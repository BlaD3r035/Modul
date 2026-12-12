# Rutas de la API. La lógica de conversión vive en logic.py y los datos en db.py.
import json

from fastapi import Depends, FastAPI, Header, Request, Response
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException
from starlette.routing import Match

from . import db, logic

# Sin redirección de "/ruta/" a "/ruta": una ruta con "/" final no existe (404).
app = FastAPI(title="Conversor de bases numéricas", version="1.0.0", redirect_slashes=False)

# CORS abierto para que frontend/index.html funcione abierto como archivo (demo local).
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])


class ApiError(Exception):
    def __init__(self, status, msg, hdrs=None):
        self.status, self.msg, self.hdrs = status, msg, hdrs


def _err(status, msg, hdrs=None):
    return JSONResponse({"error": msg}, status_code=status, headers=hdrs)


# ---------- manejadores de error: todas las respuestas de error son {"error": "..."} ----------
@app.exception_handler(ApiError)
async def on_api_error(req, exc):
    return _err(exc.status, exc.msg, exc.hdrs)


@app.exception_handler(StarletteHTTPException)
async def on_http_error(req, exc):
    if exc.status_code == 405:
        # Starlette solo informa los métodos de la primera ruta que coincide; los unimos todos.
        allowed = set()
        for route in req.app.routes:
            match, _ = route.matches(req.scope)
            if match != Match.NONE and getattr(route, "methods", None):
                allowed |= route.methods
        return _err(405, "Método no permitido en esta ruta.", {"Allow": ", ".join(sorted(allowed))})
    return _err(exc.status_code, "Ruta no encontrada." if exc.status_code == 404 else str(exc.detail), exc.headers)


# ---------- dependencias (se resuelven en el orden en que se declaran) ----------
def get_user(authorization: str | None = Header(default=None)):
    """Autenticación: devuelve el id del usuario dueño de la ficha o lanza 401."""
    if authorization and authorization.startswith("Bearer "):
        uid = db.TOKENS.get(authorization[len("Bearer "):])
        if uid is not None:
            return uid
    raise ApiError(401, "Falta una ficha de acceso válida.", {"WWW-Authenticate": 'Bearer realm="conversor"'})


async def read_body(req: Request):
    """Lee el cuerpo como JSON. Va después de la autenticación para que un 401 gane sobre un 400."""
    raw = await req.body()
    try:
        return json.loads(raw.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        raise ApiError(400, "El cuerpo no es JSON válido.")


# ---------- utilidades ----------
def _calc(body):
    """Valida el cuerpo y devuelve los campos de una conversión (sin id ni dueño)."""
    if not isinstance(body, dict):
        raise ApiError(400, "El cuerpo debe ser un objeto JSON.")
    try:
        vals = logic.convert(body.get("base"), body.get("numero"))
    except logic.DataError as e:
        raise ApiError(400, str(e))
    return {"base": body["base"], "numero": body["numero"].strip().upper(), **vals}


def _pub(conv):
    return {k: v for k, v in conv.items() if k != "uid"}  # el dueño no se expone


def _own(cid, uid):
    """Devuelve la conversión si existe (404) y pertenece al usuario (403). Llamar con el lock tomado."""
    conv = db.data["convs"].get(cid)
    if conv is None:
        raise ApiError(404, "Conversión no encontrada.")
    if conv["uid"] != uid:
        raise ApiError(403, "No puedes acceder a las conversiones de otra persona.")
    return conv


# ---------- rutas ----------
@app.get("/bases")
def list_bases():
    """RF-01: las cuatro bases de origen disponibles (el menú)."""
    return [{"nombre": name, "base": base, "simbolos": syms} for name, (base, syms) in logic.BASES.items()]


@app.post("/conversiones", status_code=201)
def create_conv(res: Response, uid: int = Depends(get_user), body=Depends(read_body)):
    fields = _calc(body)
    with db.lock:
        cid = db.data["next_id"]
        db.data["next_id"] += 1
        # Se copian solo los campos calculados: el cliente no puede imponer el id ni el dueño.
        conv = {"id": cid, "uid": uid, **fields}
        db.data["convs"][cid] = conv
        db.data["done"][uid] = db.data["done"].get(uid, 0) + 1
    res.headers["Location"] = f"/conversiones/{cid}"
    return _pub(conv)


@app.get("/conversiones")
def list_convs(uid: int = Depends(get_user)):
    with db.lock:
        mine = [c for c in db.data["convs"].values() if c["uid"] == uid]
    return [_pub(c) for c in sorted(mine, key=lambda c: c["id"])]


@app.get("/conversiones/{cid:int}")
def get_conv(cid: int, uid: int = Depends(get_user)):
    with db.lock:
        return _pub(_own(cid, uid))


@app.put("/conversiones/{cid:int}")
def replace_conv(cid: int, uid: int = Depends(get_user), body=Depends(read_body)):
    fields = _calc(body)
    with db.lock:
        _own(cid, uid)
        conv = {"id": cid, "uid": uid, **fields}
        db.data["convs"][cid] = conv
    return _pub(conv)


@app.delete("/conversiones/{cid:int}", status_code=204)
def delete_conv(cid: int, uid: int = Depends(get_user)):
    with db.lock:
        _own(cid, uid)
        del db.data["convs"][cid]
    return Response(status_code=204)


@app.get("/conversiones/{cid:int}/pasos")
def get_steps(cid: int, uid: int = Depends(get_user)):
    """RF-13, RF-14, RF-15: procedimiento de divisiones sucesivas decimal -> binario."""
    with db.lock:
        dec = _own(cid, uid)["decimal"]
    return logic.bin_steps(dec)


@app.get("/sesion")
def get_session(uid: int = Depends(get_user)):
    """RF-17: cuántas conversiones ha realizado el usuario."""
    with db.lock:
        total = db.data["done"].get(uid, 0)
    return {"usuario": uid, "total": total}

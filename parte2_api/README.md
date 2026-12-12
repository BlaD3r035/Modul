# Numeric Base Converter API (parte 2)

La app de consola de `parte1_app` expuesta como API REST con FastAPI, más su notebook de pruebas. Todo en memoria, sin bases de datos ni servicios externos.

## Estructura

```
parte2_api/
├── app/
│   ├── main.py        rutas, autenticación y manejo de errores
│   ├── logic.py       validación y conversión entre bases (sin estado)
│   └── db.py          datos en memoria y fichas de prueba
├── frontend/
│   └── index.html     interfaz web (un solo archivo) que consume la API
├── testing/
│   └── api_tests.ipynb   caja negra (HTTP real) y caja blanca (trace)
└── requirements.txt
```

## Endpoints

| Método | Ruta | Respuestas |
|---|---|---|
| GET | `/bases` | 200 (pública) |
| POST | `/conversiones` | 201 + `Location`, 400, 401 |
| GET | `/conversiones` | 200, 401 |
| GET / PUT / DELETE | `/conversiones/{id}` | 200 / 200 / 204, y 400, 401, 403, 404 |
| GET | `/conversiones/{id}/pasos` | 200, 401, 403, 404 |
| GET | `/sesion` | 200, 401 |

Cuerpo de POST y PUT: `{"base": "decimal|binaria|octal|hexadecimal", "numero": "..."}`.
Credenciales de prueba: `Authorization: Bearer ficha-ana` (usuario 1) o `ficha-beto` (usuario 2).
La respuesta de una conversión trae `id`, `base`, `numero`, `decimal`, `binaria`, `octal` y `hexadecimal`; `/pasos` trae `decimal`, `pasos`, `residuos` y `resultado`.
Todo error responde `{"error": "..."}`. Las reglas del número son las del enunciado (símbolos de la base, A-F en cualquier caso, ceros a la izquierda, máximo 1.000.000).

Decisiones de diseño:

- El cuerpo se lee a mano (no con modelos de Pydantic) para que la autenticación se resuelva antes que la validación: sin ficha responde 401 aunque el cuerpo sea inválido, y todos los errores de validación son 400 (no 422).
- Una conversión ajena responde 403 (como en `ses10api`).
- `/sesion` cuenta conversiones realizadas; borrar, reemplazar o fallar no lo cambian.

## Ejecutar

Requiere Python 3.10+. Desde la raíz del repo, con el entorno virtual:

```bash
pip install -r parte2_api/requirements.txt
cd parte2_api
uvicorn app.main:app --reload
```

Documentación interactiva en `http://127.0.0.1:8000/docs`.

## Frontend

Con la API corriendo en el puerto 8000, abre `frontend/index.html` en el navegador (doble clic). Replica el flujo de la app de consola: menú de bases, número con errores de validación, resultado en las cuatro bases, pregunta por el procedimiento de divisiones, regreso al menú y, al salir, total de conversiones e historial. El selector de usuario cambia entre Ana y Beto. La API habilita CORS para que funcione abierto como archivo.

## Ejecutar las pruebas

```bash
cd parte2_api/testing
jupyter nbconvert --to notebook --execute --inplace api_tests.ipynb
```

También se puede abrir en Jupyter y usar **Restart Kernel & Run All**. El notebook levanta la API en un puerto libre, ejecuta las pruebas y la apaga. Termina con un `assert`: si llega al final sin error, todo pasó (34 pruebas).

Todas las pruebas hacen peticiones HTTP reales al servidor (ninguna llama a las funciones del código). La cobertura se mide con `trace` dentro del servidor: `app/` queda al 100 % de líneas solo con peticiones.

Contenido: capas de la respuesta, particiones de equivalencia, valores límite, consistencia entre bases, secuencias, contrato (esquemas), seguridad (401/403, OWASP API1 y API3), propiedades HTTP (405 con `Allow`, idempotencia, tiempo) y caja blanca (casos diseñados desde las decisiones y bucles del código, ejecutados por HTTP).

# Lógica pura del conversor (sin FastAPI ni estado). Reglas: enunciado del grupo 13.
from collections import deque

LIMIT = 1_000_000
# Un número de 21 dígitos significativos vale al menos 2**20 = 1.048.576 en cualquier base >= 2.
MAX_DIGITS = 20
DIGITS = "0123456789ABCDEF"

# nombre de la base -> (valor de la base, símbolos permitidos)
BASES = {
    "decimal": (10, DIGITS[:10]),
    "binaria": (2, DIGITS[:2]),
    "octal": (8, DIGITS[:8]),
    "hexadecimal": (16, DIGITS),
}


class DataError(ValueError):
    """Dato de entrada inválido. El mensaje se devuelve al cliente tal cual."""


def check_base(name):
    if not isinstance(name, str) or name not in BASES:
        raise DataError(f"El campo 'base' debe ser una de: {', '.join(BASES)}.")
    return BASES[name][0]


def check_num(num, base_name):
    """Devuelve el número limpio (sin espacios en los extremos y en mayúscula) o lanza DataError."""
    if not isinstance(num, str):
        raise DataError("El campo 'numero' es obligatorio y debe ser texto.")
    num = num.strip().upper()
    if num == "":
        raise DataError("El campo 'numero' no puede estar vacío.")
    if "-" in num or "." in num:
        raise DataError("Solo se permiten enteros no negativos: sin signo menos ni punto decimal.")
    allowed = BASES[base_name][1]
    for sym in num:
        if sym not in allowed:
            raise DataError(f"Símbolo no permitido '{sym}' en base {base_name}.")
    return num


def to_dec(num, base):
    """RF-09: suma de cada símbolo por la base elevada a su posición (desde 0, de derecha a izquierda)."""
    total = 0
    for pos, sym in enumerate(reversed(num)):
        total += int(sym, 16) * base ** pos
    return total


def get_dec(num, base_name):
    """Valor decimal dentro del rango permitido (RF-08)."""
    msg = f"El valor no puede ser mayor que {LIMIT:,} (decimal).".replace(",", ".")
    if len(num.lstrip("0")) > MAX_DIGITS:
        raise DataError(msg)
    dec = to_dec(num, BASES[base_name][0])
    if dec > LIMIT:
        raise DataError(msg)
    return dec


def from_dec(dec, base):
    """RF-10, RF-12, RF-15: divisiones sucesivas. Devuelve (texto, pasos, residuos de abajo hacia arriba)."""
    if dec == 0:
        return "0", [], []
    steps = []
    rems = deque()
    rest = dec
    while rest > 0:
        quot, rem = divmod(rest, base)
        steps.append({"dividendo": rest, "divisor": base, "cociente": quot, "residuo": rem})
        rems.appendleft(DIGITS[rem])
        rest = quot
    return "".join(rems), steps, list(rems)


def convert(base_name, num):
    """Valida y devuelve el valor en las cuatro bases (RF-04 a RF-12)."""
    check_base(base_name)
    dec = get_dec(check_num(num, base_name), base_name)
    return {
        "decimal": dec,
        "binaria": from_dec(dec, 2)[0],
        "octal": from_dec(dec, 8)[0],
        "hexadecimal": from_dec(dec, 16)[0],
    }


def bin_steps(dec):
    """RF-14, RF-15: divisiones entre 2 y residuos leídos de abajo hacia arriba."""
    result, steps, rems = from_dec(dec, 2)
    return {"decimal": dec, "pasos": steps, "residuos": rems, "resultado": result}

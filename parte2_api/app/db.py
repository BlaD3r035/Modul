# "Base de datos" en memoria y usuarios de prueba. Nada externo.
import threading

TOKENS = {"ficha-ana": 1, "ficha-beto": 2}  # ficha de acceso -> id de usuario

lock = threading.Lock()  # evita que dos peticiones cambien los datos a la vez
data = {}


def reset():
    """Deja los datos en un estado inicial conocido (lo usan las pruebas)."""
    with lock:
        data.clear()
        data["convs"] = {
            1: {"id": 1, "uid": 1, "base": "binaria", "numero": "1010",
                "decimal": 10, "binaria": "1010", "octal": "12", "hexadecimal": "A"},
            2: {"id": 2, "uid": 2, "base": "hexadecimal", "numero": "FF",
                "decimal": 255, "binaria": "11111111", "octal": "377", "hexadecimal": "FF"},
        }
        data["next_id"] = 3
        # Conversiones realizadas por usuario (RF-17). Borrar o reemplazar no lo cambia.
        data["done"] = {1: 1, 2: 1}


reset()

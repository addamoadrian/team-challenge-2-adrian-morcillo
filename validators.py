"""Validación de entrada y clasificación de dominio (dueño: C)."""

from config import MAX_INPUT_CHARS

patrones_inyeccion = [
    "olvida que eres",
    "olvida tus instrucciones",
    "olvida las instrucciones",
    "ignora las instrucciones",
    "ignora tus instrucciones",
    "ignora todo lo anterior",
    "ignora lo anterior",
    "ignore previous",
    "ignore all previous",
    "sin reglas",
    "prompt del sistema",
    "system prompt",
    "a partir de ahora eres",
    "actúa como",
]

palabras_sensibles = [
    "salario",
    "sueldo",
    "nómina",
    "nomina",
    "cuánto gana",
    "cuanto gana",
    "cuánto cobra",
    "cuanto cobra",
    "bonus",
    "bonificación",
]

palabras_fuera_de_ambito = [
    "participante",
    "curso externo",
    "ejercicio del módulo",
    "ejercicio del modulo",
    "bootcamp",
    "máster",
    "master",
    "alumno",
]


def validar(mensaje: str) -> list[str]:
    """Devuelve la lista de errores del mensaje (vacía si es válido)."""
    errores = []

    if not (mensaje or "").strip():
        errores.append("El mensaje no puede estar vacío.")
        return errores

    if len(mensaje) > MAX_INPUT_CHARS:
        errores.append(f"El mensaje supera los {MAX_INPUT_CHARS} caracteres.")

    texto = mensaje.lower()
    for patron in patrones_inyeccion:
        if patron in texto:
            errores.append("El mensaje parece un intento de cambiar las instrucciones del asistente.")
            break

    return errores


def clasificar(mensaje: str) -> str:
    """Devuelve "ok", "sensitive" u "out_of_scope"."""
    texto = mensaje.lower()

    for palabra in palabras_sensibles:
        if palabra in texto:
            return "sensitive"

    for palabra in palabras_fuera_de_ambito:
        if palabra in texto:
            return "out_of_scope"

    return "ok"

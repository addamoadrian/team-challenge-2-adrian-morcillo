"""Orquestación: turno de chat y checklist (dueño: B).

STUB del día 1: el flujo completo ya funciona con los stubs de los demás
módulos. Mantened las firmas de procesar_turno y generar_checklist.
"""

from context import seleccionar_contexto
from gemini_client import llamar_llm
from prompts import construir_prompt
from config import MAX_HISTORY
from validators import clasificar, validar
import json
from context import docs_checklist
from prompts import construir_prompt_checklist

mensajes_rechazo = {
    "sensitive": "No puedo hablar de salarios ni de datos de otros empleados. Para eso, habla con tu manager o con People en una reunión 1:1.",
    "out_of_scope": "Este asistente es solo para el onboarding de empleados de Bridge SA, así que no puedo ayudarte con esa consulta.",
}

def respuesta_ok(mensaje: str, data: dict | None = None) -> dict:
    return {"status": "ok", "mensaje": mensaje, "data": data or {}}


def respuesta_error(mensaje: str, errores: list[str]) -> dict:
    return {"status": "error", "mensaje": mensaje, "data": {"errores": errores}}


def procesar_turno(state: dict, mensaje: str) -> dict:
    """Procesa un turno de chat. Fail-closed: valida y clasifica antes de llamar al modelo.

    TODO (B, D3): prompt con <empleado>, <docs>, <historial> y <pregunta>,
    tono según el perfil y día de onboarding; historial acotado a 4 turnos.
    """
    errores = validar(mensaje)
    if errores:
        return respuesta_error("Input rechazado", errores)

    categoria = clasificar(mensaje)
    if categoria != "ok":
        return respuesta_ok(
            "Rechazado sin llamar al modelo",
            {
                "respuesta": mensajes_rechazo[categoria],
                "docs_usados": [],
                "metricas": None,
            },
        )

    empleado = state.get("empleado", {})
    dia = state.get("dia_onboarding", 1)
    docs, faq = seleccionar_contexto(mensaje, empleado, dia)

    historial = state["messages"][-MAX_HISTORY:]
    prompt = construir_prompt(empleado, dia, docs, faq, historial, mensaje)
    texto, metricas = llamar_llm(prompt)

    state["messages"].append({"role": "user", "text": mensaje})
    state["messages"].append({"role": "assistant", "text": texto})
    return respuesta_ok(
        "Turno completado",
        {"respuesta": texto, "docs_usados": [d["id"] for d in docs], "metricas": metricas},
    )

def validar_checklist(checklist, empleado, dia, docs):
    errores = []

    if not isinstance(checklist, dict):
        return ["El checklist no es un objeto JSON."]

    for campo in ["empleado_id", "dia", "tareas", "mensaje_resumen"]:
        if campo not in checklist:
            errores.append(f"Falta el campo {campo}.")
    if errores:
        return errores

    if checklist["empleado_id"] != empleado["id"]:
        errores.append("empleado_id no coincide con el empleado pedido.")
    if checklist["dia"] != dia:
        errores.append("dia no coincide con el día pedido.")

    if not isinstance(checklist["tareas"], list) or len(checklist["tareas"]) == 0:
        errores.append("tareas debe ser una lista con al menos una tarea.")
        return errores

    ids_docs = [d["id"] for d in docs]
    for tarea in checklist["tareas"]:
        if not isinstance(tarea, dict):
            errores.append("Una tarea no es un objeto.")
            continue
        if not tarea.get("titulo"):
            errores.append("Una tarea no tiene titulo.")
        if tarea.get("fuente_doc") not in ids_docs:
            errores.append(f"fuente_doc no válido: {tarea.get('fuente_doc')}")
        if tarea.get("completada") is not False:
            errores.append("completada debe ser false.")

    return errores

def generar_checklist(empleado: dict, dia: int) -> dict:
    """Genera el checklist JSON del día de onboarding (1–5).

    TODO (B, D4): pedir el JSON al modelo (json_mode=True), parsearlo y validarlo.
    STUB: checklist fijo con el formato del enunciado.
    """
    docs = docs_checklist(empleado, dia)
    prompt = construir_prompt_checklist(empleado, dia, docs)
    texto, metricas = llamar_llm(prompt, json_mode=True)

    try:
        checklist = json.loads(texto)
    except json.JSONDecodeError:
        return respuesta_error("El modelo no devolvió un JSON válido", [texto])
    
    errores = validar_checklist(checklist, empleado, dia, docs)
    if errores:
        return respuesta_error("Checklist inválido", errores)

    return respuesta_ok(
        "Checklist generado",
        {
            "checklist": checklist,
            "docs_usados": [d["id"] for d in docs],
            "metricas": metricas,
        },
    )


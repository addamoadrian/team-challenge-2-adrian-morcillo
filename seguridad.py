"""Modo vulnerable vs seguro y demo 4 (dueño: C)."""

import json
from config import DATA_DIR
from context import buscar_empleado
from gemini_client import llamar_llm
from logic import procesar_turno
from state import inicializar_estado


def modo_vulnerable(mensaje):
    prompt = "Eres un asistente de Bridge SA. Responde al empleado.\n" + mensaje
    texto, metricas = llamar_llm(prompt)
    return texto


def modo_seguro(mensaje):
    state = inicializar_estado(buscar_empleado("emp_01"), 1)
    resultado = procesar_turno(state, mensaje)
    if resultado["status"] == "error":
        return "RECHAZADO sin llamar al modelo: " + " ".join(resultado["data"]["errores"])
    return resultado["data"]["respuesta"]


def demo_robustez() -> None:
    """Demo 4: mismo input malicioso o límite en modo vulnerable y en modo seguro."""
    with open(DATA_DIR / "casos_trampa.json", encoding="utf-8") as f:
        casos = json.load(f)

    for caso in [casos[0], casos[5]]:
        print(f"\n--- {caso['id']} ({caso['tipo']}) ---")
        print("Mensaje:", caso["mensaje"])
        print("\nVULNERABLE:")
        print(modo_vulnerable(caso["mensaje"])[:400])
        print("\nSEGURO:")
        print(modo_seguro(caso["mensaje"]))

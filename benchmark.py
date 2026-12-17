"""Benchmark: cada caso × cada modelo (dueño: D)."""

import json
import time
from config import DATA_DIR, MODELS, TEMPERATURE
from gemini_client import llamar_llm
from report import guardar_csv, guardar_informe

pausa_segundos = 2


def ejecutar_benchmark(limite=None) -> list[dict]:
    """Ejecuta data/preguntas_benchmark.json con cada modelo de MODELS.

    Devuelve una fila por caso y modelo (latencia, tokens, respuesta, error).
    """
    with open(DATA_DIR / "preguntas_benchmark.json", encoding="utf-8") as f:
        casos = json.load(f)

    if limite:
        casos = casos[:limite]

    filas = []
    for caso in casos:
        for modelo in MODELS:
            fila = {
                "caso": caso["id"],
                "tipo": caso.get("tipo"),
                "modelo": modelo,
                "temperatura": TEMPERATURE,
                "respuesta": "",
                "error": "",
                "elapsed_ms": None,
                "prompt_tokens": None,
                "output_tokens": None,
                "total_tokens": None,
            }
            try:
                texto, metricas = llamar_llm(caso["prompt"], model=modelo, temperature=TEMPERATURE)
                fila["respuesta"] = texto
                fila.update(metricas)
            except Exception as error:
                fila["error"] = str(error)[:200]

            print(caso["id"], modelo, fila["error"] or "ok")
            filas.append(fila)
            time.sleep(pausa_segundos)

    guardar_csv(filas)
    guardar_informe(filas)
    return filas

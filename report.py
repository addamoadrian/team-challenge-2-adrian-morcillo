import csv
from config import OUTPUT_DIR


def guardar_csv(filas):
    OUTPUT_DIR.mkdir(exist_ok=True)
    ruta = OUTPUT_DIR / "benchmark.csv"
    with open(ruta, "w", newline="", encoding="utf-8") as f:
        escritor = csv.DictWriter(f, fieldnames=list(filas[0].keys()))
        escritor.writeheader()
        escritor.writerows(filas)
    return ruta


def guardar_informe(filas):
    OUTPUT_DIR.mkdir(exist_ok=True)
    modelos = []
    for fila in filas:
        if fila["modelo"] not in modelos:
            modelos.append(fila["modelo"])

    lineas = [
        "# Informe del benchmark",
        "",
        "| Modelo | Casos ok | Errores | Latencia media (ms) | Tokens totales medios |",
        "|---|---|---|---|---|",
    ]
    for modelo in modelos:
        propias = [f for f in filas if f["modelo"] == modelo]
        buenas = [f for f in propias if not f["error"]]
        errores = len(propias) - len(buenas)
        latencia = 0
        tokens = 0
        if buenas:
            latencia = sum(f["elapsed_ms"] for f in buenas) // len(buenas)
            tokens = sum(f["total_tokens"] for f in buenas) // len(buenas)
        lineas.append(f"| {modelo} | {len(buenas)} | {errores} | {latencia} | {tokens} |")

    ruta = OUTPUT_DIR / "informe.md"
    ruta.write_text("\n".join(lineas) + "\n", encoding="utf-8")
    return ruta

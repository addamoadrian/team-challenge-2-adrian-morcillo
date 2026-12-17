"""Carga y selección de contexto (dueño: A).

STUB del día 1: la carga de datos ya funciona; la selección devuelve los primeros
documentos sin filtrar. Mantened la firma de seleccionar_contexto.
"""

import json

from config import DATA_DIR, MAX_DOCS, MAX_FAQ


def _cargar(nombre: str) -> list[dict]:
    with (DATA_DIR / nombre).open(encoding="utf-8") as f:
        return json.load(f)


def cargar_docs() -> list[dict]:
    return _cargar("onboarding_docs.json")


def cargar_faq() -> list[dict]:
    return _cargar("faq_onboarding.json")


def buscar_empleado(empleado_id: str) -> dict:
    for emp in _cargar("empleados_demo.json"):
        if emp["id"] == empleado_id:
            return emp
    raise ValueError(f"Empleado no encontrado: {empleado_id}")

palabras_vacias = ["qué", "que", "cómo", "como", "cuál", "cual", "dónde", "donde",
                   "cuándo", "cuando", "uno", "una", "los", "las", "del", "por",
                   "para", "con", "mis", "tengo", "puedo", "hay","día", "dia", "días", "dias", "hoy", "hacer", "voy", "tercer"]

def sacar_palabras(texto):
    texto = texto.lower()
    palabras = []
    for palabra in texto.split():
        palabra = palabra.strip("¿?¡!.,;:()")
        if len(palabra) > 2 and palabra not in palabras_vacias:
            palabras.append(palabra)
    return palabras

def puntuar_doc(doc, palabras, empleado):
    texto = doc["titulo"].lower() + " " + " ".join(doc["tags"]).lower() + " " + doc["cuerpo"].lower()
    puntos = 0
    for palabra in palabras:
        if palabra in texto:
            puntos = puntos + 1
    if puntos > 0 and doc["departamento"] == empleado["departamento"]:
        puntos = puntos + 1
    return puntos

def puntuar_faq(faq, palabras):
    texto = faq["pregunta"].lower() + " " + " ".join(faq["tags"]).lower()
    puntos = 0
    for palabra in palabras:
        if palabra in texto:
            puntos = puntos + 1
    return puntos


def por_puntos(par):
    return par[0]

def seleccionar_contexto(consulta: str, empleado: dict, dia: int) -> tuple[list[dict], list[dict]]:
    """Devuelve (docs, faq) relevantes para la consulta, el empleado y el día.

    TODO (A, D2): filtrar por departamento del empleado, keywords de la consulta
    y día de onboarding; máximo MAX_DOCS docs y MAX_FAQ FAQ.
    """
    palabras = sacar_palabras(consulta)

    docs_con_puntos = []
    for doc in cargar_docs():
        puntos = puntuar_doc(doc, palabras, empleado)
        if puntos > 0:
            docs_con_puntos.append((puntos, doc))
    docs_con_puntos.sort(key=por_puntos, reverse=True)

    docs = []
    for par in docs_con_puntos[:MAX_DOCS]:
        docs.append(par[1])

    if len(docs) == 0 and ("hoy" in consulta.lower() or "día" in consulta.lower()):
        docs = docs_checklist(empleado, dia)[:MAX_DOCS]

    faq_con_puntos = []
    for faq in cargar_faq():
        puntos = puntuar_faq(faq, palabras)
        if puntos > 0:
            faq_con_puntos.append((puntos, faq))
    faq_con_puntos.sort(key=por_puntos, reverse=True)

    faq = []
    for par in faq_con_puntos[:MAX_FAQ]:
        faq.append(par[1])

    return docs, faq

docs_generales_por_dia = {
    1: ["doc_bienvenida_01", "doc_it_01", "doc_it_02"],
    2: [],
    3: ["doc_people_01"],
    4: [],
    5: [],
}


def docs_checklist(empleado, dia):
    ids = docs_generales_por_dia.get(dia, [])
    elegidos = []
    for doc in cargar_docs():
        if doc["id"] in ids or doc["departamento"] == empleado["departamento"]:
            elegidos.append(doc)
        elif empleado["modalidad"] == "remoto" and doc["id"] == "doc_rrhh_02":
            elegidos.append(doc)
    return elegidos

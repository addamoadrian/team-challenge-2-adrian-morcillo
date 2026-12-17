"""Cliente del LLM (dueño: B).

STUB del día 1: devuelve datos de prueba sin llamar a la API, para que el resto
del equipo pueda trabajar desde el primer día. Mantened la firma.
"""

from config import MODEL, TEMPERATURE
import time
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client(http_options=types.HttpOptions(timeout=60000))

def llamar_llm(
    prompt: str,
    *,
    model: str = MODEL,
    temperature: float = TEMPERATURE,
    json_mode: bool = False,
) -> tuple[str, dict]:
    """Llama al modelo y devuelve (texto, metricas).

    metricas: {"elapsed_ms", "prompt_tokens", "output_tokens", "total_tokens"}.
    Con json_mode=True el texto debe ser un JSON válido.

    TODO (B, D2): sustituir el stub por la llamada real a Gemini (google-genai),
    con la clave cargada desde .env y midiendo latencia y tokens.
    """

    if json_mode:
        tipo = "application/json"
    else:
        tipo = "text/plain"

    opciones = types.GenerateContentConfig(
        temperature=temperature,
        response_mime_type=tipo,
    )

    inicio = time.time()
    respuesta = client.models.generate_content(
        model=model,
        contents=prompt,
        config=opciones,
    )
    fin = time.time()

    uso = respuesta.usage_metadata
    metricas = {
        "elapsed_ms": int((fin - inicio) * 1000),
        "prompt_tokens": uso.prompt_token_count,
        "output_tokens": uso.candidates_token_count,
        "total_tokens": uso.total_token_count,
    }

    return respuesta.text, metricas
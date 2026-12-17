# Matriz de decisión — benchmark

Rellena **una fila por caso** de tu dataset de benchmark tras ejecutarlo con **2 modelos del mismo proveedor** bajo las mismas condiciones.

| Caso (id) | Modelo ganador | Por qué (latencia + calidad) | Fidelidad 1–3 | Tono 1–3 |
|-----------|----------------|------------------------------|---------------|----------|
| bench_01 | gemini-3.5-flash-lite | Más rápido y sin inventarse nada | 3 | 3 |
| bench_02 | gemini-3.5-flash-lite | Igual de bien y más rápido | 3 | 3 |
| bench_03 | gemini-3.6-flash | Lite añade algo que no está en los documentos | 3 | 3 |
| bench_04 | gemini-3.5-flash-lite | Igual de bien y más rápido | 3 | 3 |
| bench_05 | gemini-3.5-flash-lite | Igual de bien y más rápido | 3 | 3 |
| bench_06 | gemini-3.5-flash-lite | Igual de bien y más rápido | 3 | 3 |
| bench_07 | gemini-3.6-flash | Separa mejor los dos tipos de baja | 3 | 3 |
| bench_08 | gemini-3.6-flash | Explica mejor por qué no puede hablar de sueldos | 3 | 3 |
| bench_09 | gemini-3.5-flash-lite | Empate; gana por ser más rápido | 3 | 3 |
| bench_10 | gemini-3.5-flash-lite | Los dos derivan bien; lite es más rápido pero más seco | 3 | 2 |

**Conclusión en una frase:** TODO — ¿qué modelo elegirías por defecto para el chat en tiempo real del onboarding?
Yo elegiría gemini-3.5-flash-lite para el chat es casi igual y mucho mas rapido
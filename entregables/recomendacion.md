# Recomendación — Employee Onboarding Assistant

## Caso de uso

Hemos hecho un asistente para los que acaban de entrar en TheBridge SA. Les resuelve dudas del día a día con los documentos de la empresa y les prepara la lista de cosas que tienen que hacer cada día. Lo que no puede hacer es hablar de sueldos, atender a gente de fuera o inventarse una política. Si no lo sabe,les manda a onboarding@bridgesa.exampl

## ¿Por qué un LLM de texto y no otra familia de modelo?

Porque un LLM es un modelo de ia especializado en lenguaje, no ibamos a poner un VLM que no tiene sentido. Hemos cogido un LLM generico como Gemini y mediante reglas lo hemos convertido en un asistente personalizado

## Modelo recomendado para producción

gemini-3.5-flash-lite

## Modelo alternativo (opcional)

gemini-3.6-flash para los checklists que no tienen prisa. No lo hemos probado todavía

## Trade-off principal

Lite contesta en menos de un segundo el otro tarda unos seis y gasta menos de la mitad de tokens. Lo que perdemos es muy poco: 103 puntos sobre 120, frente a 107 del otro. Además, el grande tampoco es perfecto, porque tambien invento algun dato

## ¿Qué pasaría si duplicáramos el tráfico?

Pues que gastaríamos el doble de tokens, y mucho más con el modelo grande, que gasta más en cada consulta. Además, con la cuota gratis nos quedaríamos cortos enseguida, así que habría que pasar a pagar

## Riesgo o condición

Antes de pasarlo a prod. tendríamos que hacer muchas mas pruebas, ya que cada vez el prompt-injection es peor

## Bonus (opcional) · Resumen del historial


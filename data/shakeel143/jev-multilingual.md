# shakeel143/jev-multilingual

## Resumen

Jev-Multilingual es un modelo de clasificación de texto desarrollado por Shakeel Ahmed Sanjrani como una extensión afinada del modelo upstream muhammadnoman76/jev-urdu, creado por Muhammad Noman y LughaatNLP. Está diseñado para tomar decisiones estructuradas sobre texto en urdu, sindhi (en escritura perso-árabe) y sindhi romanizado, devolviendo etiquetas de decisión con probabilidades asociadas en lugar de generar respuestas conversacionales. El modelo cubre tareas como análisis de sentimiento, triaje y prioridad, clasificación temática, verificación de afirmaciones, consentimiento y detección de inyección de instrucciones.

La arquitectura se basa en la familia ModernBERT (etiquetada como mmBERT en la model card), con 321.908.998 parámetros totales según los metadatos del Hub y un tamaño de repositorio de 2,0 GB. El modelo se distribuye bajo licencia Apache-2.0 y está pensado para aplicaciones que reciben texto multiforme en entornos de lengua urdu y sindhi, incluyendo texto romanizado e informal generado por usuarios.

Su relevancia actual radica en que aborda un nicho poco cubierto: el procesamiento de sindhi romanizado, que carece de una ortografía estandarizada, y la resolución de contradicciones léxicas en sindhi. La adaptación reporta mejoras en pares de contradicción controlados y una preservación del 100 % en su suite de regresión en urdu, aunque estos resultados proceden de conjuntos de evaluación propios y limitados, no de benchmarks públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (etiquetada como mmBERT en la model card) |
| Parametros totales | 321.908.998 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | urdu (ur), sindhi (sd), sindhi romanizado (evaluado por la ruta de sindhi) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de muhammadnoman76/jev-urdu, un modelo de decisión estructurada construido sobre una arquitectura de tipo ModernBERT (denominada mmBERT en la documentación), y se afina para extender la arquitectura de decisiones Jev al sindhi en escritura perso-árabe y al sindhi romanizado. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; tampoco se detalla la longitud de contexto soportada.

La innovación técnica destacable es la adaptación específica del vocabulario y los patrones ortográficos informales del sindhi romanizado, así como la definición de presets de tarea escritos específicamente para sindhi en lugar de traducir mecánicamente las cadenas del urdu. La model card menciona además una investigación de la contradicción léxica y de antónimos en sindhi, con una mejora reportada en un par de contradicción controlado (de 0/2 a 2/2) y una suite de regresión en urdu preservada al 100 % sobre los controles evaluados.

## Capacidades

- Clasificación de sentimiento y detección de insatisfacción en urdu, sindhi y sindhi romanizado.
- Triaje y priorización de incidencias, incluyendo detección de solicitud de agente humano.
- Clasificación temática o de dominio en sindhi y sindhi romanizado.
- Verificación de afirmaciones frente a un contexto (relación entre claim y contexto) en urdu y sindhi.
- Detección de consentimiento y autorización en urdu y sindhi.
- Detección de inyección de instrucciones (prompt injection) en urdu y sindhi.
- Interfaz tipada de decisión con salida de etiqueta más probabilidades del modelo, en lugar de generación de texto conversacional.
- API sensible al idioma mediante el parámetro `lang` (`ur` o `sd`), con el sindhi romanizado encauzado por la ruta de sindhi.
- No se documentan capacidades de generación de texto libre, razonamiento multi-paso, tool calling, visión ni audio.

## Casos de uso

- Análisis de sentimiento en atención al cliente: el modelo permite clasificar mensajes de usuarios en urdu, sindhi o sindhi romanizado y detectar insatisfacción, lo que resulta adecuado para bandejas de soporte que reciben texto multiforme e informal.
- Triaje y priorización de tickets: mediante `triage(text, lang=...)` se puede asignar prioridad y detectar solicitudes de agente humano, integrándose en sistemas de gestión de incidencias para enrutar casos críticos.
- Clasificación temática de contenido en sindhi: la tarea `topic` permite etiquetar por dominio textos en sindhi perso-árabe y romanizado, útil para moderación, catalogación o análisis de feedback.
- Verificación de afirmaciones en contextos locales: `check_claim(context, claim, lang=...)` permite comprobar la relación entre una afirmación y un contexto en urdu o sindhi, aplicable a sistemas de verificación de información.
- Detección de inyección de instrucciones en pipelines LLM: `detect_injection(text)` actúa como filtro previo en aplicaciones que reciben entrada de usuario en urdu o sindhi antes de pasarla a un modelo generativo.
- Control de consentimiento y autorización: `consent(text)` permite clasificar si un mensaje contiene permiso o autorización, útil en flujos de registro, consentimiento de datos o atención automatizada.
- Normalización de entrada romanizada: al evaluar vocabulario y patrones ortográficos informales del sindhi romanizado, el modelo sirve para procesar texto de redes sociales o mensajería sin normalización previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card únicamente reporta evaluaciones controladas propias:

| Evaluacion | Resultado reportado |
|---|---|
| Par de contradicción en sindhi (temperatura: گرم ↔ ٿڌي) | 0/2 → 2/2 tras la adaptación |
| Suite de regresión en urdu (controles positivo, negativo y neutro) | 100 % preservado |

Estos resultados corresponden a conjuntos de evaluación controlados y limitados, no a benchmarks públicos comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 321,9 millones de parámetros y pesos en safetensors (repositorio de 2,0 GB), la inferencia en precisión completa requiere del orden de 1,3 GB solo para pesos, más overhead de activaciones y framework.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, el modelo es compatible con GPUs de consumo, aunque no se documentan modelos concretos.
- Compatibilidad con GPU de consumo: previsiblemente sí por el tamaño del modelo, pero no confirmado en la documentación.
- Opciones de despliegue: la vía documentada es la librería `jev_urdu`, instalable desde el subdirectorio `library` del repositorio (`pip install "git+https://huggingface.co/shakeel143/jev-multilingual#subdirectory=library"`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shakeel143/jev-multilingual | 321,9 M | no disponible | Clasificación/decisión multilingüe (ur, sd, sd romanizado) | Apache-2.0 | Hugging Face |
| muhammadnoman76/jev-urdu | no disponible | no disponible | Decisión estructurada en urdu | no disponible | Hugging Face |
| Modelos de clasificación multilingües genéricos (p. ej. mBERT, XLM-R) | no disponible en esta ficha | no disponible | Clasificación de texto multilingüe | variable | Hugging Face |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; no se han publicado métricas comparables frente a otros modelos.

## Limitaciones y advertencias

- El modelo está diseñado para decisiones estructuradas, no para generación de texto conversacional; no debe emplearse como sustituto de un LLM generativo.
- Los resultados reportados (contradicción 2/2, regresión urdu 100 %) proceden de conjuntos de evaluación controlados y pequeños; no deben interpretarse como comprensión general de antónimos ni como garantía de ausencia de regresión en otros datos.
- El sindhi romanizado carece de ortografía estandarizada, por lo que la cobertura de variantes de escritura puede ser incompleta.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las etiquetas de decisión y probabilidades pueden ser erróneas en entradas fuera de distribución o muy informales.
- Sesgos conocidos: no documentados en la información disponible.
- Limitaciones de idioma: la cobertura declarada se limita a urdu y sindhi (incluido el romanizado); no se documentan otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar la licencia del modelo upstream y del subdirectorio `library` del repositorio.
- Para producción: verificar el rendimiento en el dominio concreto antes de desplegar, dado que las evaluaciones publicadas son limitadas y el modelo tiene 0 descargas y 1 like en el Hub en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shakeel143/jev-multilingual
- Modelo upstream: https://huggingface.co/muhammadnoman76/jev-urdu
- Licencia Apache-2.0 (repositorio): https://huggingface.co/shakeel143/jev-multilingual/blob/main/library/LICENSE
- Logo del modelo: https://huggingface.co/shakeel143/jev-multilingual/resolve/main/assets/jev-multilingual-logo.png

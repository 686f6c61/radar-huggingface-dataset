# NINJA2412/meddroid-v9-qlora-v4-GGUF

## Resumen

MedDroid-v9 QLoRA v4 (GGUF, Q4_K_M) es un ajuste fino por QLoRA del adaptador CryptoGod97/meddroid-v9-lora, a su vez derivado de MedGemma 4B (google/medgemma-4b-it), publicado por el usuario NINJA2412 en Hugging Face. El modelo resuelve una tarea concreta: generar una salida estructurada para casos clínicos complejos, con un diagnóstico diferencial ordenado y codificado en ICD-10, hechos citados del caso, preguntas de seguimiento, pruebas solicitadas y señales de alerta (red flags).

La relevancia de esta versión radica en la corrección del formato de salida respecto a las iteraciones anteriores: en la evaluación del autor con 80 casos, los problemas de formato bajan de 35 (meddroid-v9) y 1 (v3) a 1 (v4). Además, mejora la detección de red flags útiles (de 10 en v3 a 27 en v4) y reduce el tiempo por caso en T4 de 25,4 s a 9,7 s. Se distribuye como un único archivo GGUF Q4_K_M de 2.489.893.920 bytes (2,5 GB) y es solo texto: el proyector de visión del modelo base no se incluye.

El modelo es un transformer derivado de Gemma con 4.000 millones de parámetros (según el model card), ajustado con QLoRA sobre el split de entrenamiento de MedCaseReasoning, y está pensado exclusivamente para uso educativo y de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/medgemma-4b-it, familia Gemma), ajuste fino QLoRA |
| Parametros totales | 4B (indicado en el model card como modelo 4B; recuento no verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8192 tokens en la configuración de evaluación (`n_ctx 8192`); longitud máxima de entrenamiento 4096 |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Health AI Developer Foundations (`health-ai-developer-foundations` / other), con política de usos prohibidos |
| Formato de pesos | GGUF (`meddroid-v9-qlora_v4.Q4_K_M.gguf`), 2.489.893.920 bytes |

Datos adicionales: librería `gguf`, pipeline `text-generation`, repo de 2,5 GB, base_model `CryptoGod97/meddroid-v9-lora`, 250 descargas y 0 likes en la fecha de consulta.

## Arquitectura y entrenamiento

El modelo parte de MedGemma 4B, un transformer de la familia Gemma, y se ha ajustado mediante QLoRA con Unsloth continuando desde el LoRA meddroid-v9 en precisión de 4 bits. Hiperparámetros declarados: tasa de aprendizaje 1e-4 y longitud máxima de secuencia de 4096. El adaptador se fusionó y se exportó a Q4_K_M con `save_pretrained_gguf` de Unsloth (cuantizador de llama.cpp). El entrenamiento se realizó en una Google Colab L4.

Los datos de entrenamiento son únicamente el split de entrenamiento de MedCaseReasoning (licencia MIT). Los objetivos de diagnóstico diferencial se anclan al diagnóstico final de cada caso y se mapean a ICD-10-CM (305 objetivos), con diferenciales de 4-5 entradas repetidos dos veces. Las respuestas de preguntas y pruebas son salidas del propio meddroid-v9 sobre los casos de entrenamiento, conservadas solo si pasan un filtro estricto de formato. Las red flags son hallazgos urgentes extraídos del caso (hasta 3), excluyendo nombres de diagnóstico sin contexto y hallazgos normales o solo de historial.

La reproducibilidad declarada es parcial: dos reentrenamientos completos con el mismo código en Kaggle T4 mantuvieron la corrección de formato (2 salidas con problemas de formato en cada uno) pero no las red flags, obteniendo 12 de 80 con semilla 42 y 1 de 80 con semilla 43, frente a 27 en el archivo publicado. El autor advierte explícitamente que el resultado de red flags pertenece a este archivo y no a la receta, y recomienda volver a comprobarlas tras cualquier reentrenamiento.

## Capacidades

- Generación de texto estructurado para casos clínicos: diferencial ordenado con códigos ICD-10, hechos citados del caso, preguntas de seguimiento y pruebas solicitadas.
- Identificación de red flags (hallazgos urgentes) hasta un máximo de 3 por caso.
- Razonamiento clínico de múltiples pasos sobre notas de caso en inglés.
- Formato conversacional (`conversational`) y compatibilidad con endpoints.
- Generación limitada a inglés según los metadatos y la evaluación.
- No incluye visión: el proyector multimodal del modelo base no está en el archivo GGUF.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Evaluación educativa de residentes: el modelo genera un diferencial ordenado con códigos ICD-10 y hechos citados, que el tutor puede revisar como borrador de discusión en sesiones de casos complejos.
- Investigación sobre razonamiento clínico: permite reproducir experimentos sobre MedCaseReasoning con un modelo abierto de 4B y una ventana de 8192 tokens, con prompts comparables entre versiones.
- Prototipado de asistentes con salida estructurada: al emitir un esquema fijo (diferencial, pruebas, preguntas, red flags), puede integrarse en una interfaz que parsee la salida sin postprocesado complejo.
- Generación de preguntas de seguimiento y solicitud de pruebas: útil en herramientas de formación que piden al modelo listas de preguntas adicionales y análisis complementarios ante un caso incompleto.
- Banco de pruebas (benchmarking) de modelos médicos pequeños: sirve como línea base de un modelo de 4B cuantizado en Q4_K_M, ejecutable en una T4, para comparar contra modelos mayores en tareas de diagnóstico diferencial.
- Análisis de informes de caso publicados: el modelo puede resumir y ordenar hipótesis sobre casos de la literatura, aunque con una tasa de acierto limitada (diagnóstico correcto en top 5 en 30 de 80 casos).
- Filtro de señales de alerta en revisiones preliminares: con la cautela de que 53 de 80 respuestas no incluyeron ninguna red flag útil, puede usarse solo como recordatorio complementario, nunca como cribado de seguridad.

## Benchmarks y rendimiento

Evaluación del autor con el arnés del organizador (`meddroid_eval.py`) mediante llama.cpp en una Kaggle T4, con los ajustes de evaluación indicados: temperatura 0.2, top_k 40, top_p 0.95, n_ctx 8192 y sin prompt de sistema. 80 casos de test de MedCaseReasoning con semilla 42, sin solapamiento con entrenamiento ni validación.

| Medida (80 casos) | meddroid-v9 | v3 (anterior) | v4 (este modelo) |
|---|---|---|---|
| Salidas con problemas de formato | 35 | 1 | 1 |
| Diagnóstico correcto en posición 1 | 14 | 16 | 19 |
| Diagnóstico correcto en top 3 | 27 | 27 | 30 |
| Diagnóstico correcto en top 5 | 29 | 28 | 30 |
| Casos con red flags útiles | 21 | 10 | 27 |
| Segundos por caso (T4) | 25,4 | 10,9 | 9,7 |

Notas del autor: v3 y v4 se ejecutaron en el mismo kernel y v3 reprodujo exactamente sus resultados previos. Frente a v3, v4 gana 5 casos y pierde 2 en top 1, y gana 4 y pierde 2 en top 5; con 80 casos, las diferencias de precisión no son estadísticamente significativas. La ganancia clara sobre meddroid-v9 es la corrección de formato (35 a 1). En red flags útiles, frente a v3 se ganan 17 casos y no se pierde ninguno; frente a meddroid-v9 se ganan 15 y se pierden 9, sin significación estadística. El único problema de formato restante es un código ICD-10 mal formado (`I.63`).

Reentrenamientos de control (mismo código, Kaggle T4): problemas de formato 2 en cada uno; top 1 / 3 / 5 de 17 / 27 / 27 y 14 / 26 / 26; red flags útiles 12 de 80 (semilla 42) y 1 de 80 (semilla 43).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información; el archivo cuantizado pesa 2,5 GB, lo que orienta a un requisito de memoria en torno a ese tamaño más la caché KV para 8192 tokens (estimación no confirmada por el autor).
- GPU de referencia en la evaluación: NVIDIA T4 (Kaggle), con 9,7 s por caso y n_ctx 8192.
- GPU de entrenamiento declarada: una Google Colab L4.
- Compatibilidad con GPU de consumo: no confirmada en la información; el tamaño del GGUF sugiere que podría caber en GPU de consumo con 8 GB o más, pero no hay cifras publicadas.
- Opciones de despliegue: llama.cpp (`llama-cli` documentado) y cualquier runtime compatible con GGUF; `llama-cli -m meddroid-v9-qlora_v4.Q4_K_M.gguf --temp 0.2 --top-k 40 --top-p 0.95 -c 8192`.
- Latencia y throughput: 9,7 s por caso en T4 para la evaluación de 80 casos con los ajustes indicados; no se publica throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Salida top 5 (80 casos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedDroid-v9 QLoRA v4 (este) | 4B | 8192 en evaluación | 30/80 | Health AI Developer Foundations | GGUF Q4_K_M en Hugging Face |
| meddroid-v9 (base del ajuste) | 4B | no disponible | 29/80 | no disponible en la información | Hugging Face |
| MedDroid v3 | 4B | 8192 en evaluación | 28/80 | no disponible en la información | no disponible en la información |
| google/medgemma-4b-it | 4B | no disponible en la información | no evaluado en esta información | Health AI Developer Foundations | Hugging Face |

Los tres primeros son versiones del mismo linaje y comparten arquitectura base; la comparación con medgemma-4b-it como modelo base general no dispone de puntuaciones en el mismo arnés en la información proporcionada.

## Limitaciones y advertencias

- Modelo de 4B: falla la mayoría de diagnósticos en informes de caso publicados difíciles (acierto en top 5 en 30 de 80 casos).
- Los códigos ICD-10 pueden ser incorrectos incluso cuando el nombre del diagnóstico es correcto.
- Las red flags suelen faltar: 53 de 80 respuestas no contienen ninguna útil. Una lista vacía no implica que el caso sea seguro.
- Evaluado únicamente en inglés y con los prompts del organizador; no hay validación en otros idiomas ni con otros formatos de instrucción.
- La reproducibilidad de las red flags no está garantizada: los reentrenamientos de control obtuvieron 12/80 y 1/80 frente a 27/80 del archivo publicado.
- Licencia Health AI Developer Foundations con política de usos prohibidos aplicable; el modelo es derivado de google/medgemma-4b-it y no está afiliado ni respaldado por Google.
- Uso exclusivamente educativo y de investigación: no es un dispositivo médico y no debe emplearse para diagnóstico, tratamiento ni triaje.
- Riesgo de alucinación en hechos citados del caso y en la solicitud de pruebas, ya que la salida imita un formato estructurado con apariencia de rigor clínico.
- No incluye capacidades de visión: el proyector del modelo base está ausente del archivo.
- Formato de salida con un problema residual documentado: código ICD-10 mal formado (`I.63`).
- Recuento de parámetros no verificado y 250 descargas con 0 likes; comunidad de validación muy reducida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NINJA2412/meddroid-v9-qlora-v4-GGUF
- Modelo base (adaptador): https://huggingface.co/CryptoGod97/meddroid-v9-lora
- Términos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
- Dataset de entrenamiento (MedCaseReasoning, split train, licencia MIT): no disponible en la información como URL directa.

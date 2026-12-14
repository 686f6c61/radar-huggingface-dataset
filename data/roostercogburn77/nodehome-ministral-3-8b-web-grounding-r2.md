# RoosterCogburn77/nodehome-ministral-3-8b-web-grounding-r2

## Resumen

Nodehome-ministral-3-8b-web-grounding-r2 es un ajuste fino (fine-tuning) del modelo Ministral-3-8B-Instruct-2512-BF16 de Mistral AI, desarrollado por el usuario RoosterCogburn77 en el contexto de la competición Halo 1.3.0. El modelo está especializado en "web grounding" estricto: la tarea de anclar las respuestas generadas a evidencia textual extraída de la web, minimizando afirmaciones no respaldadas por las fuentes proporcionadas. Se trata de un checkpoint fusionado (merged) resultado de un entrenamiento en dos fases: SFT seguido de DAPO (una variante offline de GRPO).

La relevancia del modelo reside en su mejora medida sobre el modelo base en una tarea de grounding estricto sobre dominios no vistos: un 65,59% de aprobación estricta (122/186) frente al 16,13% del base, una diferencia de +49,46 puntos porcentuales con significación estadística (McNemar p=9,90e-25). Está pensado para pipelines de generación aumentada por recuperación (RAG) donde la fidelidad a la evidencia es crítica.

El modelo tiene 8.918.026.240 parámetros, se distribuye en formato safetensors con un repositorio de 17,9 GB, está entrenado únicamente en inglés y se publica bajo licencia Apache 2.0. Fue entrenado en hardware de consumo (2x RTX 3090), lo que lo hace reproducible por equipos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Mistral 3, derivado de Ministral-3-8B-Instruct-2512-BF16) |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Instruct-2512-BF16, un transformer denso de Mistral AI con aproximadamente 8,9 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino supervisado (SFT) seguido de DAPO, una variante offline de GRPO (Group Relative Policy Optimization) que optimiza la política a partir de un conjunto fijo de trayectorias y recompensas, sin necesidad de muestreo online durante el entrenamiento.

El entrenamiento se realizó sobre el dataset RoosterCogburn77/web-evidence-grounding-v2, orientado a la tarea de anclaje estricto de respuestas a evidencia web. El proceso se ejecutó en el framework Halo 1.3.0 con 2x RTX 3090. El autor reporta métricas de evaluación por conjuntos: dominios no vistos (unseen_domains_ood) con 65,59% de aprobación estricta pareada a 3 semillas (122/186), dominios vistos con 75,64% (118/156), conjunto adversarial con 78,57% (198/252) y canario general con 71,00% (71/100), con una tasa de truncamiento del 0,0%. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto y razonamiento condicionado a evidencia externa (web grounding estricto).
- Anclaje de afirmaciones a pasajes de fuentes recuperadas, reduciendo afirmaciones no respaldadas.
- Manejo de dominios no vistos (evaluado en unseen_domains_ood con 65,59% de aprobación estricta).
- Robustez frente a entradas adversariales (78,57% en el conjunto adversarial).
- Capacidad de responder sin truncamiento en el conjunto de evaluación (0,0% de truncamiento).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos del modelo.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Generación aumentada por recuperación (RAG) con citación estricta: el modelo está entrenado para anclar cada afirmación a pasajes de fuentes web recuperadas, lo que lo hace adecuado para asistentes que deben citar evidencia y evitar afirmaciones no respaldadas.
- Verificación de hechos automatizada: dado un conjunto de documentos y una afirmación, el modelo puede evaluar si la evidencia la respalda, aprovechando su entrenamiento en dominios no vistos y conjuntos adversariales.
- Respuestas de atención al cliente con base documental: en pipelines donde las respuestas deben derivarse de una base de conocimiento recuperada, el grounding estricto reduce el riesgo de información inventada.
- Investigación y periodismo asistido: síntesis de fuentes web con trazabilidad hacia los pasajes originales, útil para borradores que requieren verificación posterior.
- Evaluación de calidad de recuperación: el modelo puede usarse como juez para medir si los pasajes recuperados por un retriever contienen evidencia suficiente para responder una consulta.
- Moderación de contenido basada en fuentes: comprobación de afirmaciones en textos generados por otros modelos contra un corpus de referencia recuperado.
- Automatización de informes con evidencia: generación de resúmenes donde cada punto debe estar respaldado por un fragmento de fuente, adecuado para dominios regulados que exigen auditoría.

## Benchmarks y rendimiento

| Conjunto de evaluación | Resultado | Notas |
|---|---|---|
| unseen_domains_ood (estricto, pareado 3 semillas) | 65,59% (122/186) | +49,46 pp vs base (16,13%), +10,21 pp vs Round-1 (55,38%), McNemar p=9,90e-25 |
| Seen | 75,64% (118/156) | Dominios vistos durante el entrenamiento |
| Adversarial | 78,57% (198/252) | Entradas adversariales |
| General canary | 71,00% (71/100) | Conjunto canario general |
| Tasa de truncamiento | 0,0% | Sin truncamientos en la evaluación |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo denso de ~8,9B parámetros en BF16 se requieren aproximadamente 18 GB de VRAM, y en cuantización de 8 bits alrededor de 9-10 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: el autor entrenó con 2x RTX 3090; para inferencia en BF16 se recomienda una GPU con 24 GB o más (RTX 3090, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en GPUs con 24 GB en BF16 (RTX 3090/4090) y en GPUs con 12-16 GB si se cuantiza (no confirmado por el autor).
- Opciones de despliegue: no disponible en la información proporcionada; al ser un transformer estándar en safetensors, es compatible con frameworks habituales como vLLM, TGI o llama.cpp previa conversión a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nodehome-ministral-3-8b-web-grounding-r2 | 8,9B | no disponible | Web grounding estricto (SFT + DAPO) | Apache 2.0 | Hugging Face |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 (base) | 8,9B | no disponible | Instrucción general | Apache 2.0 | Hugging Face |
| Modelos de grounding/RAG comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base es la referencia directa: el ajuste mejora el grounding estricto en dominios no vistos de 16,13% a 65,59%. No se dispone de datos de otros modelos especializados en grounding para una comparación cuantitativa.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; el rendimiento en otros idiomas no está evaluado y probablemente sea deficiente.
- El modelo está especializado en grounding estricto; puede degradar su comportamiento en tareas generales no relacionadas con evidencia web (el canario general obtiene 71,00%, por debajo del conjunto de dominios vistos).
- Riesgo de alucinación no eliminado: aunque el grounding reduce afirmaciones no respaldadas, no las elimina por completo; en unseen_domains_ood el 34,41% de los casos no pasan la evaluación estricta.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al derivar de un modelo base entrenado con datos web, puede heredar sesgos de esos datos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y de los datos de entrenamiento.
- Modelo de competición (halo-competition) con 0 descargas y 0 likes; no hay evidencia de uso en producción ni validación independiente.
- No se documentan la longitud de contexto, los tipos de cuantización ni el soporte de tool calling, lo que limita la planificación de despliegues.
- El checkpoint es un merged de SFT + DAPO; no se detallan los hiperparámetros ni el volumen de datos, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/RoosterCogburn77/nodehome-ministral-3-8b-web-grounding-r2
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset: https://huggingface.co/datasets/RoosterCogburn77/web-evidence-grounding-v2
- Paper, blog, repositorio o demo adicionales: no disponible en la información proporcionada.

# rohand2412/VIOS-InternVL2.5-8B

## Resumen

VIOS-InternVL2.5-8B es un ajuste fino del modelo multimodal InternVL2.5-8B desarrollado por Rohan Dugad, Mi Luo y Kristen Grauman (Universidad de Texas en Austin), presentado en NeurIPS 2026. El modelo aplica VIOS (Visually-Aware On-Policy Self-Distillation), una técnica de post-entrenamiento que mide la dependencia visual de cada token generado y concentra el entrenamiento en aquellos tokens donde el modelo infrautiliza la información del vídeo. El resultado es un modelo especializado en razonamiento sobre vídeo que mejora de forma consistente sobre su base sin recurrir a recompensas externas, jueces ni modelos profesor de mayor tamaño.

La relevancia del checkpoint reside en su enfoque metodológico: en lugar de emplear RLHF clásico o destilación desde un modelo superior, VIOS utiliza una media móvil exponencial (EMA) del propio estudiante como profesor, con momentum 0,99. Esto reduce el coste computacional del post-entrenamiento (solo 100 pasos sobre 8 GPUs) y evita la dependencia de anotaciones de preferencia. El modelo mantiene el formato nativo de InternVL en Hugging Face, por lo que se carga sin `trust_remote_code`, y conserva la licencia MIT del modelo base.

Con 8.075 millones de parámetros, el checkpoint se sitúa en el rango de 8B, lo que permite despliegues en GPUs de consumo con cuantización. Su pipeline declarado es `video-text-to-text` y está entrenado sobre el dataset Video-R1-260k, con rollouts de hasta 4096 tokens y modo de razonamiento explícito mediante etiquetas think y answer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (InternVL2.5: vision encoder + LLM InternLM2.5-7B-chat) |
| Parametros totales | 8.075.365.376 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors, compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | no disponible (el prompt de ejemplo incluye texto en chino e ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de InternVL2.5-8B: un codificador visual (InternViT) acoplado a un LLM basado en InternLM2.5-7B-chat mediante un proyector multimodal. El pipeline es `image-text-to-text` y `video-text-to-text`, con soporte para procesar vídeo mediante muestreo de frames (`do_sample_frames=True`, `num_frames=32` en el ejemplo de la model card). El checkpoint se distribuye en formato nativo de Hugging Face (`AutoModelForImageTextToText`), sin necesidad de código remoto.

El post-entrenamiento VIOS se aplica sobre el dataset Video-R1-260k con 100 pasos, 64 muestras por paso (8 GPUs, 8 muestras por GPU), optimizador AdamW y learning rate 2e-6. El profesor es una EMA del estudiante (momentum 0,99), y se genera un rollout por muestra de hasta 4096 tokens. La innovación clave es la medición de la dependencia visual por token: el modelo identifica qué tokens dependen poco del vídeo y concentra el entrenamiento en ellos, sin recompensas externas ni jueces. Los pesos publicados son los del estudiante.

## Capacidades

- Razonamiento sobre vídeo con modo de pensamiento explícito (etiquetas think y answer).
- Comprensión de imagen y texto (pipeline image-text-to-text heredado del base).
- Respuesta a preguntas de opción múltiple sobre contenido audiovisual.
- Razonamiento matemático y científico aplicado a vídeo (VideoMathQA, SciVideoBench).
- Comprensión de vídeos largos (LongVideoBench, MLVU).
- Razonamiento temporal y de orden de eventos (TempCompass, TVBench).
- Comprensión espacial y de escenas (VSI-Bench, con ligera caída respecto al base).
- Soporte multilingüe: no confirmado explícitamente; el prompt de ejemplo incluye chino e inglés.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Análisis automático de vídeos de vigilancia: el modelo puede describir acciones y responder preguntas sobre lo que ocurre en un clip, usando el modo de razonamiento para justificar la respuesta ante operadores humanos.
- Moderación de contenido audiovisual: clasificación de escenas y detección de eventos con razonamiento explícito que facilita la auditoría de decisiones.
- Asistencia educativa sobre vídeo: resolución de problemas de matemáticas o ciencias presentados en vídeos docentes (VideoMathQA, SciVideoBench), con explicación paso a paso en las etiquetas think.
- Indexado y búsqueda semántica de archivos de vídeo: generación de descripciones y respuestas a consultas sobre contenido de vídeos largos, aprovechando su mejora en LongVideoBench y MLVU.
- Análisis de vídeos deportivos o de actividad física: identificación de acciones y secuencias temporales, útil para entrenadores o analistas.
- Evaluación de accesibilidad: descripción de vídeos para personas con discapacidad visual, con razonamiento sobre el orden de eventos (TempCompass, TVBench).
- Investigación en razonamiento multimodal: base para experimentos de post-entrenamiento con self-distillation, dado que el código y la configuración están publicados.

## Benchmarks y rendimiento

Resultados publicados en la model card (scoring tag-tolerant con `--loose`):

| Benchmark | InternVL2.5-8B | + VIOS |
|---|---|---|
| MVBench | 62.42 | 69.95 |
| Video-MME | 57.93 | 61.52 |
| MINERVA | 30.38 | 33.18 |
| MMVU | 56.48 | 60.96 |
| Video-MMMU | 43.56 | 45.89 |
| VideoMathQA | 19.29 | 23.81 |
| SciVideoBench | 17.90 | 22.50 |
| TempCompass | 70.12 | 72.21 |
| TVBench | 57.11 | 61.74 |
| LongVideoBench | 51.16 | 58.71 |
| MLVU | 61.96 | 66.79 |
| VSI-Bench | 38.04 | 36.33 |
| Media | 47.20 | 51.13 |

La mejora media es de 3,93 puntos. La única regresión es VSI-Bench (-1,71), que mide razonamiento espacial. No se han publicado comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Para un modelo de 8B en bf16 se requieren aproximadamente 16 GB de VRAM solo para pesos, más memoria para el codificador visual y el procesamiento de frames de vídeo (que incrementa el uso según el número de frames).
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con vídeo de muchos frames; RTX 4090 (24 GB) para bf16 en un solo dispositivo.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16; en GPUs de 12-16 GB requeriría cuantización (no confirmada oficialmente para este checkpoint).
- Opciones de despliegue: transformers (versión probada 5.3.0) con `AutoModelForImageTextToText` y `AutoProcessor`. No se confirma soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Razonamiento vídeo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VIOS-InternVL2.5-8B | 8,07B | no disponible | Media 51,13 en suite de 12 benchmarks | MIT | Hugging Face |
| InternVL2.5-8B (base) | 8,07B | no disponible | Media 47,20 en la misma suite | MIT | Hugging Face |
| Alternativas de razonamiento de vídeo de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada; la comparativa se limita al modelo base.

## Limitaciones y advertencias

- El modelo se ha post-entrenado exclusivamente sobre Video-R1-260k; su comportamiento fuera de dominios de vídeo puede degradarse respecto al base.
- Regresión en VSI-Bench (-1,71 puntos), lo que sugiere menor capacidad de razonamiento espacial que el modelo original.
- El modo de razonamiento no está garantizado: la model card indica que la respuesta casi siempre usa etiquetas answer, pero el razonamiento puede aparecer en etiquetas think, en etiquetas reasoning o sin etiquetas.
- El prompt de evaluación está en inglés e incluye un system prompt en chino; no se confirma el rendimiento en otros idiomas.
- Riesgo de alucinación inherente a los modelos multimodales; no se han publicado evaluaciones específicas de fidelidad factual.
- No se han publicado análisis de sesgos en la información disponible.
- La licencia es MIT, pero el modelo base incorpora InternLM2.5-7B-chat, cuya licencia debe consultarse en la model card del base para uso comercial.
- Las diferencias entre el pipeline de evaluación del paper y la carga vía transformers pueden producir respuestas distintas a las de los benchmarks.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la ficha; no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/rohand2412/VIOS-InternVL2.5-8B
- Paper: https://arxiv.org/pdf/2611.11949
- Página del proyecto: https://vision.cs.utexas.edu/projects/VIOS/
- Código: https://github.com/rohand2412/VIOS
- Evaluación: https://github.com/rohand2412/VIOS#-evaluation
- Modelo base: https://huggingface.co/OpenGVLab/InternVL2_5-8B
- Dataset: https://huggingface.co/datasets/Video-R1/Video-R1-data

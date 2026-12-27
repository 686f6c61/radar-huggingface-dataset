# psp-dada/Qwen3-VL-4B-Instruct-Doc-RL-Teacher

## Resumen
`Qwen3-VL-4B-Instruct-Doc-RL-Teacher` es un modelo multimodal de tipo image-text-to-text especializado en comprensión de documentos e infografías (charts), publicado bajo el usuario `psp-dada`. Se obtiene mediante ajuste fino con GRPO a partir de `Qwen/Qwen3-VL-4B-Instruct` usando los conjuntos OpenMMReasoner-RL-74K, ChartQA e InfographicVQA durante 160 pasos de entrenamiento.
Su propósito principal es servir como "teacher" (profesor) en el marco Uni-OPD, un método de destilación on-policy que consolida las capacidades de varios expertos en un estudiante único, presentado en el artículo arXiv 2605.03677, aceptado en ICLR 2027.
Es relevante porque está pensado para generar supervisión distribuida en pipelines de destilación multimodal, no tanto como asistente generalista. La ficha refleja los datos publicados por el autor en la model card y en Hugging Face; los benchmarks disponibles son cuatro (AI2D, ChartQA, DocVQA, InfoVQA).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal image-text-to-text) |
| Parametros totales | no disponible (el nombre sugiere 4B, recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (según etiquetas); otras cuantizaciones no disponibles |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | image-text-to-text |
| Tamano del repo | 8,9 GB |
| Modelo base | Qwen/Qwen3-VL-4B-Instruct |
| Datasets de entrenamiento | OpenMMReasoner/OpenMMReasoner-RL-74K, HuggingFaceM4/ChartQA, InfographicVQA |
| Pasos de entrenamiento | 160 |
| Region | us |
| Compatible con endpoints | sí |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura Qwen3-VL, un transformer multimodal que procesa pares imagen-texto y produce texto. El ajuste se realiza desde `Qwen/Qwen3-VL-4B-Instruct` mediante GRPO (Group Relative Policy Optimization) sobre una mezcla de tres conjuntos: OpenMMReasoner-RL-74K, ChartQA e InfographicVQA, donde el prompt es una imagen junto con una pregunta textual. El entrenamiento se prolonga 160 pasos.

Se trata de un fine-tuning de dominio (documento e infografía) para Convertirse en el "teacher" del marco Uni-OPD. Uni-OPD propone dos ingredientes clave: (a) balanceo de dificultad de datos offline y filtrado online de aciertos/fallos; y (b) calibración de márgenes del teacher guiada por resultado (outcome). El modelo publicado es uno de los profesores especializados que alimentan ese flujo de destilación multimodal. El autor no publica detalles adicionales sobre tamaño de lotes, temperatura, número de muestras por prompt, curriculum de datos ni reparto exacto de tokens de entrenamiento.

## Capacidades
- Comprensión multimodal de documentos e infografías: responde a preguntas sobre imágenes, tablas, gráficos e infografías (ChartQA, InfoVQA, DocVQA, AI2D).
- Respuesta a preguntas sobre diagramas de ciencias (AI2D), gráficos de barras/líneas (ChartQA), documentos corporativos (DocVQA) y visualizaciones explicativas (InfoVQA).
- Generación de texto en inglés asociada a la imagen.
- Capacidad de actuar como profesor (teacher) en pipelines de destilación on-policy (registro en `teacher_server_list.json` y uso con SGLang en el repositorio Uni-OPD).
- Soporte multimodal con entrada imagen + texto; el modelo no declara soporte de audio ni de vídeo.
- No incluye de forma explícita soporte de tool calling ni de agentes; no se documenta.
- Thinking mode/etiquetas think: no disponible.
- Multilingüismo: limitado a inglés según la model card.

## Casos de uso
- Destilación on-policy multimodal: usar el modelo como `teacher` en Uni-OPD para generar supervisión distribuida sobre rollouts del estudiante; se sirve con SGLang (`--tp 1`) y se registra en `teacher_server_list.json`.
- Evaluación automática de tablas y gráficos extraídos de informes: el modelo responde preguntas concretas sobre imágenes de charts para validar extracciones automáticas (por ejemplo, contrastar tablas extraídas con OCR con la pregunta original).
- Asistentes sobre documentación de empresa: responder preguntas sobre informes anuales, fichas de producto o manuales escaneados en inglés, aprovechando que está afinado en DocVQA.
- Extracción de datos de infografías: resolver consultas sobre porcentajes, tendencias y categorías en infografías (InfoVQA) y gráficos (ChartQA).
- Generación de preguntas de evaluación: crear ítems sobre diagramas de ciencias (estilo AI2D) a partir de imágenes, como parte de datasets docentes.
- Benchmarking y referencia comparativa: como punto de control afinado para comparar en tareas de razonamiento gráfico frente al base `Qwen3-VL-4B-Instruct` y otros modelos de la familia Qwen3-VL.
- Producción con API local: usar `transformers` o servidores SGLang/vLLM-compatible para inferencia image-text-to-text con salida bf16.

## Benchmarks y rendimiento

Los únicos resultados publicados están en la model card (referidos a este teacher frente al estudiante base):

| Modelo | AI2D | ChartQA | DocVQA | InfoVQA | Avg. |
|---|---:|---:|---:|---:|---:|
| Qwen3-VL-4B-Instruct (base) | 81,7 | 73,5 | 94,9 | 79,8 | 82,5 |
| Qwen3-VL-4B-Instruct-Doc-RL-Teacher | 82,5 | 76,4 | 95,1 | 81,6 | 83,9 |

No se han publicado resultados adicionales (MMLU, HumanEval, GSM8K u otros benchmarks de texto) en la información disponible.

## Requisitos de hardware
- VRAM aproximada: el repositorio pesa 8,9 GB; en bf16 la carga necesita ese orden de memoria más margen para estados y imágenes, por encima de 8,9 GB de VRAM. En cuantizaciones de menor precisión (no publicadas por el autor) el consumo sería menor.
- GPU recomendadas: GPU con al menos 16 GB de VRAM (por ejemplo RTX 4090) para inferencia en bf16 ajustada; A100/H100 para despliegue de mayor volumen.
- Compatibilidad con GPU de consumo: sí es posible con GPUs de 16-24 GB, aunque el tamaño del repo (8,9 GB) implica cargas de bf16 y estados adicionales; conviene probar e ir con precaución.
- Opciones de despliegue: `transformers` (biblioteca declarada); SGLang (el autor documenta `python -m sglang.launch_server --model-path ... --tp 1`); otros servidores compatibles con modelos Qwen3-VL y OpenAI-compatible (vLLM, TGI) no están documentados para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-4B-Instruct-Doc-RL-Teacher (este) | 4B (por nombre) | no disponible | Avg. 83,9 en 4 benchmarks | Apache 2.0 | Hugging Face |
| Qwen3-VL-4B-Instruct (base) | 4B (por nombre) | no disponible | Avg. 82,5 en los mismos benchmarks | Apache 2.0 | Hugging Face |
| Otros Qwen3-VL (no listados en la informacion) | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone del base inmediatamente comparable, que es también el punto de partida. No hay resultados publicados de modelos alternativos específicos de documento/gráfico en la información disponible.

## Limitaciones y advertencias
- Modelo de inglés: la etiqueta de idioma es `en`; no se ha declarado soporte de otros idiomas.
- Afinado a un dominio concreto (documento, gráfico, infografía). Fuera de esas tareas el comportamiento esperado es el del base sin mejoras; puede degradar en otras tareas visuales.
- Riesgo de alucinación en preguntas sobre visualizaciones densas (tablas subyacentes, series superpuestas) o imágenes de baja resolución; no es un OCR determinista.
- El recuento de parámetros "4B" procede del nombre del repositorio y de la taxonomía del modelo base; Hugging Face marca el conteo como no verificado. No se debe inferir VRAM exacta a partir de él.
- La model card abunda en referencias a un artículo con fecha futura (arXiv 2605.03677) y a aceptación en ICLR 2027; conviene verificar la referencia antes de citarla externamente.
- Solo se han publicado 0 descargas y 0 "likes" al momento del alta; es un checkpoint recién publicado sin uso comunitario verificado.
- La licencia declarada es Apache 2.0, pero el autor no detalla licencia de los conjuntos de datos de entrenamiento; conviene revisar sus condiciones (OpenMMReasoner, ChartQA, InfographicVQA) antes de un uso comercial intensivo.
- No se documentan mitigaciones de seguridad, filtros de contenido ni pruebas de sesgo; en producción conviene añadir capas de guardrails.

## Enlaces
- Hugging Face: https://huggingface.co/psp-dada/Qwen3-VL-4B-Instruct-Doc-RL-Teacher
- Paper Uni-OPD: https://arxiv.org/pdf/2605.03677
- Repositorio GitHub Uni-OPD: https://github.com/WenjinHou/Uni-OPD
- Licencia en GitHub: https://github.com/WenjinHou/Uni-OPD/blob/main/LICENSE
- Imagen teaser: https://github.com/WenjinHou/Uni-OPD/raw/main/docs/figures/teaser.png
- Framework: https://github.com/WenjinHou/Uni-OPD/raw/main/docs/figures/framework.png
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset OpenMMReasoner: https://huggingface.co/datasets/OpenMMReasoner/OpenMMReasoner-RL-74K
- Dataset ChartQA: https://huggingface.co/datasets/HuggingFaceM4/ChartQA
- Dataset InfographicVQA: no disponible (referenciado en la model card sin enlace propio)

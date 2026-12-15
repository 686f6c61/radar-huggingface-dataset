# tencent/WeMM-Embedding-Omni-9B-FP8

## Resumen

WeMM-Embedding-Omni-9B-FP8 es la variante cuantizada en FP8 del modelo de embeddings omnímodo WeMM-Embedding-Omni-9B, desarrollado por el equipo WeChat Vision de Tencent. Su función es proyectar texto, imágenes, documentos visuales, audio y vídeo (incluido vídeo con su banda sonora) a un espacio vectorial compartido, de modo que entradas de distinta modalidad puedan compararse directamente mediante similitud coseno. Es un modelo de extracción de características (feature-extraction), no un modelo generativo.

La arquitectura se apoya en un backbone de lenguaje denso tipo Qwen3.5 con 9.470.493.528 parámetros totales, y genera cada embedding a partir del estado oculto de la última capa, normalizado en L2, de un token dedicado de embedding situado por defecto al final de la secuencia. Incorpora Matryoshka Representation Learning (MRL), lo que permite truncar el vector a dimensiones de 64, 128, 256, 512, 1024, 2048 o 4096 sin reentrenar.

La versión FP8 es relevante ahora porque reduce el peso del repositorio a 14,1 GB (frente al checkpoint BF16) manteniendo la precisión en las proyecciones FFN del backbone de lenguaje, lo que facilita el despliegue en GPUs con soporte de multiplicación matricial FP8. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (backbone Qwen3.5) con frontend multimodal (visión, audio, vídeo) y token de embedding dedicado |
| Parametros totales | 9.470.493.528 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | FP8 (E4M3FN, weight-only con escalas FP32 estáticas por tensor) en las proyecciones gate, up y down del FFN del backbone de lenguaje; frontend multimedia y pesos protegidos en precisión original |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint cuantizado FP8); existe versión GGUF y BF16 en repositorios separados |

## Arquitectura y entrenamiento

El modelo emplea un backbone de lenguaje denso basado en Qwen3.5 con un frontend multimodal que acepta texto, imágenes, vídeos y audio, incluyendo la opción de procesar la banda sonora de un vídeo junto con sus fotogramas. Cada entrada se codifica en un único vector derivado del estado oculto de la última capa de un token dedicado de embedding, normalizado en L2. El soporte de MRL permite obtener representaciones de dimensión reducida (64 a 4096) de forma nativa, y la inferencia se realiza con Transformers 5.11.0 y el adaptador de Sentence Transformers 5.7.0.

La cuantización FP8 afecta únicamente a las proyecciones gate, up y down del FFN del backbone de lenguaje, almacenadas en E4M3FN con escalas estáticas FP32 por tensor; en tiempo de ejecución en CUDA se calculan escalas dinámicas de activación y se ejecuta la multiplicación matricial en FP8. El frontend multimedia y los pesos protegidos conservan la precisión del modelo original. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de embeddings multimodales en un espacio vectorial compartido para texto, imágenes, documentos visuales, audio y vídeo.
- Codificación conjunta de vídeo y su banda sonora mediante el parámetro `use_audio_in_video=True`, y de audio externo junto a vídeo mediante el parámetro `audio=`.
- Procesamiento de entradas que intercalan múltiples modalidades (por ejemplo, imagen con leyenda de texto).
- Embeddings de dimensión configurable mediante MRL: 64, 128, 256, 512, 1024, 2048 y 4096.
- Recuperación (retrieval) multimodal por similitud coseno entre consultas y documentos de distinta modalidad.
- Modo de codificación separado para consultas (`encode_query`) y documentos (`encode_document`).
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Búsqueda multimodal unificada: indexar un corpus heterogéneo de textos, imágenes, vídeos y audios en un único espacio vectorial y recuperar los documentos más relevantes para una consulta textual mediante similitud coseno, gracias a la codificación compartida entre modalidades.
- Búsqueda de vídeo por contenido y sonido: codificar vídeos con su banda sonora activando `use_audio_in_video=True` para recuperar clips a partir de consultas que describan tanto lo visual como lo auditivo.
- Clasificación y deduplicación de activos multimedia: generar embeddings de imágenes, audios y vídeos de un catálogo y agrupar o deduplicar elementos similares mediante vecinos más cercanos en el espacio vectorial.
- Sistemas de recomendación basados en contenido: representar ítems de distinta naturaleza (texto, imagen, vídeo) en el mismo espacio para calcular afinidades entre usuario e ítem sin necesidad de modelos separados por modalidad.
- Recuperación aumentada (RAG) con fuentes heterogéneas: usar los embeddings de 256 o 512 dimensiones para indexar documentos visuales y grabaciones junto a texto en una base vectorial, reduciendo el coste de almacenamiento gracias a MRL.
- Detección de contenido duplicado o casi duplicado entre modalidades: comparar una imagen con un vídeo o un audio mediante similitud coseno para identificar material repetido en plataformas de contenido.
- Moderación y organización de archivos multimedia: agrupar automáticamente grabaciones de audio y vídeos por temática a partir de sus embeddings para facilitar la gestión de archivos.

## Benchmarks y rendimiento

La model card enlaza una sección de evaluación con resultados en MMEB-v3, pero los valores numéricos no están incluidos en la información proporcionada. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 14,1 GB en FP8; se necesita además memoria para el frontend multimedia y las activaciones, por lo que se recomienda al menos 24 GB de VRAM para el checkpoint completo.
- GPU recomendadas: GPUs con soporte de multiplicación matricial FP8 en CUDA (familia Hopper como H100, y arquitecturas posteriores compatibles). La model card indica explícitamente que el dispositivo CUDA debe soportar FP8 matmul.
- GPU de consumo: no se confirma compatibilidad con GPUs de consumo sin soporte nativo de FP8; para esas GPUs existe la versión GGUF del modelo.
- Opciones de despliegue: Sentence Transformers 5.7.0, Transformers 5.11.0 con `trust_remote_code=True`, y serving nativo con vLLM y SGLang mediante Docker (según el repositorio de GitHub).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-9B-FP8 | 9.470.493.528 | No disponible | Texto, imagen, vídeo, audio | Apache 2.0 | Hugging Face, ModelScope |
| WeMM-Embedding-Omni-9B (BF16) | 9.470.493.528 | No disponible | Texto, imagen, vídeo, audio | Apache 2.0 | Hugging Face |
| WeMM-Embedding-Omni-9B-GGUF | No disponible | No disponible | Texto, imagen, vídeo, audio | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de datos sobre modelos comparables de otros autores en la misma categoría de embeddings omnímodos.

## Limitaciones y advertencias

- El modelo es exclusivamente de extracción de características: no genera texto ni responde preguntas, por lo que no debe usarse como modelo conversacional.
- La cuantización FP8 requiere hardware CUDA con soporte de multiplicación matricial FP8; en GPUs sin esa capacidad la inferencia no es viable y debe recurrirse a la versión BF16 o GGUF.
- El adaptador de Sentence Transformers procesa las entradas de una lista individualmente para calcular una escala de activación dinámica por entrada, lo que puede afectar al throughput en lotes grandes.
- No se dispone de información sobre sesgos conocidos ni sobre el riesgo de alucinación en la información proporcionada; al tratarse de un modelo de embeddings, el riesgo de alucinación se manifiesta como recuperaciones poco relevantes.
- No se dispone de información sobre la longitud máxima de contexto ni sobre los idiomas soportados, lo que limita la evaluación de su idoneidad para textos largos o multilingües.
- La licencia Apache 2.0 permite uso comercial, pero el modelo requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio y debe revisarse antes de desplegarlo en producción.
- El tamaño del repositorio (14,1 GB) y la necesidad de instalar dependencias específicas (Transformers 5.11.0, Sentence Transformers 5.7.0, TorchVision, TorchAudio) añaden complejidad al despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B-FP8
- Versión BF16: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B
- Versión GGUF: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B-GGUF
- Colección en Hugging Face: https://huggingface.co/collections/tencent/wemm-embedding
- Colección en ModelScope: https://www.modelscope.cn/collections/WeChat-Vision/WeMM-Embedding
- Informe técnico (arXiv): https://arxiv.org/abs/2612.15097
- Repositorio en GitHub: https://github.com/Tencent/WeMM-Embedding
- Dataset de ejemplo de Sentence Transformers: https://huggingface.co/datasets/sentence-transformers/example-documents

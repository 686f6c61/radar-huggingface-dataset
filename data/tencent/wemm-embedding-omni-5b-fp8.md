# tencent/WeMM-Embedding-Omni-5B-FP8

## Resumen

WeMM-Embedding-Omni-5B-FP8 es la versión cuantizada en FP8 del modelo de embeddings omnicanal WeMM-Embedding-Omni-5B, desarrollado por el equipo WeChat Vision de Tencent. Se trata de un modelo de tipo *embedding* (feature-extraction) que proyecta texto, imágenes, documentos visuales, audio y vídeo en un mismo espacio vectorial compartido, permitiendo recuperación multimodal cruzada (por ejemplo, buscar un vídeo a partir de una consulta en texto o emparejar un audio con una imagen).

El checkpoint tiene 5.611.130.472 parámetros (aproximadamente 5,6 mil millones) y un tamaño de repositorio de 9,0 GB. Su relevancia radica en que unifica la codificación de múltiples modalidades en un único modelo denso con soporte de dimensiones Matryoshka (MRL): el vector completo es de 2560 dimensiones y puede truncarse a 1024, 512, 256, 128 o 64 sin reentrenar. La versión FP8 reduce el coste de almacenamiento y memoria respecto al checkpoint BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en backbone Qwen3.5 (tag `qwen3_5`), con token dedicado `` |
| Parametros totales | 5.611.130.472 (5,6 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (E4M3FN weight-only con escalas FP32 estáticas por tensor); existen versiones BF16 y GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 9,0 GB) |

## Arquitectura y entrenamiento

El modelo emplea un backbone de lenguaje denso de la familia Qwen3.5 y deriva cada embedding del estado oculto de la última capa, normalizado en L2, correspondiente a un token dedicado `` que por defecto se sitúa al final de la secuencia de entrada. El modelo acepta entradas multimodales intercaladas: texto, imagen, vídeo (con o sin pista de audio mediante `use_audio_in_video=True`), audio independiente y combinaciones como imagen con pie de texto.

La cuantización FP8 afecta a las 96 proyecciones FFN del bloque de lenguaje (gate, up y down), almacenadas en E4M3FN con escalas estáticas FP32 por tensor; en tiempo de ejecución en CUDA se calculan escalas dinámicas de activación y se ejecuta la multiplicación matricial en FP8. El frontend de medios y los pesos protegidos conservan la precisión original. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de embeddings multimodales: texto, imagen, vídeo, audio y documentos visuales en un espacio vectorial compartido.
- Codificación conjunta de vídeo con su banda sonora y de entradas con modalidades intercaladas.
- Soporte de dimensiones Matryoshka (MRL): 64, 128, 256, 512, 1024 y 2560 dimensiones, con pooling y normalización nativos.
- Recuperación cruzada entre modalidades (texto-a-imagen, texto-a-vídeo, texto-a-audio, imagen-a-audio, etc.).
- Interfaz mediante Sentence Transformers (`encode_query`, `encode_document`, `similarity`) y mediante Transformers (`AutoModel`, `AutoProcessor`).
- Compatible con despliegue mediante vLLM y SGLang (según la model card).
- No es un modelo generativo: no produce texto ni razonamiento; su salida es un vector de embedding.

## Casos de uso

- Búsqueda multimodal en catálogos de producto: indexar imágenes, vídeos y descripciones textuales con el mismo modelo y recuperar por similitud coseno; la dimensión Matryoshka de 256 permite índices ANN compactos con menor huella de memoria.
- Recuperación de vídeo por consulta en lenguaje natural: codificar fotogramas y pista de audio con `use_audio_in_video=True` y emparejar contra consultas textuales en un único espacio vectorial.
- Búsqueda en archivos de audio y transcripciones: indexar grabaciones (por ejemplo, reuniones o llamadas) y recuperar fragmentos relevantes a partir de una consulta de texto.
- Sistemas RAG multimodales: usar los embeddings como capa de recuperación para documentos que mezclan texto, figuras y tablas en un pipeline de generación aumentada.
- Moderación y deduplicación de contenido: detectar duplicados o contenido semánticamente cercano entre imágenes, vídeos y textos mediante similitud vectorial.
- Clasificación y clustering zero-shot: agrupar contenidos multimodales por proximidad en el espacio de embeddings sin entrenamiento adicional, aprovechando las dimensiones reducidas para clustering a gran escala.
- Búsqueda de documentos visuales: indexar páginas escaneadas o capturas y recuperarlas por consulta textual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enlaza una sección de evaluación en MMEB-v3, pero los valores numéricos no aparecen en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 9,0 GB en FP8; se recomienda al menos 16 GB de VRAM para cargar los pesos y procesar entradas multimodales, y 24 GB o más para lotes mayores o vídeo con varios fotogramas.
- GPU recomendadas: H100, H200, A100 (80 GB) o L40S para producción; el dispositivo CUDA debe soportar multiplicación matricial FP8 (arquitecturas Hopper o Ada en adelante).
- GPU de consumo: cabe en tarjetas de 24 GB (RTX 4090, RTX 3090) si se limita el tamaño de lote y la resolución o duración de las entradas multimedia; en tarjetas sin soporte FP8 nativo la ejecución FP8 puede no ser posible.
- Opciones de despliegue: Sentence Transformers 5.7.0 con Transformers 5.11.0, vLLM y SGLang (según la model card), además de la versión GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-5B-FP8 | 5,6 B | No disponible | 2560 (MRL hasta 64) | Apache 2.0 | Hugging Face, ModelScope |
| WeMM-Embedding-Omni-5B (BF16) | 5,6 B | No disponible | 2560 (MRL hasta 64) | Apache 2.0 | Hugging Face |
| WeMM-Embedding-Omni-5B-GGUF | 5,6 B | No disponible | 2560 (MRL hasta 64) | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de datos de otros modelos de embeddings multimodales comparables (por ejemplo, de otras familias) para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- No es un modelo generativo: no responde preguntas ni genera texto; solo produce vectores de embedding.
- La cuantización FP8 requiere hardware CUDA con soporte de multiplicación matricial FP8; en GPUs sin esa capacidad el checkpoint puede no ejecutarse correctamente.
- El frontend de medios y los pesos protegidos mantienen la precisión original, por lo que el ahorro de memoria es parcial respecto al BF16.
- No se han publicado datos sobre idiomas soportados ni sobre sesgos conocidos en la información disponible.
- Riesgo de alucinación no aplica en sentido generativo, pero la calidad de recuperación depende de la similitud coseno y puede degradarse con consultas ambiguas o modalidades poco representadas en el entrenamiento.
- La longitud de contexto no está documentada; entradas de vídeo o audio muy largas pueden requerir truncado o segmentación.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar los términos completos antes de producción.
- El modelo usa `trust_remote_code=True`, lo que implica ejecutar código del repositorio; debe auditarse en entornos de producción.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/WeMM-Embedding-Omni-5B-FP8
- Versión BF16: https://huggingface.co/tencent/WeMM-Embedding-Omni-5B
- Versión GGUF: https://huggingface.co/tencent/WeMM-Embedding-Omni-5B-GGUF
- Colección Hugging Face: https://huggingface.co/collections/tencent/wemm-embedding
- Colección ModelScope: https://www.modelscope.cn/collections/WeChat-Vision/WeMM-Embedding
- Informe técnico (arXiv): https://arxiv.org/abs/2612.15097
- Referencia adicional (arXiv): https://arxiv.org/abs/2608.24053
- Repositorio GitHub: https://github.com/Tencent/WeMM-Embedding
- Dataset de ejemplo de Sentence Transformers: https://huggingface.co/datasets/sentence-transformers/example-documents

# tencent/WeMM-Embedding-Omni-35B-A3B-FP8

## Resumen

WeMM-Embedding-Omni-35B-A3B-FP8 es la versión cuantizada en FP8 del modelo de embeddings omniomodales WeMM-Embedding-Omni-35B-A3B, desarrollado por el equipo de visión de WeChat en Tencent. El modelo proyecta texto, imágenes, documentos visuales, audio y vídeo en un espacio vectorial compartido, lo que permite realizar búsquedas y recuperación cruzada entre modalidades con una única representación. La variante FP8 reduce el peso de los pesos del modelo base para facilitar su despliegue en infraestructura con memoria limitada, manteniendo la estructura de mezcla de expertos (MoE) del original.

Arquitectura de mezcla de expertos con aproximadamente 3.000 millones de parámetros activos por token sobre un total de 35.668.509.560 parámetros. Genera embeddings de 2048 dimensiones que pueden truncarse mediante Matryoshka (MRL) a 64, 128, 256, 512 o 1024 dimensiones. Cada embedding se obtiene del estado oculto de la última capa, normalizado en L2, asociado a un token dedicado `` que por defecto se sitúa al final de la secuencia de entrada.

El modelo resulta relevante para pipelines de recuperación multimodal que necesitan una sola torre de codificación en lugar de varios codificadores especializados. La licencia Apache 2.0 y la disponibilidad de checkpoints BF16, FP8 y GGUF permiten evaluar el modelo tanto en servidores como en entornos con GPUs de consumo, aunque el tamaño total del repositorio (37,8 GB) y la necesidad de una GPU con suficiente VRAM condicionan su despliegue práctico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre backbone de lenguaje, con codificadores de medios; tipo `qwen3_5_moe` |
| Parametros totales | 35.668.509.560 |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3FN, bloques 128×128, escalas FP32) para expertos enrutados y proyecciones de lenguaje seleccionadas; routers, codificadores de medios y pesos de lenguaje protegidos en precisión original; también existe checkpoint BF16 y GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint FP8); GGUF disponible en repositorio aparte |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos con unos 3.000 millones de parámetros activos por token sobre un total de 35.668.509.560 parámetros. Integra codificadores específicos para imagen, vídeo y audio dentro de una única torre que produce embeddings de 2048 dimensiones. Cada representación se extrae del estado oculto de la última capa del token ``, normalizado en L2, y admite truncamiento Matryoshka a 64, 128, 256, 512 o 1024 dimensiones. El procesador acepta entradas que intercalan modalidades: texto junto a imagen (imagen con pie de foto), vídeo con su banda sonora original mediante `use_audio_in_video=True`, o vídeo con una pista de audio externa pasada con `audio=`.

La versión FP8 utiliza cuantización E4M3FN con bloques de 128×128 y escalas en FP32 para los expertos enrutados y determinadas proyecciones de lenguaje; los routers, los codificadores de medios y los pesos de lenguaje protegidos conservan la precisión del modelo fuente. La inferencia requiere Transformers 5.11.0, el adaptador de Sentence Transformers 5.7.0 y las librerías `flash-linear-attention==0.5.2` y `causal-conv1d==1.7.0` para el núcleo GDN fusionado. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de embeddings omniomodales: texto, imágenes, documentos visuales, audio y vídeo en un espacio vectorial compartido.
- Codificación conjunta de vídeo y banda sonora, o de vídeo con pista de audio externa.
- Procesamiento de entradas que intercalan varias modalidades (por ejemplo, imagen con texto asociado).
- Embeddings con truncamiento Matryoshka (MRL) a 64, 128, 256, 512, 1024 y 2048 dimensiones, con pooling y normalización nativos.
- Recuperación cruzada entre modalidades mediante similitud coseno (texto a imagen, texto a audio, texto a vídeo, etc.).
- Integración con Sentence Transformers mediante `encode_query` y `encode_document`, y con Transformers mediante `AutoModel` y `AutoProcessor`.
- Soporte de procesamiento por lotes para entradas de texto de igual longitud; los ejemplos multimedia se procesan individualmente.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking, dado que es un modelo de embeddings y no generativo.

## Casos de uso

- Búsqueda multimodal en catálogos de producto: indexar imágenes, vídeos demostrativos y descripciones textuales de productos en un único espacio vectorial y responder consultas en lenguaje natural con similitud coseno, gracias a la codificación compartida de las cinco modalidades.
- Recuperación de fragmentos de vídeo: codificar fotogramas y pistas de audio de un archivo de vídeo con `use_audio_in_video=True` para localizar el segmento que coincide con una consulta textual, útil en archivos audiovisuales y plataformas de streaming.
- Búsqueda en archivos de audio y transcripciones: indexar grabaciones de conversaciones junto a su transcripción y permitir consultas que combinen texto y audio, como ilustra el ejemplo de la model card con una grabación de conversación.
- Deduplicación y clustering de contenido multimedia: calcular embeddings de imágenes, vídeos y audios de un repositorio y agrupar por similitud para detectar duplicados o contenido relacionado sin depender de metadatos.
- Sistemas de recomendación cross-modal: representar el historial de consumo del usuario (texto, imagen, vídeo, audio) y los ítems candidatos en el mismo espacio para puntuar afinidad mediante producto escalar.
- Recuperación aumentada (RAG) sobre documentos visuales: indexar páginas escaneadas, capturas o diapositivas como documentos visuales y recuperar los fragmentos relevantes para una consulta textual antes de pasarlos a un modelo generativo.
- Moderación y clasificación de contenido: usar los embeddings como características de entrada para clasificadores posteriores sobre contenido mixto (imagen, vídeo, audio) con una sola extracción de características.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una sección de evaluación sobre MMEB-v3 y enlaza a una página de resultados de benchmarks, pero no se incluyen cifras numéricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 ocupa 37,8 GB en el repositorio; el cargador FP8 coloca el modelo completo en un solo dispositivo, por lo que se necesita una GPU con al menos esa capacidad de memoria (por ejemplo, A100 80 GB, H100 80 GB o una GPU de 48 GB con margen ajustado).
- GPU recomendadas: A100 80 GB, H100 80 GB o superiores para el checkpoint FP8 en un solo dispositivo; el checkpoint BF16 requiere más memoria.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB (RTX 4090) en la variante FP8; la variante GGUF del repositorio aparte es la vía prevista para entornos con menos VRAM.
- Despliegue: Sentence Transformers 5.7.0, Transformers 5.11.0, `accelerate`, `flash-linear-attention==0.5.2` y `causal-conv1d==1.7.0`; selección de dispositivo con `device_map={"": "cuda:0"}`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-35B-A3B-FP8 | 35,7B totales, ~3B activos | no disponible | Texto, imagen, vídeo, audio | Apache 2.0 | Hugging Face (FP8, BF16, GGUF) |
| WeMM-Embedding-Omni-35B-A3B (BF16) | 35,7B totales, ~3B activos | no disponible | Texto, imagen, vídeo, audio | Apache 2.0 | Hugging Face |
| WeMM-Embedding-Omni-35B-A3B-GGUF | 35,7B totales, ~3B activos | no disponible | Texto, imagen, vídeo, audio | Apache 2.0 | Hugging Face |
| Alternativas de otros proveedores | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de otros proveedores en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al ser un modelo entrenado por un equipo corporativo, conviene auditar sesgos culturales y lingüísticos antes de usarlo en producción.
- Riesgo de alucinación: no aplica de forma directa al ser un modelo de embeddings, pero la recuperación puede devolver resultados poco relevantes si la consulta cae fuera de la distribución de entrenamiento.
- Limitaciones de contexto e idioma: no se especifican la longitud máxima de contexto ni la lista de idiomas soportados; la model card no los detalla.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las licencias de los componentes base (backbone de lenguaje y codificadores de medios) si se redistribuye el modelo.
- La cuantización FP8 deja routers, codificadores de medios y pesos de lenguaje protegidos en su precisión original, lo que puede provocar diferencias de calidad frente al checkpoint BF16; conviene validar la recuperación con el conjunto de evaluación propio.
- El adaptador de Sentence Transformers solo agrupa en lote entradas de texto de igual longitud; los ejemplos multimedia se procesan de uno en uno, lo que limita el throughput en indexación masiva.
- El cargador FP8 exige colocar el modelo completo en un solo dispositivo; en hosts multi-GPU hay que seleccionar explícitamente el dispositivo con `device_map`.
- No hay resultados de benchmarks publicados en la información disponible, por lo que no es posible comparar su calidad de recuperación con alternativas antes de evaluarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Embedding-Omni-35B-A3B-FP8
- Modelo base (BF16): https://huggingface.co/tencent/WeMM-Embedding-Omni-35B-A3B
- Versión GGUF: https://huggingface.co/tencent/WeMM-Embedding-Omni-35B-A3B-GGUF
- Colección WeMM-Embedding: https://huggingface.co/collections/tencent/wemm-embedding
- Informe técnico (arXiv 2612.15097): https://arxiv.org/abs/2612.15097
- Referencia adicional (arXiv 2608.24053): https://arxiv.org/abs/2608.24053
- Repositorio GitHub: https://github.com/Tencent/WeMM-Embedding
- Dataset de ejemplo de Sentence Transformers: https://huggingface.co/datasets/sentence-transformers/example-documents

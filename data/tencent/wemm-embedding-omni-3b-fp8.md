# tencent/WeMM-Embedding-Omni-3B-FP8

## Resumen

WeMM-Embedding-Omni-3B-FP8 es la versión cuantizada en FP8 del modelo de embeddings omnicanal WeMM-Embedding-Omni-3B, desarrollado por el WeChat Vision Team de Tencent. Se trata de un modelo de representación vectorial que proyecta texto, imágenes, documentos visuales, audio y vídeo en un espacio vectorial compartido, lo que permite búsquedas y recuperaciones cruzadas entre modalidades (por ejemplo, buscar un vídeo a partir de una consulta de texto o emparejar un audio con su descripción). Su relevancia radica en unificar en un único encoder tareas que tradicionalmente requerían varios modelos especializados.

El modelo emplea un backbone de lenguaje de tipo Qwen3.5 con atención densa y un token dedicado `` del que se extrae el estado oculto de la última capa, normalizado en L2. Genera embeddings de 2048 dimensiones con soporte de Matryoshka (MRL), lo que permite truncar el vector a 64, 128, 256, 512 o 1024 dimensiones reduciendo coste de almacenamiento y latencia de búsqueda sin reentrenar. La variante FP8 conserva los pesos en E4M3FN solo para las proyecciones gate/up/down de la FFN del backbone de lenguaje, manteniendo el frontend multimedia y los pesos protegidos en precisión original.

Esta ficha cubre la versión cuantizada, publicada el 7 de diciembre de 2026, con 3.283.128.720 parámetros totales y un repositorio de 5,7 GB. Es relevante ahora porque reduce los requisitos de VRAM frente al checkpoint BF16 y habilita despliegues de recuperación multimodal en GPUs con soporte de multiplicación matricial FP8, manteniendo la licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con backbone de lenguaje Qwen3.5 y frontend multimodal (visión, audio, vídeo) |
| Parámetros totales | 3.283.128.720 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP8 (E4M3FN, weight-only con escalas FP32 estáticas por tensor); existen versiones BF16 y GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizado FP8) |

## Arquitectura y entrenamiento

El modelo se construye sobre un backbone de lenguaje denso Qwen3.5 al que se añade un frontend multimedia que procesa imágenes, documentos visuales, audio y vídeo. Cada entrada se codifica en un embedding derivado del estado oculto de la última capa asociado al token ``, situado por defecto al final de la secuencia y normalizado en L2. La dimensión completa del embedding es 2048, con dimensiones Matryoshka nativas de 64, 128, 256, 512, 1024 y 2048, lo que permite elegir un compromiso entre precisión y coste de indexación.

La cuantización FP8 aplica almacenamiento weight-only E4M3FN con escalas FP32 estáticas por tensor a las proyecciones gate, up y down de la FFN del backbone de lenguaje. En tiempo de ejecución en CUDA se calculan escalas de activación dinámicas y se ejecuta la multiplicación matricial en FP8, mientras que el frontend multimedia y los pesos protegidos conservan la precisión de origen. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO en la documentación proporcionada.

## Capacidades

- Generación de embeddings multimodales unificados para texto, imagen, documento visual, audio y vídeo en un mismo espacio vectorial.
- Codificación conjunta de vídeo con su banda sonora mediante el parámetro `use_audio_in_video=True`.
- Procesamiento de entradas que intercalan varias modalidades (por ejemplo, imagen con texto de pie o vídeo con audio externo).
- Recuperación cruzada entre modalidades: consultas de texto contra índices de imagen, vídeo o audio y viceversa.
- Soporte de Matryoshka Representation Learning (MRL) con pooling y normalización nativos en dimensiones 64, 128, 256, 512, 1024 y 2048.
- Interfaz compatible con Sentence Transformers (`encode_query`/`encode_document`) y con Transformers (`AutoModel`/`AutoProcessor`) mediante `trust_remote_code=True`.
- Compatibilidad de despliegue con vLLM y SGLang según la documentación del repositorio.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento extendido; el modelo está orientado a extracción de características y recuperación.

## Casos de uso

- Búsqueda multimodal en catálogos de producto: indexar imágenes, vídeos demostrativos y fichas de texto de un catálogo en un único índice vectorial y permitir consultas en lenguaje natural que recuperen el artículo más relevante por similitud coseno.
- Moderación y organización de archivos multimedia: generar embeddings de audio y vídeo para agrupar contenido similar, detectar duplicados o clasificar grabaciones por temática sin transcripción previa.
- Recuperación aumentada (RAG) sobre documentación visual: indexar páginas de manuales, diagramas y capturas para que un sistema RAG recupere la figura o el documento correcto ante una pregunta técnica.
- Búsqueda en archivos audiovisuales de medios: localizar fragmentos de vídeo o pistas de audio a partir de descripciones textuales, aprovechando la codificación conjunta de imagen y sonido.
- Sistemas de recomendación cross-modal: calcular similitud entre el perfil textual de un usuario y el contenido multimedia del catálogo para sugerir vídeos, imágenes o audios afines.
- Indexación a gran escala con dimensión reducida: usar las dimensiones MRL de 256 o 512 para abaratar almacenamiento y acelerar la búsqueda aproximada, reordenando después con la dimensión completa de 2048.
- Detección de contenido duplicado entre modalidades: comparar un audio con su vídeo asociado o una imagen con su descripción para validar emparejamientos en pipelines de datos.

## Benchmarks y rendimiento

La model card referencia la evaluación MMEB-v3 y una gráfica de puntuaciones por número de parámetros activos, pero los valores numéricos no están incluidos en la información proporcionada. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 5,7 GB en FP8; se recomienda reservar al menos 8-10 GB de VRAM para pesos, activaciones y buffers del frontend multimedia.
- La GPU CUDA debe soportar multiplicación matricial FP8 (arquitecturas Hopper como H100, o Ada Lovelace como RTX 4090/L40S con soporte FP8).
- GPUs recomendadas: H100 o A100 con FP8 nativo para producción; RTX 4090 para desarrollo y pruebas en consumer.
- Despliegue: Sentence Transformers 5.7.0 con Transformers 5.11.0, además de vLLM y SGLang según la documentación del repositorio; también existe checkpoint GGUF para llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-3B-FP8 | 3,28 B | no disponible | texto, imagen, documento, audio, vídeo | Apache 2.0 | Hugging Face (FP8, BF16, GGUF) |
| WeMM-Embedding-Omni-3B (BF16) | 3,28 B | no disponible | texto, imagen, documento, audio, vídeo | Apache 2.0 | Hugging Face |
| Alternativas omnicanal de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos competidores en la información proporcionada para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- La cuantización FP8 puede introducir una pérdida de precisión en los embeddings respecto al checkpoint BF16; conviene validar la calidad de recuperación en el dominio concreto antes de migrar a producción.
- Requiere GPU con soporte de multiplicación matricial FP8; en hardware sin esta capacidad el checkpoint no es utilizable tal cual y debe recurrirse a la versión BF16 o GGUF.
- El uso de `trust_remote_code=True` implica ejecutar código personalizado del repositorio; auditar el código antes de desplegarlo en entornos sensibles.
- No se documentan los idiomas soportados ni el comportamiento en lenguas distintas del inglés; el rendimiento multilingüe es desconocido.
- No se publican datos sobre sesgos, tasa de alucinación ni robustez ante entradas adversariales.
- La longitud máxima de contexto no está documentada, lo que limita la planificación de cargas con secuencias largas de vídeo o audio.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribución correspondiente.
- El modelo es un encoder de embeddings, no un generador de texto; no debe emplearse para tareas generativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Embedding-Omni-3B-FP8
- Modelo base BF16: https://huggingface.co/tencent/WeMM-Embedding-Omni-3B
- Versión GGUF: https://huggingface.co/tencent/WeMM-Embedding-Omni-3B-GGUF
- Colección WeMM-Embedding: https://huggingface.co/collections/tencent/wemm-embedding
- Repositorio GitHub: https://github.com/Tencent/WeMM-Embedding
- Informe técnico: https://arxiv.org/abs/2612.15097
- Paper adicional referenciado: https://arxiv.org/abs/2608.24053
- Dataset de ejemplo de Sentence Transformers: https://huggingface.co/datasets/sentence-transformers/example-documents

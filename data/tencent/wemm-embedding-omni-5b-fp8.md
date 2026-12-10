# tencent/WeMM-Embedding-Omni-5B-FP8

## Resumen

WeMM-Embedding-Omni-5B-FP8 es la versión cuantizada en FP8 del modelo de embeddings ómnimodal WeMM-Embedding-Omni-5B, desarrollado por el equipo de visión de WeChat en Tencent. El modelo proyecta texto, imágenes, documentos visuales, audio y vídeo (incluyendo vídeo con su pista de sonido) en un espacio vectorial compartido, lo que permite búsqueda y recuperación cruzada entre modalidades con una única representación.

Se trata de un modelo de 5.611.130.472 parámetros (~5,6 B) con backbone de lenguaje denso Qwen3.5 y una dimensión de embedding completa de 2560, con soporte de Matryoshka Representation Learning (MRL) para truncar a 64, 128, 256, 512 o 1024 dimensiones. La versión FP8 reduce el peso del repositorio a 9,0 GB y acelera la inferencia en GPUs con soporte de multiplicación matricial FP8, manteniendo la precisión del backbone original mediante escalas estáticas por tensor.

Es relevante porque unifica la recuperación multimodal en un solo modelo open source bajo licencia Apache 2.0, con adaptador para Sentence Transformers y soporte de despliegue en vLLM y SGLang. La ficha se basa exclusivamente en la información disponible en la model card y los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (backbone Qwen3.5) con codificador ómnimodal y token `` dedicado |
| Parametros totales | 5.611.130.472 (~5,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3FN, weight-only con escalas estáticas FP32 por tensor); existe checkpoint BF16 y GGUF |
| Idiomas soportados | no disponibles (la model card no detalla cobertura lingüística) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con escalas de cuantización empaquetadas) |

## Arquitectura y entrenamiento

El modelo emplea un backbone de lenguaje denso Qwen3.5 que actúa como núcleo de representación, combinado con un frontend multimodal que procesa imágenes, vídeo (frames y pista de audio opcional) y audio. Cada embedding se deriva del estado oculto de la última capa, normalizado en L2, correspondiente a un token `` dedicado que por defecto se coloca al final de la secuencia de entrada. El modelo soporta entradas que intercalan varias modalidades, como una imagen con su pie de texto o un vídeo con su banda sonora original.

La cuantización FP8 afecta a las proyecciones gate, up y down de las FFN del modelo de lenguaje (96 capas), almacenadas en E4M3FN con escalas estáticas FP32 por tensor. En tiempo de ejecución CUDA se calculan escalas dinámicas de activación y se ejecuta la multiplicación matricial en FP8; el frontend de medios y los pesos protegidos conservan la precisión original. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de embeddings ómnimodales: texto, imagen, documento visual, audio y vídeo en un espacio vectorial compartido.
- Codificación conjunta de vídeo con su pista de sonido (`use_audio_in_video=True`) y de audio externo emparejado con vídeo.
- Codificación de imagen con pie de texto intercalado (`text=` junto a `image=`).
- Embeddings con truncamiento Matryoshka a 64, 128, 256, 512, 1024 y 2560 dimensiones, con pooling y normalización nativos.
- Recuperación y ranking por similitud coseno entre consultas y documentos de cualquier modalidad.
- Adaptador para Sentence Transformers (`encode_query` / `encode_document`) y uso directo con `AutoModel` / `AutoProcessor` de Transformers.
- Inferencia en FP8 con escalas dinámicas por entrada (el adaptador procesa cada elemento de la lista individualmente).
- No se documentan en la información disponible capacidades de tool calling, agentes ni modo de razonamiento explícito; el modelo es de extracción de características, no generativo conversacional.

## Casos de uso

- Búsqueda multimodal en catálogos de producto: indexar imágenes, vídeos demostrativos y fichas de texto en un único espacio vectorial y recuperar por consulta textual o visual, aprovechando el truncamiento MRL a 256 dimensiones para reducir memoria del índice.
- Moderación y búsqueda de contenido audiovisual: codificar vídeos con su audio original para detectar duplicados, clips relacionados o material similar a una consulta de referencia.
- Sistemas de recomendación de contenido: generar embeddings de vídeo y audio de usuarios y elementos para similitud coseno en pipelines de recomendación, con despliegue en vLLM o SGLang.
- Recuperación aumentada (RAG) sobre documentación visual: indexar documentos escaneados, capturas y diagramas junto a texto para responder consultas que mezclan modalidades.
- Búsqueda en archivos de audio y transcripciones: indexar grabaciones de voz y recuperarlas por consulta textual o por similitud con otro audio, útil en atención al cliente o compliance.
- Deduplicación y clustering de medios: calcular embeddings de grandes lotes de imágenes y vídeos para agrupar contenido similar con la dimensión truncada más adecuada al presupuesto de memoria.
- Búsqueda cruzada en plataformas de vídeo: localizar el fotograma o clip que responde a una pregunta textual, combinando frames y banda sonora en una sola representación.

## Benchmarks y rendimiento

La model card incluye una referencia a la evaluación en MMEB-v3 (enlace "MMEB-v3 Evaluation") y una figura con puntuaciones por número de parámetros activos, pero los valores numéricos no están incluidos en la información proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 9,0 GB en FP8; con overhead de activaciones y frontend multimodal se recomienda al menos 16-24 GB de VRAM para lotes pequeños.
- GPU recomendadas: A100, H100, H200 y GPUs con soporte nativo de multiplicación matricial FP8 (arquitecturas Hopper o superior). El runtime CUDA debe soportar FP8.
- En GPU consumer: posible en RTX 4090 (24 GB) si la arquitectura soporta FP8; en GPUs sin FP8 nativo habría que recurrir al checkpoint BF16 o GGUF.
- Opciones de despliegue: Sentence Transformers 5.7.0, Transformers 5.11.0 con `trust_remote_code`, vLLM y SGLang (con configuración Docker descrita en el repositorio GitHub), además del checkpoint GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de modelos comparables de la misma categoría (embeddings ómnimodales). La model card menciona una comparación por número de parámetros activos en MMEB-v3, pero sin cifras.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WeMM-Embedding-Omni-5B-FP8 | 5,6 B | no disponible | Apache 2.0 | Hugging Face (FP8, BF16, GGUF) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no detalla la cobertura lingüística; el rendimiento multilingüe no está documentado.
- No se especifica la longitud máxima de contexto; entradas largas (vídeos extensos, documentos multipágina) pueden truncarse sin aviso claro.
- Riesgo de alucinación no aplica en el sentido generativo, pero la similitud coseno puede producir recuperaciones espurias en dominios alejados de los datos de entrenamiento.
- La cuantización FP8 requiere hardware con soporte de multiplicación matricial FP8; en GPUs sin esa capacidad hay que usar el checkpoint BF16 o GGUF.
- El adaptador procesa cada entrada individualmente para calcular escalas dinámicas, lo que puede limitar el throughput en lotes grandes.
- El uso de `trust_remote_code=True` implica ejecutar código del autor; conviene revisar el repositorio antes de desplegar en producción.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni condiciones de atribución específicas más allá de las de la licencia.
- No se documentan sesgos conocidos en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Embedding-Omni-5B-FP8
- Checkpoint BF16: https://huggingface.co/tencent/WeMM-Embedding-Omni-5B
- Checkpoint GGUF: https://huggingface.co/tencent/WeMM-Embedding-Omni-5B-GGUF
- Colección WeMM-Embedding: https://huggingface.co/collections/tencent/wemm-embedding
- Repositorio GitHub: https://github.com/Tencent/WeMM-Embedding
- Informe técnico (arXiv 2612.15097): https://arxiv.org/abs/2612.15097
- Referencia adicional (arXiv 2608.24053): https://arxiv.org/abs/2608.24053
- Dataset de ejemplo de Sentence Transformers: https://huggingface.co/datasets/sentence-transformers/example-documents

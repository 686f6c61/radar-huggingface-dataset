# tencent/WeMM-Embedding-Omni-0.9B-FP8

## Resumen

WeMM-Embedding-Omni-0.9B-FP8 es la versión cuantizada en FP8 del modelo de embeddings omniomodales WeMM-Embedding-Omni-0.9B, desarrollado por el equipo WeChat Vision de Tencent. Se trata de un modelo de tipo encoder que proyecta texto, imágenes, documentos visuales, audio y vídeo a un único espacio vectorial compartido, lo que permite realizar búsqueda y recuperación multimodal con una sola representación. Su relevancia actual radica en que unifica la codificación de modalidades que tradicionalmente requieren modelos separados, y lo hace en un tamaño compacto de aproximadamente 960 millones de parámetros, apto para despliegue en producción.

La arquitectura se apoya en un backbone de lenguaje denso (etiquetado como qwen3_5 en los metadatos) con un frontend multimodal que procesa imagen, vídeo y audio. El modelo genera cada embedding a partir del estado oculto normalizado L2 de la capa final de un token dedicado de tipo embedding, colocado por defecto al final de la secuencia. El vector completo tiene 1024 dimensiones y soporta dimensiones Matryoshka (MRL) de 64, 128, 256, 512 y 1024, lo que permite truncar la representación según los requisitos de almacenamiento o latencia.

Esta variante FP8 aplica almacenamiento de pesos en E4M3FN con escalas estáticas por tensor en FP32 a las proyecciones gate, up y down del FFN del backbone de lenguaje, mientras que el frontend multimedia y los pesos protegidos mantienen la precisión original. El modelo se distribuye bajo licencia Apache 2.0 y está orientado a tareas de feature-extraction y recuperación semántica multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal con frontend de medios y token de embedding dedicado |
| Parametros totales | 960.586.120 (aproximadamente 0,96 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (E4M3FN weight-only con escalas estáticas por tensor en FP32); disponibles también versiones BF16 y GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

WeMM-Embedding-Omni-0.9B-FP8 emplea un backbone de lenguaje denso (qwen3_5 según los metadatos del Hub) combinado con un frontend multimodal capaz de ingerir texto, imagen, vídeo y audio. Cada entrada se codifica en una representación vectorial derivada del estado oculto de la capa final, normalizado en L2, correspondiente a un token dedicado de embedding situado al final de la secuencia. El modelo soporta entradas intercaladas de múltiples modalidades, incluyendo vídeo con su banda sonora mediante el parámetro `use_audio_in_video`, o con audio externo pasado junto al vídeo.

La cuantización FP8 afecta exclusivamente a las proyecciones gate, up y down del FFN del backbone de lenguaje, que se almacenan en E4M3FN con escalas estáticas por tensor en FP32; el runtime CUDA calcula escalas de activación dinámicas y ejecuta multiplicaciones de matrices en FP8. El frontend multimedia y los pesos protegidos conservan la precisión original (BF16). El modelo soporta dimensiones Matryoshka (MRL) nativas de 64, 128, 256, 512 y 1024, lo que permite truncar el vector de embedding sin reentrenar. No se dispone de información detallada sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de embeddings omniomodales: codifica texto, imágenes, documentos visuales, audio y vídeo en un espacio vectorial compartido.
- Recuperación multimodal: permite consultas de texto contra documentos de imagen, vídeo y audio, y viceversa, mediante similitud coseno.
- Entradas intercaladas: procesa combinaciones de múltiples modalidades en una misma secuencia (por ejemplo, imagen con pie de texto o vídeo con banda sonora).
- Soporte de dimensiones Matryoshka (MRL): dimensiones nativas de 64, 128, 256, 512 y 1024 para ajustar el equilibrio entre precisión y coste de almacenamiento.
- Vídeo con audio: opción `use_audio_in_video` para incluir la pista de sonido original del vídeo, o audio externo pasado junto al vídeo.
- Audio independiente: genera embeddings a partir de grabaciones de audio (por ejemplo, MP3).
- Integración con Sentence Transformers (adaptador 5.7.0) y con Transformers (5.11.0) mediante `trust_remote_code`.
- Compatibilidad con despliegue mediante vLLM y SGLang según la documentación del proyecto.
- No se dispone de información sobre soporte de tool calling, agentes o razonamiento multi-paso, ya que el modelo es de tipo encoder/embedding y no de generación.

## Casos de uso

- Búsqueda multimodal en catálogos de producto: indexar imágenes, vídeos y descripciones textuales en un mismo espacio vectorial permite consultas en lenguaje natural que recuperan tanto fichas de texto como medios visuales, usando similitud coseno sobre embeddings de 1024 o 256 dimensiones.
- Recuperación de vídeo por contenido y audio: el modelo puede codificar un vídeo junto con su banda sonora (`use_audio_in_video`) y recuperar clips relevantes a partir de una consulta textual o de una grabación de audio, útil en archivos audiovisuales y plataformas de contenido.
- Búsqueda en grabaciones de audio y transcripciones: la codificación de audio independiente permite localizar conversaciones o segmentos hablados a partir de consultas de texto, aplicable a atención al cliente, soporte telefónico o archivos de reuniones.
- Sistemas de recomendación y deduplicación de contenido: generar embeddings de 64 o 128 dimensiones (MRL) para almacenar y comparar millones de ítems multimodales con bajo coste de memoria, detectando duplicados o contenido similar entre imágenes, vídeos y texto.
- Recuperación aumentada (RAG) con documentos visuales: indexar páginas de documentos, capturas o diagramas junto a texto para que un sistema RAG recupere la evidencia visual relevante ante una consulta textual, aprovechando el soporte de texto más imagen en una misma entrada.
- Moderación y clasificación de contenido multimedia: usar los embeddings como características de entrada para clasificadores posteriores que detecten contenido inapropiado en imágenes, vídeo o audio, reduciendo la necesidad de pipelines separados por modalidad.
- Búsqueda de productos por imagen o audio en comercio electrónico: consultas con una foto o una descripción hablada que recuperan artículos del catálogo, gracias a la proyección conjunta de modalidades en un espacio común.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una sección de evaluación con MMEB-v3 y un informe técnico en arXiv, pero no se incluyen cifras concretas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1,7 GB en disco; con pesos FP8 y activaciones en BF16 se estima un consumo de VRAM en torno a 2-3 GB para inferencia, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: el runtime requiere una GPU CUDA con soporte de multiplicación de matrices FP8 (arquitecturas Hopper o superior, como H100; también GPU con soporte FP8 como las series RTX 40 y superiores en la práctica, sujeto a validación del entorno).
- Cabe en GPU de consumo: por tamaño (menos de 1.000 millones de parámetros), es viable en GPU de consumo con soporte FP8; no se dispone de confirmación oficial de qué modelos concretos están validados.
- Opciones de despliegue: Sentence Transformers (adaptador 5.7.0), Transformers (5.11.0) con `trust_remote_code`, vLLM y SGLang según la documentación del proyecto; existe también una versión GGUF para despliegues con llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-0.9B-FP8 | 960.586.120 | No disponible | Texto, imagen, vídeo, audio | Apache 2.0 | Hugging Face, ModelScope, GitHub |
| WeMM-Embedding-Omni-0.9B (BF16) | 960.586.120 | No disponible | Texto, imagen, vídeo, audio | Apache 2.0 | Hugging Face |
| WeMM-Embedding-Omni-0.9B-GGUF | 960.586.120 | No disponible | Texto, imagen, vídeo, audio | Apache 2.0 | Hugging Face |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada. Las tres variantes listadas comparten arquitectura y parámetros; difieren en el formato de cuantización (FP8, BF16 y GGUF) y en el soporte de despliegue asociado.

## Limitaciones y advertencias

- La cuantización FP8 exige una GPU CUDA con soporte de multiplicación de matrices FP8; en hardware sin esa capacidad no es posible ejecutar esta variante y habría que recurrir a la versión BF16 o GGUF.
- El adaptador de Sentence Transformers procesa las entradas de la lista una a una para aplicar escalas de activación dinámicas por entrada, lo que puede afectar al throughput en lotes grandes.
- No se dispone de información sobre sesgos conocidos, idiomas soportados ni comportamiento en dominios específicos.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero la calidad de la recuperación depende de la representación vectorial y puede degradarse con entradas fuera de distribución.
- La longitud de contexto no está documentada, lo que limita la planificación de entradas largas (vídeos extensos o documentos de muchas páginas).
- La licencia Apache 2.0 permite uso comercial, pero el modelo requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; conviene auditar dicho código antes de desplegarlo en producción.
- Los pesos del frontend multimedia y los pesos protegidos no están cuantizados en FP8, por lo que el ahorro de memoria es parcial respecto a la versión BF16.
- La model card menciona el uso de Transformers 5.11.0 y Sentence Transformers 5.7.0; versiones distintas pueden presentar incompatibilidades.

## Enlaces

- Hugging Face (FP8): https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B-FP8
- Hugging Face (BF16): https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B
- Hugging Face (GGUF): https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B-GGUF
- Colección en Hugging Face: https://huggingface.co/collections/tencent/wemm-embedding
- Colección en ModelScope: https://www.modelscope.cn/collections/WeChat-Vision/WeMM-Embedding
- Informe técnico (arXiv): https://arxiv.org/abs/2612.15097
- Repositorio GitHub: https://github.com/Tencent/WeMM-Embedding
- Dataset de ejemplo de Sentence Transformers: https://huggingface.co/datasets/sentence-transformers/example-documents

# tencent/WeMM-Embedding-Omni-9B

## Resumen

WeMM-Embedding-Omni-9B es un modelo de embeddings omnimodales desarrollado por el WeChat Vision Team de Tencent. Su funcion es proyectar texto, imagenes, documentos visuales, audio y video en un unico espacio vectorial compartido, lo que permite hacer busqueda y recuperacion multimodal cruzada: consultar con texto y recuperar videos, o consultar con audio y recuperar imagenes, por ejemplo.

El modelo se construye sobre un backbone de lenguaje denso con arquitectura Qwen3.5 y cuenta con 9.470.493.432 parametros. Genera embeddings de 4096 dimensiones y soporta dimensiones Matryoshka (MRL) de 64, 128, 256, 512, 1024, 2048 y 4096, lo que permite ajustar el coste de almacenamiento y latencia en recuperacion. Cada embedding se deriva del estado oculto final normalizado en L2 de un token dedicado ``.

Es relevante porque unifica en un solo checkpoint tareas de recuperacion que normalmente requieren modelos separados por modalidad, y porque puede procesar entradas que intercalan varias modalidades, incluyendo video con su pista de audio. Se distribuye bajo licencia Apache 2.0, con checkpoints cuantizados FP8 y GGUF disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (backbone Qwen3.5) con token `` dedicado y pooling MRL |
| Parametros totales | 9.470.493.432 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal), FP8, GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 19.0 GB) |
| Dimension de embedding | 4096 (MRL: 64, 128, 256, 512, 1024, 2048, 4096) |
| Modalidades de entrada | texto, imagen, documento visual, audio, video |
| Librerias | sentence-transformers 5.7.0, Transformers 5.11.0 |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo emplea un backbone de lenguaje denso Qwen3.5 que actua como codificador multimodal. La representacion final se obtiene del estado oculto de la ultima capa asociado a un token especial ``, colocado por defecto al final de la secuencia de entrada, y se normaliza en L2. El soporte de Matryoshka Representation Learning (MRL) permite truncar el vector a dimensiones menores (64 a 4096) manteniendo la calidad de recuperacion, con pooling y normalizacion nativos en el modelo en lugar de un simple recorte posterior.

El modelo procesa entradas multimodales intercaladas: puede combinar texto e imagen en una misma muestra, video con su banda sonora mediante el parametro `use_audio_in_video=True`, o una pista de audio externa junto al video. Los detalles concretos del dataset de entrenamiento, el numero de tokens vistos y si se aplicaron tecnicas de RLHF o DPO no estan disponibles en la informacion proporcionada. El informe tecnico asociado (arXiv:2612.15097) y una referencia adicional (arXiv:2608.24053) se citan en la model card como fuente de detalles de evaluacion y protocolo.

## Capacidades

- Generacion de embeddings multimodales en un espacio vectorial compartido para texto, imagen, documento visual, audio y video.
- Recuperacion cruzada entre modalidades: consulta de texto contra indice de imagenes, video o audio, y viceversa.
- Procesamiento de entradas intercaladas con multiples modalidades en una misma muestra.
- Codificacion de video con su pista de audio original o con una pista externa.
- Codificacion de imagenes con leyenda (texto e imagen en la misma muestra).
- Soporte de dimensiones Matryoshka (MRL) para ajustar el tamano del vector sin reentrenar.
- Separacion explicita entre codificacion de consultas (`encode_query`) y de documentos (`encode_document`).
- Compatibilidad con Sentence Transformers y con el pipeline de Transformers (`AutoModel`, `AutoProcessor`).
- Servido nativo con vLLM y SGLang segun la documentacion del proyecto.
- No es un modelo generativo: no produce texto, codigo ni razonamiento; su salida son vectores.

## Casos de uso

- Busqueda multimodal en catálogos de producto: indexar imagenes, videos y descripciones textuales en un unico indice vectorial y permitir consultas en lenguaje natural que recuperen el producto por imagen o por video, usando dimensiones MRL reducidas (por ejemplo 256) para abaratar el almacenamiento.
- Recuperacion de documentos visuales: indexar paginas de PDF, capturas de pantalla o presentaciones como documentos visuales y recuperarlos ante consultas textuales, aprovechando el bloque de evaluacion de "visual document" del modelo.
- Busqueda en archivos de audio y video: localizar fragmentos de video o grabaciones que contienen determinada tematica o conversacion, codificando el video con su banda sonora mediante `use_audio_in_video=True`.
- Sistemas de recomendacion y similitud: calcular similitud coseno entre embeddings de usuario (texto) y elementos multimedia (imagen, video) para ranking de contenido.
- Agentes y recuperacion aumentada (RAG) multimodal: usar el modelo como codificador de un pipeline RAG que recupera imagenes, videos o audio relevantes para una consulta de texto antes de pasarlos a un modelo generativo.
- Moderacion y clasificacion por similitud: comparar entradas multimodales contra un conjunto de referencias etiquetadas para detectar contenido similar, con la dimension de embedding ajustada segun el presupuesto de latencia.
- Deduplicacion de contenido multimedia: detectar imagenes, videos o audios casi duplicados en grandes repositorios mediante similitud coseno en el espacio compartido.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados en MMEB-v3 (190 tareas en total) obtenida con checkpoints BF16, desglosada por categoria: Image (37 tareas), Video (18), Visual document (24), Audio (11), Text (53) y Agent (47). Sin embargo, los valores numericos de esa tabla no estan disponibles en la informacion proporcionada, por lo que no se reproducen cifras concretas.

| Benchmark | Resultado |
|---|---|
| MMEB-v3 (overall y por categoria) | valores no disponibles en la informacion proporcionada |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 19 GB solo para pesos (9.470.493.432 parametros a 2 bytes), mas overhead de activaciones y del procesador multimodal; se recomienda al menos 24 GB de VRAM para BF16.
- Checkpoint FP8: reduce el peso de los pesos a la mitad aproximadamente, lo que permite ejecucion en GPUs de 16 GB si el overhead lo permite; no se dispone de cifras exactas de VRAM.
- Checkpoint GGUF: permite cuantizacion adicional para ejecucion en hardware mas limitado; no se dispone de cifras concretas de VRAM por nivel de cuantizacion.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano de pesos, GPUs de datacenter como A100 o H100 y GPUs de consumo de gama alta con 24 GB o mas son las candidatas razonables.
- Opciones de despliegue: Sentence Transformers, Transformers (`AutoModel`/`AutoProcessor`), vLLM y SGLang (servido nativo documentado con Docker).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card menciona una comparativa propia en la figura "omni-performance-overview" del informe tecnico, pero los valores no estan incluidos en el material disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WeMM-Embedding-Omni-9B | 9.470.493.432 | no disponible | Apache 2.0 | Hugging Face, ModelScope |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, codigo ni respuestas; solo devuelve embeddings. No debe usarse para tareas de generacion.
- Los idiomas soportados no estan declarados en la informacion disponible; la cobertura multilingue no puede confirmarse.
- La longitud de contexto no esta disponible, lo que impide estimar el limite de documentos o videos largos que puede codificar de una vez.
- Riesgo de sesgo y alucinacion en el sentido habitual de modelos generativos no aplica directamente, pero los sesgos del dataset de entrenamiento pueden reflejarse en la calidad de recuperacion entre modalidades y culturas.
- Requiere `trust_remote_code=True` y versiones especificas de Transformers (5.11.0) y Sentence Transformers (5.7.0), lo que introduce dependencias fragiles en produccion.
- El checkpoint BF16 ocupa 19.0 GB en el repositorio, lo que exige hardware con VRAM considerable o el uso de las variantes FP8/GGUF.
- La dimension de embedding debe ser la misma para consultas e indice; mezclar dimensiones invalida la comparacion por similitud coseno.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia; no se han identificado restricciones adicionales en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B
- Checkpoint FP8: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B-FP8
- Checkpoint GGUF: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B-GGUF
- Coleccion en Hugging Face: https://huggingface.co/collections/tencent/wemm-embedding
- Coleccion en ModelScope: https://www.modelscope.cn/collections/WeChat-Vision/WeMM-Embedding
- Informe tecnico: https://arxiv.org/abs/2612.15097
- Referencia adicional: https://arxiv.org/abs/2608.24053
- Repositorio GitHub: https://github.com/Tencent/WeMM-Embedding
- Dataset de ejemplo de Sentence Transformers: https://huggingface.co/datasets/sentence-transformers/example-documents

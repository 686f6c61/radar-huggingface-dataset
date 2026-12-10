# tencent/WeMM-Embedding-Omni-5B

## Resumen

WeMM-Embedding-Omni-5B es un modelo de embeddings omniomodales desarrollado por el WeChat Vision Team de Tencent. Su funcion es proyectar texto, imagenes, documentos visuales, audio y video a un espacio vectorial compartido, lo que permite busqueda y recuperacion cruzada entre modalidades (por ejemplo, usar una consulta de texto para localizar un fragmento de video o una grabacion de audio). Pertenece a la familia WeMM-Embedding-Omni, que se distribuye en varios tamanos.

El checkpoint de este repositorio es la version BF16 de 5B parametros (5.611.130.376 parametros segun los pesos en safetensors, 11,2 GB de repositorio). Se apoya en un backbone de lenguaje de la familia Qwen 3.5 (etiqueta `qwen3_5`) y se integra con Sentence Transformers y Transformers para extraccion de caracteristicas. Genera embeddings de 2560 dimensiones que pueden truncarse mediante Matryoshka Representation Learning (MRL) a 64, 128, 256, 512 o 1024 dimensiones.

Su relevancia practica esta en que unifica la recuperacion multimodal en un solo encoder, evitando mantener pipelines separados por modalidad. Ademas ofrece versiones cuantizadas FP8 y GGUF, y soporte de servicio nativo con vLLM y SGLang, lo que facilita su despliegue en produccion. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone de lenguaje familia Qwen 3.5, etiqueta `qwen3_5`), con token dedicado `` |
| Parametros totales | 5.611.130.376 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este repositorio); FP8 y GGUF en repositorios separados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repositorio aparte |
| Dimension del embedding | 2560 (completo); MRL: 64, 128, 256, 512, 1024, 2560 |
| Modalidades de entrada | Texto, imagen, documento visual, audio, video (con o sin pista de audio) |
| Libreria | sentence-transformers, transformers (Transformers 5.11.0, Sentence Transformers 5.7.0) |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo se construye sobre un backbone de lenguaje de la familia Qwen 3.5 y emplea un token dedicado `` del que se extrae el estado oculto de la ultima capa, normalizado en L2. Por defecto ese token se coloca al final de la secuencia de entrada. El modelo procesa entradas que intercalan varias modalidades: puede codificar un video junto con su banda sonora (`use_audio_in_video=True`), combinar texto e imagen en una misma entrada (imagen con pie de foto) o anadir una pista de audio externa a un video. La salida es un unico vector por entrada en el espacio compartido.

La representacion usa Matryoshka Representation Learning, de modo que el vector de 2560 dimensiones puede recortarse a 64, 128, 256, 512 o 1024 dimensiones con pooling y normalizacion nativos, lo que permite ajustar el coste de almacenamiento e indizacion. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La evaluacion se realiza sobre MMEB-v3 (190 tareas) y aparece una referencia a un segundo paper (arXiv:2608.24053) ademas del informe tecnico principal.

## Capacidades

- Generacion de embeddings para texto, imagen, documento visual, audio y video en un espacio vectorial comun.
- Recuperacion cruzada entre modalidades: consulta de texto contra documentos de imagen, video o audio, y viceversa.
- Codificacion conjunta de video con su banda sonora o con una pista de audio externa.
- Procesamiento de entradas multimodales intercaladas (texto + imagen, video + audio).
- Soporte de dimensiones MRL (64, 128, 256, 512, 1024, 2560) para indexacion flexible.
- API de Sentence Transformers con `encode_query` y `encode_document`, y uso directo con Transformers (`AutoModel`, `AutoProcessor`).
- Servicio con vLLM y SGLang mediante Docker.
- No es un modelo generativo: su funcion es la extraccion de caracteristicas y el ranking por similitud coseno.

## Casos de uso

- Busqueda multimodal empresarial: indexar un corpus mixto de documentos, imagenes, videos y audios con un unico encoder y permitir consultas de texto contra todo el corpus, gracias al espacio vectorial compartido y a las dimensiones MRL para controlar el coste del indice.
- Busqueda dentro de archivos audiovisuales: localizar fragmentos de video o grabaciones de audio relevantes para una consulta textual, incluyendo la banda sonora del video con `use_audio_in_video=True`.
- Recuperacion sobre documentos visuales: indexar paginas escaneadas, presentaciones o capturas y recuperarlas por contenido, apoyandose en la puntuacion de documento visual del modelo.
- Moderacion y clasificacion de contenido multimedia: calcular similitud entre contenidos y catalogos de referencia para detectar duplicados o material similar entre modalidades.
- Sistemas de recomendacion: representar items de distinta naturaleza (texto, imagen, video, audio) en un mismo espacio para calcular afinidad con el perfil del usuario.
- Asistentes con memoria multimodal: almacenar embeddings de conversaciones, imagenes y audios compartidos para recuperar contexto relevante en turnos posteriores.
- Analisis de reuniones y transcripciones: combinar audio y texto asociado para recuperar segmentos por tema mediante consultas en lenguaje natural.

## Benchmarks y rendimiento

Resultados en MMEB-v3 con checkpoints BF16 (la puntuacion global es la media sobre 190 tareas; entre parentesis, numero de tareas por categoria):

| Checkpoint BF16 | Global | Imagen (37) | Video (18) | Documento visual (24) | Audio (11) | Texto (53) | Agente (47) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0.9B | 58,1 | 73,0 | 66,5 | 78,5 | 49,9 | 45,6 | 48,8 |
| 3B | 61,8 | 78,2 | 70,8 | 80,8 | 54,3 | no disponible | no disponible |
| 5B (este modelo) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card referenciada no incluye en el extracto disponible la fila de resultados del checkpoint de 5B; el informe tecnico (arXiv:2612.15097) contiene resultados adicionales y los protocolos de evaluacion.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 11,2 GB solo para pesos, mas memoria para activaciones y procesadores de vision y audio; en la practica se recomienda reservar 16-24 GB para inferencia con lotes pequenos.
- Version FP8: reduce el peso de los pesos a la mitad aproximadamente, lo que permite desplegar en GPUs de 16 GB con margen.
- Version GGUF: permite cuantizaciones adicionales para CPU y GPU de gama consumer mediante llama.cpp.
- GPUs recomendadas: A100 o H100 para servicio de alto rendimiento; RTX 4090 (24 GB) para inferencia en BF16 con lotes pequenos o en FP8 con mayor holgura.
- Cabe en GPU consumer: si, en tarjetas de 16 GB o mas con FP8 o GGUF; en BF16 requiere al menos 16 GB y preferiblemente 24 GB.
- Despliegue: vLLM y SGLang con configuracion Docker documentada en el repositorio de GitHub; tambien sentence-transformers y Transformers con `trust_remote_code=True` y `attn_implementation="sdpa"`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| WeMM-Embedding-Omni-5B | 5,6B | no disponible | Texto, imagen, documento visual, audio, video | 2560 (MRL hasta 64) | Apache 2.0 | Hugging Face, FP8, GGUF |
| WeMM-Embedding-Omni-3B | 3B (aproximado) | no disponible | Multimodal (familia Omni) | no disponible | Apache 2.0 | Hugging Face |
| WeMM-Embedding-Omni-0.9B | 0,9B (aproximado) | no disponible | Multimodal (familia Omni) | no disponible | Apache 2.0 | Hugging Face |
| Otros encoders multimodales de la competencia | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible solo permite comparar dentro de la propia familia WeMM-Embedding-Omni; no se han proporcionado datos de modelos de otros fabricantes.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, codigo ni respuestas; solo embeddings para recuperacion y similitud.
- La model card no detalla sesgos conocidos, composicion del dataset ni cobertura idiomatica; no hay garantias documentadas sobre equidad o representatividad.
- Riesgo de alucinacion no aplica en sentido generativo, pero la similitud coseno puede producir recuperaciones irrelevantes si el corpus y las consultas no estan bien alineados.
- La longitud de contexto no esta publicada; entradas largas (videos extensos, audios prolongados) pueden truncarse sin aviso documentado.
- El uso de `trust_remote_code=True` implica ejecutar codigo del autor del modelo; conviene auditar el repositorio antes de desplegarlo en produccion.
- Las dimensiones MRL deben elegirse de forma coherente entre consulta e indice; mezclar dimensiones invalida el ranking.
- Requiere un stack CUDA con TorchVision y TorchAudio, y versiones concretas de Transformers (5.11.0) y Sentence Transformers (5.7.0), lo que puede generar conflictos de dependencias.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones de los datasets de ejemplo y de los modelos base utilizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Embedding-Omni-5B
- Version FP8: https://huggingface.co/tencent/WeMM-Embedding-Omni-5B-FP8
- Version GGUF: https://huggingface.co/tencent/WeMM-Embedding-Omni-5B-GGUF
- Coleccion WeMM-Embedding: https://huggingface.co/collections/tencent/wemm-embedding
- Repositorio GitHub: https://github.com/Tencent/WeMM-Embedding
- Informe tecnico: https://arxiv.org/abs/2612.15097
- Paper adicional: https://arxiv.org/abs/2608.24053
- Dataset de ejemplo de Sentence Transformers: https://huggingface.co/datasets/sentence-transformers/example-documents

# tencent/WeMM-Embedding-Omni-9B

## Resumen

WeMM-Embedding-Omni-9B es un modelo de embeddings omniomodales desarrollado por el WeChat Vision Team de Tencent. Su funcion es proyectar texto, imagenes, documentos visuales, audio y video a un espacio vectorial compartido, de forma que sea posible comparar y recuperar contenido entre modalidades mediante similitud coseno. El modelo se distribuye como checkpoint BF16 con licencia Apache 2.0 y esta pensado para tareas de retrieval multimodal, busqueda semantica y construccion de indices vectoriales heterogeneos.

El modelo parte de un backbone denso tipo Qwen3.5 con 9.470.493.432 parametros totales y genera embeddings de 4096 dimensiones, con soporte de Matryoshka Representation Learning (MRL) que permite truncar a 64, 128, 256, 512, 1024, 2048 o 4096 dimensiones sin reentrenar. Cada embedding se obtiene a partir del estado oculto de la ultima capa, normalizado en L2, asociado a un token dedicado de embedding que por defecto se coloca al final de la secuencia de entrada.

Su relevancia actual radica en que unifica en un solo encoder modalidades que normalmente requieren pipelines separados (CLIP para imagen, modelos de audio dedicados, encoders de texto), lo que simplifica la infraestructura de busqueda y permite consultas cruzadas como buscar un video a partir de una descripcion textual o localizar una grabacion de audio por su contenido hablado. La version 9B se situa en la gama alta de la familia WeMM-Embedding-Omni, que tambien incluye variantes de 0,9B y 3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con backbone Qwen3.5 y adaptador multimodal (custom_code) |
| Parametros totales | 9.470.493.432 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal), FP8 y GGUF (repositorios separados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension del embedding | 4096 (MRL: 64, 128, 256, 512, 1024, 2048, 4096) |
| Normalizacion | L2 sobre el estado oculto de la ultima capa del token de embedding |
| Modalidades | texto, imagen, documento visual, audio, video (con o sin pista de audio) |
| Libreria | sentence-transformers (adaptador 5.7.0), transformers 5.11.0 |
| Pipeline | feature-extraction |
| Tamano del repositorio | 19,0 GB |

## Arquitectura y entrenamiento

El modelo emplea un transformer denso construido sobre un backbone de lenguaje Qwen3.5, al que se anaden componentes de codificacion para imagen, video y audio que proyectan cada modalidad al mismo espacio latente que el texto. La representacion final de una entrada se extrae del estado oculto de la ultima capa en la posicion de un token especial de embedding, que por defecto se situa al final de la secuencia; ese vector se normaliza en L2 y se utiliza para el calculo de similitud coseno. El soporte de MRL permite obtener subespacios de 64 a 4096 dimensiones mediante pooling y normalizacion nativos, no mediante truncado posterior, lo que preserva la calidad relativa en dimensiones reducidas.

El modelo acepta entradas intercaladas de varias modalidades: un video puede procesarse junto con su banda sonora mediante el flag `use_audio_in_video=True`, o combinarse con una pista de audio externa; una imagen puede acompanarse de un texto descriptivo. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO; esa informacion se remite al informe tecnico (arXiv:2612.15097). El repositorio incluye codigo personalizado (`trust_remote_code=True`) para el procesador y el modelo.

## Capacidades

- Generacion de embeddings de texto con vectores de hasta 4096 dimensiones y truncado MRL a 64, 128, 256, 512, 1024 o 2048.
- Embeddings de imagen para retrieval visual y comparacion texto-imagen.
- Embeddings de documentos visuales (paginas renderizadas, capturas, diagramas) orientados a busqueda documental.
- Embeddings de audio, incluyendo grabaciones de voz y conversaciones.
- Embeddings de video a partir de sus fotogramas, con opcion de incorporar la pista de audio original.
- Procesamiento de entradas intercaladas multimodal (texto + imagen, video + audio externo).
- Recuperacion cross-modal: consultas textuales contra indices de imagen, video, audio o documento visual.
- Integracion con Sentence Transformers mediante `encode_query` y `encode_document` con parametro `dimension`.
- Compatibilidad con despliegue en vLLM y SGLang mediante configuracion Docker documentada en el repositorio GitHub.
- Soporte de cuantizacion FP8 y GGUF en repositorios separados para inferencia con menor huella de memoria.

## Casos de uso

- Busqueda semantica multimodal unificada: indexar un corpus heterogeneo de articulos, imagenes, videos y grabaciones en un unico indice vectorial y resolver consultas en lenguaje natural contra todas las modalidades con una sola infraestructura de embeddings.
- Recuperacion de video por descripcion textual: codificar fotogramas o clips como documentos y consultas de texto como queries, usando dimensiones MRL reducidas (por ejemplo 256) para abaratar el indice y reservar 4096 para la reordenacion final.
- Busqueda en archivos de audio y transcripciones habladas: localizar conversaciones o fragmentos de voz relevantes a partir de una pregunta escrita, util en centros de contacto, archivos de reuniones o mediatecas.
- Recuperacion aumentada en asistentes multimodales: alimentar un pipeline RAG que reciba imagenes o capturas del usuario y recupere documentos visuales o texto relacionado, aprovechando que un mismo encoder cubre ambas modalidades.
- Busqueda documental empresarial: indexar paginas escaneadas, presentaciones e informes como documentos visuales y permitir consultas cruzadas con texto, sin OCR previo obligatorio.
- Deduplicacion y agrupacion de contenido multimedia: calcular similitud coseno entre embeddings de imagenes, videos o audios para detectar duplicados, near-duplicates o agrupar contenido por tematica.
- Moderacion y clasificacion de contenido multimodal: comparar embeddings de entradas nuevas contra un conjunto de referencia etiquetado para asignar categorias o detectar contenido similar a casos conocidos.
- Sistemas de recomendacion cross-modal: representar items de distinta naturaleza (post, video, audio) en el mismo espacio y recomendar a partir de las preferencias expresadas en texto.

## Benchmarks y rendimiento

La model card reporta resultados en MMEB-v3 (190 tareas) para los checkpoints BF16 de la familia. La tabla publicada en el README se corta en la fila del modelo 3B, por lo que los resultados del checkpoint de 9B no estan disponibles en la informacion proporcionada.

| Checkpoint BF16 | Overall | Imagen (37) | Video (18) | Documento visual (24) | Audio (11) | Texto (53) | Agente (47) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0,9B | 58,1 | 73,0 | 66,5 | 78,5 | 49,9 | 45,6 | 48,8 |
| 3B | 61,8 | 78,2 | 70,8 | 80,8 | no disponible | no disponible | no disponible |
| 9B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la informacion disponible los resultados del checkpoint de 9B en MMEB-v3 ni en otros benchmarks; el informe tecnico (arXiv:2612.15097) es la referencia para ampliar estos datos.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 19 GB solo para pesos, mas activaciones y buffers de procesamiento multimodal; en la practica se recomienda reservar 24 GB o mas para inferencia comoda con lotes pequenos.
- VRAM estimada en FP8: en torno a 10-11 GB para pesos, adecuado para GPUs de 16-24 GB.
- VRAM estimada en GGUF: depende del nivel de cuantizacion; las variantes de 4-5 bits suelen situarse en el rango de 6-8 GB para un modelo de 9B, lo que permite ejecucion en GPUs consumer de 8-12 GB.
- GPUs recomendadas: A100 40/80 GB o H100 para despliegue en produccion con lotes grandes y vLLM/SGLang; RTX 4090 (24 GB) para BF16 con lotes pequenos o FP8 con mayor margen; RTX 3090, 4080 y GPUs de 16 GB en FP8 o GGUF.
- Cabe en GPU consumer: si, en FP8 o GGUF; en BF16 requiere al menos 24 GB.
- Opciones de despliegue: sentence-transformers, transformers con `trust_remote_code=True`, vLLM y SGLang (con configuracion Docker documentada en el repositorio GitHub), llama.cpp u Ollama a traves del checkpoint GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-9B | 9,47B | no disponible | texto, imagen, video, audio, documento visual | Apache 2.0 | Hugging Face (BF16, FP8, GGUF) |
| WeMM-Embedding-Omni-3B | no disponible | no disponible | texto, imagen, video, audio, documento visual | Apache 2.0 | Hugging Face (familia WeMM) |
| WeMM-Embedding-Omni-0,9B | no disponible | no disponible | texto, imagen, video, audio, documento visual | Apache 2.0 | Hugging Face (familia WeMM) |

La informacion proporcionada solo permite comparar dentro de la propia familia WeMM-Embedding-Omni. No se dispone de datos de benchmarks ni especificaciones de modelos competidores de embedding multimodal en la informacion disponible, por lo que no se incluyen alternativas externas.

## Limitaciones y advertencias

- La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO; la trazabilidad del entrenamiento queda remitida al informe tecnico.
- No se detallan los idiomas soportados; aunque el backbone Qwen3.5 suele tener cobertura multilingue amplia, no hay confirmacion oficial para este checkpoint.
- La longitud de contexto no esta publicada, lo que impide planificar con precision la indexacion de documentos o videos largos.
- Los resultados de benchmarks del checkpoint de 9B no estan disponibles en la informacion proporcionada; las cifras de la familia corresponden a los checkpoints de 0,9B y 3B.
- Como modelo de embeddings, no genera texto: no debe emplearse como modelo generativo ni de chat.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de recuperaciones irrelevantes cuando las consultas son ambiguas o el corpus de indexacion es ruidoso.
- El uso de `trust_remote_code=True` implica ejecutar codigo del autor del modelo; conviene auditar el repositorio antes de desplegarlo en entornos de produccion.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el informe tecnico y los terminos del repositorio GitHub por si hubiera condiciones adicionales sobre los datos de entrenamiento.
- El checkpoint BF16 ocupa 19 GB, lo que exige planificacion de memoria en despliegues con multiples instancias; las variantes FP8 y GGUF mitigan este punto a costa de posible perdida de calidad en el retrieval.
- El procesamiento de video con audio incorporado requiere pasar `use_audio_in_video=True`; una configuracion incorrecta produce embeddings solo de fotogramas y degrada la recuperacion de contenido sonoro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B
- Checkpoint FP8: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B-FP8
- Checkpoint GGUF: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B-GGUF
- Coleccion WeMM-Embedding: https://huggingface.co/collections/tencent/wemm-embedding
- Repositorio GitHub: https://github.com/Tencent/WeMM-Embedding
- Informe tecnico (arXiv:2612.15097): https://arxiv.org/abs/2612.15097
- Referencia adicional (arXiv:2608.24053): https://arxiv.org/abs/2608.24053
- Dataset de ejemplo de Sentence Transformers: https://huggingface.co/datasets/sentence-transformers/example-documents

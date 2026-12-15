# tencent/WeMM-Embedding-Omni-0.9B

## Resumen

WeMM-Embedding-Omni-0.9B es un modelo de embeddings omnimodal desarrollado por el WeChat Vision Team de Tencent. Su funcion es proyectar texto, imagenes, documentos visuales, audio y video a un espacio vectorial compartido, de modo que se pueda recuperar cualquier modalidad a partir de una consulta de cualquier otra. Con 960.586.048 parametros (aproximadamente 0,9B), se distribuye en BF16 con licencia Apache 2.0 y se integra con la libreria sentence-transformers y con Transformers.

El modelo emplea un backbone denso basado en la arquitectura qwen3_5 y genera cada embedding a partir del estado oculto de la ultima capa asociado a un token dedicado de embedding, normalizado en L2. Soporta dimensiones Matryoshka (MRL) de 64, 128, 256, 512 y 1024, lo que permite truncar la representacion segun el coste de almacenamiento y latencia del indice. Su relevancia actual radica en que unifica la recuperacion multimodal en un unico encoder de menos de mil millones de parametros, con variantes cuantizadas FP8 y GGUF para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone denso tipo qwen3_5 (transformer multimodal) con token de embedding dedicado |
| Parametros totales | 960.586.048 (aproximadamente 0,9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal), FP8, GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); variantes FP8 y GGUF |
| Dimension de embedding | 1024 completa; Matryoshka: 64, 128, 256, 512, 1024 |
| Tamano del repositorio | 1,9 GB |
| Libreria | sentence-transformers (adaptador 5.7.0), Transformers 5.11.0 |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

Se trata de un encoder multimodal denso construido sobre un backbone de la familia qwen3_5. El modelo procesa entradas que pueden intercalar varias modalidades (texto, imagen, video, audio) y extrae el embedding a partir del estado oculto de la ultima capa correspondiente a un token especial de embedding, que por defecto se situa al final de la secuencia; la representacion resultante se normaliza en L2. La dimension de salida es configurable mediante pooling Matryoshka, con opciones nativas de 64, 128, 256, 512 y 1024 dimensiones.

El procesamiento de video admite dos modos: usar solo los fotogramas o incorporar la pista de audio original mediante el parametro `use_audio_in_video=True`. Tambien se puede pasar una pista de audio externa junto al video, o combinar texto e imagen para entradas con leyenda. El modelo usa codigo personalizado (`trust_remote_code=True`) y el adaptador de sentence-transformers expone metodos `encode_query` y `encode_document` con similitud coseno. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de embeddings multimodales en un espacio vectorial compartido para texto, imagen, documento visual, audio y video.
- Recuperacion cruzada entre modalidades: consultas de texto sobre indices de imagen, video o audio, y viceversa.
- Procesamiento de video con fotogramas o con fotograma y banda sonora combinados.
- Entradas intercaladas con multiples modalidades en una misma secuencia.
- Pooling Matryoshka (MRL) con dimensiones nativas de 64, 128, 256, 512 y 1024.
- Separacion de roles query y document mediante `encode_query` y `encode_document`.
- Integracion con sentence-transformers y con Transformers mediante `AutoModel` y `AutoProcessor`.
- Despliegue nativo en vLLM y SGLang (segun la documentacion del proyecto).
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso como tales.

## Casos de uso

- Busqueda multimodal en catálogos de producto: indexar imagenes, videos y descripciones textuales en un mismo indice vectorial y recuperar por consulta en lenguaje natural; el modelo unifica las modalidades en un espacio comun y permite elegir dimensiones MRL para ajustar el coste del indice.
- Recuperacion de documentos visuales: indexar PDF, capturas o paginas escaneadas como documentos visuales y recuperar fragmentos relevantes a partir de preguntas textuales, aprovechando la modalidad visual document del benchmark MMEB-v3.
- Busqueda por voz o transcripcion: indexar grabaciones de audio y recuperar registros a partir de consultas de texto, o al contrario, usando la modalidad de audio con embeddings de 256 o 512 dimensiones para reducir almacenamiento.
- Recuperacion de video con audio: localizar clips por contenido visual y por banda sonora combinados mediante `use_audio_in_video=True`, util en archivos de medios y sistemas de recomendacion.
- Sistemas de recomendacion multimodal: calcular similitud coseno entre el perfil del usuario (texto o imagen) y elementos del catalogo (imagen, video o audio) para generar candidatos en una etapa de recuperacion.
- Clasificacion y agrupamiento zero-shot: generar embeddings de documentos heterogeneos y aplicar clustering o clasificacion por vecino mas cercano sin entrenamiento adicional, gracias a la normalizacion L2 y a la similitud coseno.
- Deduplicacion de contenido multimedia: detectar copias o variantes de imagenes, videos y audios comparando embeddings en el espacio compartido con umbrales de similitud coseno.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados en MMEB-v3 con checkpoints BF16, donde la puntuacion global es la media de 190 tareas. Las columnas visibles en la informacion proporcionada son: Overall, Image (37 tareas), Video (18), Visual document (24), Audio (11), Text (53) y Agent (47). Los valores numericos de esas columnas no estan disponibles en el extracto proporcionado, por lo que no se reproducen.

| Benchmark | Tareas | Resultado |
|---|---|---|
| MMEB-v3 Overall | 190 | No disponible |
| MMEB-v3 Image | 37 | No disponible |
| MMEB-v3 Video | 18 | No disponible |
| MMEB-v3 Visual document | 24 | No disponible |
| MMEB-v3 Audio | 11 | No disponible |
| MMEB-v3 Text | 53 | No disponible |
| MMEB-v3 Agent | 47 | No disponible |

No se han publicado en la informacion disponible resultados numericos de benchmarks adicionales.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2 GB en BF16 para los pesos (960M parametros), mas memoria para activaciones y procesamiento de imagen, video y audio; la variante FP8 reduce el peso a aproximadamente 1 GB y la GGUF permite cargas aun menores.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia en BF16; A100, H100 o L40S para servir a gran escala con vLLM o SGLang.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o RTX 4090, especialmente con cuantizacion FP8 o GGUF.
- Opciones de despliegue: sentence-transformers, Transformers con `trust_remote_code=True`, vLLM, SGLang y llama.cpp u Ollama a traves de la variante GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia estructural, el propio autor publica variantes del mismo modelo en FP8 y GGUF, pero no se incluyen resultados de terceros ni alternativas de la misma categoria con las que contrastar parametros, contexto o rendimiento.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WeMM-Embedding-Omni-0.9B | 960.586.048 | No disponible | Apache 2.0 | Hugging Face, ModelScope |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse sobre datos web y multimedia, es esperable un sesgo hacia los idiomas y culturas dominantes en esos datos.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la recuperacion puede devolver resultados irrelevantes si la similitud coseno no discrimina bien entre modalidades o dominios.
- Limitaciones de contexto e idioma: la longitud de contexto y la lista de idiomas soportados no estan disponibles; conviene validar el comportamiento multilingue antes de usarlo en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el modelo requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor y revisar su contenido antes de desplegarlo.
- Caveats de produccion: la dimension de embedding debe fijarse de forma coherente entre consulta e indice; mezclar dimensiones MRL distintas invalida la comparacion por similitud coseno. El adaptador de sentence-transformers requiere la version 5.7.0 y Transformers 5.11.0, lo que puede imponer restricciones en entornos con versiones fijadas.
- El procesamiento de video y audio anade coste computacional y de memoria frente a entradas solo textuales; los ejemplos de la model card usan `batch_size=1` para documentos multimedia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B
- Variante FP8: https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B-FP8
- Variante GGUF: https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B-GGUF
- Coleccion en Hugging Face: https://huggingface.co/collections/tencent/wemm-embedding
- Coleccion en ModelScope: https://www.modelscope.cn/collections/WeChat-Vision/WeMM-Embedding
- Repositorio GitHub: https://github.com/Tencent/WeMM-Embedding
- Informe tecnico (arXiv 2612.15097): https://arxiv.org/abs/2612.15097
- Referencia adicional citada en los tags (arXiv 2608.24053): https://arxiv.org/abs/2608.24053
- Requisitos de inferencia: https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B/resolve/main/requirements-inference.txt
- Dataset de ejemplo de Sentence Transformers: https://huggingface.co/datasets/sentence-transformers/example-documents

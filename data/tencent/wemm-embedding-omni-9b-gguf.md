# tencent/WeMM-Embedding-Omni-9B-GGUF

## Resumen

WeMM-Embedding-Omni-9B-GGUF es la version cuantizada en formato GGUF del modelo de embeddings omnimodales WeMM-Embedding-Omni-9B, desarrollado por el equipo WeChat Vision de Tencent. El modelo proyecta texto, imagenes, documentos visuales, audio y video (incluido video con su pista de audio) a un espacio vectorial compartido de 4096 dimensiones, permitiendo busqueda y recuperacion multimodal sobre una unica representacion.

Esta variante GGUF cuantiza los pesos de las capas feed-forward del backbone de lenguaje (arquitectura Qwen3.5 densa) y se distribuye junto con los encoders multimodales (vision y audio Whisper con Q-Former) y un frontend en safetensors en BF16. El modelo emplea un token dedicado de embedding al final de la secuencia y soporta dimensiones Matryoshka (64, 128, 256, 512, 1024, 2048 y 4096), lo que permite truncar el vector segun el coste de almacenamiento y latencia deseado.

Su relevancia radica en que unifica recuperacion multimodal (imagen, video, audio, documento visual y texto) en un solo modelo de 9B con licencia Apache 2.0, compitiendo con sistemas especializados por modalidad. Los metadatos del Hub indican 1.078.789.128 parametros de pesos completos y un repositorio de 36,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (backbone Qwen3.5) con encoders de vision y audio (Whisper + Q-Former) |
| Parametros totales | 1.078.789.128 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K (por defecto), Q8_0; frontend multimodal en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (lenguaje) + safetensors (frontend) + Python de modelado |

## Arquitectura y entrenamiento

El modelo se apoya en un backbone de lenguaje denso Qwen3.5 con dimension de embedding completa de 4096. Cada embedding se obtiene del estado oculto de la ultima capa, normalizado en L2, correspondiente a un token dedicado de embedding colocado por defecto al final de la secuencia de entrada. La parte multimodal combina un encoder de vision y un encoder de audio Whisper con Q-Former, cargados desde los ficheros Python incluidos en el repositorio. El modelo procesa entradas que intercalan multiples modalidades y puede codificar video junto con su pista de audio.

La cuantizacion GGUF afecta unicamente a los pesos feed-forward del backbone de lenguaje; el frontend multimodal se mantiene en un unico `frontend.safetensors` en BF16 compartido entre las distintas cuantizaciones. El repositorio incluye ficheros de configuracion y modelado (`configuration_qwen3_5.py`, `modeling_qwen3_5.py`, `modeling_whisper.py`, `modeling_bert.py`) necesarios para el runtime hibrido en Python. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de embeddings multimodales en un espacio vectorial compartido para texto, imagen, documento visual, audio y video.
- Codificacion conjunta de video con su pista de audio (evaluado en MVEB con 70,4 en el checkpoint BF16 de 9B).
- Procesamiento de entradas que intercalan varias modalidades en una misma secuencia.
- Dimensiones Matryoshka: 64, 128, 256, 512, 1024, 2048 y 4096, seleccionables por consulta e indice.
- Recuperacion multimodal mediante similitud coseno sobre embeddings normalizados en L2.
- Soporte de audio mediante encoder Whisper con Q-Former.
- No es un modelo generativo: su tarea es feature-extraction, no tool calling ni razonamiento multi-paso.

## Casos de uso

- Busqueda multimodal en catálogos de producto: indexar imagenes, videos y descripciones textuales en un mismo espacio vectorial de 4096 dimensiones y recuperar por similitud coseno sin mantener sistemas separados por modalidad.
- Busqueda de video con audio: el modelo codifica video y su pista de audio conjuntamente (MVEB 70,4 en BF16 9B), adecuado para localizar fragmentos por contenido visual o sonoro en archivos multimedia.
- Recuperacion de documentos visuales: con 82,9 en la tarea de visual document de MMEB-v3 (BF16 9B), sirve para indexar PDFs, capturas y presentaciones como vectores y recuperarlos por consulta.
- Transcripcion y busqueda de audio: el encoder Whisper integrado permite indexar contenido hablado y recuperarlo por texto, util en archivos de reuniones o podcasts.
- Sistemas RAG multimodales: al compartir espacio vectorial, se pueden mezclar fragmentos de texto, imagen y audio en un unico indice y hacer una sola consulta.
- Despliegue en CPU o GPU de gama media: las cuantizaciones Q4_K_M (8,52 GiB), Q6_K (9,48 GiB) y Q8_0 (10,57 GiB) permiten ejecutar el backbone de lenguaje en hardware con 10-12 GB de VRAM o en CPU mediante el runtime llama.cpp fijado.
- Filtrado y deduplicacion de datasets multimodales: calcular embeddings de grandes colecciones de imagenes, video y audio para detectar duplicados o agrupar por similitud.

## Benchmarks y rendimiento

Resultados publicados en la model card para los checkpoints BF16 (no para la version GGUF). La puntuacion global de MMEB-v3 es la media de 190 tareas.

| Checkpoint BF16 | Global | Imagen (37) | Video (18) | Documento visual (24) | Audio (11) | Texto (53) | Agente (47) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0.9B | 58.1 | 73.0 | 66.5 | 78.5 | 49.9 | 45.6 | 48.8 |
| 3B | 61.8 | 78.2 | 70.8 | 80.8 | 54.3 | 49.2 | 51.7 |
| 5B | 63.8 | 79.4 | 72.8 | 82.2 | 56.6 | 52.5 | 52.9 |
| 9B | 64.7 | 81.1 | 74.5 | 82.9 | 57.0 | 52.9 | 54.1 |
| 35B-A3B | 65.4 | 80.8 | 75.1 | 82.7 | 54.1 | 54.8 | 55.2 |

En MVEB, que evalua video con su pista de audio, el modelo 9B BF16 obtiene 70,4. No se han publicado resultados de benchmarks especificos para las cuantizaciones GGUF en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el backbone de lenguaje cuantizado: aproximadamente 8,52 GiB (Q4_K_M), 9,48 GiB (Q6_K) y 10,57 GiB (Q8_0), mas la memoria del frontend multimodal en BF16 y los encoders de vision y audio.
- GPU recomendadas: el runtime permite `--device cuda` para el frontend Python; con estas cuantizaciones es viable en GPUs consumer de 12-16 GB (RTX 3060 12 GB, RTX 4070, RTX 4080) y en GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU consumer: si, con las cuantizaciones Q4_K_M, Q6_K y Q8_0, siempre que se reserve memoria adicional para los encoders multimodales.
- Opciones de despliegue: runtime hibrido Python de WeMM (`runtime.gguf.infer`) con worker `wemm-gguf-embed` sobre llama.cpp fijado por revision; entrada nativa C++ (`wemm-native-embed`) para audio y audio-video conjunto. Requiere FFmpeg para decodificacion de medios.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMEB-v3 global | Licencia | Formato |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-9B (BF16) | 9B | No disponible | 64,7 | Apache 2.0 | safetensors |
| WeMM-Embedding-Omni-5B | 5B | No disponible | 63,8 | Apache 2.0 | safetensors |
| WeMM-Embedding-Omni-35B-A3B | 35B (MoE, A3B) | No disponible | 65,4 | Apache 2.0 | safetensors |
| WeMM-Embedding-Omni-9B-GGUF | 9B (cuantizado) | No disponible | No disponible (solo BF16) | Apache 2.0 | GGUF |

La comparativa se limita a la propia familia WeMM-Embedding-Omni, ya que no se dispone de datos de modelos de embeddings multimodales de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, codigo ni razonamiento; solo embeddings. No soporta tool calling ni uso como agente conversacional.
- Los benchmarks publicados corresponden a los checkpoints BF16; no hay datos de degradacion por cuantizacion en Q4_K_M, Q6_K o Q8_0.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar entradas largas con garantias.
- Los idiomas soportados no estan documentados; el rendimiento multilingue no puede evaluarse con los datos disponibles.
- El despliegue requiere un runtime especifico (WeMM GGUF runtime, worker `wemm-gguf-embed`, llama.cpp fijado por revision, FFmpeg y builds compatibles de PyTorch, TorchVision y TorchAudio), lo que anade complejidad operativa frente a un modelo GGUF estandar.
- El frontend multimodal se mantiene en BF16, por lo que el ahorro de memoria de la cuantizacion solo aplica al backbone de lenguaje.
- Riesgo de sesgos y alucinacion en recuperacion: no hay informacion sobre evaluaciones de sesgo ni sobre tasas de error en dominios especificos.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las licencias de los componentes de terceros incluidos (Whisper, BERT, llama.cpp).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B-GGUF
- Modelo base BF16: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B
- Version FP8: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B-FP8
- Coleccion en Hugging Face: https://huggingface.co/collections/tencent/wemm-embedding
- Coleccion en ModelScope: https://www.modelscope.cn/collections/WeChat-Vision/WeMM-Embedding
- Repositorio en GitHub: https://github.com/Tencent/WeMM-Embedding
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.15097
- Referencia adicional (arXiv): https://arxiv.org/abs/2608.24053

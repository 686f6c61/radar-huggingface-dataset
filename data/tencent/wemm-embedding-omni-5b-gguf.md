# tencent/WeMM-Embedding-Omni-5B-GGUF

## Resumen

WeMM-Embedding-Omni-5B-GGUF es la version cuantizada en formato GGUF del modelo de embeddings omnimodales WeMM-Embedding-Omni-5B, desarrollado por el WeChat Vision Team de Tencent. El modelo proyecta texto, imagenes, documentos visuales, audio y video en un espacio vectorial compartido, lo que permite tareas de recuperacion y similitud entre modalidades heterogeneas, incluyendo la codificacion conjunta de video con su pista de audio.

Esta variante GGUF esta pensada para ejecucion local mediante llama.cpp y el runtime propio de WeMM, con tres niveles de cuantizacion (Q4_K_M, Q6_K y Q8_0) que reducen el peso del backbone de lenguaje a entre 4,90 y 5,87 GiB. El modelo emplea un backbone denso Qwen3.5 con 2560 dimensiones de embedding y soporte de dimensiones Matryoshka (64, 128, 256, 512, 1024 y 2560), lo que permite truncar los vectores para indexacion a gran escala.

Su relevancia actual radica en que ofrece una alternativa abierta (licencia Apache 2.0) para pipelines de busqueda multimodal y RAG que necesitan una unica representacion vectorial para texto, imagen, audio y video, con opciones de despliegue en hardware de consumo gracias a la cuantizacion GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de lenguaje denso Qwen3.5 con torre de vision y codificador de audio Whisper con Q-Former; embedding multimodal |
| Parametros totales | 1.072.483.848 (pesos completos segun metadatos del Hub); el modelo base se denomina 5B |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (GGUF); versiones BF16 y FP8 en el modelo base |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (language-Q4_K_M.gguf, language-Q6_K.gguf, language-Q8_0.gguf) mas mmproj.gguf, audio.gguf y frontend.safetensors |

## Arquitectura y entrenamiento

WeMM-Embedding-Omni-5B combina un backbone de lenguaje denso Qwen3.5 con un codificador visual y un codificador de audio Whisper equipado con Q-Former. Cada embedding se obtiene del estado oculto de la ultima capa, normalizado en L2, correspondiente a un token dedicado `` que por defecto se situa al final de la secuencia de entrada. El vector resultante tiene 2560 dimensiones y admite truncamiento Matryoshka a 64, 128, 256, 512 o 1024 dimensiones.

El modelo procesa entradas que intercalan multiples modalidades y puede codificar video junto con su banda sonora. La version GGUF mantiene el backbone de lenguaje cuantizado en llama.cpp, mientras que la configuracion de vision, el codificador visual y el codificador de audio Whisper con su Q-Former se cargan desde archivos Python incluidos en el repositorio. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de embeddings multimodales en un espacio vectorial compartido para texto, imagen, documento visual, audio y video.
- Codificacion conjunta de video con su pista de audio mediante la opcion `--use-audio-in-video`.
- Procesamiento de entradas que intercalan varias modalidades en una misma secuencia.
- Dimensiones Matryoshka seleccionables (64, 128, 256, 512, 1024, 2560) para equilibrar coste de almacenamiento y calidad de recuperacion.
- Ranking de candidatos por similitud coseno entre query e indice.
- Inferencia mediante runtime Python hibrido (`runtime.gguf.infer`) y runner nativo C++ (`wemm-native-embed`).
- Soporte de decodificacion de medios mediante FFmpeg.
- No se documentan capacidades de generacion de texto, tool calling ni razonamiento agentico: el pipeline declarado es `feature-extraction`.

## Casos de uso

- Busqueda multimodal en catálogos de producto: indexar imagenes y descripciones textuales en el mismo espacio vectorial para recuperar productos por consulta en lenguaje natural o por imagen de referencia, usando una dimension Matryoshka reducida (por ejemplo 512) para acelerar la busqueda.
- RAG sobre documentos visuales: generar embeddings de PDF con tablas, graficos y texto para recuperacion aumentada en asistentes documentales, aprovechando la puntuacion de 82,2 en la categoria de documentos visuales de MMEB-v3.
- Recuperacion de fragmentos de video y audio: indexar videos con su banda sonora y recuperar clips relevantes a partir de consultas textuales o de audio, gracias al codificador Whisper con Q-Former y a la codificacion conjunta video-audio.
- Moderacion y deduplicacion de contenido multimedia: comparar imagenes, audio y video por similitud coseno para detectar duplicados o contenido proximo en plataformas con grandes volumenes de medios.
- Sistemas de recomendacion multimodal: representar articulos, clips y consultas de usuario en un unico espacio vectorial para calcular vecinos mas cercanos en tiempo real.
- Busqueda por voz en archivos de audio: transcribir implicitamente mediante el codificador de audio y recuperar segmentos relacionados sin necesidad de un pipeline ASR separado.
- Evaluacion de similitud entre modalidades en investigacion: usar el modelo como extractor de caracteristicas en experimentos de retrieval multimodal con las dimensiones Matryoshka como variable de control.

## Benchmarks y rendimiento

Resultados en MMEB-v3 con checkpoints BF16 (la puntuacion global es la media de 190 tareas). La figura y la tabla proceden de la model card del autor:

| Checkpoint BF16 | Overall | Image (37) | Video (18) | Visual document (24) | Audio (11) | Text (53) | Agent (47) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0.9B | 58.1 | 73.0 | 66.5 | 78.5 | 49.9 | 45.6 | 48.8 |
| 3B | 61.8 | 78.2 | 70.8 | 80.8 | 54.3 | 49.2 | 51.7 |
| **5B** | **63.8** | **79.4** | **72.8** | **82.2** | **56.6** | **52.5** | **52.9** |
| 9B | 64.7 | 81.1 | 74.5 | 82.9 | 57.0 | 52.9 | 54.1 |
| 35B-A3B | 65.4 | 80.8 | 75.1 | 82.7 | 54.1 | 54.8 | 55.2 |

No se han publicado resultados de benchmarks especificos para la version GGUF cuantizada en la informacion disponible; los datos anteriores corresponden a los checkpoints BF16 del modelo base.

## Requisitos de hardware

- VRAM estimada para el backbone de lenguaje cuantizado: entre 4,90 GiB (Q4_K_M) y 5,87 GiB (Q8_0), segun el archivo de lenguaje descargado.
- A esos pesos hay que sumar el codificador visual (`mmproj.gguf`), el codificador de audio (`audio.gguf`) y el frontend (`frontend.safetensors`), cuyo tamano individual no se detalla en la informacion disponible; el repositorio completo ocupa 23,0 GB.
- GPU recomendadas: no se especifican modelos concretos en la informacion proporcionada; por el tamano de los pesos, el backbone cuantizado cabe en GPUs de consumo con 8 GB o mas de VRAM, aunque el margen depende de los modulos de vision y audio.
- Cabe en GPU de consumo: si, al menos el backbone de lenguaje en Q4_K_M o Q6_K; la viabilidad completa con vision y audio no esta confirmada por falta de datos de tamano de esos modulos.
- Opciones de despliegue: llama.cpp (compilacion con el flag `GGML_CUDA` para GPU), runtime Python hibrido `runtime.gguf.infer` con el worker `wemm-gguf-embed`, y runner nativo C++ `wemm-native-embed` para audio y video. Requiere FFmpeg para decodificacion de medios.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMEB-v3 Overall | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-5B (BF16) | 5B (denominacion del autor) | No disponible | 63.8 | Apache 2.0 | Hugging Face |
| WeMM-Embedding-Omni-5B-GGUF | 1.072.483.848 (pesos en metadatos) | No disponible | No disponible para GGUF | Apache 2.0 | Hugging Face |
| WeMM-Embedding-Omni-3B | 3B | No disponible | 61.8 | Apache 2.0 | Hugging Face |
| WeMM-Embedding-Omni-9B | 9B | No disponible | 64.7 | Apache 2.0 | Hugging Face |
| WeMM-Embedding-Omni-35B-A3B | 35B (MoE, 3B activos) | No disponible | 65.4 | Apache 2.0 | Hugging Face |

La comparativa se limita a la propia familia WeMM-Embedding-Omni, ya que en la informacion proporcionada no se incluyen modelos de terceros comparables.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de robustez fuera de MMEB-v3.
- Riesgo de alucinacion: al ser un modelo de embeddings no genera texto, pero la calidad de recuperacion depende de la similitud coseno y puede degradarse en dominios alejados de los datos de entrenamiento.
- No se especifican los idiomas soportados; la cobertura multilingue no esta confirmada.
- La longitud de contexto no esta documentada, lo que limita el diseno de pipelines con entradas largas (video o audio extensos).
- Los resultados de benchmarks publicados corresponden a checkpoints BF16; no hay datos de degradacion por cuantizacion en Q4_K_M, Q6_K o Q8_0.
- La ejecucion requiere el runtime propietario de WeMM (`runtime.gguf.infer`, `wemm-gguf-embed`, `wemm-native-embed`) y archivos Python adicionales, por lo que no es un GGUF estandar que funcione directamente en Ollama o llama.cpp sin ese runtime.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos de los componentes de terceros (Qwen3.5, Whisper) incluidos en el repositorio.
- El repositorio completo ocupa 23,0 GB, muy por encima del tamano de un unico archivo de lenguaje cuantizado.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/tencent/WeMM-Embedding-Omni-5B-GGUF
- Hugging Face (BF16): https://huggingface.co/tencent/WeMM-Embedding-Omni-5B
- Hugging Face (FP8): https://huggingface.co/tencent/WeMM-Embedding-Omni-5B-FP8
- Coleccion en Hugging Face: https://huggingface.co/collections/tencent/wemm-embedding
- Coleccion en ModelScope: https://www.modelscope.cn/collections/WeChat-Vision/WeMM-Embedding
- Informe tecnico (arXiv 2612.15097): https://arxiv.org/abs/2612.15097
- Referencia adicional (arXiv 2608.24053): https://arxiv.org/abs/2608.24053
- Repositorio GitHub: https://github.com/Tencent/WeMM-Embedding
- llama.cpp: https://github.com/ggml-org/llama.cpp

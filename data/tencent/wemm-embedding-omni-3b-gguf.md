# tencent/WeMM-Embedding-Omni-3B-GGUF

## Resumen

WeMM-Embedding-Omni-3B-GGUF es la version cuantizada en formato GGUF del modelo de embeddings omnimodal WeMM-Embedding-Omni-3B, desarrollado por el equipo WeChat Vision de Tencent. El modelo proyecta texto, imagenes, documentos visuales, audio y video (incluido video con pista de audio) a un espacio vectorial compartido, lo que permite busqueda y recuperacion multimodal con un unico modelo.

La arquitectura combina un backbone de lenguaje denso basado en Qwen3.5 con un codificador de vision y un codificador de audio Whisper con Q-Former, y genera un embedding de 2048 dimensiones a partir del estado oculto de la capa final del token especial de embedding, normalizado en L2. Soporta dimensiones Matryoshka de 64, 128, 256, 512, 1024 y 2048, lo que permite ajustar el coste de almacenamiento e indexacion.

Es relevante porque el ecosistema GGUF/llama.cpp carece historicamente de modelos de embedding omnimodales: esta version permite ejecutar recuperacion multimodal en CPU o GPU de consumo mediante un runtime hibrido propio (Python + llama.cpp) y un runner nativo en C++ para audio y audio-video conjunto. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de lenguaje denso Qwen3.5 + codificador de vision + codificador de audio Whisper con Q-Former |
| Parametros totales | 1.070.382.088 segun metadatos del Hub (el nombre comercial indica 3B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K (por defecto), Q8_0 para los pesos del lenguaje; F16 para los modulos multimedia nativos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (language-*.gguf, mmproj.gguf, audio.gguf) + frontend.safetensors en BF16 |

## Arquitectura y entrenamiento

WeMM-Embedding-Omni-3B es un modelo de embeddings universal omnimodal. El backbone de lenguaje es denso (Qwen3.5) y convive con un codificador de vision y un codificador de audio Whisper acompanado de un Q-Former. Cada entrada se codifica en un embedding derivado del estado oculto de la capa final del token especial de embedding, normalizado en L2; por defecto ese token se situa al final de la secuencia. El modelo puede codificar video junto con su pista de audio y procesar entradas que intercalan varias modalidades.

La version GGUF cuantiza unicamente los pesos feed-forward del lenguaje, mientras que los modulos multimedia nativos (mmproj.gguf para vision y audio.gguf para audio) se mantienen en F16 y se comparten entre todas las cuantizaciones. El paquete conserva un frontend.safetensors en BF16 compartido por el runtime de Python. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de embeddings multimodales en un espacio vectorial compartido para texto, imagenes, documentos visuales, audio y video.
- Codificacion conjunta de video con su pista de audio (evaluado en MVEB).
- Procesamiento de entradas que intercalan varias modalidades.
- Dimensiones Matryoshka configurables: 64, 128, 256, 512, 1024 y 2048.
- Recuperacion por similitud coseno entre consulta e indice.
- Ejecucion en CPU o GPU CUDA mediante el runtime hibrido de Python y el runner nativo en C++.
- Soporte de audio y audio-video conjunto a traves del runner nativo wemm-native-embed.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso como tales.

## Casos de uso

- Busqueda multimodal unificada: indexar texto, imagenes, audio y video en un mismo espacio vectorial de 2048 dimensiones y recuperar candidatos por similitud coseno con una unica consulta, evitando mantener pipelines separados por modalidad.
- Recuperacion de video con audio: usar la codificacion conjunta de video y pista de audio (score 67.8 en MVEB) para localizar fragmentos por contenido visual y sonoro simultaneamente, por ejemplo en archivos de medios o grabaciones de reunion.
- Busqueda en documentos visuales: el modelo obtiene 80.8 en la categoria de documentos visuales de MMEB-v3, lo que lo hace adecuado para indexar PDF escaneados, capturas y presentaciones y recuperarlos por consulta textual.
- Recuperacion aumentada (RAG) multimodal: generar embeddings de imagenes y texto de soporte tecnico o documentacion de producto para alimentar un sistema RAG que responda con evidencia visual.
- Indexacion con presupuesto de almacenamiento ajustado: aplicar dimensiones Matryoshka (por ejemplo 256 o 512) para reducir el tamano del indice vectorial manteniendo la misma consulta y el mismo modelo.
- Despliegue en entornos sin GPU: ejecutar la cuantizacion Q4_K_M (2.34 GiB) en CPU con llama.cpp para servicios de recuperacion de baja concurrencia o entornos de desarrollo.
- Moderacion y deduplicacion de contenido multimedia: calcular embeddings de audio y video para detectar duplicados o contenido proximo en grandes colecciones.

## Benchmarks y rendimiento

Resultados publicados en la model card para los checkpoints BF16 (la puntuacion global de MMEB-v3 es la media de 190 tareas):

| Checkpoint BF16 | Global | Imagen (37) | Video (18) | Documento visual (24) | Audio (11) | Texto (53) | Agente (47) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0.9B | 58.1 | 73.0 | 66.5 | 78.5 | 49.9 | 45.6 | 48.8 |
| 3B | 61.8 | 78.2 | 70.8 | 80.8 | 54.3 | 49.2 | 51.7 |
| 5B | 63.8 | 79.4 | 72.8 | 82.2 | 56.6 | 52.5 | 52.9 |
| 9B | 64.7 | 81.1 | 74.5 | 82.9 | 57.0 | 52.9 | 54.1 |
| 35B-A3B | 65.4 | 80.8 | 75.1 | 82.7 | 54.1 | 54.8 | 55.2 |

En MVEB, que evalua video con su pista de audio, el modelo 3B en BF16 obtiene 67.8. No se han publicado resultados de benchmarks especificos para la version GGUF cuantizada en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos del lenguaje ocupan 2.34 GiB (Q4_K_M), 2.52 GiB (Q6_K) o 2.72 GiB (Q8_0); a esto se suman mmproj.gguf y audio.gguf en F16 y el frontend.safetensors en BF16, cuyo tamano individual no esta detallado en la informacion disponible. El repositorio completo ocupa 13.8 GB.
- GPU recomendadas: no se especifican modelos concretos; el runtime admite --device cuda para el frontend de Python y --device cpu para el runner nativo.
- Cabe en GPU de consumo: si, gracias a las cuantizaciones Q4_K_M y Q6_K, aunque el consumo total depende del tamano de los modulos multimedia no detallado.
- Opciones de despliegue: runtime hibrido de WeMM (runtime.gguf.infer con el worker wemm-gguf-embed), runner nativo wemm-native-embed para audio y audio-video, y llama.cpp fijado a una revision concreta (runtime/gguf/llama.cpp.rev). Requiere FFmpeg para decodificacion de medios.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMEB-v3 global | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-3B (BF16) | 3B (nombre comercial) | No disponible | 61.8 | Apache 2.0 | Hugging Face, ModelScope |
| WeMM-Embedding-Omni-0.9B | 0.9B | No disponible | 58.1 | Apache 2.0 | Hugging Face, ModelScope |
| WeMM-Embedding-Omni-5B | 5B | No disponible | 63.8 | Apache 2.0 | Hugging Face, ModelScope |
| WeMM-Embedding-Omni-9B | 9B | No disponible | 64.7 | Apache 2.0 | Hugging Face, ModelScope |
| WeMM-Embedding-Omni-35B-A3B | 35B totales, 3B activos | No disponible | 65.4 | Apache 2.0 | Hugging Face, ModelScope |

La comparativa se limita a la propia familia WeMM-Embedding-Omni; no se dispone de datos de modelos de embedding omnimodales de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es de extraccion de caracteristicas (feature-extraction), no generativo: no produce texto ni responde instrucciones.
- La cuantizacion GGUF solo afecta a los pesos feed-forward del lenguaje; los modulos multimedia permanecen en F16 y el frontend en BF16, por lo que el ahorro de memoria es parcial.
- La inferencia de audio y de audio-video conjunto requiere el runner nativo en C++ y FFmpeg; el runtime de Python cubre el resto de rutas.
- El runtime depende de una revision concreta de llama.cpp (runtime/gguf/llama.cpp.rev), lo que puede complicar actualizaciones.
- Los resultados de benchmarks publicados corresponden a los checkpoints BF16; no hay datos de rendimiento para las cuantizaciones GGUF.
- No se dispone de informacion sobre sesgos, idiomas soportados ni longitud de contexto.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos de los componentes de terceros (Qwen3.5, Whisper, llama.cpp) incluidos en el paquete.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/WeMM-Embedding-Omni-3B-GGUF
- Modelo base BF16: https://huggingface.co/tencent/WeMM-Embedding-Omni-3B
- Version FP8: https://huggingface.co/tencent/WeMM-Embedding-Omni-3B-FP8
- Coleccion en Hugging Face: https://huggingface.co/collections/tencent/wemm-embedding
- Coleccion en ModelScope: https://www.modelscope.cn/collections/WeChat-Vision/WeMM-Embedding
- Informe tecnico: https://arxiv.org/abs/2612.15097
- Repositorio GitHub: https://github.com/Tencent/WeMM-Embedding
- llama.cpp: https://github.com/ggml-org/llama.cpp

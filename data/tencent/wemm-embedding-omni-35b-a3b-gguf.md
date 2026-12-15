# tencent/WeMM-Embedding-Omni-35B-A3B-GGUF

## Resumen

WeMM-Embedding-Omni-35B-A3B-GGUF es la version cuantizada en formato GGUF del modelo de embeddings omnimodal WeMM-Embedding-Omni-35B-A3B, desarrollado por el WeChat Vision Team de Tencent. El modelo proyecta texto, imagenes, documentos visuales, audio y video en un espacio vectorial compartido, incluyendo la capacidad de codificar un video junto con su pista de audio y de procesar entradas que intercalan varias modalidades.

Se trata de un modelo de arquitectura Mixture of Experts (MoE) con aproximadamente 3.000 millones de parametros activos por token y una dimension de embedding completa de 2048, con soporte de dimensiones Matryoshka de 64, 128, 256, 512, 1024 y 2048. El embedding se obtiene del estado oculto normalizado L2 de la capa final asociado a un token `` dedicado, colocado por defecto al final de la secuencia de entrada.

Su relevancia actual radica en que permite desplegar un modelo de embeddings multimodal de gran tamano en infraestructura con recursos limitados gracias a las cuantizaciones GGUF (Q4_K_M, Q6_K y Q8_0), y en que unifica tareas de recuperacion y ranking sobre texto, imagen, video, audio y documentos visuales en un unico modelo, lo que simplifica arquitecturas RAG y de busqueda multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) sobre backbone Qwen3.5 MoE; codificador de vision MoE y codificador de audio Whisper con Q-Former |
| Parametros totales | 35B (segun denominacion del modelo) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible de forma explicita; el ejemplo de inferencia usa `--context 8192` |
| Tipos de cuantizacion | Q4_K_M, Q6_K (por defecto) y Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`language-Q4_K_M.gguf`, `language-Q6_K.gguf`, `language-Q8_0.gguf`), `mmproj.gguf`, `audio.gguf` y `frontend.safetensors` en BF16 |

## Arquitectura y entrenamiento

El modelo combina un backbone de lenguaje Mixture of Experts con alrededor de 3.000 millones de parametros activos por token, un codificador de vision tambien basado en MoE (cargado a traves de Transformers) y un codificador de audio Whisper acompanado de un Q-Former. La representacion final se extrae del estado oculto de la capa final normalizado L2 correspondiente al token ``, que por defecto se situa al final de la secuencia de entrada. El modelo soporta dimensiones Matryoshka de 64, 128, 256, 512, 1024 y 2048, lo que permite truncar el vector de embedding para reducir costes de almacenamiento e indexacion.

Las cuantizaciones GGUF cuantizan los pesos de las capas feed-forward de expertos enrutados y compartidos, y omiten la proyeccion de salida independiente del vocabulario (`lm_head.weight` en Safetensors y `output.weight` en GGUF), manteniendo la tabla de embeddings de entrada en BF16. El frontend de vision y audio se distribuye como un unico fichero BF16 `frontend.safetensors`. En la informacion disponible no se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de embeddings multimodales en un espacio vectorial compartido para texto, imagenes, documentos visuales, audio y video.
- Codificacion conjunta de video con su pista de audio.
- Procesamiento de entradas que intercalan multiples modalidades.
- Embeddings de dimension flexible mediante dimensiones Matryoshka (64 a 2048).
- Recuperacion y ranking por similitud coseno entre consulta e indice.
- Extraccion de caracteristicas (`feature-extraction`) como pipeline principal.
- No es un modelo generativo de texto: su salida es un vector de embedding, no texto.
- No se documenta soporte de tool calling ni de agentes en la informacion disponible.

## Casos de uso

- Busqueda multimodal unificada: indexar un corpus heterogeneo de texto, imagenes, audio y video en un unico espacio vectorial de 2048 dimensiones y recuperar por similitud coseno, evitando mantener indices separados por modalidad.
- RAG sobre documentos visuales: codificar paginas de PDF, capturas de pantalla o tablas como documentos visuales y recuperar fragmentos relevantes para alimentar un LLM generativo.
- Busqueda de video con audio: codificar videos junto con su pista sonora para localizar clips por contenido visual, por lo que se dice o por ambos, usando el codificador Whisper con Q-Former integrado.
- Indexacion de archivos de audio: transcribir y representar grabaciones, podcasts o llamadas en el espacio vectorial para recuperacion por contenido semantico.
- Sistemas de recomendacion y deduplicacion: calcular similitud entre items multimodales para agrupar o recomendar contenido, aprovechando las dimensiones Matryoshka para ajustar el coste de almacenamiento (por ejemplo, 256 o 512 dimensiones en lugar de 2048).
- Clasificacion zero-shot por prototipos: comparar embeddings de entradas multimodales contra embeddings de etiquetas textuales para clasificar sin entrenamiento adicional.
- Despliegue en infraestructura limitada: usar la cuantizacion Q4_K_M (21,65 GiB) para servir el modelo en entornos con menos memoria que los necesarios para el checkpoint BF16 o FP8.

## Benchmarks y rendimiento

Resultados de MMEB-v3 con checkpoints BF16 (media sobre 190 tareas), segun la model card:

| Checkpoint BF16 | Overall | Image (37) | Video (18) | Visual document (24) | Audio (11) | Text (53) | Agent (47) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0.9B | 58.1 | 73.0 | 66.5 | 78.5 | 49.9 | 45.6 | 48.8 |
| 3B | 61.8 | 78.2 | 70.8 | 80.8 | 54.3 | 49.2 | 51.7 |
| 5B | 63.8 | 79.4 | 72.8 | 82.2 | 56.6 | 52.5 | 52.9 |
| 9B | 64.7 | 81.1 | 74.5 | 82.9 | 57.0 | 52.9 | 54.1 |
| **35B-A3B** | **65.4** | **80.8** | **75.1** | **82.7** | **54.1** | **54.8** | **55.2** |

Los resultados corresponden a los checkpoints BF16; no se publican en la informacion disponible resultados especificos para las cuantizaciones GGUF. Para los resultados del checkpoint base en MMEB-v3 y MVEB se remite a la model card del modelo BF16.

## Requisitos de hardware

- VRAM estimada para inferencia segun el fichero de lenguaje seleccionado: Q4_K_M 21,65 GiB, Q6_K 28,12 GiB, Q8_0 35,42 GiB, mas el frontend BF16 de vision y audio (`frontend.safetensors`), `mmproj.gguf` y `audio.gguf`, cuyo tamano no se detalla en la informacion disponible.
- GPU recomendadas: no se especifican en la informacion disponible; por volumen de memoria, las cuantizaciones Q4_K_M y Q6_K requieren GPUs de gama alta con 24 GiB o mas (por ejemplo, RTX 4090) o GPUs de centro de datos (A100, H100) para margen adicional.
- No cabe en GPUs de consumo con menos de 24 GiB de VRAM en ninguna de las cuantizaciones publicadas.
- Opciones de despliegue: runtime hibrido de WeMM (`runtime.gguf.infer` con el worker `wemm-gguf-embed`), entrada nativa en C++ con `wemm-native-embed` para audio y audio-video conjunto, y llama.cpp como base compilada; requiere FFmpeg para decodificacion de medios.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMEB-v3 Overall | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-35B-A3B (GGUF) | 35B totales, ~3B activos | No disponible (ejemplo con 8192) | 65.4 (BF16) | Apache 2.0 | Hugging Face, ModelScope |
| WeMM-Embedding-Omni-9B | 9B | No disponible | 64.7 (BF16) | Apache 2.0 | Hugging Face, ModelScope |
| WeMM-Embedding-Omni-5B | 5B | No disponible | 63.8 (BF16) | Apache 2.0 | Hugging Face, ModelScope |
| WeMM-Embedding-Omni-3B | 3B | No disponible | 61.8 (BF16) | Apache 2.0 | Hugging Face, ModelScope |
| WeMM-Embedding-Omni-0.9B | 0.9B | No disponible | 58.1 (BF16) | Apache 2.0 | Hugging Face, ModelScope |

La comparativa se limita a la propia familia WeMM-Embedding-Omni, ya que en la informacion disponible no se incluyen resultados de modelos de embeddings multimodales de otros desarrolladores.

## Limitaciones y advertencias

- El modelo es de extraccion de caracteristicas (embeddings), no un modelo generativo: no produce texto ni responde preguntas directamente.
- No se documentan sesgos conocidos ni riesgos de alucinacion en la informacion disponible; al ser un modelo de recuperacion, los errores se manifiestan como rankings incorrectos, no como texto inventado.
- Los idiomas soportados no estan documentados en la model card.
- La longitud de contexto no se especifica; el ejemplo de inferencia usa 8192, pero no se confirma como maximo.
- Las cuantizaciones GGUF omiten la proyeccion de salida del vocabulario (`lm_head.weight` / `output.weight`), por lo que estos ficheros no sirven para generacion de texto.
- El despliegue requiere el runtime especifico de WeMM y la compilacion de llama.cpp en una revision fijada (`runtime/gguf/llama.cpp.rev`), ademas de FFmpeg y builds compatibles de PyTorch, TorchVision y TorchAudio.
- Licencia Apache 2.0, permisiva para uso comercial, con las obligaciones habituales de atribucion y aviso de licencia.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/tencent/WeMM-Embedding-Omni-35B-A3B-GGUF
- Hugging Face (BF16): https://huggingface.co/tencent/WeMM-Embedding-Omni-35B-A3B
- Hugging Face (FP8): https://huggingface.co/tencent/WeMM-Embedding-Omni-35B-A3B-FP8
- Coleccion en Hugging Face: https://huggingface.co/collections/tencent/wemm-embedding
- Coleccion en ModelScope: https://www.modelscope.cn/collections/WeChat-Vision/WeMM-Embedding
- Informe tecnico: https://arxiv.org/abs/2612.15097
- Repositorio GitHub: https://github.com/Tencent/WeMM-Embedding
- Referencia adicional (arXiv): https://arxiv.org/abs/2608.24053

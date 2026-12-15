# tencent/WeMM-Embedding-Omni-0.9B-GGUF

## Resumen

WeMM-Embedding-Omni-0.9B-GGUF es la versión cuantizada en formato GGUF del modelo de embeddings omni-modales WeMM-Embedding-Omni-0.9B, desarrollado por el equipo WeChat Vision de Tencent. El modelo proyecta texto, imágenes, documentos visuales, audio y vídeo (incluyendo vídeo con su pista de audio) a un espacio vectorial compartido de 1024 dimensiones, lo que permite búsqueda y recuperación multimodal con un único modelo.

La arquitectura emplea un backbone de lenguaje denso basado en Qwen3.5 junto con un codificador de visión y un codificador de audio Whisper con Q-Former. Cada embedding se obtiene del estado oculto de la última capa, normalizado en L2, asociado a un token dedicado ``. Soporta dimensiones Matryoshka de 64, 128, 256, 512 y 1024, lo que permite ajustar el coste de almacenamiento y búsqueda.

Esta variante GGUF está pensada para ejecución local eficiente con llama.cpp y el runtime híbrido de WeMM, reduciendo el peso del fichero de lenguaje a entre 1,07 y 1,18 GiB según la cuantización, mientras mantiene en F16 los codificadores de visión y audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (backbone Qwen3.5) con codificador de visión y codificador de audio Whisper con Q-Former |
| Parametros totales | 107.847.424 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K (por defecto), Q8_0 para el fichero de lenguaje; codificadores de visión y audio en F16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (language-Q4_K_M.gguf, language-Q6_K.gguf, language-Q8_0.gguf, mmproj.gguf, audio.gguf) más frontend.safetensors en BF16 |

## Arquitectura y entrenamiento

El modelo combina un backbone de lenguaje denso Qwen3.5 con un codificador de visión y un codificador de audio Whisper acompañado de un Q-Former. El embedding de cada entrada se extrae del estado oculto de la última capa correspondiente al token ``, que por defecto se sitúa al final de la secuencia, y se normaliza en L2. El modelo produce un vector de 1024 dimensiones con soporte Matryoshka para truncar a 64, 128, 256 o 512 dimensiones.

En esta variante GGUF solo se cuantizan los pesos feed-forward del modelo de lenguaje; el frontend compartido se mantiene en BF16 en `frontend.safetensors`, y los ficheros nativos `mmproj.gguf` (visión) y `audio.gguf` (audio) permanecen en F16 y son comunes a todas las cuantizaciones. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de embeddings multimodales en un espacio vectorial compartido para texto, imágenes, documentos visuales, audio y vídeo.
- Codificación conjunta de vídeo con su pista de audio (evaluado en MVEB).
- Procesamiento de entradas que intercalan múltiples modalidades.
- Dimensiones Matryoshka configurables (64, 128, 256, 512, 1024) para equilibrar precisión y coste.
- Recuperación y ranking por similitud coseno entre consultas y candidatos multimodales.
- Inferencia local mediante llama.cpp y el runtime híbrido de WeMM (entrada Python `runtime.gguf.infer` y runner nativo en C++ `wemm-native-embed`).
- Soporte de decodificación de medios mediante FFmpeg (imagen, audio y vídeo).

## Casos de uso

- Búsqueda multimodal en catálogos de producto: indexar imágenes, vídeos y descripciones textuales en un mismo espacio vectorial de 1024 dimensiones y recuperar candidatos por similitud coseno ante consultas de cualquier modalidad.
- Recuperación aumentada (RAG) sobre documentos visuales: indexar páginas escaneadas, capturas y PDF con tablas o gráficos, y recuperar fragmentos relevantes para alimentar un LLM.
- Búsqueda de vídeo por contenido y audio: aprovechar la codificación conjunta de vídeo con su pista de audio para localizar escenas por lo que se ve y por lo que se oye.
- Moderación y clasificación de contenido audiovisual: generar embeddings de audio y vídeo para detectar duplicados, contenido similar o clusters temáticos en pipelines de revisión.
- Sistemas de recomendación multimodales: representar ítems con texto, imagen y audio en un único vector y calcular vecinos más cercanos para sugerencias.
- Búsqueda por voz en archivos multimedia: transcribir o codificar consultas de audio y recuperar fragmentos de audio o vídeo relacionados sin necesidad de transcripción previa.
- Deduplicación de archivos multimedia a escala: usar las dimensiones reducidas (64 o 128) para indexar grandes volúmenes con menor coste de almacenamiento y filtrar duplicados aproximados.

## Benchmarks y rendimiento

Resultados en MMEB-v3 (media de 190 tareas) con checkpoints BF16; la variante GGUF no publica métricas propias.

| Checkpoint BF16 | Overall | Image (37) | Video (18) | Visual document (24) | Audio (11) | Text (53) | Agent (47) |
|---|---:|---:|---:|---:|---:|---:|---:|
| **0.9B** | **58.1** | **73.0** | **66.5** | **78.5** | **49.9** | **45.6** | **48.8** |
| 3B | 61.8 | 78.2 | 70.8 | 80.8 | 54.3 | 49.2 | 51.7 |
| 5B | 63.8 | 79.4 | 72.8 | 82.2 | 56.6 | 52.5 | 52.9 |
| 9B | 64.7 | 81.1 | 74.5 | 82.9 | 57.0 | 52.9 | 54.1 |
| 35B-A3B | 65.4 | 80.8 | 75.1 | 82.7 | 54.1 | 54.8 | 55.2 |

En MVEB (vídeo con pista de audio), el modelo 0.9B BF16 obtiene 63.2.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de lenguaje cuantizado ocupa entre 1,07 GiB (Q4_K_M) y 1,18 GiB (Q8_0); a ello se suman `mmproj.gguf` y `audio.gguf` en F16 (tamaño no especificado en la información disponible) y el frontend BF16.
- GPU recomendadas: no se especifican modelos concretos; el runtime admite `--device cuda` para el frontend Python y `--device cpu` para el runner nativo.
- Cabe en GPU de consumo: sí, el tamaño del fichero de lenguaje (en torno a 1 GiB) permite ejecución en GPUs de consumo con suficiente VRAM para los codificadores de visión y audio; no se detalla el mínimo exacto.
- Opciones de despliegue: llama.cpp (fuente fijada por `runtime/gguf/llama.cpp.rev`), runtime híbrido de WeMM (`runtime.gguf.infer` con worker `wemm-gguf-embed`) y runner nativo C++ `wemm-native-embed` para audio y audio-vídeo conjunto. Requiere FFmpeg para decodificación de medios.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMEB-v3 Overall | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-0.9B (este, GGUF) | 107,8 M | no disponible | 58.1 (BF16) | apache-2.0 | Hugging Face, ModelScope, GitHub |
| WeMM-Embedding-Omni-3B | no disponible | no disponible | 61.8 (BF16) | no disponible | Hugging Face (colección WeMM-Embedding) |
| WeMM-Embedding-Omni-5B | no disponible | no disponible | 63.8 (BF16) | no disponible | Hugging Face (colección WeMM-Embedding) |
| WeMM-Embedding-Omni-9B | no disponible | no disponible | 64.7 (BF16) | no disponible | Hugging Face (colección WeMM-Embedding) |
| WeMM-Embedding-Omni-35B-A3B | no disponible (MoE) | no disponible | 65.4 (BF16) | no disponible | Hugging Face (colección WeMM-Embedding) |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo ni sobre su comportamiento en idiomas distintos del inglés o el chino.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero la calidad de la recuperación depende de la similitud coseno y puede degradarse en dominios muy alejados de los datos de entrenamiento.
- La longitud de contexto no está especificada; entradas muy largas (vídeos extensos o documentos grandes) pueden requerir truncado o segmentación.
- El rendimiento en MMEB-v3 cae de forma notable en las categorías de texto (45.6) y audio (49.9) frente a imagen (73.0) y documento visual (78.5), por lo que conviene validar en el dominio concreto antes de producción.
- La licencia Apache 2.0 permite uso comercial, pero el runtime híbrido depende de una revisión fijada de llama.cpp y de ficheros Python (`configuration_qwen3_5.py`, `modeling_qwen3_5.py`, `*modeling_whisper.py`, `*modeling_bert.py`) que deben mantenerse junto al fichero de lenguaje.
- Los benchmarks publicados corresponden a los checkpoints BF16; no hay métricas específicas para las cuantizaciones GGUF, por lo que puede haber una degradación no cuantificada.
- El despliegue requiere compilar el runtime con CMake, un compilador C++17, FFmpeg y versiones compatibles de PyTorch, TorchVision y TorchAudio, lo que añade complejidad operativa frente a un despliegue estándar de llama.cpp.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B-GGUF
- Hugging Face (BF16): https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B
- Hugging Face (FP8): https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B-FP8
- Colección WeMM-Embedding en Hugging Face: https://huggingface.co/collections/tencent/wemm-embedding
- Colección WeMM-Embedding en ModelScope: https://www.modelscope.cn/collections/WeChat-Vision/WeMM-Embedding
- Repositorio GitHub: https://github.com/Tencent/WeMM-Embedding
- Informe técnico (arXiv 2612.15097): https://arxiv.org/abs/2612.15097
- Referencia adicional (arXiv 2608.24053): https://arxiv.org/abs/2608.24053

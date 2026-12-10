# tencent/WeMM-Embedding-Omni-0.9B-GGUF

## Resumen

WeMM-Embedding-Omni-0.9B-GGUF es la versión cuantizada en formato GGUF de WeMM-Embedding-Omni-0.9B, un modelo de embeddings omnicanal desarrollado por el WeChat Vision Team de Tencent. El modelo proyecta texto, imágenes, documentos visuales, audio y vídeo (incluida la pista de audio de un vídeo) en un espacio vectorial compartido, de modo que cualquier combinación de estas modalidades puede compararse mediante similitud coseno. La arquitectura combina un backbone de lenguaje denso de tipo Qwen 3.5, un codificador visual y un codificador de audio Whisper con Q-Former, todo ello bajo una única licencia Apache 2.0.

Este repositorio concreto no contiene el checkpoint original, sino pesos cuantizados (Q4_K_M, Q6_K y Q8_0) para su uso con llama.cpp y con el runtime propio de WeMM. El embedding completo tiene 1024 dimensiones y admite dimensiones Matryoshka de 64, 128, 256, 512 y 1024, lo que permite ajustar el coste de indexación y búsqueda. El modelo base declara 107.847.424 parámetros en safetensors, si bien el nombre comercial "0.9B" hace referencia a la familia completa.

La relevancia actual reside en que se trata de un modelo de recuperación multimodal de tamaño reducido (menos de 1 GB por fichero de lenguaje cuantizado) que cubre cinco modalidades en un solo encoder, lo que simplifica arquitecturas de búsqueda que de otro modo requerirían modelos especializados por modalidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone de lenguaje denso Qwen 3.5 + codificador visual + codificador de audio Whisper con Q-Former; token dedicado de embedding |
| Parámetros totales | 107.847.424 (safetensors del modelo base; familia comercializada como 0.9B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M, Q6_K (por defecto), Q8_0; frontend compartido en BF16; codificadores de visión y audio en F16 |
| Idiomas soportados | No disponible (la model card no detalla cobertura lingüística) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (language-*.gguf, mmproj.gguf, audio.gguf) + frontend.safetensors + ficheros Python de modelado |

## Arquitectura y entrenamiento

El modelo sigue un diseño de tres torres: un transformer de lenguaje denso (Qwen 3.5) que actúa como backbone, un codificador visual y un codificador de audio basado en Whisper con un módulo Q-Former para alinear la representación acústica con el espacio del lenguaje. La representación final de cada entrada se obtiene del estado oculto de la última capa asociado a un token dedicado ``, normalizado en L2; por defecto ese token se sitúa al final de la secuencia. El modelo puede procesar entradas que intercalan varias modalidades y codificar un vídeo junto con su banda sonora en un único vector.

La cuantización afecta únicamente a los pesos feed-forward del modelo de lenguaje; el frontend se mantiene en BF16 y los dos ficheros de medios nativos (`mmproj.gguf` para visión y `audio.gguf` para audio) se conservan en F16 y son compartidos entre todas las cuantizaciones. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; la model card remite al informe técnico (arXiv:2612.15097) para esos detalles.

## Capacidades

- Generación de embeddings multimodales para texto, imágenes, documentos visuales, audio y vídeo en un espacio vectorial compartido.
- Codificación conjunta de vídeo con su pista de audio (evaluado en el benchmark MVEB).
- Procesamiento de entradas que intercalan varias modalidades en una misma secuencia.
- Dimensiones Matryoshka: 64, 128, 256, 512 y 1024, seleccionables por consulta e índice.
- Similitud coseno sobre vectores normalizados en L2 para ranking de candidatos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (es un modelo de extracción de características, no generativo).
- Capacidades multilingües: no detalladas en la información disponible.
- Modo thinking, visión generativa o audio generativo: no aplica; el modelo solo produce embeddings.

## Casos de uso

- Búsqueda multimodal unificada: indexar un corpus heterogéneo (texto, imágenes, PDF escaneados, clips de audio y vídeo) con un único modelo y recuperar por similitud coseno sin mantener un encoder distinto por modalidad.
- Recuperación de vídeo por contenido audiovisual: usar `--video` con `--use-audio-in-video` para generar un vector que combine imagen y sonido, útil en catálogos de medios o archivos broadcast.
- Deduplicación y clustering de activos multimedia: agrupar imágenes, audios o vídeos similares en pipelines de moderación o gestión de DAM (digital asset management) aprovechando las dimensiones Matryoshka reducidas (64 o 128) para acelerar el clustering.
- Búsqueda en documentos visuales: el modelo obtiene 78,5 en la categoría de documentos visuales de MMEB-v3, por lo que es adecuado para indexar páginas de PDF, capturas de pantalla o formularios escaneados y recuperarlos mediante consultas de texto.
- Sistemas RAG con soporte de audio: transcribir o indexar directamente notas de voz y reuniones grabadas sin un paso previo de ASR, usando el codificador Whisper integrado.
- Despliegue en entornos con recursos limitados: los ficheros de lenguaje Q4_K_M (1,07 GiB) y Q6_K (1,12 GiB) permiten ejecutar la extracción de embeddings en CPU o en GPU de consumo mediante llama.cpp, lo que facilita prototipos locales y servicios edge.
- Filtrado y recomendación de contenido: comparar la representación de un ítem multimedia con el perfil vectorial de un usuario para generar recomendaciones en catálogos de vídeo o audio.

## Benchmarks y rendimiento

Resultados publicados en la model card para los checkpoints BF16 (no para los GGUF), sobre MMEB-v3 (190 tareas):

| Checkpoint BF16 | Overall | Imagen (37) | Vídeo (18) | Documento visual (24) | Audio (11) | Texto (53) | Agente (47) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0.9B | 58,1 | 73,0 | 66,5 | 78,5 | 49,9 | 45,6 | 48,8 |
| 3B | 61,8 | 78,2 | 70,8 | 80,8 | 54,3 | 49,2 | 51,7 |
| 5B | 63,8 | 79,4 | 72,8 | 82,2 | 56,6 | 52,5 | 52,9 |
| 9B | 64,7 | 81,1 | 74,5 | 82,9 | 57,0 | 52,9 | 54,1 |
| 35B-A3B | 65,4 | 80,8 | 75,1 | 82,7 | 54,1 | 54,8 | 55,2 |

En MVEB (vídeo con pista de audio), el checkpoint BF16 de 0,9B obtiene 63,2. No se han publicado en la información disponible resultados de benchmarks específicos para los ficheros GGUF cuantizados.

## Requisitos de hardware

- VRAM estimada: el fichero de lenguaje Q4_K_M ocupa 1,07 GiB, Q6_K 1,12 GiB y Q8_0 1,18 GiB; a ello se suman `mmproj.gguf` (visión, F16) y `audio.gguf` (audio, F16) y el frontend BF16, por lo que el conjunto completo requiere varios GiB según las modalidades activas.
- GPU recomendadas: cualquier GPU con soporte CUDA para el frontend Python (`--device cuda`); el offload de llama.cpp se configura con `--gpu-layers` en una build con CUDA.
- GPU de consumo: sí, cabe en tarjetas con 8 GB o más al usar cuantizaciones Q4_K_M o Q6_K y cargar solo las torres de medios necesarias.
- Despliegue: llama.cpp nativo (runner `wemm-native-embed`) y runtime híbrido Python de WeMM (`runtime.gguf.infer` con el worker `wemm-gguf-embed`). Requiere FFmpeg para decodificar medios.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMEB-v3 overall | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-0.9B (este) | ~0,9B | No disponible | 58,1 | Apache 2.0 | GGUF, BF16, FP8 en Hugging Face |
| WeMM-Embedding-Omni-3B | ~3B | No disponible | 61,8 | Apache 2.0 | Familia Tencent WeMM |
| WeMM-Embedding-Omni-5B | ~5B | No disponible | 63,8 | Apache 2.0 | Familia Tencent WeMM |
| WeMM-Embedding-Omni-35B-A3B | 35B totales / 3B activos | No disponible | 65,4 | Apache 2.0 | Familia Tencent WeMM |

La comparación con modelos de otros proveedores (por ejemplo, encoders multimodales de CLIP o SigLIP, o embeddings de texto tipo E5) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de extracción de características: no genera texto, no razona de forma multi-paso y no soporta tool calling.
- Los benchmarks publicados corresponden a los checkpoints BF16; el rendimiento de las cuantizaciones GGUF puede degradarse, especialmente en Q4_K_M.
- La model card no detalla sesgos conocidos, cobertura idiomática ni comportamiento ante entradas fuera de distribución.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la similitud coseno puede producir recuperaciones irrelevantes si el corpus y las consultas no comparten dominio.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los componentes subyacentes (Qwen 3.5, Whisper) antes de redistribuir.
- El despliegue requiere compilar el runtime de WeMM y una revisión concreta de llama.cpp (`llama.cpp.rev`), lo que añade complejidad operativa frente a un simple `pip install`.
- La longitud de contexto no está documentada, lo que impide planificar con precisión entradas largas de vídeo o audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B-GGUF
- Modelo base BF16: https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B
- Versión FP8: https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B-FP8
- Colección WeMM-Embedding: https://huggingface.co/collections/tencent/wemm-embedding
- Repositorio GitHub: https://github.com/Tencent/WeMM-Embedding
- Informe técnico: https://arxiv.org/abs/2612.15097
- Referencia adicional citada en los tags: https://arxiv.org/abs/2608.24053
- llama.cpp: https://github.com/ggml-org/llama.cpp

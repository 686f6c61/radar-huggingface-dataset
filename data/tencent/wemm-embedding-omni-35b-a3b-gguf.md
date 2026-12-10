# tencent/WeMM-Embedding-Omni-35B-A3B-GGUF

## Resumen

WeMM-Embedding-Omni-35B-A3B es un modelo de embeddings omniomodales desarrollado por el WeChat Vision Team de Tencent. Su función es proyectar texto, imágenes, documentos visuales, audio y vídeo a un espacio vectorial compartido, de modo que sea posible comparar y recuperar contenido entre modalidades mediante similitud coseno. La arquitectura combina un backbone de lenguaje de tipo mezcla de expertos (MoE) con unos 3.000 millones de parámetros activos por token, junto con encoders de visión y audio, y genera un embedding de 2048 dimensiones con soporte de dimensiones Matryoshka (64, 128, 256, 512, 1024 y 2048).

Esta ficha corresponde a la versión cuantizada en GGUF del checkpoint base, pensada para ejecutarse con llama.cpp y un runtime híbrido propio de Tencent. El repositorio ofrece tres niveles de cuantización para el backbone de lenguaje (Q4_K_M, Q6_K y Q8_0) y mantiene en BF16 la parte frontal de visión y audio, por lo que el consumo de memoria y el tamaño en disco son considerablemente menores que en la versión completa.

El interés actual de este modelo radica en su enfoque unificado: en lugar de mantener pipelines separados para texto, imagen y audio, permite indexar y buscar sobre vídeo con su banda sonora o sobre documentos visuales dentro de una misma colección vectorial. La licencia Apache 2.0 y la disponibilidad en GGUF facilitan su integración en infraestructuras propias sin depender de servicios externos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone de lenguaje MoE (tipo qwen3_5_moe) con encoders de visión y audio; embedding derivado del estado oculto de la última capa del token `` |
| Parámetros totales | 35B-A3B (unos 3B activos por token); el dato de safetensors del repo GGUF indica 1.070.382.088, correspondiente a los tensores incluidos en la cuantización |
| Parámetros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible en la información proporcionada (el ejemplo de ejecución usa `--context 8192`) |
| Tipos de cuantización | Q4_K_M, Q6_K (por defecto) y Q8_0 para el backbone de lenguaje; frontend de visión y audio en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (language-Q4_K_M.gguf, language-Q6_K.gguf, language-Q8_0.gguf) más mmproj.gguf, audio.gguf y frontend.safetensors |
| Dimensión de embedding | 2048 (Matryoshka: 64, 128, 256, 512, 1024, 2048) |
| Tamaño en disco por tier | Q4_K_M: 21,65 GiB; Q6_K: 28,12 GiB; Q8_0: 35,42 GiB |

## Arquitectura y entrenamiento

El modelo se apoya en un backbone de lenguaje de mezcla de expertos con alrededor de 3.000 millones de parámetros activos por token y un total de 35B, etiquetado en el repositorio como `qwen3_5_moe`. A este backbone se le añaden un encoder de visión de tipo MoE (cargado desde Transformers) y un encoder de audio basado en Whisper con su Q-Former, cuyos ficheros de modelado en Python se distribuyen junto a los pesos. La representación final de cada entrada se obtiene a partir del estado oculto de la última capa, normalizado en L2, correspondiente a un token dedicado `` que, por defecto, se coloca al final de la secuencia.

La cuantización GGUF afecta a los pesos feed-forward de los expertos enrutados y compartidos y omite la proyección de salida de vocabulario independiente (`lm_head.weight` en Safetensors y `output.weight` en GGUF), mientras que conserva en BF16 la tabla de embeddings de entrada. El frontend en BF16 gestiona la tokenización, los embeddings de medios y el MRoPE, y el worker de llama.cpp consume la entrada ya preparada. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de embeddings omniomodales: texto, imágenes, documentos visuales, audio y vídeo en un espacio vectorial compartido.
- Codificación conjunta de vídeo con su banda sonora mediante la opción `--use-audio-in-video`.
- Procesamiento de entradas que intercalan varias modalidades en una misma secuencia.
- Embeddings de dimensión reducible mediante Matryoshka (64 a 2048), lo que permite ajustar el coste de almacenamiento y búsqueda.
- Recuperación y ranking por similitud coseno entre consultas y candidatos de distinta modalidad.
- Extracción de características para pipelines de `feature-extraction`.
- No se documentan en la información disponible capacidades de tool calling, razonamiento multi-paso ni modo de pensamiento, al tratarse de un modelo de embeddings y no de un modelo generativo de chat.

## Casos de uso

- Búsqueda multimodal en catálogos de producto: indexar imágenes, descripciones textuales y vídeos de demostración en una única colección vectorial y recuperar candidatos por similitud coseno con una consulta en cualquiera de esas modalidades.
- Búsqueda dentro de vídeo con audio: usar `--video` junto con `--use-audio-in-video` para generar un embedding que combine imagen y banda sonora, útil en archivos audiovisuales o plataformas de formación.
- Recuperación sobre documentos visuales: indexar páginas escaneadas, presentaciones o capturas y permitir consultas en lenguaje natural, aprovechando la puntuación de 82,7 en la categoría de documentos visuales de MMEB-v3.
- Deduplicación y clustering de contenido multimedia: calcular embeddings de audio y vídeo para agrupar fragmentos similares en tareas de moderación o curación de archivos.
- Sistemas de recomendación cross-modal: representar ítems de distinta naturaleza (texto, imagen, audio) en el mismo espacio y calcular afinidades con un coste de almacenamiento ajustable mediante dimensiones Matryoshka.
- Búsqueda por voz en bases documentales: generar el embedding de una consulta de audio con el encoder Whisper y recuperar documentos textuales o visuales relacionados.
- Evaluación de agentes y recuperación aumentada: emplear la categoría Agent de MMEB-v3 como referencia para construir memorias o índices de herramientas y observaciones multimodales.

## Benchmarks y rendimiento

Resultados en MMEB-v3 con checkpoints BF16 (la puntuación global promedia 190 tareas):

| Checkpoint | Global | Imagen (37) | Vídeo (18) | Documento visual (24) | Audio (11) | Texto (53) | Agente (47) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0.9B | 58,1 | 73,0 | 66,5 | 78,5 | 49,9 | 45,6 | 48,8 |
| 3B | 61,8 | 78,2 | 70,8 | 80,8 | 54,3 | 49,2 | 51,7 |
| 5B | 63,8 | 79,4 | 72,8 | 82,2 | 56,6 | 52,5 | 52,9 |
| 9B | 64,7 | 81,1 | 74,5 | 82,9 | 57,0 | 52,9 | 54,1 |
| 35B-A3B | 65,4 | 80,8 | 75,1 | 82,7 | 54,1 | 54,8 | 55,2 |

Los resultados de MVEB y de otros benchmarks del checkpoint base se remiten a la model card del 35B-A3B en BF16. No se han publicado en la información disponible resultados específicos de los ficheros GGUF cuantizados.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de lenguaje Q6_K ocupa 28,12 GiB, el Q4_K_M 21,65 GiB y el Q8_0 35,42 GiB; a ello hay que sumar el frontend BF16 de visión y audio y el encoder Whisper, por lo que el total supera el tamaño del fichero de lenguaje.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, un despliegue cómodo requiere GPUs de 40-80 GB (A100, H100) o varias GPUs consumer de 24 GB.
- GPU consumer: el tier Q4_K_M (21,65 GiB) se acerca al límite de una RTX 4090 de 24 GB, pero el frontend y los encoders adicionales probablemente obligan a repartir carga entre CPU y GPU o a usar varias tarjetas.
- Opciones de despliegue: runtime híbrido de WeMM sobre llama.cpp (`runtime.gguf.infer` con el worker `wemm-gguf-embed`) y entrada nativa en C++ con `wemm-native-embed`; requiere compilar llama.cpp desde la revisión fijada en `runtime/gguf/llama.cpp.rev` y disponer de FFmpeg para decodificar medios.
- Latencia y throughput: no disponibles en la información proporcionada. El ejemplo de la model card ejecuta en CPU con `--context 8192` y `--dim 256`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-35B-A3B (GGUF) | 35B totales, ~3B activos | No disponible | 2048 (Matryoshka) | Apache 2.0 | GGUF, BF16 y FP8 en Hugging Face |
| WeMM-Embedding-Omni-9B | 9B | No disponible | No disponible | Apache 2.0 | Familia WeMM-Embedding |
| WeMM-Embedding-Omni-5B | 5B | No disponible | No disponible | Apache 2.0 | Familia WeMM-Embedding |
| WeMM-Embedding-Omni-3B | 3B | No disponible | No disponible | Apache 2.0 | Familia WeMM-Embedding |

La información disponible no incluye comparaciones con modelos de embeddings de otros proveedores; los únicos puntos de referencia publicados son los distintos tamaños de la propia familia WeMM-Embedding-Omni.

## Limitaciones y advertencias

- El repositorio GGUF no incluye la proyección de salida de vocabulario, por lo que el modelo está pensado para extracción de embeddings y no para generación de texto.
- La inferencia con audio y con audio-vídeo conjunto requiere el runner nativo en C++ (`wemm-native-embed`); la ruta Python híbrida cubre texto, imagen y vídeo.
- Es necesario compilar llama.cpp desde una revisión concreta y usar los ficheros de modelado Python distribuidos con el modelo; no basta con un llama.cpp estándar.
- La puntuación en la categoría de audio (54,1) es inferior a la de los checkpoints 5B y 9B de la familia, por lo que para tareas centradas en audio puede ser preferible otro tamaño.
- No se detallan sesgos conocidos, tasas de alucinación ni limitaciones idiomáticas en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos de los componentes de terceros (Whisper, llama.cpp) incluidos en el pipeline.
- El modelo se publicó con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tencent/WeMM-Embedding-Omni-35B-A3B-GGUF
- Modelo base en BF16: https://huggingface.co/tencent/WeMM-Embedding-Omni-35B-A3B
- Versión FP8: https://huggingface.co/tencent/WeMM-Embedding-Omni-35B-A3B-FP8
- Colección WeMM-Embedding: https://huggingface.co/collections/tencent/wemm-embedding
- Informe técnico: https://arxiv.org/abs/2612.15097
- Repositorio GitHub: https://github.com/Tencent/WeMM-Embedding
- llama.cpp: https://github.com/ggml-org/llama.cpp

# patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-384E-IQ1M-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-128GB-384E-IQ1M-GGUF es una cuantización GGUF del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario patrickbdevaney. El modelo base es un transformer de tipo Mixture of Experts (MoE) desarrollado por DeepSeek, con 551.880.835.512 parámetros totales según los metadatos del Hub. Esta variante concreta conserva los 384 expertos enrutados por capa: 312 expertos del pool original más 72 expertos adicionales que la versión U312 había podado, almacenados en un pool IQ1_M independiente por capa (20,8 GiB en total).

El modelo está pensado para ejecutarse en hardware con memoria limitada, como una Jetson AGX Thor, mediante un runtime "tiered" implementado en un fork de llama.cpp. En modo tiered, los 312 expertos originales residen en memoria y los 72 expertos restantes permanecen en disco, con una caché de slots por capa que se gestiona entre pasos de forward. El GGUF ocupa 127.169.650.688 bytes repartidos en 7 shards de como máximo 20 GB, e incluye un proyector de visión y un drafter DSpark para decodificación especulativa.

Su relevancia radica en que permite ejecutar un modelo MoE de más de 550.000 millones de parámetros en un único dispositivo con 128 GB de memoria, a costa de un runtime personalizado y de requisitos de almacenamiento NVMe rápido para los expertos en disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con 384 expertos enrutados por capa, atención NVFP4, indexer y shared expert |
| Parametros totales | 551.880.835.512 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_M (mayoría de expertos enrutados), MXFP4 (bit-exact del original), IQ2_XXS, IQ2_XS, Q3_K; NVFP4 con escala por tensor para atención, indexer y shared expert; BF16 para el router |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (7 shards, 127.169.650.688 bytes totales); proyector de visión en GGUF BF16 (972.208.160 bytes); drafter DSpark en GGUF Q8_0 (7.976.913.344 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 384 expertos enrutados por capa. En esta cuantización, los expertos 0..311 corresponden a los pools de la versión U312 (mayoritariamente IQ1_M, con slots MXFP4 bit-exact del original, IQ2_XXS, IQ2_XS y Q3_K), mientras que los expertos 312..383 son los 72 expertos podados por U312, almacenados como un pool IQ1_M adicional por capa (20,8 GiB en 40 capas). El router se mantiene en BF16 con 384 filas por capa (las 312 originales más los expertos tail). La atención, el indexer y el shared expert usan NVFP4 con una escala F32 por tensor. Las tablas Engram no están incluidas en el GGUF y deben construirse localmente como archivos de filas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. Como innovaciones técnicas destacables, el GGUF incluye un runtime "tiered" en un fork de llama.cpp (rama `v41-384-tiered`, commit `40b326ae2c89`) que permite dos modos de carga: resident (todos los 384 expertos en memoria) y tiered (312 expertos residentes y 72 en disco con una caché de slots LRU por capa, por defecto `LLAMA_TIERED_K=16`). En modo tiered, los expertos tail no cacheados se enmascaran del top-6 del router y los pesos se renormalizan; la caché se actualiza solo entre forwards, de modo que la salida depende del historial de peticiones y no del timing de E/S. También incluye un drafter DSpark Q8_0 para decodificación especulativa y un proyector de visión BF16.

## Capacidades

- Generación de texto conversacional (tag `conversational` en el Hub).
- Razonamiento y matemáticas: capacidades inferidas del modelo base DeepSeek-V4.1-Flash-1214, aunque no se detallan en la información disponible.
- Generación de código: no se especifica en la model card, pero es esperable en un modelo DeepSeek de esta familia.
- Visión: soportada mediante el proyector `mmproj-DeepSeek-V4.1-Flash-1214-bf16.gguf` (972.208.160 bytes).
- Decodificación especulativa: soportada mediante el drafter `dspark-DeepSeek-V4.1-Flash-1214-Q8_0.gguf` (7.976.913.344 bytes).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (idiomas no disponibles en el Hub).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Jetson AGX Thor: el modelo está diseñado para ejecutarse en un dispositivo con 128 GB de memoria mediante el modo tiered, manteniendo 312 expertos residentes y sirviendo los 72 restantes desde NVMe con una caché LRU por capa. Es adecuado cuando se quiere ejecutar un MoE de más de 550.000 millones de parámetros en un único nodo edge.
- Servicio de chat conversacional con memoria limitada: el tag `conversational` y el modo resident/tiered permiten desplegar un asistente multi-turno en hardware que no puede alojar los 118,4 GiB de tensores completos, aceptando una degradación controlada en la selección de expertos cuando la caché no cubre el top-6 del router.
- Análisis de imágenes con el proyector de visión: el archivo `mmproj-DeepSeek-V4.1-Flash-1214-bf16.gguf` habilita tareas de visión-lenguaje sobre el mismo runtime, útil para inspección visual en entornos edge.
- Aceleración de generación con decodificación especulativa: el drafter DSpark Q8_0 permite reducir la latencia de decodificación en modo resident o tiered, adecuado para aplicaciones interactivas donde el tiempo por token es crítico.
- Investigación sobre enrutamiento MoE y poda de expertos: al conservar los 384 expertos (312 originales más 72 podados por U312) en un único GGUF, el modelo sirve para estudiar el impacto de los expertos tail en la calidad de salida comparando los modos resident y tiered.
- Evaluación de cuantizaciones extremas IQ1_M en modelos de gran escala: el GGUF combina IQ1_M, MXFP4, IQ2_XXS, IQ2_XS, Q3_K y NVFP4 en un mismo archivo, lo que permite analizar el compromiso entre tamaño y calidad por tipo de tensor.
- Despliegue en equipos multi-GPU o Apple Silicon: el repositorio de portabilidad (`PORTING/`) incluye recetas investigadas (no probadas) para DGX Spark, RTX 50/40/30, H100/H200/B200, Apple Silicon, AMD Strix Halo/Radeon/Instinct, Intel Arc y CPU, lo que facilita adaptar el runtime a otras plataformas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el GGUF contiene 118,4 GiB de tensores. En modo resident se necesita memoria libre suficiente para el archivo completo más `LLAMA_TIERED_RESERVE_GIB` (por defecto 8 GiB). En modo tiered, los 312 expertos residentes ocupan aproximadamente 97,7 GiB (junto con el resto de tensores U312) y los 72 expertos tail (20,8 GiB) permanecen en disco.
- Caché tiered: cada slot de caché almacena un experto tail y ocupa 7,4 MiB por capa, es decir, 0,288 GiB por unidad de `k` sobre 40 capas. Con `LLAMA_TIERED_K=16` por defecto, la caché añade aproximadamente 4,6 GiB.
- GPU recomendadas: Jetson AGX Thor (objetivo principal del autor). El repositorio `PORTING/` incluye recetas investigadas, no probadas, para DGX Spark, RTX 50/40/30-series, H100/H200/B200, Apple Silicon, AMD Strix Halo/Radeon/Instinct e Intel Arc.
- Cabe en consumer GPU: no en una sola GPU consumer con menos de 128 GB; requiere un rig multi-GPU o hardware con 128 GB de memoria unificada.
- Almacenamiento: se recomienda NVMe rápido para las lecturas tiered de los expertos tail (`O_DIRECT` donde esté disponible).
- Opciones de despliegue: exclusivamente el fork de llama.cpp rama `v41-384-tiered` (commit `40b326ae2c89`). El llama.cpp upstream no puede cargarlo (tensores de expertos por pool, NVFP4 con escala por tensor y almacén de filas Engram). Una compilación antigua del fork sin runtime tiered solo carga el archivo en modo resident.
- Variables de entorno relevantes: `LLAMA_TIERED` (off/on/auto, por defecto auto), `LLAMA_TIERED_K` (16), `LLAMA_TIERED_RESERVE_GIB` (8), `LLAMA_TIERED_STRICT` (1), `LLAMA_TIERED_IO_THREADS` (8), `LLAMA_TIERED_STAGING_MB` (256), `LLAMA_TIERED_STATS` (archivo de estadísticas de aciertos, lecturas y tiempos de espera).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-128GB-384E-IQ1M-GGUF (este) | 551.880.835.512 | no disponible | MIT | GGUF (7 shards, 127,2 GB) | 384 expertos por capa, runtime tiered en fork de llama.cpp |
| DeepSeek-V4.1-Flash-1214-128GB-312E-IQ1M-GGUF | no disponible | no disponible | MIT | GGUF | 312 expertos por capa; mismo proyector de visión y drafter DSpark; base byte a byte de esta versión |
| DeepSeek-V4.1-Flash-1214 (modelo base) | 551.880.835.512 (según metadatos) | no disponible | no disponible | no disponible | Modelo original de DeepSeek; esta cuantización deriva de él |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Requiere un fork específico de llama.cpp (`v41-384-tiered`, commit `40b326ae2c89`); el llama.cpp upstream no puede cargar el archivo.
- Las tablas Engram no están incluidas en el GGUF y deben construirse localmente como archivos de filas, igual que en la versión U312.
- En modo tiered, los expertos tail no cacheados se enmascaran del top-6 del router y los pesos se renormalizan, por lo que la salida puede diferir de la del modelo con los 384 expertos residentes.
- La salida en modo tiered depende del historial de peticiones (la caché se actualiza solo entre forwards), lo que introduce no determinismo entre ejecuciones con distinto historial.
- Se recomienda NVMe rápido para las lecturas tiered; un almacenamiento lento degrada la latencia.
- `LLAMA_TIERED_STRICT=1` (por defecto) aborta en lugar de reducir silenciosamente la caché, lo que puede provocar fallos de carga si la memoria no alcanza.
- Las recetas de portabilidad a otras plataformas (DGX Spark, RTX, H100/H200/B200, Apple Silicon, AMD, Intel Arc, CPU) están investigadas pero no probadas.
- Riesgo de alucinación: no disponible en la información proporcionada; es un riesgo general de los modelos de lenguaje.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible (longitud de contexto e idiomas no especificados).
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución y aviso de licencia. No obstante, la licencia del modelo base DeepSeek-V4.1-Flash-1214 no se detalla en la información disponible y conviene verificarla antes de uso comercial.
- Cuantización IQ1_M en la mayoría de expertos enrutados: es una cuantización de muy baja precisión que puede degradar la calidad respecto al modelo original; no se han publicado benchmarks que cuantifiquen la pérdida.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del funcionamiento.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-384E-IQ1M-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Versión U312 (312 expertos): https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-312E-IQ1M-GGUF
- Fork de llama.cpp (rama `v41-384-tiered`): https://github.com/patrickbdevaney/llama.cpp/tree/v41-384-tiered
- Repositorio de portabilidad y recetas: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor/tree/main/PORTING

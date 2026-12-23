# patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-384E-IQ1M-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-128GB-384E-IQ1M-GGUF es una cuantización GGUF de tipo MoE (mixture of experts) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario patrickbdevaney. El archivo contiene los 384 expertos enrutados por capa del modelo original, empaquetados en 7 shards que suman 127.169.650.688 bytes (unos 118,4 GiB de tensores), con una mezcla de cuantizaciones IQ1_M, MXFP4, IQ2_XXS, IQ2_XS y Q3_K en los expertos, y NVFP4 con escala por tensor en atención, indexador y experto compartido.

Su relevancia radica en que permite ejecutar un modelo MoE de gran tamaño (551.880.835.512 parámetros según los metadatos del Hub) en hardware de memoria limitada, como una Jetson AGX Thor, mediante un runtime "tiered" implementado en un fork de llama.cpp (rama `v41-384-tiered`). En modo tiered, 312 expertos por capa permanecen residentes y los 72 restantes se cargan bajo demanda desde disco con una caché LRU por capa, de modo que cada token sigue siendo enrutado sobre los 384 expertos.

El modelo incluye además un proyector de visión (`mmproj`, 972.208.160 bytes) y un drafter DSpark en Q8_0 (7.976.913.344 bytes) para decodificación especulativa. La licencia declarada es MIT. No se dispone de información sobre idiomas soportados ni sobre el pipeline en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con 384 expertos enrutados por capa, ruta densa NVFP4 (GPTQ) y tablas Engram; detalles de capas y atención no disponibles |
| Parametros totales | 551.880.835.512 (metadatos del Hub) |
| Parametros activos | no disponible (el router selecciona top-6 expertos por token según la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_M (mayoría de expertos), MXFP4 (bit-exact del origen), IQ2_XXS, IQ2_XS, Q3_K, NVFP4 con escala F32 por tensor, BF16 (router), Q8_0 (drafter DSpark), BF16 (proyector de visión) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (7 shards de hasta 20 GB, `llama-gguf-split`; archivo sin dividir de 127.169.650.688 bytes, sha256 `8ab29006a7cf759d1281a6841d59d05853e83a80a5f34674b847bb652088a5ec`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 384 expertos enrutados por capa. Esta cuantización conserva los 312 expertos de la variante U312 sin cambios (pools mayoritariamente IQ1_M con slots MXFP4 bit-exactos del origen, IQ2_XXS, IQ2_XS y Q3_K) y añade los 72 expertos por capa que U312 había podado, almacenados como un pool IQ1_M adicional por capa (20,8 GiB en total sobre 40 capas). El router está en BF16 con 384 filas por capa; la atención, el indexador y el experto compartido usan NVFP4 con una escala F32 por tensor. Nada se recuantizó desde otro GGUF.

El runtime del fork `v41-384-tiered` de llama.cpp implementa dos modos seleccionables con `LLAMA_TIERED`: residente (carga los 384 expertos) y tiered (312 residentes y 72 en disco con una caché de slots por capa, `LLAMA_TIERED_K`, por defecto 16, con política LRU). En modo tiered con `LLAMA_TIERED_MISS=fetch` (por defecto), un experto no cacheado se recupera del GGUF con `O_DIRECT` antes de ejecutar la capa, de modo que la salida coincide con la del modo residente a costa de latencia; `LLAMA_TIERED_MISS=mask` enmascara el experto no cacheado del top-6 del router, es más rápido pero con pérdida y dependiente del historial de peticiones. El archivo usa alineación de 4096 bytes para que cada slice de experto tail empiece en un offset de 4 KiB. Las tablas Engram no están incluidas en el GGUF y deben construirse localmente. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni métodos de alineación (RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Razonamiento y matemáticas: no disponible en la información proporcionada.
- Generación de código: no disponible en la información proporcionada.
- Visión: sí, mediante el proyector `mmproj-DeepSeek-V4.1-Flash-1214-bf16.gguf` (972.208.160 bytes).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Decodificación especulativa: sí, mediante el drafter DSpark `dspark-DeepSeek-V4.1-Flash-1214-Q8_0.gguf` (7.976.913.344 bytes).
- Ejecución tiered con caché de expertos en disco: sí, con el fork de llama.cpp rama `v41-384-tiered`.
- Endpoints compatibles: etiqueta `endpoints_compatible` en el Hub.

## Casos de uso

- Inferencia de un MoE de 551.880 millones de parámetros en una Jetson AGX Thor: el modo tiered mantiene residentes 312 expertos por capa y recupera los 72 restantes desde NVMe con `O_DIRECT`, permitiendo ejecutar el modelo completo en un dispositivo con memoria inferior a los 118,4 GiB de tensores.
- Despliegue en estaciones de trabajo con GPU de consumo (RTX 30/40/50) o Apple Silicon: el repositorio incluye recetas investigadas (no probadas) en `PORTING/` para DGX Spark, RTX 50/40/30, multi-GPU, H100/H200/B200, Apple Silicon, AMD Strix Halo/Radeon/Instinct, Intel Arc y CPU.
- Servicio conversacional multimodal: combinando el GGUF con el proyector `mmproj` en BF16 se habilita entrada de imagen junto con texto en un pipeline de llama.cpp.
- Aceleración de generación con decodificación especulativa: el drafter DSpark en Q8_0 permite proponer tokens candidatos y verificarlos con el modelo principal, reduciendo la latencia por token en modo residente.
- Evaluación comparativa de cuantizaciones extremas: el archivo permite medir la degradación de calidad de IQ1_M frente a las rutas MXFP4/IQ2/Q3 y frente a la variante U312, ya que comparte byte a byte los pools de 312 expertos con esta última.
- Investigación sobre enrutamiento MoE con expertos en disco: los modos `fetch` y `mask` permiten estudiar el impacto de la latencia de E/S y del enmascarado de expertos en la calidad de salida y en el throughput.
- Integración en pipelines compatibles con endpoints: la etiqueta `endpoints_compatible` sugiere su uso tras una capa de servicio HTTP, aunque no se detalla el servidor concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 118,4 GiB de tensores en el GGUF; el repo completo ocupa 136,1 GB. En modo residente hay que cargar los 384 expertos; en modo tiered, 312 expertos residentes más una caché de `LLAMA_TIERED_K` expertos tail por capa (por defecto 16).
- GPU recomendadas: Jetson AGX Thor (objetivo principal, con binarios aarch64 CUDA 13); el repositorio incluye recetas investigadas para DGX Spark, RTX 30/40/50, H100/H200/B200, Apple Silicon, AMD Strix Halo/Radeon/Instinct, Intel Arc y CPU.
- GPU de consumo: no hay datos de que quepa completo en una GPU de consumo; las recetas para RTX 30/40/50 están investigadas pero no probadas.
- Opciones de despliegue: exclusivamente el fork de llama.cpp rama `v41-384-tiered` (commit `b3c889c8a4df`, tag `v41-1214-384-bin1`); llama.cpp upstream no puede cargarlo por los tensores de expertos por pool, el NVFP4 con escala por tensor y el almacén de filas Engram. Binarios precompilados en la release `v41-1214-384-bin1` (Linux aarch64 CUDA 13; x86_64 CUDA 13 y 12.8; todos ejecutables en CPU) con `SHA256SUMS`.
- Latencia y throughput: no disponibles; la model card indica que el modo tiered es más lento cuando debe esperar lecturas de disco y que `mask` es más rápido pero con pérdida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-128GB-384E-IQ1M-GGUF (este) | 551.880.835.512 | no disponible | IQ1_M, MXFP4, IQ2_XXS, IQ2_XS, Q3_K, NVFP4 | MIT | 384 expertos por capa; requiere fork de llama.cpp |
| DeepSeek-V4.1-Flash-1214-128GB-312E-IQ1M-GGUF | no disponible | no disponible | IQ1_M, MXFP4, IQ2_XXS, IQ2_XS, Q3_K, NVFP4 | no disponible | 312 expertos por capa; misma base byte a byte en los pools U312; 97,7 GiB con el resto de tensores |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | pesos originales (no disponible) | no disponible | Modelo de referencia sin cuantizar |

## Limitaciones y advertencias

- Requiere un fork específico de llama.cpp (rama `v41-384-tiered`); llama.cpp upstream no puede cargar el archivo. Las builds antiguas del fork sin runtime tiered solo cargan en modo residente.
- Las tablas Engram no están incluidas en el GGUF y deben construirse localmente.
- El modo `LLAMA_TIERED_MISS=mask` produce salidas con pérdida y dependientes del historial de peticiones; solo `fetch` garantiza equivalencia con el modo residente.
- La cuantización IQ1_M en la mayoría de expertos es extremadamente agresiva; no hay benchmarks publicados que cuantifiquen la degradación de calidad.
- Solo la build aarch64 fue ejecutada en una Jetson AGX Thor; el resto de binarios se compilan por GitHub Actions pero no se han probado en hardware.
- Las recetas de portabilidad a otras plataformas están investigadas pero no probadas.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto del modelo base.
- La licencia MIT se declara en el Hub y en la model card; no se detallan restricciones adicionales del modelo base.
- El autor del repositorio es un usuario individual (patrickbdevaney), no el laboratorio DeepSeek; conviene verificar la procedencia y la integridad mediante los sha256 publicados.

## Enlaces

- Hugging Face: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-384E-IQ1M-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Variante U312: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-312E-IQ1M-GGUF
- Fork de llama.cpp (rama `v41-384-tiered`): https://github.com/patrickbdevaney/llama.cpp/tree/v41-384-tiered
- Release de binarios `v41-1214-384-bin1`: https://github.com/patrickbdevaney/llama.cpp/releases/tag/v41-1214-384-bin1
- Documentación de binarios precompilados: https://github.com/patrickbdevaney/llama.cpp/blob/v41-384-tiered/docs/PREBUILT.md
- Recetas de portabilidad: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor/tree/main/PORTING

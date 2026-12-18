# sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q4_K-MXFP4-MTP-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) de 95,2 mil millones de parametros totales con 6,7 mil millones activos por token, desarrollado por Mistral AI. Emplea 512 expertos enrutados con 10 activos por token y una arquitectura que combina capas recurrentes GDP con atencion y proyecciones indexer, segun se desprende de las referencias tecnicas de la model card. La version aqui descrita es una conversion a GGUF realizada por el usuario sh0wie, orientada a `llama.cpp` y a Apple Silicon.

La relevancia de esta ficha reside en que se trata de una cuantizacion especializada que preserva de forma byte a byte los 58 tensores de expertos MoE en formato nativo MXFP4 (46,22 GiB), evitando la re-cuantizacion accidental que ocurre con `llama-quantize` por defecto. El tronco denso se cuantiza directamente de BF16 a Q4_K_M en un solo paso, lo que reduce el archivo a 49,18 GiB y los pesos activos por token a unos 3,7 GB (un 61% menos que la variante BF16). Incluye soporte nativo de MTP (Multi-Token Prediction) para decodificacion especulativa y un parche opcional para profundidad MTP adaptativa a la concurrencia.

El modelo base soporta diez idiomas (ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso y chino) y se distribuye bajo la licencia Mistral 5 Ecosystem Open-Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) con capas recurrentes GDP, atencion y proyecciones indexer; verificada con `nemochonk` en llama.cpp |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B (512 expertos enrutados, 10 activos por token) |
| Longitud de contexto | 32.768 tokens (valor de `--ctx-size` empleado en los comandos de ejemplo; no se especifica maximo oficial) |
| Tipos de cuantizacion | Tronco denso Q4_K_M; expertos MoE en MXFP4 nativo; normas, routers y proyecciones indexer en F32 |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | GGUF (archivo unico de 49,18 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 512 expertos enrutados y 10 activos por token. La model card menciona explicitamente "GDP recurrent layers" y un `ggml_lightning_indexer`, lo que indica la presencia de capas recurrentes y de un mecanismo de indexado tipo lightning indexer (atencion dispersa o lineal). Se incluye una capa MTP (`blk.40`) para decodificacion especulativa nativa. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La conversion GGUF emplea reglas explicitas `--tensor-type 'ffn_.*_exps=mxfp4'` para mantener intactos los 58 tensores de expertos MoE (46,22 GiB repartidos en 28 capas del tronco mas la capa MTP `blk.40`), mientras que el tronco denso, `lm_head` y embeddings se cuantizan a Q4_K_M en un unico paso desde BF16. Las normas, routers y proyecciones indexer se conservan en F32. El parche `adaptive-mtp.patch` (22 lineas en `common/speculative.cpp`) habilita profundidad MTP adaptativa a la concurrencia mediante `PARA_NANO_MTP_AT_2` y `PARA_NANO_MTP_AT_4` para 4 a 8 slots concurrentes.

## Capacidades

- Generacion de texto conversacional y razonamiento en diez idiomas.
- Decodificacion especulativa nativa mediante MTP (Multi-Token Prediction) con `--spec-type draft-mtp`.
- Perfil optimizado para Apple Silicon (Metal) y tambien compatible con CUDA, Vulkan y CPU a traves de `llama.cpp`.
- Capacidad de servir multiples slots concurrentes con el parche de profundidad MTP adaptativa.
- Soporte de modo razonamiento con presupuesto acotado (`reasoning_budget_tokens`), segun la recomendacion de la model card para turnos de codigo acotados.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni function calling especificas.

## Casos de uso

- Inferencia local en Apple Silicon: el archivo unico de 49,18 GiB encaja en equipos con 64 GB de memoria unificada; la model card reporta hasta 96,2 tok/s en decodificacion de un solo flujo con las builds MLX acompanantes, lo que permite uso interactivo en un Mac Studio o MacBook Pro de gama alta.
- Servicio multi-slot en produccion ligera: con `--spec-p-min 0.0` y el parche `adaptive-mtp.patch` se pueden atender de 4 a 8 slots concurrentes manteniendo la decodificacion especulativa, adecuado para un servidor de desarrollo de equipo.
- Asistentes de codigo con presupuesto de razonamiento: el modelo expone un modo de razonamiento acotado mediante `reasoning_budget_tokens`; reservando aproximadamente el 50% de `max_tokens` para la implementacion se evita el truncamiento por sobre-razonamiento en turnos acotados.
- Despliegue en entornos sin GPU dedicada: al ser GGUF compatible con `llama.cpp` en CPU, Vulkan y Metal, sirve para prototipado en estaciones de trabajo sin CUDA.
- Evaluacion comparativa de cuantizaciones: la preservacion byte a byte de los expertos MXFP4 y la reduccion del 61% en pesos activos por token lo convierten en una referencia para medir el impacto de cuantizar solo el tronco denso frente a re-cuantizar los expertos.
- Traduccion y generacion multilingue: con diez idiomas soportados (incluido espanol) y contexto de 32.768 tokens, es apto para tareas de traduccion de documentos largos y generacion de contenido multilingue.
- Investigacion sobre decodificacion especulativa MTP: la capa `blk.40` y el parche de profundidad adaptativa permiten estudiar el rendimiento de MTP bajo distintas cargas de concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de memoria y ancho de banda activo:

| Metrica | Esta build (Q4_K_M GGUF) | GGUF BF16-Trunk estandar |
|---|---:|---:|
| Tamano del archivo | 49,18 GiB | 59,8 GiB |
| Pesos activos por token | ~3,7 GB/tok (-61% vs BF16) | 9,61 GB/tok |
| RAM pico estimada (1 a 4 slots) | 52,5 a 54,0 GiB | 58,2 a 60,0 GiB |
| Expertos MXFP4 nativos + MTP | 58/58 intactos (46,22 GiB) | 58/58 |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 52,5 a 54,0 GiB de pico para 1 a 4 slots (segun la model card); el archivo GGUF ocupa 49,18 GiB en disco.
- GPU recomendadas: no se especifican; la build esta optimizada para Apple Silicon con Metal, y es compatible con CUDA y Vulkan via `llama.cpp`.
- Cabe en GPU consumer: no en tarjetas de 24 GB o 32 GB por el tamano del archivo; requiere 64 GB de memoria unificada en Apple Silicon o varias GPU.
- Opciones de despliegue: `llama.cpp` con soporte de arquitectura `nemochonk` y `draft-mtp` nativo (verificado con `ggml-org/llama.cpp#35025` en el commit `374b0e3`), mediante `llama-server`. Existen builds MLX acompanantes en la misma coleccion de Hugging Face para Apple Silicon.
- Latencia y throughput estimados: hasta 96,2 tok/s en decodificacion de un solo flujo en Apple Silicon con las builds MLX (49,0 GiB); no se reportan cifras para CUDA ni CPU.
- Flags criticos: `--spec-p-min 0.0` con multiples slots y MTP; mantener `--kv-unified` desactivado en el commit `374b0e3` por una asercion en `ggml_lightning_indexer`; `--flash-attn on`, `--batch-size 2048`, `--ubatch-size 512`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (esta build) | 95,2B totales / 6,7B activos | 32.768 (ejemplo) | Mistral 5 Ecosystem Open-Weight License | GGUF Q4_K_M + MXFP4 | Expertos MXFP4 intactos, MTP nativo |
| NemoChonk-Nano-95B-A7B-Preview (GGUF BF16-Trunk) | 95,2B / 6,7B | no disponible | Mistral 5 Ecosystem Open-Weight License | GGUF BF16 | 59,8 GiB, 9,61 GB/tok activo |
| Builds MLX de la misma coleccion | 95,2B / 6,7B | no disponible | Mistral 5 Ecosystem Open-Weight License | MLX | Hasta 96,2 tok/s en Apple Silicon |

No se dispone de datos de rendimiento (benchmarks) para establecer comparaciones de calidad frente a otros modelos MoE de tamano similar.

## Limitaciones y advertencias

- No se han publicado benchmarks de calidad; no hay evidencia en la informacion disponible sobre rendimiento en MMLU, HumanEval u otras tareas.
- La model card no documenta sesgos conocidos ni tasas de alucinacion.
- El contexto maximo oficial no se indica; el valor de 32.768 tokens es el usado en los comandos de ejemplo.
- La licencia Mistral 5 Ecosystem Open-Weight License impone restricciones de uso comercial que deben revisarse en `LICENSE.md` antes de desplegar en produccion.
- Requiere una build de `llama.cpp` con arquitectura `nemochonk` y soporte `draft-mtp` (PR #35025, commit `374b0e3`); no funciona con versiones estandar de `llama.cpp`.
- Con multiples slots y MTP es obligatorio `--spec-p-min 0.0`; de lo contrario `llama-batch` serializa todos los slots a ubatches de 1 slot en las capas recurrentes GDP.
- `--kv-unified` debe permanecer desactivado en el commit `374b0e3` por una asercion en `ggml_lightning_indexer`.
- En turnos de codigo acotados se recomienda reservar aproximadamente el 50% de `max_tokens` para la implementacion mediante `reasoning_budget_tokens` para evitar truncamiento por sobre-razonamiento.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; es una build reciente y sin validacion comunitaria extensa.
- El recuento de parametros no esta verificado por la plataforma; no se debe inferir el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q4_K-MXFP4-MTP-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Pull request de llama.cpp con soporte nemochonk y draft-mtp: https://github.com/ggml-org/llama.cpp/pull/35025
- Licencia: LICENSE.md en el repositorio de Hugging Face

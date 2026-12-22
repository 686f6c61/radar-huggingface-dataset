# sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q6_K-MXFP4-MTP-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Mistral, con 95,2 mil millones de parametros totales y 6,7 mil millones activos por token. Esta ficha corresponde a la conversion GGUF realizada por el usuario sh0wie para su uso en `llama.cpp`, que preserva los 58 tensores de expertos en formato nativo MXFP4 y cuantiza el tronco denso a Q6_K en un unico paso.

La relevancia de esta version radica en que evita la re-cuantizacion accidental de los expertos MXFP4 que ocurre en los flujos estandar de `llama-quantize`, reduciendo el peso activo por token de decodificacion a aproximadamente 4,5 GB (un 53% menos que un GGUF con tronco en BF16) y manteniendo el soporte nativo de Multi-Token Prediction (MTP) para decodificacion especulativa.

El modelo esta orientado a generacion de texto conversacional, soporta diez idiomas y se distribuye bajo la licencia Mistral 5 Ecosystem Open-Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas recurrentes GDP e indexer (segun la model card) |
| Parametros totales | 95,2 B |
| Parametros activos | 6,7 B (512 expertos enrutados, 10 activos por token) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso emplea `--ctx-size 32768`) |
| Tipos de cuantizacion | Q6_K (tronco denso, `lm_head` y embeddings), MXFP4 nativo (expertos enrutados), F32 (normas, routers y proyecciones del indexer) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | GGUF (fichero unico de 50,26 GiB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 95,2 B parametros totales con 6,7 B activos, compuesto por 512 expertos enrutados de los cuales se activan 10 por token. La model card menciona capas recurrentes GDP y un `ggml_lightning_indexer`, lo que sugiere una arquitectura hibrida con componentes de atencion dispersa o indexada. El checkpoint incluye soporte nativo de Multi-Token Prediction (MTP) mediante el bloque `blk.40`, que habilita decodificacion especulativa en `llama.cpp` con `--spec-type draft-mtp`.

La conversion GGUF de sh0wie se realizo directamente desde el GGUF BF16-MXFP4-MTP usando reglas explicitas `--tensor-type 'ffn_.*_exps=mxfp4'` para mantener los 58 tensores de expertos (46,22 GiB distribuidos en 28 capas del tronco mas el bloque MTP) byte a byte identicos al original, mientras que el tronco denso se cuantiza de BF16 a Q6_K en un solo paso. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en diez idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Razonamiento multi-paso con presupuesto de razonamiento configurable (`reasoning_budget_tokens`).
- Decodificacion especulativa nativa mediante MTP (`--spec-type draft-mtp`), con profundidad de borrador configurable.
- Soporte de multiples slots concurrentes en `llama-server` con un parche opcional (`adaptive-mtp.patch`) para profundidad MTP adaptativa a la concurrencia.
- Ejecucion en Metal (Apple Silicon), CUDA, Vulkan y CPU a traves de `llama.cpp`.
- Capacidad de edicion de codigo (la model card reporta metricas de "code edits" en los builds complementarios MLX).

## Casos de uso

- Servicio conversacional multi-turno en produccion: el modelo puede atender conversaciones en diez idiomas con un contexto de al menos 32.768 tokens (segun el ejemplo de despliegue) y multiples slots concurrentes mediante `llama-server`, con MTP reduciendo la latencia de decodificacion.
- Edicion de codigo asistida: la model card reporta metricas especificas de "code edits" en los builds MLX complementarios, y el soporte de MTP acelera la generacion de parches en turnos acotados con `reasoning_budget_tokens`.
- Despliegue en Apple Silicon de gama alta: con 50,26 GiB de fichero y un pico estimado de 53,5 a 55,0 GiB de RAM para 1 a 4 slots, es viable en equipos con 64 GB o mas de memoria unificada usando Metal.
- Inferencia en servidor con GPU: al ser un MoE con solo 6,7 B parametros activos, el ancho de banda activo por token es de aproximadamente 4,5 GB, lo que reduce los requisitos de memoria frente a un modelo denso de tamano equivalente.
- Generacion de texto multilingue en entornos con recursos limitados: la cuantizacion Q6_K del tronco y MXFP4 de los expertos permite ejecutar un modelo de 95 B en hardware consumer de gama alta o estaciones de trabajo.
- Evaluacion e investigacion de decodificacion especulativa: el bloque MTP nativo y el parche `adaptive-mtp.patch` permiten experimentar con profundidades de borrador adaptativas en cargas concurrentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de rendimiento de los builds MLX complementarios (hasta 96,2 tok/s en decodificacion de un solo flujo, 2,1x mas rapido en decodificacion individual, 2,9x en throughput de 8 carriles con 290,4 tok/s y 1.087 tok/s de prefill con ANE+Metal), que no corresponden a este build GGUF.

## Requisitos de hardware

- VRAM/RAM estimada: pico de 53,5 a 55,0 GiB para 1 a 4 slots segun la model card; fichero GGUF de 50,26 GiB.
- Ancho de banda activo por token: aproximadamente 4,5 GB por token de decodificacion (un 53% menos que el GGUF con tronco BF16, que requiere 9,61 GB/token).
- GPU recomendadas: no se especifican modelos concretos en la informacion proporcionada; el build soporta Metal (Apple Silicon), CUDA, Vulkan y CPU.
- Cabe en GPU consumer: si, en equipos con al menos 64 GB de memoria unificada (Apple Silicon) o GPUs con 55 GB o mas de VRAM; no cabe en GPUs consumer de 24 GB.
- Opciones de despliegue: `llama.cpp` (requiere una build con arquitectura `nemochonk` y soporte nativo de `draft-mtp`, verificado con ggml-org/llama.cpp#35025 en el commit `374b0e3`), `llama-server` para servicio HTTP.
- Latencia y throughput: no disponibles para este build GGUF concreto; la model card solo reporta cifras de los builds MLX complementarios.
- Banderas criticas de despliegue: usar `--spec-p-min 0.0` con multiples slots y MTP, mantener `--kv-unified` desactivado en el commit `374b0e3`, y reservar aproximadamente el 50% de `max_tokens` para la implementacion mediante `reasoning_budget_tokens`.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview Q6_K-MXFP4-MTP (este build) | 95,2 B / 6,7 B | No disponible (ejemplo con 32.768) | Mistral 5 Ecosystem Open-Weight License | GGUF | Hugging Face, 1.320 descargas |
| NemoChonk-Nano-95B-A7B-Preview BF16-Trunk GGUF | 95,2 B / 6,7 B | No disponible | Mistral 5 Ecosystem Open-Weight License | GGUF | Referenciado en la model card (59,8 GiB) |
| NemoChonk-Nano-95B-A7B-Preview MLX (builds complementarios) | 95,2 B / 6,7 B | No disponible | Mistral 5 Ecosystem Open-Weight License | MLX | Coleccion de Hugging Face de sh0wie |
| NemoChonk-Nano-95B-A7B-Preview REAP-384-Flex | No disponible | No disponible | Mistral 5 Ecosystem Open-Weight License | No disponible | Coleccion de Hugging Face de sh0wie |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de otros desarrolladores.

## Limitaciones y advertencias

- La licencia Mistral 5 Ecosystem Open-Weight License impone restricciones de uso comercial que deben revisarse en `LICENSE.md` antes de un despliegue en produccion.
- El modelo puede alucinar; no se han publicado evaluaciones de fiabilidad en la informacion disponible.
- La model card advierte de que un razonamiento excesivo puede truncar turnos de codigo acotados; se recomienda reservar aproximadamente el 50% de `max_tokens` mediante `reasoning_budget_tokens`.
- Con multiples slots y MTP es obligatorio pasar `--spec-p-min 0.0`; de lo contrario, `llama-batch` serializa todos los slots a ubatches de un solo slot en las capas recurrentes GDP.
- `--kv-unified` debe permanecer desactivado en el commit `374b0e3` de ggml-org/llama.cpp#35025 por una asercion en `ggml_lightning_indexer`.
- Requiere una build de `llama.cpp` con arquitectura `nemochonk` y soporte `draft-mtp`; las builds estandar no son compatibles.
- El alcance del recuento de parametros no esta verificado; no deben inferirse tamanos de pesos ni VRAM a partir de el.
- No se dispone de informacion sobre sesgos conocidos ni sobre el rendimiento en idiomas distintos de los diez listados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q6_K-MXFP4-MTP-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Coleccion de builds Mistral 5 Nano de sh0wie: https://huggingface.co/collections/sh0wie/mistral-5-nano-nemochonk-95b-native-mxfp4-mtp-6b24ddad89bc211c33749056
- Motor `chonkmetal` (Rust + Metal 3.2 + ANE): https://github.com/eyaltoledano/chonkmetal
- Pull request de soporte `nemochonk` y `draft-mtp` en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35025

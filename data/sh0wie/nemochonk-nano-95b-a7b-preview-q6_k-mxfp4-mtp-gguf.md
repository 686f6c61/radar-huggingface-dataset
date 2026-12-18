# sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q6_K-MXFP4-MTP-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Mistral AI, con 95.200 millones de parametros totales y 6.700 millones activos por token. La ficha que nos ocupa es una conversion a GGUF realizada por el usuario sh0wie, pensada para su ejecucion en `llama.cpp` en Apple Silicon, CUDA, Vulkan y CPU. El modelo emplea 512 expertos enrutados con 10 activos por token, e incluye soporte nativo de decodificacion especulativa mediante Multi-Token Prediction (MTP).

La relevancia de esta publicacion radica en su estrategia de cuantizacion: en lugar de recuantizar los expertos MoE nativos en MXFP4 (como ocurre en conversiones estandar con `llama-quantize`), este build conserva los 58 tensores de expertos enrutados en MXFP4 byte a byte (46,22 GiB) y cuantiza unicamente el tronco denso de BF16 a Q6_K en un solo paso. El resultado es un unico archivo GGUF de 50,26 GiB, con un peso activo de aproximadamente 4,5 GB por token, lo que reduce el ancho de banda activo un 53 % frente a un GGUF con tronco en BF16.

La ventana de contexto verificada en la configuracion de ejemplo es de 32.768 tokens, el modelo soporta diez idiomas (ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso y chino) y se distribuye bajo la licencia Mistral 5 Ecosystem Open-Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con capas recurrentes GDP y MTP nativo |
| Parametros totales | 95.200 millones (95,2B) |
| Parametros activos | 6.700 millones (6,7B) por token |
| Longitud de contexto | 32.768 tokens (configuracion de ejemplo; no se indica maximo oficial) |
| Tipos de cuantizacion | Tronco denso Q6_K, expertos MoE nativos MXFP4, `lm_head` y embeddings Q6_K, normas/routers/indexer en F32 |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (archivo unico) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts con 512 expertos enrutados, de los cuales 10 se activan por token. La model card menciona explicitamente capas recurrentes GDP ("NemoChonk's GDP recurrent layers") y un bloque MTP nativo (`blk.40`) que habilita decodificacion especulativa con `draft-mtp`. El checkpoint base se publica en precision BF16 para el tronco y MXFP4 para los expertos, con MTP incluido. La conversion a GGUF mantiene 58 tensores de expertos (46,22 GiB repartidos en 28 capas de tronco mas el bloque MTP) sin modificar, y cuantiza el resto a Q6_K.

No se dispone en la informacion proporcionada de datos sobre volumen de tokens de entrenamiento, composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable de esta conversion es la preservacion del formato MXFP4 nativo para los expertos, que evita la degradacion y el sobrecrecimiento tipicos de las recuantizaciones estandar, combinada con la integracion de MTP para decodificacion especulativa y un parche opcional (`adaptive-mtp.patch`, 22 lineas) que ajusta la profundidad de MTP segun la concurrencia.

## Capacidades

- Generacion de texto conversacional en diez idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Razonamiento multi-paso con modo de pensamiento extenso: la model card recomienda reservar aproximadamente el 50 % de `max_tokens` para la fase de implementacion mediante `reasoning_budget_tokens` en turnos de codigo acotados.
- Decodificacion especulativa nativa via MTP (`--spec-type draft-mtp`), con profundidad configurable (`--draft-max`).
- Servicio multi-slot concurrente en `llama-server` con ajustes especificos (`--spec-p-min 0.0`, `--kv-unified` desactivado).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- No se documentan en la informacion disponible capacidades de vision, audio ni tool calling explicito.

## Casos de uso

- Servicio de inferencia local en Apple Silicon: el modelo cabe en un unico archivo GGUF de 50,26 GiB con pico de RAM estimado de 53,5 a 55,0 GiB para 1 a 4 slots, lo que permite ejecutarlo en equipos con memoria unificada de 64 GB o superior usando Metal.
- Despliegue en servidor con concurrencia moderada: con `llama-server`, `--ctx-size 32768` y el parche `adaptive-mtp.patch` se pueden atender de 4 a 8 slots concurrentes ajustando la profundidad de MTP, adecuado para asistencia conversacional multi-turno.
- Generacion de codigo con presupuesto de razonamiento controlado: la recomendacion de reservar el 50 % de `max_tokens` via `reasoning_budget_tokens` encaja en pipelines de generacion de codigo donde se necesita acotar el tiempo de "pensamiento" antes de emitir la respuesta.
- Analisis y resumen multilingue: el soporte de diez idiomas (incluidos japones, coreano y chino) permite tareas de traduccion, resumen y extraccion sobre documentos en esos idiomas sin modelos auxiliares.
- Experimentacion en investigacion con MoE y cuantizacion: la preservacion byte a byte de los expertos MXFP4 convierte este build en una referencia para estudiar el impacto de la cuantizacion del tronco denso frente a la de los expertos.
- Evaluacion de decodificacion especulativa: al incluir MTP nativo y un parche de profundidad adaptativa, sirve como banco de pruebas para medir ganancias de throughput en `llama.cpp` con distintas configuraciones de draft.
- Despliegue en CPU o Vulkan: al ser un GGUF compatible con `llama.cpp`, puede ejecutarse en entornos sin GPU dedicada, aunque con latencias mucho mayores que en Metal o CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card si aporta metricas de memoria y ancho de banda activo de esta conversion frente a un GGUF con tronco en BF16:

| Metrica | Este build (Q6_K GGUF) | GGUF estandar con tronco BF16 |
|---|---:|---:|
| Tamano de archivo (GGUF unico) | 50,26 GiB | 59,8 GiB |
| Pesos activos por token en decodificacion | ~4,5 GB/tok (-53 %) | 9,61 GB/tok |
| Pico de RAM estimado (1 a 4 slots) | 53,5 a 55,0 GiB | 58,2 a 60,0 GiB |
| Expertos MXFP4 nativos + MTP | 58/58 intactos (46,22 GiB) | 58/58 |

Ademas, se menciona un rendimiento de hasta 96,2 tok/s en decodificacion de flujo unico en Apple Silicon con 49,0 GiB, aunque esa cifra corresponde a los builds MLX de la misma coleccion, no a este GGUF.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: pico de 53,5 a 55,0 GiB para 1 a 4 slots segun la model card; el archivo GGUF ocupa 50,26 GiB.
- Memoria unificada en Apple Silicon: se cita un punto de funcionamiento de 49,0 GiB para los builds MLX; para este GGUF se requiere al menos ~55 GiB de RAM disponible.
- GPU recomendadas: no se especifican modelos concretos; la model card indica compatibilidad con Metal, CUDA, Vulkan y CPU. Por el tamano, encaja en GPU con 80 GB (A100/H100) o en configuraciones multi-GPU; no cabe en GPUs de consumo de 24 GB sin offload a RAM.
- Cabe en GPU de consumo: no en su totalidad; solo con offload parcial a RAM del sistema, lo que degrada el throughput.
- Opciones de despliegue: `llama.cpp` (requiere una build con soporte de arquitectura `nemochonk` y `draft-mtp`, verificada con ggml-org/llama.cpp#35025 en el commit `374b0e3`), `llama-server` para servicio HTTP. La model card menciona builds MLX como alternativa para Apple Silicon.
- Latencia y throughput: no se proporcionan cifras especificas para este GGUF; los 96,2 tok/s citados corresponden a los builds MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (GGUF de sh0wie) | 95,2B totales / 6,7B activos | 32.768 tokens (ejemplo) | Sin benchmarks publicados; ~4,5 GB/tok activos | Mistral 5 Ecosystem Open-Weight | GGUF en HF |
| NemoChonk-Nano-95B-A7B-Preview (checkpoint base) | 95,2B totales / 6,7B activos | no disponible | no disponible | Mistral 5 Ecosystem Open-Weight | BF16/MXFP4 en HF |
| Builds MLX de la misma coleccion | 95,2B totales / 6,7B activos | no disponible | Hasta 96,2 tok/s en Apple Silicon (49,0 GiB) | Mistral 5 Ecosystem Open-Weight | MLX en HF |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere una build especifica de `llama.cpp` con arquitectura `nemochonk` y soporte `draft-mtp`; el commit verificado (`374b0e3` en el PR #35025) no esta fusionado en `master`, por lo que la compatibilidad puede romperse con actualizaciones.
- Con multiples slots y MTP es obligatorio pasar `--spec-p-min 0.0`; de lo contrario, `llama-batch` serializa todos los slots a ubatches de un solo slot en las capas recurrentes GDP, degradando el rendimiento.
- `--kv-unified` debe permanecer desactivado en el commit indicado: provoca una asercion en `ggml_lightning_indexer` con lotes multi-slot.
- El modelo tiende a un razonamiento extenso; en turnos de codigo acotados conviene reservar aproximadamente el 50 % de `max_tokens` via `reasoning_budget_tokens` para evitar truncamientos por "sobrepensamiento".
- La licencia Mistral 5 Ecosystem Open-Weight impone condiciones de uso que deben revisarse en `LICENSE.md` antes de un despliegue comercial; no es una licencia permisiva generica.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad frente a alternativas.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria.
- No se documentan capacidades de vision, audio ni tool calling; no deben asumirse.
- El contexto verificado es de 32.768 tokens en la configuracion de ejemplo; no se confirma un maximo oficial mayor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q6_K-MXFP4-MTP-GGUF
- Checkpoint base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Pull request de `llama.cpp` con soporte `nemochonk` y `draft-mtp`: https://github.com/ggml-org/llama.cpp/pull/35025
- Licencia (LICENSE.md en el repo): https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q6_K-MXFP4-MTP-GGUF/blob/main/LICENSE.md

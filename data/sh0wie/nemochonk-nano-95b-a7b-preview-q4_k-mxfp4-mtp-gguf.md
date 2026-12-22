# sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q4_K-MXFP4-MTP-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Mistral AI, con 95.200 millones de parametros totales y 6.700 millones activos por token. Esta ficha describe la conversion a GGUF realizada por el usuario sh0wie, publicada bajo el identificador `sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q4_K-MXFP4-MTP-GGUF`, pensada para su ejecucion en `llama.cpp` sobre Metal, CUDA, Vulkan y CPU.

La particularidad de esta build es que preserva byte a byte los 58 tensores de expertos MoE en formato nativo MXFP4 (46,22 GiB repartidos en 28 capas del tronco y el bloque MTP `blk.40`), mientras cuantiza unicamente el tronco denso de BF16 a Q4_K_M en un solo paso. El resultado es un unico fichero GGUF de 49,18 GiB con un peso activo de aproximadamente 3,7 GB por token decodificado, un 61 % menos que una build GGUF con tronco en BF16.

El modelo incluye soporte nativo de Multi-Token Prediction (MTP) para decodificacion especulativa y esta orientado a despliegues en Apple Silicon y GPU de consumo, con una licencia de pesos abiertos del ecosistema Mistral 5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) con capas recurrentes GDP y MTP integrado |
| Parametros totales | 95,2 B |
| Parametros activos | 6,7 B (512 expertos enrutados, 10 activos por token) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso emplea `--ctx-size 32768`) |
| Tipos de cuantizacion | Q4_K_M en tronco denso, `lm_head` y embeddings; MXFP4 nativo en expertos; F32 en normas, routers y proyecciones del indexer |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other` en Hugging Face) |
| Formato de pesos | GGUF (fichero unico de 49,18 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 512 expertos enrutados y 10 activos por token, complementado con capas recurrentes GDP (mencionadas en las notas de despliegue del autor de la cuantizacion) y un modulo nativo de Multi-Token Prediction en el bloque `blk.40`. La cuantizacion se realizo con `llama-quantize` aplicando reglas explicitas `--tensor-type 'ffn_.*_exps=mxfp4'` y `--tensor-type 'indexer\.proj=f32'`, de modo que los expertos no se recuantizan y el tronco denso pasa directamente de BF16 a Q4_K_M.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable de esta build es la preservacion del formato MXFP4 nativo en los expertos junto con el soporte de MTP para decodificacion especulativa, lo que reduce el ancho de banda activo por token a unos 3,7 GB y habilita aceleracion por draft especulativo en `llama.cpp`.

## Capacidades

- Generacion de texto conversacional en diez idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Razonamiento y edicion de codigo, con un modo de razonamiento acotado mediante `reasoning_budget_tokens` segun las notas del autor.
- Decodificacion especulativa nativa mediante MTP (`--spec-type draft-mtp`), con profundidad de draft configurable.
- Servido multi-slot en `llama.cpp` con el parche opcional `adaptive-mtp.patch` para profundidad MTP adaptativa a la concurrencia.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y pipeline `text-generation`.
- No se documentan en la informacion disponible capacidades de vision, audio ni tool calling explicito.

## Casos de uso

- Asistente conversacional multilingue en local: el modelo cubre diez idiomas y puede servir conversaciones multi-turno con `llama-server` usando `--ctx-size 32768`, adecuado para equipos que necesitan privacidad sin depender de API externa.
- Edicion de codigo asistida en estaciones de trabajo Apple Silicon: con MTP y el motor `chonkmetal` el autor reporta hasta 205,9 tok/s en edicion de codigo y 122,6 tok/s en decodificacion sola, lo que permite iterar sobre parches en local.
- Servido concurrente de baja latencia: con 4 a 8 slots y `adaptive-mtp.patch` se alcanzan 290,4 tok/s agregados en 8 carriles, util para equipos pequenos que comparten un unico servidor.
- Prototipado de agentes con presupuesto de razonamiento: la opcion `reasoning_budget_tokens` permite acotar el thinking en turnos de codigo y reservar aproximadamente el 50 % de `max_tokens` para la implementacion.
- Evaluacion de modelos MoE de gran tamano en hardware de consumo: al ocupar 52,5-54,0 GiB de RAM pico con 1 a 4 slots, cabe en Mac Studio de memoria unificada alta y en GPUs con suficiente VRAM.
- Prefill intensivo en Apple Silicon: el autor reporta 1.087 tok/s de prefill con ANE+Metal, adecuado para cargar contextos largos antes de generar respuestas.
- Investigacion sobre decodificacion especulativa: el fichero incluye MTP nativo y un parche de `llama.cpp`, lo que lo convierte en banco de pruebas para estudiar el equilibrio entre profundidad de draft y throughput multi-slot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor si reporta metricas de rendimiento de inferencia en Apple Silicon con el motor `chonkmetal`:

| Metrica | Valor reportado |
|---|---|
| Decodificacion sola (mediana) | 122,6 tok/s |
| Edicion de codigo | 205,9 tok/s |
| Throughput en 8 carriles | 290,4 tok/s |
| Prefill ANE+Metal | 1.087 tok/s |
| Decodificacion MLX de un solo flujo | hasta 96,2 tok/s |
| Peso activo por token | ~3,7 GB/tok (-61 % frente a BF16) |
| RAM pico estimada (1 a 4 slots) | 52,5 a 54,0 GiB |

## Requisitos de hardware

- VRAM/RAM estimada: 52,5 a 54,0 GiB de pico para 1 a 4 slots; el fichero GGUF ocupa 49,18 GiB en disco.
- GPU recomendadas: el autor menciona Apple Silicon (Metal y ANE) como objetivo principal; tambien se soporta CUDA y Vulkan via `llama.cpp`. No se especifican modelos concretos de GPU NVIDIA.
- Cabe en GPU de consumo: si, en configuraciones con al menos 52-54 GiB de memoria (por ejemplo, Mac Studio de memoria unificada alta o GPUs con VRAM equivalente). No cabe en GPUs de 24 GiB.
- Opciones de despliegue: `llama.cpp` (`llama-server`) con soporte de arquitectura `nemochonk` y `draft-mtp` (verificado con `ggml-org/llama.cpp#35025` en el commit `374b0e3`), y builds MLX o `REAP-384-Flex` de la coleccion del autor para Apple Silicon.
- Latencia y throughput: ver tabla de benchmarks; el autor reporta hasta 2,1x mas rapido en decodificacion sola y 2,9x en throughput de 8 carriles usando `chonkmetal` frente a la build GGUF.
- Flags criticos: `--spec-p-min 0.0` con multiples slots y MTP, mantener `--kv-unified` desactivado en el commit indicado y reservar aproximadamente el 50 % de `max_tokens` para implementacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (esta build GGUF) | 95,2 B totales / 6,7 B activos | No disponible | 122,6 tok/s solo, 290,4 tok/s en 8 carriles (Apple Silicon) | mistral-5-ecosystem-open-weight-license | Hugging Face, 3.681 descargas |
| NemoChonk-Nano-95B-A7B-Preview (GGUF con tronco BF16) | 95,2 B / 6,7 B activos | No disponible | Peso activo 9,61 GB/tok; fichero 59,8 GiB | mistral-5-ecosystem-open-weight-license | Referenciado por el autor |
| Builds MLX y REAP-384-Flex del mismo modelo | 95,2 B / 6,7 B activos | No disponible | Hasta 96,2 tok/s en decodificacion MLX de un flujo | mistral-5-ecosystem-open-weight-license | Coleccion del autor en Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos MoE de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al ser un modelo base de Mistral, cabe esperar los sesgos habituales de los corpus multilingues empleados.
- Riesgo de alucinacion: no se reportan evaluaciones de fidelidad; el modo de razonamiento acotado puede truncarse si no se reserva presupuesto suficiente para la implementacion.
- Limitaciones de contexto o idioma: la longitud de contexto no se especifica en la model card; los diez idiomas listados no garantizan calidad uniforme.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight-license` es de pesos abiertos con condiciones; es necesario revisar `LICENSE.md` antes de uso comercial.
- Caveats de produccion: requiere un `llama.cpp` con soporte de arquitectura `nemochonk` y `draft-mtp` (no disponible en `master` estable segun la informacion); con multiples slots y MTP es obligatorio `--spec-p-min 0.0` y mantener `--kv-unified` desactivado para evitar aserciones en `ggml_lightning_indexer`.
- El recuento de parametros de la model card figura como no verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- El modelo no incluye en la informacion disponible capacidades de vision, audio ni tool calling explicito.

## Enlaces

- Hugging Face: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q4_K-MXFP4-MTP-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Coleccion Mistral 5 Nano: https://huggingface.co/collections/sh0wie/mistral-5-nano-nemochonk-95b-native-mxfp4-mtp-6b24ddad89bc211c33749056
- Motor `chonkmetal`: https://github.com/eyaltoledano/chonkmetal
- PR de `llama.cpp` con soporte `nemochonk`: https://github.com/ggml-org/llama.cpp/pull/35025
- Licencia: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q4_K-MXFP4-MTP-GGUF/blob/main/LICENSE.md

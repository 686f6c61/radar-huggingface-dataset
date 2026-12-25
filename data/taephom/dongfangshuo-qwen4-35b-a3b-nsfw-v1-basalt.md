# Taephom/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-Basalt

## Resumen

Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-Basalt es una conversion cuantizada a formato Basalt (version 2) del modelo dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1, publicada por el usuario Taephom. El modelo base es un fine-tune de Qwen4 con arquitectura MoE de 35B parametros totales y aproximadamente 3B activos por token (denominacion A3B), orientado a generacion de texto con soporte de razonamiento estructurado (etiquetas think), torre de vision y un drafter MTP integrado.

La relevancia de esta variante reside en la cuantizacion: los expertos enrutados se transfieren sin perdida desde el checkpoint NVFP4 original (formato `compressed-tensors`), mientras que la tabla PLE (`per_layer_token_embd.weight`) se sustituye por una version Q8_0 extraida de un GGUF Q4_K_M-imatrix. El resultado es un unico archivo `.basalt` de 44,07 GB que puede cargarse en una GPU de consumo de 16 GB con 32 GB de RAM del sistema (`19,9 GiB` cargados, ~120 tok/s de decodificacion).

Este es un modelo "not-for-all-audiences" con licencia `other`, publicado el 25 de diciembre de 2026, sin descargas ni likes en el momento de la consulta. El contenido NSFW del fine-tune y las peculiaridades de su plantilla de razonamiento (requiere un parche en `serve/models/qwen4_encoding.py` de Basalt) condicionan su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer) con Gated DeltaNet, hyper-connection matrices, MTP drafter y torre de vision |
| Parametros totales | 35B (segun nombre del modelo) |
| Parametros activos | ~3B (segun denominacion A3B) |
| Longitud de contexto | 128.000 tokens (configuracion de referencia) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, bit-exact desde E2M1/UE4M3); dense_i8, head_i8, hc_fp8, Q8_0 para la tabla PLE, q2_0 para expertos MTP |
| Idiomas soportados | zh, en |
| Licencia | other |
| Formato de pesos | `.basalt` (format version 2, single-file pack); el modelo base usa `compressed-tensors` / safetensors |

Detalle adicional de la conversion:

| Componente | Tamano | Formato |
|---|---|---|
| Expertos enrutados (40 capas x 256 expertos) | 16,875 GiB | NVFP4 nativo (`type 40`) |
| Tabla PLE (`per_layer_token_embd.weight`, `[128, 160003584]`) | 21,76 GB | Q8_0 |
| Dense backbone (`dense_i8`) | 1,323 GiB | int8 |
| `lm_head` (`head_i8`) | 0,475 GiB | int8 |
| Hyper-connection matrices (`hc_fp8`) | 0,329 GiB | fp8 |
| Router gates, norms, conv1d (`dense`) | 0,121 GiB | BF16 / mixto |
| MTP drafter | 0,252 GiB | q2_0 + draft_vocab |
| Vision tower | 0,856 GiB | mixto |
| Archivo total | 44.073.094.894 bytes (41,05 GiB) | `.basalt` |

SHA256 del archivo: `50f726371afdaf07a9b142ae2d43d9eadf6c716dba2164ecbe2f23623fa5b92a`.

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de tipo transformer con mezcla de expertos (MoE): 40 capas con 256 expertos enrutados cada una. Ademas de la atencion convencional, la model card menciona modulos Gated DeltaNet y matrices de hyper-connection (`hc_fp8`), lo que sugiere un diseno hibrido con capas recurrentes/lineales de atencion combinadas con atencion clasica. El modelo incorpora tambien un drafter MTP (multi-token prediction) para decodificacion especulativa y una torre de vision separada, lo que indica capacidad multimodal de entrada visual ademas de generacion de texto.

La conversion no re-entrena el modelo: los expertos enrutados se transfieren bit-exact desde el checkpoint NVFP4 calibrado (`requires_calibration_data: true`) sin descompresion ni recuantizacion intermedias, guardando `1.0 / weight_global_scale` en la cola FP32 del bloque Basalt. El resto del backbone se cuantiza una sola vez desde BF16 mediante las opciones `--dense-i8`, `--head-i8` y `--hc-fp8`. La unica modificacion sustancial es el intercambio de la tabla PLE de IQ4_NL a Q8_0, extraida byte a byte de un GGUF Q4_K_M-imatrix del mismo modelo base. No se dispone de informacion sobre datos de entrenamiento, tokens consumidos, composicion del dataset ni si el fine-tune NSFW utilizo RLHF o DPO.

## Capacidades

- Generacion de texto en chino e ingles (los unicos idiomas declarados en los tags de la model card).
- Razonamiento estructurado mediante modo thinking con etiquetas think; el autor recomienda `reasoning_effort: "low"` para este fine-tune.
- Capacidad de vision: el paquete incluye una torre de vision (`vision/*`, `mmproj` + `text_vocab`) configurable en modo `dynamic`.
- Decodificacion especulativa integrada con drafter MTP; tasa de aceptacion reportada de ~40%.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- Contenido NSFW: el modelo deriva de un fine-tune marcado como `not-for-all-audiences`, por lo que el comportamiento en dominios sensibles esta condicionado por dicho fine-tune.

## Casos de uso

- Inferencia local en hardware de consumo: el modelo cabe en una GPU de 16 GB con 32 GB de RAM del sistema (`19,9 GiB` cargados en 16 s, ~120 tok/s con drafter MTP), lo que permite desplegar un MoE de 35B en un PC domestico con RTX 5060 Ti.
- Generacion de texto creativo en chino e ingles: la combinacion de contexto de 128K tokens y modo thinking permite generar ficcion o roleplay de gran longitud con coherencia narrativa entre turnos.
- Roleplay conversacional multi-turno (cliente tipo SillyTavern): el modelo esta pensado para ese ecosistema de clientes, aunque requiere el parche de `qwen4_encoding.py` para mantener la consistencia del bloque think entre turnos.
- Analisis de imagenes con descripcion textual: la torre de vision permite entrada multimodal combinada con generacion de texto en los idiomas soportados.
- Servidores de inferencia con decodificacion especulativa: el drafter MTP integrado reduce la latencia de decodificacion sin necesidad de cargar un modelo draft separado, util en despliegues de baja concurrencia.
- Experimentacion con cuantizacion NVFP4 en pipelines de investigacion: el paquete sirve como referencia reproducible de conversion bit-exact de `compressed-tensors` NVFP4 a formato Basalt, con un SHA256 verificable.
- Documentacion y traduccion tecnica zh-en: util como modelo secundario para tareas de ida y vuelta entre chino e ingles dentro de una ventana de 128K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

El autor si reporta una medicion de rendimiento en inferencia, que se reproduce tal cual:

| Metrica | Valor | Condiciones |
|---|---|---|
| Hardware | RTX 5060 Ti 16 GB + 32 GB RAM + i5-12600KF | — |
| Contexto maximo | 128K | `max-context: 128000` |
| Cuantizacion KV | int8 | `kv: int8` |
| Drafter | MTP | `drafter: mtp` |
| Vision | dynamic | `vision: dynamic` |
| Memoria cargada | 19,9 GiB | — |
| Tiempo de carga | 16 s | — |
| Velocidad de decodificacion | ~120 tok/s | — |
| Aceptacion del draft MTP | ~40% | — |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo ocupa 41,05 GiB en disco, pero con cuantizacion KV int8 el autor carga 19,9 GiB en una GPU de 16 GB de VRAM mas 32 GB de RAM del sistema (parte de los pesos en memoria del host).
- GPU recomendadas: para carga completa en VRAM se necesita al menos una GPU de 24-48 GB (p. ej. RTX 4090 24 GB, A6000 48 GB, A100 40/80 GB). Para despliegue parcial como el probado, una RTX 5060 Ti 16 GB es suficiente si se acompana de 32 GB de RAM del sistema.
- Cabe en GPU de consumo: si, en GPU de 16 GB o mas con memoria del sistema suficiente; el caso probado es RTX 5060 Ti 16 GB.
- Opciones de despliegue: el formato `.basalt` requiere **Basalt 0.8.0 o superior** (libreria `basalt`, configuracion via `basalt_config.json`). El modelo base es compatible con runtimes `compressed-tensors` y con GGUF/llama.cpp/LM Studio si se obtiene una conversion separada (el autor proporciona una plantilla Jinja de referencia para clientes basados en Jinja); no se documenta soporte directo en vLLM, TGI u Ollama para este archivo `.basalt`.
- Latencia y throughput estimados: ~120 tok/s de decodificacion en RTX 5060 Ti 16 GB con drafter MTP, 128K de contexto, KV int8; no se reportan metricas de prefill ni latencia por peticion.

## Comparativa con modelos similares

No se dispone de datos de benchmark publicados de este modelo ni de sus alternativas directas en la informacion proporcionada. La comparativa de abajo se limita a atributos no numericos verificables.

| Modelo | Parametros | Contexto | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-Basalt | 35B (A3B) | 128K | other | Basalt v2 | Cuantizacion NVFP4 + Q8_0 PLE; drafter MTP y vision incluidos |
| dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1 | 35B (A3B) | no disponible | no disponible | compressed-tensors / safetensors | Modelo base; no cuantizado a `.basalt` |
| Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-Q4_K_M-imatrix.gguf | 35B (A3B) | no disponible | no disponible | GGUF | Fuente de la tabla PLE Q8_0; compatible con llama.cpp/LM Studio |
| DFlash2 | no disponible | no disponible | no disponible | no disponible | Segun la model card, esta variante no incluye DFlash2 (`Has DFlash2: False`) |

## Limitaciones y advertencias

- Licencia `other`: las condiciones concretas de uso comercial no estan detalladas en la informacion disponible; es necesario consultar la model card raiz o al autor antes de uso comercial.
- Contenido NSFW: el modelo lleva el flag `not-for-all-audiences` y deriva de un fine-tune con ese proposito; puede generar contenido sexual o sensible y no es apto para productos generalistas sin filtrado.
- Idiomas: solo zh y en declarados; el rendimiento en castellano o en otros idiomas no esta garantizado.
- Sesgos y alucinaciones: no hay datos publicados de evaluacion de sesgos o alucinacion en la informacion disponible. Como modelo cuantizado, la cuantizacion int8/NVFP4 introduce perdida adicional no medida.
- Fragmentacion del despliegue: el formato `.basalt` requiere Basalt 0.8.0+; no hay soporte documentado en vLLM, TGI, Ollama o llama.cpp para este archivo, lo que limita la portabilidad a infraestructuras de produccion estandar.
- Parche obligatorio en `serve/models/qwen4_encoding.py`: sin las tres modificaciones indicadas por el autor (fijar `reasoning_effort = "low"`, anadir `\n` tras `THINK_O` y omitir bloques think vacios en turnos historicos), el modelo tiende a omitir su formato de razonamiento o a dejar de pensar despues del primer turno en clientes que no devuelven `reasoning_content` (p. ej. SillyTavern).
- Tasa de aceptacion del drafter MTP de ~40%: el ahorro de latencia de la decodificacion especulativa es moderado y dependiente del dominio.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa de la conversion.
- Tamanos: el archivo de 41,05 GiB puede no caber en sistemas con poco espacio en disco o memoria del sistema inferior a 32 GB si se usa una GPU de 16 GB.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Taephom/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-Basalt
- Modelo base: https://huggingface.co/dongfangshuo/Dongfangshuo-Qwen4-35B-A3B-NSFW-v1
- Referencia al GGUF origen de la tabla PLE: `Dongfangshuo-Qwen4-35B-A3B-NSFW-v1-Q4_K_M-imatrix.gguf` (mencionado en la model card, sin URL directa disponible)
- Paper, blog o demo adicionales: no disponible

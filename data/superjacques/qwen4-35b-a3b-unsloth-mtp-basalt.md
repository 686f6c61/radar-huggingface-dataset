# superjacques/Qwen4-35B-A3B-Unsloth-MTP-Basalt

## Resumen

Qwen4-35B-A3B-Unsloth-MTP-Basalt es un conjunto de tres paquetes cuantizados en formato Basalt del modelo Qwen4-35B-A3B, un transformer con arquitectura MoE (mixture of experts) de 35.000 millones de parametros totales y 3.000 millones activos por token. El autor, superjacques, parte de los GGUF UD de Unsloth y les injerta el drafter MTP nativo del paquete oficial NVFP4 de Basalt, con el objetivo de habilitar decodificacion especulativa en GPUs de consumo con poca VRAM.

La relevancia de esta ficha radica en que demuestra una tecnica de empaquetado que reduce el peso del modelo a 25,4-30,7 GB (cuantizaciones IQ2_XXS e IQ3_XXS) manteniendo el drafter MTP para acelerar la generacion, y ofrece una variante con un segundo drafter DFlash2 de 5 capas que alcanza 196,9 tok/s de decodificacion con una tasa de aceptacion del 55,9 % en dos RTX 5070 Ti / 5080. Es un ejemplo practico de optimizacion de inferencia para modelos MoE de gran tamano en hardware consumer, con licencia Apache-2.0 y pesos en formato Basalt v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con MTP y hyper-connections |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | Hasta 409.600 tokens verificado en el pack DFlash2; 65.536 y 256.000 en smokes de IQ3_XXS |
| Tipos de cuantizacion | IQ2_XXS, IQ3_XXS (expert gate/up); Q2_0 (expert down); IQ4_NL (tabla Engram/PLE); FP8/BF16 (hyper-connections); BF16 (drafter DFlash2); F16 (proyector de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt v2 (`.basalt`); pesos origen en GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura MoE de 35B parametros totales y 3B activos, lo que permite un coste de inferencia por token equivalente a un modelo denso de 3B. Sobre esa base, el autor aplica una conversion a formato Basalt v2 que reorganiza los tensores en secciones: expert gate/up en IQ2_XXS o IQ3_XXS, expert down en Q2_0, tabla Engram/PLE en IQ4_NL (11,5 GB), hyper-connections en FP8/BF16 y un proyector de vision en F16 (deshabilitado por defecto). El drafter MTP se injerta desde el paquete oficial NVFP4 de Basalt, y la variante DFlash2 anade un drafter adicional BF16 de 5 capas con block 8, target layers 19/23/27/31/35, mask token 248077 y ventana 2048.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La innovacion tecnica destacable es el injerto de drafters para decodificacion especulativa: MTP (multi-token prediction) nativo y DFlash2, seleccionables en el arranque del motor Basalt con `--drafter mtp` o `--drafter dflash2`. El pack DFlash2 fue construido como copia byte a byte del pack IQ2_XXS-MTP con el drafter de RadixArk anadido y 16 entradas meta `blk.40.*` obsoletas eliminadas; las 18 secciones verifican contra la tabla canonica de tensores.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con 3B activos.
- Generacion de codigo: HumanEval base 149/164 (90,9 %) en IQ2_XXS-MTP y 153/164 (93,3 %) en IQ3_XXS-MTP; HumanEval+ 142/164 (86,6 %) y 147/164 (89,6 %) respectivamente.
- Aritmetica basica verificada: 19 x 23 = 437 en smoke test de IQ2_XXS-MTP.
- Capacidades de vision: el proyector F16 (`mmproj-F16.gguf`) esta incluido en el pack pero deshabilitado; verificado funcionando en v0.7.1 con test de paneles rojo/verde/azul e identificacion de imagenes reales.
- Decodificacion especulativa con MTP (multi-token prediction) y, en la variante DFlash2, con un drafter adicional de 5 capas.
- Soporte de contexto largo: hasta 409.600 tokens en el pack DFlash2 con dos slots (`max-running: 2`).
- Soporte de KV cache en int8 y nvfp4 (nvfp4 falla en modo split-GPU).
- No se dispone de informacion sobre tool calling, function calling, agentes o capacidades multilingues especificas.

## Casos de uso

- Generacion de codigo en produccion con GPUs de consumo: el pack IQ3_XXS-MTP mantiene un 93,3 % en HumanEval base y un 89,6 % en HumanEval+, practicamente identico al paquete oficial NVFP4 de referencia (93,3 % y 88,4 %), lo que permite desplegar un modelo de 35B en una unica RTX 5070 Ti o RTX 5080 con 16 GB de VRAM.
- Asistente de programacion local con contexto largo: el pack DFlash2 soporta 409.600 tokens de contexto con dos slots concurrentes, adecuado para analizar repositorios completos o conversaciones multi-turno extensas sin salir de la maquina local.
- Inferencia de bajo consumo en edge o estaciones de trabajo: la cuantizacion IQ2_XXS reduce el peso a 25,4 GB, permitiendo cargar el modelo en configuraciones de dos GPUs consumer con split de capas y KV en int8.
- Procesamiento de imagenes con vision: el proyector F16 incluido en el pack, ejecutado como sidecar `basalt-vision` en una segunda GPU, permite tareas de descripcion de imagenes y clasificacion visual sin cargar un modelo multimodal separado.
- Servicio de chat concurrente con dos slots: la configuracion verificada de dos workers (`max-running: 2`) con 409.600 tokens de contexto y `answer-room: 512` ofrece throughput de 363,06 t/s (2K), 340,51 t/s (4K) y 207,34 t/s (16K) en RTX 5070 Ti.
- Evaluacion comparativa de tecnicas de cuantizacion: los tres packs (IQ2_XXS-MTP, IQ3_XXS-MTP y IQ2_XXS-MTP-DFlash2) permiten medir el impacto de la cuantizacion y del drafter en la calidad (HumanEval) y en la velocidad de decodificacion con el mismo harness de Docker.

## Benchmarks y rendimiento

Calidad en HumanEval (Docker-graded, mismo harness):

| Pack | HumanEval base | HumanEval+ |
|---|---|---|
| Official NVFP4 (referencia) | 153/164 (93,3 %) | 145/164 (88,4 %) |
| IQ3_XXS-MTP | 153/164 (93,3 %) | 147/164 (89,6 %) |
| IQ2_XXS-MTP | 149/164 (90,9 %) | 142/164 (86,6 %) |

Rendimiento de generacion verificado:

| Configuracion | Metrica | Valor |
|---|---|---|
| IQ2_XXS-MTP, split GPUs 0/1, int8 KV, 65.536 contexto, 2 workers, spec=2 | 2K 1 worker | 124,5 tok/s |
| IQ2_XXS-MTP | 2K 2 workers | 84,0 tok/s |
| IQ2_XXS-MTP | 4K 1 worker | 74,6 tok/s |
| IQ2_XXS-MTP | 4K 2 workers | 37,9 tok/s |
| IQ2_XXS-MTP | 16K 1 worker | 36,8 tok/s |
| IQ2_XXS-MTP | 16K 2 workers | 17,0 tok/s |
| IQ2_XXS-MTP-DFlash2, RTX 5070 Ti, 2 workers | 2K / 4K / 16K | 363,06 / 340,51 / 207,34 t/s |
| IQ2_XXS-MTP-DFlash2, RTX 5080, 2 workers | 2K / 4K / 16K | 359,30 / 332,52 / 226,91 t/s |
| IQ2_XXS-MTP-DFlash2, decodificacion de 48 tokens | decode | 196,9 tok/s, aceptacion 55,9 % (34 draft, 19 aceptados) |

Carga del pack DFlash2: 10,5 s en Basalt v0.7.0 con 409.600 tokens de contexto y dos slots.

## Requisitos de hardware

- VRAM estimada: IQ2_XXS-MTP 25,4 GB, IQ3_XXS-MTP 30,7 GB, IQ2_XXS-MTP-DFlash2 26,2 GB de pesos; a ello se suman KV cache (int8 o nvfp4) y el proyector de vision F16 (899.283.200 bytes).
- GPU recomendadas: dos GPUs consumer (RTX 5070 Ti + RTX 5080 verificadas) para el pack DFlash2 con modelo en una tarjeta y vision en la otra; el pack IQ2_XXS-MTP se verifico en split GPUs 0/1.
- Cabe en consumer GPU: si, con dos tarjetas de 16 GB o mas; en una sola tarjeta de 16 GB no cabe el pack completo (25,4-30,7 GB de pesos).
- Opciones de despliegue: motor Basalt v0.7.1 (rama `qwen4-35b` para las secciones MTP injertadas y expert down Q2_0; v0.7.x mainline para DFlash2). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; DFlash2 requiere modo single-card o peer, el modo split lo rechaza; el modo peer resulto mas lento que single-GPU por el fallback de host del peer-kernel de 512 anchos de Qwen4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unsloth-MTP-Basalt (IQ3_XXS) | 35B totales / 3B activos | hasta 256.000 verificado | HumanEval 93,3 % / HumanEval+ 89,6 % | Apache-2.0 | Basalt v2 |
| Qwen4-35B-A3B-Unsloth-MTP-Basalt (IQ2_XXS) | 35B totales / 3B activos | 65.536 verificado | HumanEval 90,9 % / HumanEval+ 86,6 % | Apache-2.0 | Basalt v2 |
| Qwen4-35B-A3B-NVFP4 (oficial) | 35B totales / 3B activos | no disponible | HumanEval 93,3 % / HumanEval+ 88,4 % | Apache-2.0 | Basalt NVFP4 |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | no disponible | Apache-2.0 | GGUF |

## Limitaciones y advertencias

- El KV cache en 4 bits falla en modo split-GPU (issue #1510 de Basalt); en perfiles split hay que usar int8 KV.
- IQ2_XXS fallo en la recuperacion de codigo de referencia en 2K, 4K y 16K, lo que sugiere perdida de fidelidad en tareas de recuperacion con contexto corto y medio.
- DFlash2 requiere modo single-card o peer; el modo split lo rechaza explicitamente.
- El modo peer cargo pero resulto mas lento que single-GPU por el fallback de host del peer-kernel de Qwen4 de 512 anchos.
- La cuantizacion IQ2_XXS reduce la calidad frente a IQ3_XXS y al paquete oficial NVFP4 (HumanEval+ 86,6 % frente a 89,6 % y 88,4 %).
- El proyector de vision viene incluido pero deshabilitado por defecto; requiere un sidecar `basalt-vision` en una segunda GPU.
- Las secciones MTP injertadas y los expert down Q2_0 solo estan verificados en la build de la rama `qwen4-35b` (commit del conversor `4c83d3fe`); el pack DFlash2 se verifico ademas en mainline v0.7.x.
- No se dispone de informacion sobre sesgos conocidos, riesgo de alucinacion ni idiomas soportados.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los donantes deben cumplir sus propias condiciones (todos Apache-2.0 segun la model card).

## Enlaces

- Hugging Face: https://huggingface.co/superjacques/Qwen4-35B-A3B-Unsloth-MTP-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF de origen: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Issue de Basalt sobre KV 4-bit en split-GPU: no disponible (referencia #1510 en la model card)

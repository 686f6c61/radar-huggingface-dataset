# olnnn/Qwen4-35B-A3B-EMEANS

## Resumen

Qwen4-35B-A3B-EMEANS es una familia de cuantizaciones GGUF del modelo Qwen4-35B-A3B (56.380 millones de parametros totales, 3B activos, arquitectura MoE con 256 expertos) publicada por el usuario olnnn. El modelo base lo desarrolla el equipo Qwen de Alibaba, mientras que esta version aporta un esquema de cuantizacion propio denominado E-Means, disenado para conservar la precision del modelo original con una huella en disco reducida y un escalado automatico de VRAM/RAM en GPUs de consumo.

La particularidad principal es que los ficheros GGUF no funcionan con llama.cpp estandar: requieren un motor parcheado (llama.cpp-emeans) con kernels LUT especificos y cache LRU de expertos en GPU. Ademas, el autor publica LAD (Look-Ahead Drafter), un sustituto de 104 MB de la cabeza MTP del modelo que acelera la decodificacion especulativa sin perdida de calidad.

El interes actual radica en que permite ejecutar un MoE de 56B parametros con 3B activos en GPUs de 12 GB y 24 GB con velocidades de decodificacion de 69-77 tok/s, algo poco habitual en modelos de este tamano. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (256 expertos, 3B activos) |
| Parametros totales | 56.378.232.736 (56,38B) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible (los benchmarks usan hasta 32k tokens) |
| Tipos de cuantizacion | E-Means: EM-SMP (Q3/Q4 mixto + Q8 dense), EM-Q4 (4-bit uniforme), EM-Q6 (6-bit uniforme) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (single-file) + safetensors para LAD |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 256 expertos y 3B parametros activos por token. La version EMEANS conserva los 256 expertos intactos y aplica cuantizacion selectiva: capas densas en Q8 y expertos en Q3/Q4 mixto (EM-SMP) o cuantizacion uniforme de 4 y 6 bits (EM-Q4, EM-Q6). No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens ni proceso de alineacion (RLHF/DPO) en la informacion proporcionada.

La innovacion tecnica destacable es el motor llama.cpp-emeans, que implementa kernels LUT para los tipos E-Means y cache LRU automatico de expertos en GPU, permitiendo que modelos que exceden la VRAM disponible mantengan velocidades razonables. A esto se suma LAD, un drafter especulativo de 104 MB que sustituye la cabeza MTP blk.40 del modelo base; como solo reemplaza esa capa y la verificacion especulativa se hace contra los logits exactos del modelo, la aceleracion es matematicamente sin perdida de calidad.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-turno.
- Generacion de codigo: los benchmarks reportados incluyen HumanEval (95,7%), HumanEval+ (90,2%) y MBPP (88,1%) sobre EM-SMP.
- Modo thinking: los benchmarks distinguen velocidades con y sin modo think (por ejemplo 71,32 tok/s con think frente a 69,01 sin el en RX 6700 XT).
- Decodificacion especulativa MTP nativa y acelerada mediante LAD.
- Soporte de contexto largo: pruebas a 32k tokens en codigo y prosa.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en GPU de consumo: con EM-SMP (22,08 GiB) y LAD, un desarrollador con una RX 6700 XT de 12 GB obtiene 69-71 tok/s sobre prompts de 8k tokens, suficiente para autocompletado interactivo y chat de codigo en local.
- Despliegue en servidores con GPU de 24 GB: en una NVIDIA L4, EM-SMP cabe al 100% en VRAM y alcanza 77,46 tok/s de decodificacion y 836 tok/s de prefill, adecuado para APIs internas de generacion con latencia baja.
- Procesamiento de repositorios y documentos largos: el soporte de contexto de 32k tokens (probado a 51,91 tok/s en prosa) permite resumir, revisar o extraer informacion de ficheros extensos en una sola pasada.
- Razonamiento asistido con modo thinking: para tareas de analisis o depuracion compleja, el modelo puede activar el modo think manteniendo velocidades de 71 tok/s en hardware de gama media.
- Investigacion sobre cuantizacion: el esquema E-Means y el motor asociado sirven como banco de pruebas para estudiar el impacto de la cuantizacion mixta en MoE con 256 expertos.
- Evaluacion de decodificacion especulativa: LAD permite medir el impacto de un drafter MTP de 104 MB sobre distintos GGUF (incluidos cuantos estandar de llama.cpp como Unsloth UD-IQ3_S), con incrementos de hasta el 48,2%.
- Prototipado offline y entornos sin conectividad: al ser GGUF single-file y ejecutable con binarios precompilados para Windows/Linux (CUDA, ROCm, CPU), se puede desplegar en estaciones de trabajo aisladas.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre EM-SMP (calidad):

| Benchmark | Resultado |
|---|---|
| WikiText-2 PPL | 7,980 |
| HumanEval | 95,7% |
| HumanEval+ | 90,2% |
| MBPP | 88,1% |

Rendimiento en RX 6700 XT (12 GB, 384 GB/s, prompt de ~8.750 tokens, 256 tokens generados, KV cache q8_0, -c 16384):

| Modelo / motor | Tamano disco | Prefill (pp8k) | Sin MTP | MTP stock | LAD MTP |
|---|---:|---:|---:|---:|---:|
| EM-SMP | 22,08 GiB | 640,8 t/s | 53,92 t/s | 58,23 t/s | 69,01 t/s (71,32 think) |
| EM-Q4 | 25,54 GiB | 572,1 t/s | 47,02 t/s | 48,27 t/s | 67,87 t/s |
| EM-Q6 | 33,23 GiB | 429,6-481,2 t/s | 31,72 t/s | 40,98 t/s | 48,65 t/s |
| Unsloth UD-IQ3_S | 28,60 GB | 214,4 t/s | 20,27 t/s | 25,68 t/s | 30,04 t/s |

Rendimiento en NVIDIA L4 (24 GB, 300 GB/s):

| Modelo / motor | Tamano disco | VRAM | Prefill (pp8k) | Sin MTP | MTP stock | LAD MTP |
|---|---:|---:|---:|---:|---:|---:|
| EM-SMP | 22,08 GiB | 100% | 828,6-836,4 t/s | 45,53 t/s | 62,13 t/s | 77,46 t/s |
| EM-Q4 | 25,54 GiB | 87,4% | 297,0 t/s | 41,31 t/s | 41,01 t/s | 46,87 t/s |
| EM-Q6 | 33,23 GiB | 59,4% | 215,7 t/s | 34,60 t/s | 36,26 t/s | 38,58 t/s |
| Unsloth UD-IQ3_S | 28,60 GB | --cpu-moe | 164,4 t/s | 18,07 t/s | 18,21 t/s | 18,71 t/s |

Contexto largo en RX 6700 XT con LAD v5.1: 56,84 tok/s a 32k en codigo y 51,91 tok/s a 32k en prosa.

## Requisitos de hardware

- VRAM estimada: EM-SMP requiere 22,08 GiB (cabe al 100% en 24 GB); EM-Q4 requiere 25,54 GiB; EM-Q6 requiere 33,23 GiB.
- GPU de 12 GB: RX 6700 XT funciona con EM-SMP + LAD usando cache de expertos en disco/NVMe (8k_code sobre NVMe), con 69-71 tok/s.
- GPU de 24 GB: NVIDIA L4 ejecuta EM-SMP al 100% en VRAM con 77,46 tok/s. Se recomienda EM-SMP sobre EM-Q4/EM-Q6 en este rango.
- GPU de 32-48 GB o superior: necesarias para EM-Q4 y EM-Q6 sin spill de expertos por PCIe.
- Despliegue: obligatorio llama.cpp-emeans (binarios precompilados para Windows/Linux en CUDA, ROCm y CPU, version v0.5.2-emeans). No funciona con llama.cpp estandar.
- Latencia y throughput: prefill de 640,8 t/s (RX 6700 XT) y 828,6-836,4 t/s (L4) con EM-SMP; decodificacion de 69,01-77,46 t/s con LAD.
- Almacenamiento: los benchmarks con 12 GB usan NVMe (8k_code) para el cache de expertos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EMEANS (EM-SMP) | 56,38B totales / 3B activos | hasta 32k probado | Apache 2.0 | GGUF + motor propio | 69-77 t/s con LAD en 12-24 GB |
| Unsloth UD-IQ3_S (Qwen4-35B-A3B) | 56,38B / 3B activos | no disponible | Apache 2.0 | GGUF estandar llama.cpp | 20,27-30,04 t/s en 12 GB; 18,07-18,71 t/s en L4 |
| Strata Balanced (Q4-Lite 0.1.75.1) | 56,38B / 3B activos | no disponible | no disponible | no GGUF (motor propio) | 32,30-54,79 t/s sin MTP; 240,4-1.635,5 t/s prefill |

## Limitaciones y advertencias

- Requiere un motor parcheado (llama.cpp-emeans): los GGUF E-Means no se ejecutan en llama.cpp estandar, lo que limita la portabilidad y anade dependencia de un fork mantenido por un unico autor.
- EM-Q4 y EM-Q6 exceden 24 GB de VRAM y provocan spill de expertos por PCIe en GPUs de ese rango, con caidas notables de rendimiento.
- El modelo base es de diciembre de 2026; la informacion disponible no detalla sesgos, composicion del dataset ni proceso de alineacion, por lo que no se pueden evaluar riesgos de sesgo con rigor.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de factualidad en la informacion disponible.
- Idiomas soportados no documentados: no se garantiza un rendimiento multilingue equilibrado.
- La licencia Apache 2.0 del modelo base y de esta cuantizacion permite uso comercial, pero el motor llama.cpp-emeans y LAD deben verificarse por separado en cuanto a sus propias licencias.
- Las cifras de rendimiento proceden del autor y de un conjunto limitado de hardware (RX 6700 XT y NVIDIA L4); no hay validacion independiente.
- El repositorio ocupa 175,9 GB, lo que exige espacio de almacenamiento considerable aunque se descargue un solo fichero.

## Enlaces

- Hugging Face: https://huggingface.co/olnnn/Qwen4-35B-A3B-EMEANS
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor llama.cpp-emeans (release v0.5.2-emeans): https://github.com/olsn-bit/llama.cpp-emeans/releases/tag/v0.5.2-emeans
- LAD safetensors: https://huggingface.co/olnnn/Qwen4-35B-A3B-EMEANS/resolve/main/LAD/Qwen4-35B-A3B-LAD-v5.1.safetensors
- Script de parcheo LAD: https://huggingface.co/olnnn/Qwen4-35B-A3B-EMEANS/resolve/main/LAD/patch_lad.py

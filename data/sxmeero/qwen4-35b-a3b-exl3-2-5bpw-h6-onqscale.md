# sxmeero/Qwen4-35B-A3B-EXL3-2.5bpw-h6-OnQScale

## Resumen

Qwen4-35B-A3B-EXL3-2.5bpw-h6-OnQScale es una cuantización EXL3 de 2,5 bits por peso del modelo Qwen/Qwen4-35B-A3B, un transformer MoE de 40 capas con arquitectura híbrida GDN + QSA (atención lineal Gated DeltaNet combinada con QSA), 256 expertos enrutados por capa y un sidecar PLE (n-gram) de Layer-2. La ha publicado el usuario sxmeero usando su pipeline abierto `hybrid-ptq` (licencia MIT), con cuantización post-entrenamiento híbrida: PTQ global con calibración por Hessianos (64x2.048 teacher-forced) y una fase de recuperación `OnQ-Scale` que ajusta solo parámetros densos y escalas con los expertos enrutados congelados.

El objetivo es hacer caber un MoE de 35B totales y 3B activos en una única GPU de 24 GB (L4/A10/RTX 4090), con pesos residentes en GPU de 11,80 GB y el sidecar PLE de 8 bits (20,80 GB) en NVMe o RAM del host, fuera de la VRAM. No requiere kernels personalizados ni forks: carga directamente en ExLlamaV3 estándar v1.7.6 o superior.

Es relevante porque demuestra que es viable cuantizar a 2,5 bpw un MoE híbrido moderno con decodificación tipo GDN y PLE sin degradar la perplejidad de forma apreciable (ratio frente a referencia BF16 de 1,0036 en PPL held-out) y manteniendo 86,86 % de acuerdo Top-1 con la referencia, con licencia Apache 2.0 y sin dependencias propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 40 capas, 3:1 GDN (Gated DeltaNet) + QSA, 256 expertos enrutados por capa, sidecar PLE n-gram en Layer-2 |
| Parametros totales | 35B (denominacion del modelo base); recuento verificado no disponible |
| Parametros activos | 3B (denominacion A3B del modelo base); recuento verificado no disponible |
| Longitud de contexto | No indicada de forma explicita en la model card; las pruebas cubren prefill de 4K a 32K y 16K/32K con KV4 |
| Tipos de cuantizacion | EXL3 2,5 bpw promedio en el trunk (2,5004 bpw; 2,7334 bpw excluyendo embeddings); histograma: 2,0 bpw (517 tensores), 2,5 bpw (30.069), 3,0 bpw (244), 4,0 bpw (142), 6,0 bpw (11); `lm_head` y `qsa_indexer` a 6,0 bpw; `attn_kv`, expertos compartidos y `ple_proj` a 4,0 bpw; routers, hiperconexiones y normas en FP16; `A_log`/`dt_bias` en FP32; sidecar PLE a 8 bits; MTP opcional a 5 bits; vision opcional a 6 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, 128.810 tensores), biblioteca exllamav3, pipeline image-text-to-text |
| Tamano del repositorio | 34,83 GB (32,44 GiB); pesos safetensors 34,73 GB excluyendo tokenizer y config (~0,10 GB) |
| Huella en GPU | 11,7977 GB (10,9874 GiB) de pesos residentes |
| Huella en disco/RAM | Sidecar PLE de 20.8005 GB en NVMe (modo streaming) o RAM del host; `embed_tokens` BF16 de 1,0171 GB en RAM del host |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE híbrida de 40 capas con una proporcion 3:1 entre capas GDN (Gated DeltaNet, atencion/estado lineal con transiciones de estado en FP32) y capas QSA. Cada capa dispone de 256 expertos enrutados ademas de expertos compartidos (`moe_shared`), routers e hiperconexiones. Incorpora un sidecar PLE (n-gram) en Layer-2, que actua como memoria de n-gramas externa al trunk. La cuantizacion conserva las 30 capas GDN en FP32 para los parametros de estado (`A_log`, `dt_bias`) y no introduce kernels nuevos: `custom_keys=[]`, compatible con ExLlamaV3 v1.7.6 sin modificaciones.

El proceso de cuantizacion se divide en dos fases. La fase 1 (PTQ) aplica una asignacion global de bits con calibracion por Hessianos teacher-forced (64x2.048) y presupuesto de VRAM. La fase 2 (`OnQ-Scale`, step80 con alpha=0,75) entrena 1.489.664 parametros `.suh`/`.svh` y 699.648 parametros de norma en el trunk denso, expertos compartidos, proyecciones PLE, `lm_head` y normas, manteniendo congelados los 30.720 lineales de expertos enrutados para no exceder 24 GB de VRAM (pico de 18,82 GB). La paridad de forward frente a EXL3 estandar es top1=0,9844 y MAE de log-probabilidades top1=0,0170. No se ha publicado informacion sobre los datos de entrenamiento originales del modelo base (tokens, composicion, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional y multimodal (pipeline image-text-to-text; vision opcional cuantizada a 6 bits).
- Razonamiento de multiples pasos y resolucion de problemas tipo GSM y Python, segun las evaluaciones `cap50` (24 problemas GSM y 16 de Python resueltos) y `micro20` (18/20).
- Generacion de codigo con baja perplejidad en dominio codigo (Code PPL16 de 2,2953).
- Modo de decodificacion especulativa via MTP opcional (5 bits, 0,56 GB).
- Soporte de agentes y tareas "agentic" evaluadas en la puerta de 5 dominios.
- Contexto largo con cache KV cuantizada (KV4/KV8) probada hasta 32K.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en una unica GPU de consumo de 16-24 GB: el modelo cabe con pesos residentes de ~11 GB y el sidecar PLE en NVMe o RAM, lo que permite servir un MoE de 35B en una RTX 4090, L4 o A10 sin infraestructura multi-GPU.
- Asistente conversacional multi-turno en produccion: con soporte de contexto hasta 32K y KV4/KV8, se puede mantener el historial de conversacion de un usuario en una sesion larga sin reentrenar ni recortar turnos.
- Generacion de codigo asistida por IDE: la cuantizacion mantiene Code PPL16 en 2,2953 frente a 6,4189 en texto general, lo que permite autocompletado y generacion de funciones en local con una GPU de 16 GB.
- Resolucion de problemas matematicos y de razonamiento: los resultados en `cap50` (24/24 en GSM dentro de la muestra) y `micro20` (18/20) lo hacen adecuado para tutoria o evaluacion automatica de ejercicios.
- Procesamiento de documentos extensos con contexto largo: la ventana de hasta 32K y el sidecar PLE permiten resumir o extraer informacion de informes y expedientes de varias decenas de paginas en una sola pasada.
- Analisis de imagenes y texto combinados: el pipeline image-text-to-text con vision opcional a 6 bits permite clasificacion de imagenes, extraccion de datos de capturas o descripcion de graficos en aplicaciones de facturacion o documentales.
- Evaluacion de agentes en local: la naturaleza híbrida GDN reduce el coste de memoria de la cache KV y el MTP especulativo acelera la decodificacion, lo que encaja en loop de agentes con muchas llamadas cortas.

## Benchmarks y rendimiento

Mediciones en L4 24 GB con ExLlamaV3 v1.7.6 estandar y estado GDN en FP32. Prefill frio y decodificacion sobre 3.580 tokens de prompt y 512 tokens de decodificacion. KLD held-out sobre 16 documentos disjuntos (7.152 posiciones, 512 tokens por slice, `score_from=64`).

| Metrica | Stage 1 (P1) | P1 + OnQ-Scale (esta release) | Delta |
|---|---|---|---|
| WT2 PPL16 (menor es mejor) | 6,5079 | 6,4189 | -1,37 % |
| Code PPL16 (menor es mejor) | 2,3008 | 2,2953 | -0,24 % |
| `micro20` strict (mayor es mejor) | 17/20 (10/10 orig10) | 18/20 | +1 |
| `cap50` (mayor es mejor) | 39/50 (23 GSM, 16 Py) | 40/50 (24 GSM, 16 Py) | +1 |
| `cap50` tiempo / `out_tokens` (min/media/max) | 193,3 s · 2/50,0/183 | 195,4 s · 2/53,2/195 | +2,1 s |
| KLD held-out, media (menor es mejor) | 0,145020 | 0,145050 | +0,02 % |
| KLD held-out, p99.9 (menor es mejor) | 4,4923 | 4,3261 | -3,70 % |
| Top-1 agreement held-out (mayor es mejor) | 86,83 % | 86,86 % | +0,03 pp |
| Ratio PPL candidato/referencia BF16 (menor es mejor) | 1,0119 (4,5746/4,5209) | 1,0036 (4,5372/4,5209) | mejora |
| Decode L4, KV8 / KV4 / FP16, ngram en RAM | 18,57 / 17,24 / 15,47 tok/s | 16,68 / 16,02 / 16,34 tok/s | medido |
| Prefill frio L4, KV8 / KV4 / FP16, ngram en RAM | 503,5 / 694,5 / 961,9 tok/s | 1.264,8 / 1.362,9 / 1.373,7 tok/s | medido |
| Decode L4, KV8 / KV4 / FP16, ngram en disco | 16,08 / 16,28 / 16,22 tok/s | 16,12 / 16,16 / 16,31 tok/s | medido |
| Prefill frio L4, KV8 / KV4 / FP16, ngram en disco | 1.366,6 / 1.354,5 / 1.344,7 tok/s | 1.337,5 / 1.364,2 / 1.329,5 tok/s | medido |

Nota de la model card: la repeticion de medidas tras subir el checkpoint a Hugging Face dio WT2 6,4194, Code 2,2944, KLD held-out 0,144956 (p99.9 4,32611, Top-1 86,90 %, ratio PPL 1,0041); `micro20` 18/20 y `cap50` 40/50 coinciden. En la puerta de 5 dominios (25 segmentos, 30.370 tokens) la media agrupada mejoro -0,75 % (0,13189 -> 0,13090) y p99.9 -3,29 % (5,2434 -> 5,0707), con 4 de 5 dominios mejorando (`agentic`, `code`, `math`, `prose`) y `chat_multi` empeorando +0,41 %.

## Requisitos de hardware

- VRAM residente: 10,9874 GiB de pesos en GPU (11,7977 GB). En reposo, `nvidia-smi` marca 11,54-11,57 GiB.
- Pico de VRAM: 12,20-12,24 GiB tras prefill de 4K mas 128 tok de decode con KV4/KV8; 12,26-12,40 GiB con 16K/32K y KV4; 12,61 GiB con concurrencia de batch de 4. Esto desborda una tarjeta de 12 GB a 8K con todo en GPU, por lo que se recomienda GPU de 16 GB o mas.
- RAM del host: 3,34 GiB de pico `VmHWM` en modo streaming de n-gramas por disco (`EXL3_NGRAM_STREAM=1`), frente a 22,70 GiB en modo RAM (`EXL3_NGRAM_STREAM=0`). El `embed_tokens` BF16 de 1,0171 GB reside en RAM.
- Almacenamiento: 34,73 GB de safetensors; el sidecar PLE ocupa 20,8005 GB en NVMe o RAM.
- GPU recomendadas: L4 24 GB (medida referenciada), A10 24 GB, RTX 4090 24 GB; funcionamiento posible en 16 GB con PLE en streaming por disco.
- Opciones de despliegue: ExLlamaV3 v1.7.6 o superior (unico backend soportado; sin kernels personalizados). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido en L4 24 GB: decodificacion de 16,02-18,57 tok/s segun KV y modo; prefill frio de 503,5-1.373,7 tok/s en RAM y 1.329,5-1.366,6 tok/s en disco.
- Flags de carga relevantes: `-eb 16`, `-ngb 8`, `-mb 5` (MTP), `-vb 6` (vision), variable `EXL3_NGRAM_STREAM`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-2.5bpw-h6-OnQScale | 35B totales / 3B activos | Hasta 32K probado con KV4 | WT2 PPL16 6,4189; ratio PPL 1,0036 frente a BF16 | Apache 2.0 | Hugging Face, exllamav3 |
| Qwen/Qwen4-35B-A3B (original FP16/BF16) | 35B totales / 3B activos | No disponible en la info | Referencia: ratio PPL 1,0 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B Stage 1 (P1, sin OnQ-Scale) | 35B totales / 3B activos | No disponible | WT2 PPL16 6,5079; ratio PPL 1,0119 | Apache 2.0 | Release previa del mismo autor |

No se dispone de datos de terceros en la informacion proporcionada para comparar con otros modelos del mismo tamano o categoria.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bpw introduce perdida frente al modelo original: el ratio PPL candidato/referencia es 1,0036 y el acuerdo Top-1 es 86,86 %, lo que supone aproximadamente un 13 % de discrepancias en el token predicho frente a la referencia.
- La fase OnQ-Scale congela los 30.720 lineales de expertos enrutados: la recuperacion solo afecta a capas densas, expertos compartidos, PLE, `lm_head` y normas.
- En la puerta de 5 dominios, `chat_multi` empeora +0,41 %; aunque dentro de la tolerancia del 2 %, indica dependencia del dominio.
- El pico de VRAM de 12,6 GiB con batch concurrente impide ejecutar a 8K completos en GPUs de 12 GB.
- En modo streaming de n-gramas por disco se necesita un NVMe; la latencia de decodificacion queda en torno a 16 tok/s en L4 y puede degradar con I/O lento.
- Riesgo de alucinacion no cuantificado especificamente en la model card; aplican los riesgos del modelo base, no detallados.
- No se han publicado datos sobre idiomas soportados ni sobre sesgos del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero se deben mantener los archivos `LICENSE` y `NOTICE` incluidos y las atribuciones del tokenizer/processing upstream.
- La model card advierte que el recuento de parametros no esta verificado y no permite inferir tamano de pesos ni VRAM a partir de el; las cifras de VRAM de esta ficha son las medidas por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/sxmeero/Qwen4-35B-A3B-EXL3-2.5bpw-h6-OnQScale
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pipeline de cuantizacion `hybrid-ptq`: https://github.com/sxmeero/hybrid-ptq
- Papers referenciados en los tags (identificadores arXiv): 2610.29378, 2505.16297, 2608.20953, 2402.04396, 2406.11235, 2605.18475, 2610.09183, 2412.06464, 2609.04098, 2609.38166, 2612.29580, 2611.38968. No se proporcionan URLs completas en la informacion disponible.

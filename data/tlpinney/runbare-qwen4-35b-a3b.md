# tlpinney/runbare-qwen4-35b-a3b

## Resumen

runbare-qwen4-35b-a3b es un empaquetado optimizado del modelo Qwen4-35B-A3B de Alibaba Qwen, distribuido por el desarrollador independiente tlpinney bajo el formato propietario "runbare" (motor `bare`/`bared`) en lugar de los habituales GGUF o safetensors. El paquete incluye una cuantizacion EXL3 de 2,65 bits por peso (`2.65bpw_h4_ng8`) con un binario unico alineado a paginas de 16 KB, pensado para ejecucion bare-metal sobre Apple Silicon (Metal) y GPUs NVIDIA (CUDA sm_89 y sm_121).

El modelo base es un MoE hibrido de 57B parametros totales: 35B en el cuerpo transformer (30 capas Gated DeltaNet y 10 capas QSA de atencion dispersa), 20,5B en una tabla n-gram PLE de capa 1 y 2B en un drafter MTP nativo, con unos 3B parametros activos por token. La arquitectura declara soporte de contexto de hasta 1M tokens mediante atencion dispersa QSA con indice comprimido por bloques de 4.

Su relevancia practica esta en la ingenieria de despliegue: consigue ejecutar un modelo de 57B en Macs de 24 GB de RAM unificada mapeando solo 11,76 GiB en memoria y transmitiendo la tabla PLE de 19,4 GiB directamente desde NVMe, ademas de ofrecer decodificacion especulativa MTP con tasas de aceptacion del 64-97% segun plataforma. El repositorio ocupa 33,4 GB y se publica con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE: 30 capas Gated DeltaNet (GDN) con compuerta sigmoide + 10 capas QSA de atencion completa dispersa; tabla PLE n-gram de capa 1; drafter MTP de 1 capa |
| Parametros totales | 57B (35B cuerpo MoE + 20,5B tabla PLE + 2B drafter MTP) |
| Parametros activos | ~3B por token |
| Longitud de contexto | Arquitectura de 1M tokens; verificado con recuperacion exacta de aguja (needle) a 4.392 tokens y prefill QSA disperso a 8.192 tokens |
| Tipos de cuantizacion | EXL3 `2.65bpw_h4_ng8` (trellis `mul1`, rango 2,0-6,0 bpw); routers MoE y Hyper-Connections en Q8_0 simetrico; variante `2.17bpw` (9,82 GiB) para Macs de 16 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Binario propietario `QW4M3V1` (zero-copy, `MAP_SHARED`, sin GGUF); libreria `runbare` |

## Arquitectura y entrenamiento

El cuerpo del modelo combina atencion lineal y atencion completa: 30 capas de Gated DeltaNet con compuerta sigmoide, que mantienen estado recurrente y evitan el coste cuadratico, alternadas en proporcion 3:1 con 10 capas QSA (Qwen Sparse Attention) con indexador disperso de K comprimido por bloques de 4 y presupuesto de 2.048 tokens, con seleccion top-512 mediante radix sort IEEE-754 de tres pasadas. Esta hibridacion es la que sostiene la ventana de 1M tokens declarada. Ademas del cuerpo, el modelo incorpora una tabla PLE (probablemente "Parallel Lookup Embedding") de capa 1 con 20,5B parametros que actua como memoria n-gram, y un drafter MTP nativo de una capa que comparte arquitectura QSA+MoE con el modelo principal.

El empaquetado de tlpinney no reentrena el modelo: parte de la cuantizacion EXL3 de turboderp (`turboderp/Qwen4-35B-A3B-exl3`) y la reorganiza en un unico binario `QW4M3V1` alineado a paginas de 16 KB, con mapeo `MAP_SHARED` zero-copy y lectura paralela con `pread()` de la tabla PLE desde NVMe. La innovacion tecnica principal es el motor `runbare`: decodificacion con CUDA Graph y Split-K determinista, MoE con deduplicacion de expertos WS4 (dispatch fusionado gate+up a B=1), prefill MoE con CSR agrupado por experto y WMMA 16x128 en Tensor Cores, decodificacion especulativa MTP con rejection sampling sin perdida tanto en greedy como estocastica, y servidor HTTP/SSE compatible con OpenAI. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni las fases de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo "thinking" separado: las etiquetas think se extraen a `reasoning_content` en la API.
- Generacion de codigo verificada en pruebas unitarias (3/3 en el shootout de `mst`, `lru` y `expr`).
- Tool calling nativo: traduccion de XML `<tool_call>` interno a JSON `tool_calls` en formato OpenAI.
- Decodificacion especulativa MTP integrada (greedy y estocastica con `temp`, `top_p`, `top_k`, `presence_penalty`).
- Recuperacion en contexto largo mediante atencion dispersa QSA con presupuesto configurable (`--force-sparse` verificado bit-exacto).
- Servidor HTTP/SSE compatible con OpenAI integrado en el binario, sin dependencias externas.
- Capacidades multilingues: no disponible (la model card no detalla idiomas).
- Vision y audio: no disponible; no se mencionan en la informacion.

## Casos de uso

- Asistente de codigo en Mac de 24 GB: el modelo cabe en 11,76 GiB de RAM mapeada y genera codigo con tool calling y modo thinking a 25-28 tok/s, suficiente para autocompletado interactivo y generacion de funciones completas en un portatil Apple M3.
- Agente con contexto largo en estacion de trabajo NVIDIA L4: con 11,85 GiB de VRAM, prefill de 900 tok/s a 512 tokens y recuperacion exacta de agujas a 4.375 tokens, sirve para analisis de documentos extensos y RAG con ventanas de varios miles de tokens.
- Servidor de inferencia en DGX Spark GB10: a 120,86 tok/s con `--draft-k 3` y 87-97% de aceptacion MTP, es viable como backend OpenAI para equipos pequenos que necesiten baja latencia sin GPUs de centro de datos.
- Extraccion estructurada y function calling: la traduccion nativa de `<tool_call>` a JSON de OpenAI permite integrarlo en pipelines existentes de agentes sin adaptadores.
- Procesamiento por lotes con contexto de 8K tokens: prefill de 827,6 tok/s en GB10 y 743,4 tok/s en L4 con QSA disperso permiten clasificar o resumir documentos largos en produccion.
- Analisis de repositorios y recuperacion de passcodes: la recuperacion exacta verificada a 4.392 tokens lo hace apto para tareas de localizacion de informacion en logs, codigo o documentacion tecnica.
- Despliegue en Macs de 16 GB: la variante `2.17bpw` de 9,82 GiB permite ejecutar el modelo en portatiles de gama de entrada con memoria unificada limitada.

## Benchmarks y rendimiento

Datos medidos por el autor. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

Rendimiento en Apple M3 MacBook Air 24 GB (EXL3 2.65bpw):

| Modo | RAM mapeada | Decode (tok/s) | Aceptacion MTP | tau (tok/paso) | PLE NVMe (ms/tok) |
|---|---:|---:|---:|---:|---:|
| Greedy simple (`--draft-k 0`) | 11,76 GiB | 19,05 | - | 1,00 | 0,08 |
| MTP greedy (`--draft-k 2`, temp=0) | 11,76 GiB | 25,84 | 64,0% | 2,27 | 0,08 |
| MTP estocastico (`--draft-k 2`, temp=0,6) | 11,76 GiB | 28,54 | 78,4% | 2,57 | 0,08 |

Shootout de codigo Python en M3 24 GB (greedy, sin thinking):

| Modelo | Tests pasados | Decode medio (tok/s) | Tiempo total |
|---|---:|---:|---:|
| Qwen4-35B-A3B EXL3 2.65bpw (`--draft-k 2`) | 3/3 | 25,9 | 90,6 s |
| Qwen3.8-27B EXL3 2.50bpw (`--draft-k 3`) | 3/3 | 8,8 | 184,3 s |

Rendimiento en NVIDIA L4 24 GiB (sm_89, 300 GB/s, 11,85 GiB VRAM):

| Modo | Decode (tok/s) | Aceptacion MTP | tau | Prefill (tok/s) |
|---|---:|---:|---:|---:|
| Greedy simple (CUDA Graph + Split-K) | 57,17 (16,90 ms GPU) | - | 1,00 | 900,4 (512 tok) / 799,8 (2048 tok) |
| MTP greedy (`--draft-k 2`, temp=0) | 71,66 | 66,9% | 2,33 | 743,4 (4096 tok, QSA) |
| MTP estocastico (`--draft-k 2`, temp=0,6) | 69,44 | 65,2% | 2,29 | 341,2 (26 tok) |
| Aguja QSA dispersa 4.375 tok | 32,92 | 25,0% | 1,38 | Passcode exacto |

Rendimiento en NVIDIA DGX Spark GB10 128 GiB (sm_121, 273 GB/s):

| Modo | Decode (tok/s) | Aceptacion MTP | Prefill (tok/s) |
|---|---:|---:|---:|
| Greedy simple (`--draft-k 0`) | 57,86 (65,10 sin PLE) | - | 1.033,1 (512 tok) / 883,3 (2048 tok) |
| MTP greedy (`--draft-k 2`, temp=0) | 109,67 | 87,1% | 827,6 (8192 tok, QSA) |
| MTP greedy (`--draft-k 3`, temp=0) | 120,86 | 76,7% | - |
| Contexto 2,5K con MTP (`--draft-k 2` / `3`) | 105,12 / 125,34 | 97,7% / 96,0% | 851,9 (2500 tok) |

## Requisitos de hardware

- VRAM/RAM para inferencia: 11,76 GiB en Apple Silicon (mas 19,4 GiB de tabla PLE en NVMe), 11,85 GiB de VRAM en NVIDIA L4, 11,40 GiB en memoria unificada en DGX Spark GB10. La variante de 16 GB requiere 9,82 GiB.
- GPU recomendadas: NVIDIA L4 24 GiB (sm_89), NVIDIA DGX Spark GB10 128 GiB (sm_121 Grace Blackwell); Apple Silicon M-series con 24 GB o mas de memoria unificada (M3 verificado).
- Cabe en GPU consumer: no hay datos de RTX 4090 u otras consumer; el soporte documentado cubre L4, GB10 y Apple Silicon. Cabe en Macs de 24 GB y, con la variante de 2,17 bpw, en Macs de 16 GB.
- Opciones de despliegue: exclusivamente el motor propietario `runbare` (`bare`/`bared`) con binario unico para Metal y CUDA; no hay soporte GGUF, por lo que no es compatible con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: 19-28 tok/s en M3, 57-72 tok/s en L4, 58-126 tok/s en GB10; prefill de 800-1.033 tok/s a 512-2.048 tokens; carga en caliente de 2,45-3,67 s; coste de PLE en NVMe de 0,08 ms/token en M3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Decode (M3 24 GB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| runbare-qwen4-35b-a3b (este) | 57B totales, ~3B activos | 1M (arquitectura) | 25,9 tok/s (MTP) | Apache 2.0 | Hugging Face, motor runbare |
| Qwen3.8-27B EXL3 2.50bpw | 27B | no disponible | 8,8 tok/s | no disponible en la informacion | Hugging Face (via runbare) |
| Qwen/Qwen4-35B-A3B (base) | 57B totales, ~3B activos | 1M (arquitectura) | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a los datos aportados por el autor; no se dispone de resultados de modelos de otros fabricantes en la misma categoria para esta ficha.

## Limitaciones y advertencias

- El formato de pesos es propietario (`QW4M3V1`) y solo funciona con el motor `runbare`; no es portable a llama.cpp, Ollama, vLLM, TGI ni transformers.
- La tabla PLE de 19,4 GiB se transmite desde NVMe en cada token: en discos lentos o en contenedores sin acceso directo al dispositivo el rendimiento caera drasticamente.
- La cuantizacion a 2,65 bpw (y mas aun la de 2,17 bpw) degrada la calidad frente a los pesos originales; no se han publicado evaluaciones de calidad (perplejidad, MMLU) que cuantifiquen esa perdida.
- El modelo base es una version Qwen4 de fecha posterior a diciembre de 2026; no hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad.
- Riesgo de alucinacion no evaluado: no se han publicado tasas de fidelidad ni pruebas de robustez.
- Idiomas soportados no documentados; no se puede asumir un rendimiento multilingue equivalente al del modelo base.
- El autor reporta 0 descargas y 0 likes, y el repositorio se creo el 8 de diciembre de 2026: no hay validacion independiente de los benchmarks, que son mediciones locales del propio autor.
- La licencia Apache 2.0 se hereda del modelo base y de la cuantizacion EXL3, pero el binario y el motor `runbare` pueden tener condiciones propias no detalladas en la model card.
- El soporte de hardware esta limitado a Metal en Apple Silicon y CUDA sm_89/sm_121; no hay soporte documentado para GPUs consumer, ROCm ni CPU.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tlpinney/runbare-qwen4-35b-a3b
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion EXL3 de referencia: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3
- Motor runbare: https://runbare.dev

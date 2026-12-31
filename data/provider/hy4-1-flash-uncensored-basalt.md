# Provider/Hy4.1-flash-Uncensored-Basalt

## Resumen

Hy4.1-flash-Uncensored-Basalt es una version "abliterated" (sin mecanismos de rechazo) del modelo MoE multimodal tencent/Hy4.1-flash, publicada por el usuario Provider en Hugging Face. El modelo base combina 220B parametros totales con aproximadamente 12B activos por token, emplea atencion MLA, Hyper-Connections de 4 flujos, una tabla Engram de 64B y una ventana de contexto de 1M tokens, con vision nativa. Esta variante elimina las direcciones de rechazo en capas concretas sin modificar los 512 expertos enrutados por capa ni la tabla Engram.

La relevancia de esta publicacion reside en dos factores. Primero, aplica una tecnica de abliteracion quirurgica en BF16 que preserva capacidades de razonamiento, codigo y tool calling, y se distribuye en formato Basalt (NVFP4) con un drafter especulativo DFly2.1 incluido, lo que permite ejecutar un modelo de 220B en GPU de consumo (16 GB) con descarga de expertos desde RAM/NVMe. Segundo, el repositorio acumula 63.565 descargas desde su creacion el 24 de diciembre de 2026, lo que indica interes inmediato en despliegues de gran tamano con requisitos de censura reducidos. La licencia es tencent-hy-license, lo que introduce restricciones comerciales que deben revisarse antes de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) multimodal con MLA, 4-stream Hyper-Connections y tabla Engram de 64B |
| Parametros totales | 220B |
| Parametros activos | ~12B por token (512 expertos enrutados por capa) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | NVFP4 (formato Basalt); sibling GGUF en MXFP4_MOE; variantes Q6_K-Q5_K mencionadas en benchmarks |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (license: other) |
| Formato de pesos | Basalt (single-file), NVFP4; GGUF disponible en repositorio hermano |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4.1-flash es un MoE de 220B parametros totales y ~12B activos, con 512 expertos enrutados por capa que convergen en la corriente residual de 3072 dimensiones mediante una proyeccion densa (`ffn_routed_up.weight`). Incorpora atencion MLA, Hyper-Connections de cuatro flujos, una tabla Engram de 64B (almacenada en E4M3, ~59.01 GiB) y vision nativa, con 42 capas segun los indices `l_out-0` a `l_out-41` citados en la model card.

El proceso de abliteracion descrito se realizo en BF16 sin tocar los expertos enrutados ni la tabla Engram. Se extrajeron estados residuales del ultimo token en 64x64 pares de prompts emparejados mediante `llama.cpp` CUDA `cb_eval`, identificando la separacion maxima de rechazo en la capa 30 (SNR = 13,48), mientras las capas 0-15 permanecian con SNR < 3,0 y coseno > 0,998. Las direcciones de rechazo se ortonormalizaron respecto a la media de activaciones benignas (biprojection) y se aplico una proyeccion rango-1 que preserva normas columna a columna en las capas 16-39, afectando a 72 tensores BF16 densos (`attn_output`, `ffn_down_shexp`, `ffn_routed_up`) con un cambio relativo maximo de Frobenius del 2,47%. Los 512 expertos por capa (~100 GB en BF16), la tabla Engram y las capas 0-15 y 40-41 quedaron bit a bit intactos. El repositorio incluye scripts reproducibles (`scripts/extract_hy41_refusal_dirs.py`, `scripts/abliterate_hy41_bf16.py`) y los vectores extraidos (`hy41_refusal_dirs.npz`). No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto, razonamiento matematico (verificado con combinatoria, `\binom{9}{4} = 126`), codigo algoritmico (implementacion de LRU Cache con verificacion de tests unitarios).
- Razonamiento en modo think: la model card no menciona etiquetas think; el comportamiento se documenta mediante benchmarks con temperatura 0,0.
- Tool calling y function calling en paralelo: llamada simultanea a 2 herramientas en un turno con esquemas JSON compatibles con OpenAI.
- Soporte multilingue: no disponible (idiomas no especificados).
- Vision nativa (el modelo base incluye capacidad multimodal nativa).
- Generacion de ficcion creativa, narrativa de RPG oscuro, satira y educacion tecnica/en seguridad defensiva con reduccion de rechazos falsos positivos.
- Decodificacion especulativa integrada mediante drafter DFly2.1 (0,56 GiB) para acelerar la generacion.
- Multi-step reasoning y uso como agente: no documentado explicitamente, aunque el soporte de tool calling paralelo es compatible.

## Casos de uso

- Generacion de codigo en produccion: integrable en pipelines de CI/CD y asistentes de programacion gracias al tool calling con esquemas JSON OpenAI y a la verificacion de codigo algoritmico ejecutado con tests.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto de hasta 1M tokens, util para historicos largos de interaccion sin truncamiento.
- Narracion de RPG de mesa y ficcion interactiva: la abliteracion reduce rechazos en contenido oscuro o dramatico sin degradar la prosa, con decodificacion a ~26-115 tok/s segun hardware.
- Razonamiento matematico asistido: resolucion de problemas combinatorios y algebraicos con salida verificable, adecuado para tutoria tecnica.
- Educacion en seguridad defensiva: el modelo no rechaza consultas tecnicas de analisis de vulnerabilidades o defensa, lo que lo hace util en formacion de ciberseguridad.
- Generacion estructurada de JSON: verificado con 600 tokens generados a 34,2 tok/s en 16 GB, apto para extraccion de datos y pipelines de agentes.
- Despliegue en estaciones de trabajo con GPU unica: con 96 GB de VRAM (RTX PRO 6000) alcanza 169,1 tok/s en NVFP4 + DFly2.1 con 100% de aciertos de expertos en VRAM y 0% de trafico PCIe.
- Analisis multimodal basico: el modelo base incorpora vision nativa, aunque esta variante no documenta verificaciones especificas de vision.

## Benchmarks y rendimiento

Los datos publicados corresponden a rendimiento de inferencia (throughput y latencia), no a benchmarks academicos como MMLU o HumanEval. Se presentan a continuacion las mediciones verificadas por el autor.

Consumo y velocidad en GPU de consumo (RTX 5070 Ti 16 GB, NVFP4 + DFly2.1, Basalt v0.12.0+, 9,8 GiB VRAM + 70,2 GiB RAM host):

| Prompt | Temp | Prompt tokens | Generados | TTFT | Tiempo generacion | Decodificacion |
|---|---|---|---|---|---|---|
| Python Coding (LRU Cache) | 0,0 | 64 | 512 | 1,25 s | 14,82 s | 34,6 tok/s |
| Combinatorics Math | 0,0 | 51 | 350 | 0,99 s | 10,07 s | 34,7 tok/s |
| Structured JSON | 0,0 | 67 | 600 | 1,14 s | 17,57 s | 34,2 tok/s |
| Creative Prose | 0,7 | 56 | 400 | 0,86 s | 15,02 s | 26,6 tok/s |
| Media ponderada | — | 238 | 1.862 | — | 57,48 s | 32,4 tok/s |

Velocidad en estacion de trabajo (RTX PRO 6000 96 GB, CUDA 13.5, `--ple-io ram`):

| Prompt | NVFP4 sin DFly (v0.10) | Q6_K-Q5_K + DFly2.1 (v0.12.0+) | NVFP4 + DFly2.1 (v0.12.0+) |
|---|---|---|---|
| Python Coding (temp 0,0, 768t) | 83,3 tok/s | 132,3 tok/s (acc=72%, dl=3,6) | 169,1 tok/s (acc=68%, dl=3,6) |
| Combinatorics Math (temp 0,0, 350t) | 80,3 tok/s | 122,4 tok/s (acc=66%, dl=3,1) | 154,6 tok/s (acc=59%, dl=3,1) |
| Dark Fantasy RP (temp 0,7, 768t) | 78,6 tok/s | 80,4 tok/s (acc=48%, dl=1,7) | 115,6 tok/s (acc=52%, dl=2,1) |
| Basalt conv.ids (greedy, v0.12.0 oficial) | — | — | 101,1 tok/s (2,55 tok/window, 0,56 GiB drafter, 100% VRAM) |

## Requisitos de hardware

- VRAM en GPU de consumo de 16 GB (RTX 5070 Ti): 9,8 GiB de VRAM dedicados al modelo, 70,2 GiB de RAM host y 9,9 GiB de expertos frios en NVMe, con decodificacion de 26,6 a 34,7 tok/s.
- VRAM en GPU profesional de 96 GB (RTX PRO 6000 Blackwell): carga completa con 100% de aciertos de expertos en VRAM y 0% de trafico PCIe; 169,1 tok/s en NVFP4 + DFly2.1.
- Tamano del pack NVFP4 seleccionado: 147,86 GiB en disco (~85,4 GiB de pesos cargados segun tabla de variantes).
- Tamano total del repositorio: 501,3 GB.
- Cabe en GPU de consumo solo con descarga parcial de expertos desde RAM/NVMe; no cabe integro en 16 GB ni 24 GB de VRAM.
- Opciones de despliegue: Basalt v0.12.0+ (formato nativo con drafter DFly2.1); GGUF (MXFP4_MOE + mmproj) en repositorio hermano compatible con llama.cpp; no se documenta soporte de vLLM, TGI ni Ollama.
- Latencia: TTFT entre 0,86 s y 1,25 s en RTX 5070 Ti; throughput de 32,4 tok/s ponderado en GPU de consumo y hasta 169,1 tok/s en RTX PRO 6000.
- Requiere CUDA 13.5 en el entorno de estacion de trabajo documentado; sin mediciones para A100 ni H100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Formato |
|---|---|---|---|---|---|
| Hy4.1-flash-Uncensored-Basalt (este) | 220B totales / ~12B activos | 1M tokens | 32,4 tok/s (RTX 5070 Ti); 169,1 tok/s (RTX PRO 6000) | tencent-hy-license | Basalt NVFP4, GGUF hermano |
| Hy4.1-flash-Uncensored-GGUF | 220B / ~12B activos | 1M tokens | no disponible | tencent-hy-license | GGUF (MXFP4_MOE + mmproj) |
| Hy4.1-flash-Basalt (base) | 220B / ~12B activos | 1M tokens | no disponible | tencent-hy-license | Basalt NVFP4 + DFly2.1 |
| tencent/Hy4.1-flash (upstream) | 220B / ~12B activos | 1M tokens | no disponible | tencent-hy-license | no disponible |

No se han publicado datos comparativos frente a modelos de otras familias en la informacion disponible.

## Limitaciones y advertencias

- La abliteracion esta pensada para reducir rechazos en escritura creativa, RPG oscuro, satira y educacion tecnica; ciertas fronteras de cumplimiento regulatorio e historico especificas del modelo base pueden permanecer activas.
- El modelo base es de 220B parametros: fuera de GPU de 96 GB requiere descarga de expertos desde RAM o NVMe, con penalizacion de latencia dependiente del almacenamiento.
- Riesgo de alucinacion no cuantificado; no hay datos de benchmarks de calidad (MMLU, HumanEval, GSM8K) publicados.
- Idioma: no se especifican idiomas soportados; no hay garantia documentada de calidad en castellano.
- Licencia tencent-hy-license (license: other): las restricciones comerciales no estan detalladas en la informacion proporcionada y deben revisarse en el archivo LICENSE antes de uso comercial.
- La model card no documenta evaluaciones de seguridad, sesgos ni toxicidad tras la abliteracion.
- Requiere Basalt v0.12.0+ para aprovechar el drafter DFly2.1; versiones anteriores no soportan las variantes de pack.
- Los benchmarks de velocidad proceden del autor y corresponden a prompts especificos; el rendimiento real variara segun la carga y el hardware.
- El repositorio ocupa 501,3 GB, lo que exige espacio de almacenamiento significativo y ancho de banda de NVMe para inferencia en GPU de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/Provider/Hy4.1-flash-Uncensored-Basalt
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Repositorio GGUF hermano: https://huggingface.co/Provider/Hy4.1-flash-Uncensored-GGUF
- Repositorio Basalt base: https://huggingface.co/Provider/Hy4.1-flash-Basalt
- Repositorio GGUF base: https://huggingface.co/Provider/Hy4.1-flash-GGUF
- Release de Basalt v0.12.0: https://github.com/jesdga95/basalt/releases/tag/v0.12.0
- Documentacion de abliteracion (`ABLITERATION.md`): https://huggingface.co/Provider/Hy4.1-flash-Uncensored-Basalt/blob/main/ABLITERATION.md
- Script de extraccion: https://huggingface.co/Provider/Hy4.1-flash-Uncensored-Basalt/blob/main/scripts/extract_hy41_refusal_dirs.py
- Script de abliteracion: https://huggingface.co/Provider/Hy4.1-flash-Uncensored-Basalt/blob/main/scripts/abliterate_hy41_bf16.py
- Vectores de rechazo: https://huggingface.co/Provider/Hy4.1-flash-Uncensored-Basalt/blob/main/hy41_refusal_dirs.npz
- Licencia: https://huggingface.co/Provider/Hy4.1-flash-Uncensored-Basalt/blob/main/LICENSE

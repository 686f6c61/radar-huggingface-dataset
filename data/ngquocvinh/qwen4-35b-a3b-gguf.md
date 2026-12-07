# ngquocvinh/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal de tipo Mixture of Experts (MoE) desarrollado por Alibaba Qwen. El modelo base cuenta con 35.000 millones de parametros totales y 3.000 millones de parametros activos por token, a los que se suman 20.000 millones de embeddings n-gram y 2.000 millones adicionales de Multi-Token Prediction (MTP). Incorpora una longitud de contexto nativa de 1 millon de tokens y combina arquitecturas híbridas Gated DeltaNet con Qwen Sparse Attention.

La ficha que nos ocupa, `ngquocvinh/Qwen4-35B-A3B-GGUF`, no es el modelo original sino una coleccion de cuantizaciones GGUF de la comunidad, generadas directamente desde los pesos BF16 bloqueados del modelo base, con una imatrix especifica de 64 chunks y mediciones de fidelidad frente a BF16 sobre particiones de validacion. Esta publicada bajo licencia Apache 2.0 y esta pensada para su uso con llama.cpp, Ollama y LM Studio.

Su relevancia practica radica en que permite ejecutar un modelo multimodal de 35B con contexto de 1M en hardware de consumo, gracias a la combinacion de cuantizacion agresiva (desde ~31 GB en IQ4_XS) y a la posibilidad de descargar los expertos a CPU mediante `--cpu-moe`. El repositorio acumula mas de 46.000 descargas en pocos dias, lo que refleja el interes de la comunidad por variantes locales de modelos MoE de gran contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con Gated DeltaNet y Qwen Sparse Attention; multimodal (vision) |
| Parametros totales | 56.376.690.560 (~56,4B, incluyendo 20B de embeddings n-gram y 2B de MTP) |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 1.000.000 tokens nativo |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_XL, Q5_K_S, Q5_K_M, Q5_1, Q5_0, Q4_K_XL, Q4_K_M, Q4_K_S, Q4_1, Q4_0, IQ4_XS, IQ4_NL, Q3_K_L, Q3_K_M, Q3_K_S, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, Q2_K, Q2_K_S, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, Q1_0; ademas mmproj en Q8_0 y BF16 |
| Idiomas soportados | no disponible (la model card no los detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (single-file), con mmproj separado para vision |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 35B parametros totales y 3B activos por token, complementado con 20B de embeddings n-gram y 2B de Multi-Token Prediction (MTP). La innovacion arquitectonica principal es la hibridacion de Gated DeltaNet (un mecanismo de atencion lineal/SSM-like) con Qwen Sparse Attention, disenada para sostener contextos de 1M tokens con coste computacional contenido. El pipeline es multimodal (image-text-to-text) e incluye un proyector de vision distribuido aparte como `mmproj`.

Las cuantizaciones de esta ficha se generaron desde los pesos BF16 bloqueados del modelo base, usando una imatrix especifica del modelo de 64 chunks y midiendo la fidelidad frente a BF16 sobre particiones hold-out de WikiText-2 (4 chunks de 2.048 tokens, llama.cpp build b12973). No se dispone de informacion sobre la composicion del dataset de entrenamiento original, el numero de tokens vistos ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card oficial de Qwen, no incluida en la informacion proporcionada. La innovacion tecnica destacable de esta publicacion concreta es el uso de imatrix y la medicion de fidelidad (KLD, ΔPPL, Top-1, RMS Δp) para justificar elecciones de cuantizacion poco convencionales, como preferir IQ4_XS sobre Q4_K_M o IQ3_M sobre Q3_K_L.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto nativo de 1M tokens.
- Razonamiento y matemáticas (hereda las capacidades del modelo base Qwen4-35B-A3B).
- Generacion de codigo y soporte de tool calling / function calling (via plantilla Jinja y `--jinja` en llama.cpp).
- Capacidades multimodales de vision: procesa imagenes junto a texto mediante el proyector `mmproj` (Q8_0 o BF16).
- Modo de razonamiento configurable (`--reasoning off` en los ejemplos de la model card), con etiquetas think.
- Capacidades multilingues: no detalladas en la model card; se asume herencia del modelo base.
- Despliegue local con llama.cpp, Ollama y LM Studio; servidor compatible con API de OpenAI via `llama-server`.
- Descarga parcial de expertos a CPU (`--cpu-moe`) para reducir requisitos de VRAM.

## Casos de uso

- Analisis de documentos largos: gracias a su contexto nativo de 1M tokens, puede procesar libros completos, expedientes o bases de codigo en una sola pasada sin troceado, algo inviable en modelos de 8K-128K.
- Asistente de codigo en local: con soporte de tool calling y plantilla Jinja, se integra en flujos de edicion asistida, generacion de tests y refactorizacion dentro de un IDE o pipeline, sin enviar codigo a la nube.
- Procesamiento de imagenes y texto combinados: con el `mmproj` puede describir capturas, extraer datos de formularios escaneados o responder preguntas sobre diagramas tecnicos en local.
- Atencion al cliente automatizada: conversaciones multi-turno con historial extenso y contexto de producto largo, servidas via `llama-server` con API compatible con OpenAI.
- Resumen y extraccion de informacion en corpus juridicos o cientificos: el contexto de 1M permite resumir contratos o papers completos manteniendo coherencia entre secciones.
- Despliegue en estaciones de trabajo con GPU de consumo: la variante IQ4_XS (~31 GB) o Q4_K_M (~36 GB) permite servir el modelo en una RTX 4090 + RAM del sistema usando `--cpu-moe`, para prototipos y demos internas.
- Investigacion sobre cuantizacion: el repositorio incluye mediciones reproducibles (TSV y manifest) que sirven como referencia para estudiar el impacto de distintos formatos GGUF en la fidelidad del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; la model card remite a la imagen de benchmarks del modelo base en la model card oficial de Qwen. Lo que si se proporciona son metricas de fidelidad de cuantizacion frente a BF16 sobre WikiText-2 (menor KLD/ΔPPL/RMS Δp y mayor Top-1 = mas cercano a BF16):

| Archivo | Tamano (GB) | KLD medio ↓ | Top-1 vs BF16 ↑ | ΔPPL | RMS Δp |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 59,99 | 0,022971 | 93,915% | +0,170% | 4,259% |
| Q6_K | 51,31 | 0,029640 | 92,913% | -0,148% | 4,605% |
| Q5_K_XL | 48,19 | 0,028981 | 93,267% | -0,512% | 4,791% |
| Q4_K_XL | 44,83 | 0,046932 | 91,349% | +0,543% | 5,976% |
| Q5_1 | 42,26 | 0,045468 | 91,569% | +0,030% | 5,961% |
| Q5_K_M | 41,02 | 0,046581 | 91,117% | -0,017% | 5,889% |
| Q5_K_S | 40,21 | 0,048167 | 91,374% | -0,130% | 6,120% |
| Q5_0 | 38,91 | 0,077104 | 88,722% | +2,475% | 7,415% |
| Q4_K_M | 36,08 | 0,089434 | 87,793% | +1,504% | 7,979% |
| Q4_1 | 35,39 | 0,091309 | 87,842% | +1,567% | 7,957% |
| Q4_K_S | 34,69 | 0,094412 | 87,549% | +1,732% | 8,248% |
| IQ4_NL | 32,05 | 0,103406 | 87,610% | +1,681% | 8,788% |
| Q4_0 | 32,04 | 0,154948 | 84,201% | +5,755% | 10,290% |
| IQ4_XS | 30,97 | 0,106742 | 87,439% | +1,735% | 8,800% |
| Q3_K_L | 30,40 | 0,577843 | 72,275% | +52,776% | 17,796% |
| Q3_K_M | 28,93 | 0,584114 | 71,787% | +51,666% | 18,077% |
| IQ3_M | 27,67 | 0,202919 | 81,586% | +3,962% | 12,142% |
| IQ3_S | 27,48 | 0,216922 | 80,901% | +3,979% | 12,387% |
| Q3_K_S | 27,38 | 0,580804 | 71,188% | +47,050% | 18,506% |
| IQ3_XS | 26,71 | 0,238941 | 80,181% | +5,092% | 12,975% |
| IQ3_XXS | 25,85 | 0,279216 | 78,250% | +8,778% | 14,700% |
| Q2_K | 24,99 | 0,900024 | 64,100% | +87,753% | 23,977% |
| Q2_K_S | 24,37 | 0,975415 | 63,233% | +100,763% | 24,651% |
| IQ2_M | 23,85 | 0,478265 | 71,884% | +24,323% | 19,017% |
| IQ2_S | 22,83 | 0,552096 | 70,491% | +31,474% | 20,810% |
| IQ2_XS | 22,71 | 0,632758 | 67,803% | +41,676% | 22,536% |
| IQ2_XXS | 21,69 | 0,824797 | 63,160% | +67,235% | 27,011% |
| IQ1_M | 20,42 | 1,286380 | 56,085% | +160,207% | 33,178% |
| Q1_0 | 8,40 | 12,269503 | 0,000% | +14.628.296,411% | 65,013% |

## Requisitos de hardware

- VRAM estimada para inferencia (pesos, sin KV cache): ~31 GB en IQ4_XS, ~36 GB en Q4_K_M, ~40 GB en Q5_K_S, ~48 GB en Q5_K_XL, ~51 GB en Q6_K, ~60 GB en Q8_0. Anadir ~0,6-0,9 GB para el proyector de vision (`mmproj` Q8_0 = 614 MB; BF16 = 903 MB).
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para cargar los pesos completos en VRAM; RTX 6000 Ada / RTX A6000 (48 GB) para Q5_K_S o inferiores; RTX 4090 (24 GB) solo con descarga parcial de expertos a CPU.
- En GPU de consumo: si cabe en RTX 4090 24 GB usando `--cpu-moe` (expertos en RAM del sistema) con cuantizaciones IQ4_XS o Q4_K_M; el KV cache para 1M de contexto excede cualquier GPU de consumo, por lo que el contexto practico debe limitarse (p. ej. `-c 16384` en los ejemplos).
- Opciones de despliegue: llama.cpp (build b12973 o superior), `llama-cli`, `llama-server` (API compatible con OpenAI), Ollama (`ollama run hf.co/ngquocvinh/Qwen4-35B-A3B-GGUF:IQ4_XS`) y LM Studio (deteccion automatica de GGUFs single-file).
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen en gran medida de si los expertos se ejecutan en GPU o en CPU (`--cpu-moe`).

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (base, BF16) | 35B / 3B (+20B n-gram +2B MTP) | 1M | Apache 2.0 | Hugging Face (oficial) |
| Esta ficha (GGUF comunitario) | 56,4B totales / 3B activos | 1M (limitado por VRAM) | Apache 2.0 | Hugging Face, llama.cpp, Ollama, LM Studio |
| Alternativas de mismo tamano (p. ej. otros MoE ~30-40B con ~3B activos) | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento de tareas para comparar directamente con alternativas; solo se ofrecen metricas de fidelidad de cuantizacion frente a BF16.

## Limitaciones y advertencias

- La model card no detalla sesgos conocidos del modelo base; se heredan los del modelo Qwen4-35B-A3B original, no documentados aqui.
- Riesgo de alucinacion estandar en modelos generativos; mayor en cuantizaciones de baja fidelidad.
- Las cuantizaciones por debajo de Q4 (Q2_K*, IQ2_*, IQ1_M) son experimentales y muestran degradacion severa: Q2_K cae a ~64% Top-1 y Q1_0 a 0% Top-1 (ΔPPL +14.628.296%), por lo que no deben usarse cuando importa la calidad.
- Los formatos Q3_K_L, Q3_K_M y Q3_K_S son claramente inferiores a IQ3_M (~72% vs ~81,6% Top-1); la model card recomienda evitarlos.
- El contexto nativo de 1M tokens no es practico en hardware de consumo: el KV cache excede la VRAM disponible, por lo que en la practica se limita a decenas de miles de tokens (`-c 16384` en los ejemplos).
- Los idiomas soportados no estan documentados en esta ficha; no se garantiza cobertura multilingue mas alla de la del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen4-35B-A3B y las condiciones de atribucion.
- Las mediciones de fidelidad son de next-token prediction sobre WikiText-2; el rendimiento en tareas especificas puede variar segun la carga de trabajo.
- El repositorio ocupa 1.064 GB; conviene descargar solo el archivo GGUF y el `mmproj` necesarios, no el repo completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ngquocvinh/Qwen4-35B-A3B-GGUF
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Imagen de benchmarks upstream: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
- Mediciones de fidelidad (TSV): reproducibility/fidelity-measurements.tsv (dentro del repositorio)
- Manifest de reproducibilidad: reproducibility/manifest.md (dentro del repositorio)
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com

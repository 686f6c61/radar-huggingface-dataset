# trannhiem/TranNhiem-DeepCompression-Qwen3.8-27B

## Resumen

TranNhiem-DeepCompression-Qwen3.8-27B es una version cuantizada en precision mixta del modelo multimodal Qwen3.8-27B, publicada por el usuario trannhiem dentro de su linea de trabajo "Collaborative Deep Compression" (CDC). El modelo base es un transformer denso hibrido de 64 capas que combina atencion completa con capas Gated-DeltaNet (Mamba lineal) y acepta entradas de texto, imagen y video, con modo de razonamiento nativo.

El problema que resuelve es el coste de despliegue del modelo original: la release reduce el peso en disco de 52,0 GiB a 24,26 GiB (−53,3 %, factor 2,14x), manteniendo el 100 % del rendimiento en vision, al menos el 99,5 % en los benchmarks de texto y un modo de razonamiento practicamente sin perdida (‑0,35 pp en el modo con etiquetas think activadas, con p = 0,34). La compresion se consigue exclusivamente mediante cuantizacion consciente de sensibilidad (pillar C), sin poda ni clustering.

Es relevante ahora porque demuestra una receta de precision mixta reproducible y transferible entre generaciones (el perfil de sensibilidad ΔKL del modelo base correlaciona con Qwen3.6-27B con Spearman rho = 0,9353) y porque aprovecha los Tensor Cores nativos FP8 y NVFP4 de las GPU Blackwell, lo que se traduce en un 43 % mas de velocidad de decodificacion single-stream y un 36 % mas de throughput con batch 64 segun el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido, 64 capas decodificadoras (Gated-DeltaNet `linear_attn` + `self_attn` completo), hidden size 5.120, MLP intermedio 17.408 |
| Parametros totales | No disponible en la informacion proporcionada (el nombre comercial indica 27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Precision mixta `compressed-tensors`: FP8 W8A8 en atencion (self_attn y linear_attn) y en las 24 capas MLP de mayor ΔKL (capas 7, 10-13, 15-33); NVFP4 W4A4 con GPTQ v2 y ajuste p99.9 en las 40 capas MLP restantes; torre de vision, embeddings y `lm_head` en bf16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`compressed-tensors`), 18,9 GB de tamano de repo, 24,26 GiB de tamano efectivo |

## Arquitectura y entrenamiento

El modelo base, Qwen3.8-27B (`Qwen3_5ForConditionalGeneration`), es un transformer denso hibrido de 64 capas que alterna atencion lineal tipo estado-espacio (Gated-DeltaNet) con atencion completa, disenado para procesar texto, imagen y video y con razonamiento nativo. Esta release no entrena desde cero: parte de los pesos del modelo original y aplica un pipeline de cuantizacion en dos niveles.

La innovacion tecnica es la asignacion de presupuesto de precision por capa guiada por sensibilidad ΔKL (diferencia entre la divergencia KL con NVFP4 y con FP8): las capas donde FP8 elimina la mayor parte del error de cuantizacion se quedan en FP8 W8A8, mientras que las 40 capas MLP de menor sensibilidad pasan a NVFP4 W4A4 usando GPTQ v2 con `actorder` a nivel de hardware, propagacion secuencial del error, busqueda de escala de bloque fiel al almacenamiento y recorte de activaciones p99.9 calibrado sobre datos mixtos de texto y multimodal. Segun el autor, en las capas intermedias (L16-L32) FP8 reduce el KL de 0,187 a 0,010, con un pico de ΔKL_mm de +0,101 en L24. El pipeline completo de CDC contempla poda y clustering, pero no se aplicaron en esta release.

## Capacidades

- Generacion de texto y razonamiento en modo nativo (etiquetas think activables mediante `--think on` en vLLM).
- Comprension de imagen y video (pipeline `image-text-to-text`; evaluado en AI2D, ChartQA, MMBench, MMMU, MMStar, OCRBench y MVBench).
- Razonamiento matematico (MATH-500 con el modo think activado: +1,20 pp respecto a bf16 segun el autor).
- OCR y lectura de graficos y diagramas.
- Conversacional multi-turno.
- Integracion con vLLM para servicio compatible con endpoint tipo OpenAI (`endpoints_compatible` en los tags).
- No se especifica soporte de tool calling ni de agentes en la informacion proporcionada.

## Casos de uso

- Analisis de documentos y graficos en produccion: el modelo puntua 88,24 en ChartQA y 87,00 en OCRBench tras la compresion, por lo que puede extraer datos de tablas e imagenes de informes sin necesidad de hardware de 52 GiB.
- Revision de video en pipelines de inspeccion industrial: soporta video directamente (MVBench 72,89) y el 43 % de mejora en decodificacion single-stream reduce el tiempo por fotograma en analisis secuencial.
- Servicio de vision por lotes en GPU Blackwell: con un 36 % mas de throughput a batch 64, es adecuado para clasificacion y subtitulado masivo a escala, siempre que se disponga de B200, GB200 o GB10.
- Asistente de razonamiento matemático y tecnico: activando las etiquetas think se obtiene MATH-500 con +1,20 pp sobre bf16, util para resolucion de problemas con verificacion de pasos.
- Despliegue multimodal en entornos con memoria limitada: los 24,26 GiB entran en una GPU de 48 GB con margen para KV cache, a diferencia de los 52 GiB del bf16.
- Motor de razonamiento interno de un sistema mayor (routing de consultas, extraccion estructurada): licencia Apache 2.0 sin restricciones de uso comercial, con precision de MMLU de 82,97.
- Demostraciones y prototipos de investigacion sobre cuantizacion: el modelo sirve como referencia reproducible de precision mixta FP8/NVFP4 con resultados documentados en tres semillas de calibracion.

## Benchmarks y rendimiento

Resultados con `enable_thinking=False` sobre vLLM 0.30.1rc1 en GB200, segun el autor:

| Benchmark | bf16 original | Este modelo (media de 3 semillas) |
|---|---|---|
| MMLU | 83,25 | 82,97 |
| AI2D | 84,97 | 85,16 |
| ChartQA | 88,04 | 88,24 |
| MMBench | 90,46 | 90,46 |
| MMMU | 59,44 | 61,48 |
| MMStar | 65,87 | 66,87 |
| OCRBench | 87,40 | 87,00 |
| MVBench (video) | 72,89 | 72,89 |

Metricas de eficiencia declaradas: 52,0 GiB a 24,26 GiB (−53,3 %), +43 % en decodificacion single-stream, +36 % en throughput con batch 64 y 1,60-1,68x tokens por julio. En modo think: −0,35 pp (p = 0,34) y MATH-500 +1,20 pp. La tabla de la model card queda truncada en OCRBench y no se facilitan resultados de HumanEval, GSM8K ni consenso de otros benchmarks no detallados.

## Requisitos de hardware

- GPU Blackwell obligatoria para NVFP4: B200, GB200, B300, RTX PRO 6000 Blackwell, DGX Spark GB10 o GeForce RTX 50. Las GPU anteriores carecen de Tensor Cores FP4 nativos.
- VRAM estimada: al menos 24,26 GiB de pesos; el autor recomienda `--gpu-memory-utilization >= 0.50` en vLLM para bloques de cache de Gated-DeltaNet, por lo que el minimo practico ronda los 32-48 GB de VRAM libre.
- Consumidor: cabe en RTX 5090 (32 GB) con margen minimo; no cabe en RTX 4090 (24 GB) por los pesos mas cache.
- Despliegue: vLLM >= 0.30.1 (nightly 2026-10-02 o posterior) con `VLLM_DISABLED_KERNELS=FlashInferFP8ScaledMMLinearKernel`; no se especifican otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: +43 % en decodificacion single-stream y +36 % a batch 64 respecto a bf16, medido en GB200; no se publican tokens/s absolutos ni latencias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| TranNhiem-DeepCompression-Qwen3.8-27B | 27B denso (nombre comercial) | No disponible | MMLU 82,97; MMMU 61,48 | Apache 2.0 |
| Qwen3.8-27B (bf16, base) | 27B denso | No disponible | MMLU 83,25; MMMU 59,44 | Apache 2.0 |
| Version all-FP8 del mismo modelo base (mencionada en la model card) | 27B denso | No disponible | No disponible; 29,07 GiB en disco | Apache 2.0 |

No se dispone de datos sobre alternativas de terceros directamente comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere GPU Blackwell para funcionar con NVFP4; en hardware anterior la precision mixta no es aprovechable y el modelo no ejecutara de forma optima.
- Depende de vLLM >= 0.30.1 y de una variable de entorno especifica; las versiones anteriores pueden no cargar las capas `compressed-tensors`.
- La evaluacion se realizo en GB200; el rendimiento en RTX 50 puede diferir de las cifras publicadas.
- En OCRBench baja 0,40 pp (87,40 a 87,00) y en MMLU 0,28 pp, dentro de los margenes pero no es perdida cero.
- El modo think muestra una varianza estadistica no significativa, pero la model card no documenta sesgos de idioma ni culturales; los idiomas soportados no se listan.
- Riesgo de alucinacion no cuantificado en la informacion; modelos de razonamiento con modo think pueden generar razonamiento erroneo y fluido.
- El tamano de parametros exacto no esta documentado y la tabla de resultados de la model card esta truncada, lo que impide verificar otros benchmarks mencionados.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero se remite a la licencia del modelo base, que el autor enlaza explicitamente.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/trannhiem/TranNhiem-DeepCompression-Qwen3.8-27B)
- [Modelo base Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)
- [Licencia del modelo base](https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE)
- [Coleccion Collaborative Deep Compression Models](https://huggingface.co/collections/trannhiem/collaborative-deep-compression-models)
- Paper "Collaborative Deep Compression for Foundation Models": enlace no disponible (marcado como "link coming soon" en la model card).

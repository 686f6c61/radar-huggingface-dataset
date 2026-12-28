# Xylolabs/Pine-1-Preview-GGUF

## Resumen
Pine-1-Preview-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Pine-1-Preview, desarrollado por Xylolabs. El modelo base es un MoE multimodal de 35B parametros totales con 3B activos, afinado a partir de Qwen4-35B-A3B para razonamiento, programacion y uso de herramientas, con soporte adicional de coreano. Esta version GGUF anade projectores de vision (`mmproj`), una cabeza MTP nativa para decodificacion especulativa y tablas PLE externas intercambiables, pensadas para su uso con llama.cpp.

La relevancia de la publicacion radica en que permite ejecutar localmente un modelo multimodal con ventana de contexto de 256K y decodificacion especulativa integrada usando llama.cpp desde la build b12969. El repo incluye cuantizaciones Q4_K_M (35,73 GB) y Q8_0 (59,99 GB) con metricas de divergencia KL publicadas frente a BF16, lo que facilita decisiones de despliegue segun memoria disponible.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal transforme híbrida (Gated DeltaNet + Sparse Attention) con vision encoder y MTP nativo |
| Parametros totales | 56.376.690.560 segun metadatos del Hub (etiqueta del modelo: 35B-A3B, 256 expertos) |
| Parametros activos | 3B |
| Longitud de contexto | 256K |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (PLE en IQ4_NL o Q8_0 segun cuantizacion); sidecars MTP en BF16, Q8_0 y Q4_K_M |
| Idiomas soportados | No disponible (la model card menciona soporte de coreano, sin listado completo) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con ficheros `mmproj`, PLE y MTP sidecar |

## Arquitectura y entrenamiento
El modelo base Pine-1-Preview parte de Qwen/Qwen4-35B-A3B y lo afina para razonamiento, codigo y tool use con soporte de coreano. La arquitectura consta de 40 capas hibridas que combinan Gated DeltaNet y Sparse Attention, un MoE con 256 expertos (3B activos sobre 35B totales), un encoder de vision integrado para entrada imagen-texto, una tabla n-gram de 20B parametros y una cabeza MTP (multi-token prediction) nativa para decodificacion especulativa.

La distribucion GGUF anade la cabeza MTP embebida en cada fichero principal (`blk.40.*`, +915 MB en Q8_0 y +557 MB en Q4_K_M), projectores de vision `mmproj` y tablas PLE (per-layer embedding) que pueden mantenerse en RAM del sistema o intercambiarse. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si intervino RLHF o DPO. La cuantizacion emplea tecnicas imatrix segun los tags del repo.

## Capacidades
- Generacion de texto y razonamiento de varios pasos.
- Generacion y finalizacion de codigo, con soporte para tool calling y function calling.
- Entrada multimodal imagen-texto mediante el projector de vision embebido (pipeline image-text-to-text).
- Automatizacion y uso de agentes (benchmarks AutomationBench incluidos en la model card base).
- Multilingue: no se detalla la lista completa; se indica soporte de coreano y evaluationes KMMLU-Pro/KoBALT/CLIcK en la ficha del modelo base.
- Decodificacion especulativa con MTP nativo (hasta 3 tokens de borrador) o sidecar MTP de mayor precision.
- Modo conversacional con plantilla Jinja (`--jinja`).
- Ventana de contexto de 256K.

## Casos de uso
- Atencion al cliente multimodal: el modelo puede recibir capturas o fotos junto a texto y mantener conversaciones multi-turno con hasta 256K tokens de contexto.
- Asistente de programacion en local: llama-server con `--jinja` y tool calling permite integrarlo en editores o CLI para completar codigo y explicar ficheros.
- Vision por computadora para documentacion tecnica: el projector `mmproj` habilita describir diagramas o tablas escaneadas sin servicio en la nube.
- Agentes de automatizacion: la evaluacion en AutomationBench indica capacidad para encadenar llamadas a herramientas internas dentro de flujos de trabajo.
- Razonamiento cientifico o de matematicas: los scores AIME y GPQA Diamond permiten usarlo como asistente en analisis cuantitativo donde la privacidad impide APIs externas.
- Motor de decodificacion especulativa local: la cabeza MTP nativa puede aprovecharse para acelerar generacion en entornos con GGUF y llama.cpp, especialmente en despliegues con contexto largo.
- Procesamiento de contenido multilingue (EN/KO): evaluaciones KMMLU y KoBALT del modelo base lo orientan a casos en coreano ademas de ingles.
- Analisis de oficina/office automation: los benchmarks OfficeQA del modelo base orientan su uso para extraccion y resumen de documentos.

## Benchmarks y rendimiento
Resultados del modelo base publicados en la model card de Pine-1-Preview:

| Benchmark | Pine-1-Preview | Solar Mini 4.5 | Mi:dm K 3.0 Pro | Qwen4-35B-A3B |
|---|---:|---:|---:|---:|
| Parametros | 35B-A3B | 34B-A3B | 120B-A12B | 35B-A3B |
| AIME 2026 / GPQA Diamond | 83.3% / 86.4% | 90.0% / 86.9% | 93.3% / 80.3% | 93.3% / 85.1% |
| MMLU-Pro / SuperGPQA | 83.6% / 64.8% | 82.7% / 59.8% | 80.4% / 59.8% | 84.6% / 66.5% |
| LiveCodeBench v6 / HumanEval+ | 53.7% / 92.1% | 71.4% / 94.5% | 55.4% / 95.1% | 56.6% / 91.8% |
| IFEval (EN) / IFBench | 90.4% / 50.9% | 96.3% / 86.9% | 86.7% / 81.1% | 89.6% / 45.9% |
| CLIcK / KMMLU-Pro / KoBALT | 79.8% / 70.2% / 55.1% | 90.8% / 75.6% / 65.4% | 84.9% / 72.5% / 58.9% | 82.7% / 72.2% / 60.1% |
| AutomationBench (Zapier 60Q) | 26.7% | 13.3% | 1.7% | 46.7% |
| KoBALT-700 CJK Leak ↓ | 8.7% | 13.7% | 28.1% | 59.4% |

Metricas de fidelidad de la cuantizacion GGUF frente a BF16 medididas en NVIDIA H200 con llama.cpp (`-ngl 99`, contexto 512):

| Cuantizacion | Tamano | Mean KL | WikiText-2 KL / top-1 | Chat KL / top-1 | Held-out KL / top-1 |
|---|---:|---:|---|---|---|
| Xylolabs Q8_0 | 59.99 GB | 0.014724 | 0.018401 / 93.91% | 0.006530 / 96.96% | 0.019241 / 94.51% |
| Xylolabs Q4_K_M | 35.73 GB | 0.025100 | 0.029135 / 92.55% | 0.011420 / 96.09% | 0.034744 / 92.91% |

## Requisitos de hardware
- Inferencia recomendada: Q4_K_M (35,73 GB) en maquinas de 32 GB y Q8_0 (59,99 GB) en maquinas de 48 GB o superior, segun la tabla de memoria del autor.
- GPU recomendadas: NVIDIA H200 para mediciones de referencia; con cuantizacion Q4_K_M puede caber en A100 40GB/H100 con contexto ajustado.
- GPU de consumo: no disponible una recomendacion explicita; un Q4_K_M de 35,73 GB no cabe en GPUs consumer tipicas (RTX 4090 24GB) sin offload agresivo, y se recomienda apoyarse en el soporte de PLE en RAM (`-ot per_layer_token_embd=CPU`).
- Opciones de despliegue: llama.cpp build b12969 o posterior con soporte `--ple` y `--spec-type draft-mtp`; llama-server, llama-cli; descarga directa via `-hf` de Hugging Face.
- Latencia y throughput: no disponibles de forma numerica. El modo speculativo MTP se activa con `--spec-type draft-mtp --spec-draft-n-max 3` y permite usar sidecar MTP de mayor precision con `-md`.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Fortalezas | Licencia |
|---|---|---|---|---|
| Pine-1-Preview-GGUF (Qwen4-35B-A3B afinado) | 56,38 B totales / 3B activos (según metadatos); etiqueta 35B-A3B | 256K | Multimodal, MTP nativo, coreano, PLE | Apache-2.0 |
| Qwen4-35B-A3B | 35B-A3B | 256K | Mejor MMLU-Pro/SuperGPQA, AutomationBench y KoBALT-700 | Apache-2.0 |
| Solar Mini 4.5 | 34B-A3B | no disponible | Mejor AIME/GPQA y codigo, IFEval/IFBench | no disponible |
| Mi:dm K 3.0 Pro | 120B-A12B | no disponible | Mejor AIME y HumanEval+; mucho mayor tamaño | no disponible |

## Limitaciones y advertencias
- La model card no documenta sesgos conocidos explicitamente; deben asumirse los del modelo origen Qwen4-35B-A3B.
- Riesgo de alucinacion presente como en cualquier LLM; los benchmarks AutomationBench (26.7%) son modestos y no garantizan fiabilidad en agentes.
- Idioma: la documentacion solo menciona coreano e ingles en evaluaciones; el soporte del resto de idiomas no esta detallado. El espanol no aparece listado.
- La discrepancia entre los 56.376.690.560 parametros reportados en metadatos del Hub y la etiqueta 35B-A3B indica que el modelo descargado pesa mas de lo que sugiere su etiqueta comercial.
- La correccion de la model card sobre los scores CSAT 2027 indica que las cifras previas procedian de evaluaciones no equiparables.
- Uso comercial permitido por Apache-2.0, pero deben conservarse LICENSE y NOTICE.
- Requiere una version muy reciente de llama.cpp (build b12969 o posterior); versiones anteriores no interpretan PLE externas ni MTP.
- La tabla n-gram de 11,6-21,8 GB se lee de disco en llama.cpp, lo que anade I/O y afecta a latencia en almacenamiento lento.
- Tamanos de cuantizacion altos (35,7-60 GB) complican despliegues en GPUs consumer.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Pine-1-Preview-GGUF
- Modelo base: https://huggingface.co/Xylolabs/Pine-1-Preview
- Modelo origen (Qwen4-35B-A3B): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web de Xylolabs: https://xylolabs.com/en/
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/pine-1-preview-gguf/

# pually1720/Qwen4-35B-A3B-ScaleQAD-GGUF

## Resumen

Qwen4-35B-A3B-ScaleQAD-GGUF es una compilación cuantizada en formato GGUF del modelo Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado originalmente por el equipo Qwen (Alibaba). Esta versión concreta la publica el usuario pually1720 y aplica una técnica propia de cuantización denominada ScaleQAD (Scale-Unlocked Quantization-Aware Distillation) combinada con GPTQ intra-superbloque, con el objetivo de comprimir el modelo hasta unos 12,6-13,9 GiB manteniendo los 256 expertos MoE activos, sin poda de expertos.

El modelo base tiene 35.896 millones de parámetros totales, arquitectura MoE con expertos enrutados, capacidad de visión (pipeline image-text-to-text) y una capa MTP (multi-token prediction) para decodificación especulativa. Esta compilación GGUF incluye además el proyector visual oficial en BF16 (mmproj) y es compatible tanto con llama.cpp como con el runtime Strata.

Su relevancia radica en que permite ejecutar un modelo MoE de ~36B parámetros con capacidades de visión y razonamiento en GPUs de consumo de 12-16 GB de VRAM, algo imposible con los pesos BF16 originales (67 GiB). El autor reporta métricas cercanas o superiores al BF16 oficial en GPQA Diamond y HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), 40 bloques troncales + capa MTP (blk.40), vision projector ViT de 27 capas |
| Parametros totales | 35.896.231.808 (~35,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 256k en modo thinking (segun benchmarks GPQA 256k reportados) |
| Tipos de cuantizacion | GGUF sub-3,5 bits: IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S (mezcla por tensor); ScaleQAD + GPTQ intra-superbloque; engram table en IQ4_NL, Q5_1, Q8_0, BF16 |
| Idiomas soportados | en, ja, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos builds: 13,91 GiB y 12,60 GiB) + mmproj-BF16.gguf |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 256 expertos enrutados por capa y un tronco de 40 bloques, más una capa adicional de multi-token prediction (MTP, blk.40) que actúa como drafter para decodificación especulativa. Incorpora además un proyector visual (ViT de 27 capas con merger) para entrada image-text-to-text. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicó RLHF o DPO en el modelo base.

La innovación de esta compilación reside en la cuantización ScaleQAD: el autor aplica GPTQ intra-superbloque en GPU junto con escalas "scale-unlocked" derivadas de SmoothQuant, preservando los 256 expertos sin podarlos. La versión v2.2 actualiza quirúrgicamente algunos tensores ffn_gate_exps (de IQ2_XS a IQ2_S en tres capas del build de 12,60 GiB; de IQ2_S a IQ3_XXS en dos capas del build de 13,91 GiB) directamente desde pesos BF16 limpios, con una reducción de RMSE de ~20% en esos tensores. El resto de tensores (908 de 911) son idénticos byte a byte a la v2.1. Se incluye la tabla Engram/N-gram PLE como fichero complementario en RAM o NVMe.

## Capacidades

- Generación de texto y razonamiento en modo thinking (etiquetas think activadas por defecto).
- Comprensión de imágenes, OCR y entendimiento de interfaces de usuario mediante el proyector visual mmproj-BF16.
- Razonamiento matemático y de nivel avanzado (evaluado en GPQA Diamond y MATH-500).
- Generación de código (evaluado en HumanEval).
- Decodificación especulativa nativa mediante la capa MTP incluida en el fichero.
- Soporte multilingüe, con inglés y japonés como idiomas declarados.
- Conversación multi-turno con contexto largo (hasta 256k en modo thinking).
- Compatibilidad con tool calling / function calling: no confirmada explícitamente en la información disponible; el tag "conversational" y "endpoints_compatible" sugieren uso conversacional, pero no se detalla soporte de herramientas.
- Soporte de agentes y razonamiento multi-paso: no detallado explícitamente en la información disponible.

## Casos de uso

- Razonamiento científico y QA de alto nivel: el modelo alcanza 86,87-88,38% en GPQA Diamond con contexto de 256k, por lo que sirve para responder preguntas de dominio experto (física, química, biología) en local sobre una GPU de 12-16 GB.
- Generación de código en local: con HumanEval reportado en 92,1%, es adecuado para asistencia de programación y autocompletado en entornos sin conexión, desplegado con llama.cpp o Strata.
- Procesamiento de documentos con OCR: gracias al proyector visual incluido (mmproj-BF16), puede extraer texto de imágenes y capturas, útil para digitalización de facturas, formularios o escaneos.
- Comprensión de interfaces de usuario: el pipeline image-text-to-text permite analizar capturas de pantalla para tareas de automatización de UI o testing visual.
- Asistente conversacional multilingüe EN/JA: los idiomas declarados y la baja perplejidad reportada en EN (7,625) y JA (11,079) lo hacen apto para atención al cliente en inglés y japonés con contexto largo.
- Razonamiento matemático asistido: con MATH-500 en 68,0% en el build de 13,91 GiB, sirve para tutoría o resolución de problemas paso a paso en modo thinking.
- Despliegue en hardware de consumo: al caber en 12 GB de VRAM (con caché hot/warm de Strata o offload parcial de MoE a CPU en llama.cpp), permite prototipado e inferencia local sin GPUs de datacenter.

## Benchmarks y rendimiento

Datos reportados por el autor de la cuantización (no verificados de forma independiente):

| Benchmark | Build 13,91 GiB | Build 12,60 GiB | BF16 oficial (referencia) |
|---|---|---|---|
| GPQA Diamond (198 preguntas, thinking max=256k) | 86,87% (172/198) | 88,38% (175/198) | 86,9% |
| HumanEval | no disponible | 92,1% | no disponible |
| MMLU-Pro | 71,9% | no disponible | no disponible |
| MATH-500 | 68,0% | no disponible | no disponible |
| IFEval | 71,6% | no disponible | no disponible |
| Perplejidad EN | no disponible | 7,625 | no disponible |
| Perplejidad JA | no disponible | 11,079 | no disponible |
| KLD vs BF16 | 0,2203 | no disponible | — |
| Fugas ZH (0/16) | no disponible | 0/16 | — |

## Requisitos de hardware

- VRAM estimada: build de 13,91 GiB ocupa ~13,13 GiB de model_buf con --ple en CPU; build de 12,60 GiB ocupa ~11,82 GiB (~12,20 GiB con MTP); el proyector visual añade ~0,86 GiB cuando está activo.
- GPU recomendadas: GPU con 16 GB o más de VRAM para el build de 13,91 GiB en modo all-GPU; GPU de 12 GB para el build de 12,60 GiB usando caché hot/warm de Strata o offload parcial de MoE a CPU con -ot en llama.cpp.
- Cabe en GPU de consumo: sí, en tarjetas de 12-16 GB (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 Ti Super 16 GB, RTX 4080/4090) con las estrategias de offload indicadas.
- Opciones de despliegue: Strata v0.2.29+ (CUDA, ROCm/HIP, SYCL; visión y MTP nativos) y llama.cpp >= b13016 (CUDA, ROCm/Vulkan, Metal, CPU en Linux/Windows/macOS). En macOS Metal se recomienda llama.cpp, ya que Strata aún no cubre todos los kernels.
- Fichero complementario obligatorio: tabla Engram/N-gram PLE en RAM o NVMe (IQ4_NL 10,73 GiB recomendado; Q5_1 14,31 GiB; Q8_0 20,27 GiB; BF16 38,15 GiB).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-ScaleQAD-GGUF (esta ficha) | ~35,9B (MoE) | hasta 256k | Apache-2.0 | GGUF 12,6-13,9 GiB | Vision + MTP, sin poda de expertos |
| Qwen4-35B-A3B (BF16 oficial) | ~35,9B (MoE) | hasta 256k | Apache-2.0 | safetensors BF16 (67 GiB) | Referencia de precisión; no cabe en GPU de consumo |
| Qwen4-35B-A3B-GGUF (unsloth) | ~35,9B (MoE) | hasta 256k | Apache-2.0 | GGUF (varias precisiones) | Fuente de la tabla Engram; cuantizaciones estándar |
| Modelos MoE densos comparables (p. ej. otros ~30-40B MoE) | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

## Limitaciones y advertencias

- Cuantización sub-3,5 bits: aunque el autor reporta métricas cercanas al BF16, la compresión agresiva puede degradar coherencia en conversaciones multi-turno y estabilidad lingüística, especialmente si se desactiva el modo thinking.
- Modo thinking obligatorio en la práctica: el autor advierte de no usar --reasoning-budget 0 ni enable_thinking: false, ya que desactivar el scratchpad de razonamiento degrada la calidad en estos cuantizados de muy baja precisión.
- Dependencia de fichero externo: requiere descargar la tabla Engram/N-gram PLE desde el repo de unsloth, lo que añade entre 10,73 y 38,15 GiB adicionales en RAM/NVMe.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo LLM, puede generar contenido plausible pero incorrecto, especialmente en dominios especializados.
- Sesgos: no documentados en la información proporcionada.
- Idiomas: solo se declaran inglés, japonés y multilingüe genérico; el rendimiento en castellano no está evaluado.
- Compatibilidad de backend: en Apple Silicon Metal, Strata no cubre todos los kernels (solo IQ3_S+ down a 2048×512), por lo que se debe usar llama.cpp; verificar versión mínima b13016.
- Licencia Apache-2.0: permite uso comercial, pero el autor de la cuantización no ofrece garantías sobre la fidelidad de los pesos cuantizados respecto al original.
- Benchmarks no verificados de forma independiente: las cifras de GPQA, HumanEval, MMLU-Pro y MATH-500 provienen del propio autor de la cuantización.

## Enlaces

- Repositorio Hugging Face de esta cuantización: https://huggingface.co/pually1720/Qwen4-35B-A3B-ScaleQAD-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla Engram (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/engram
- Fichero Engram IQ4_NL: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/blob/main/engram/Qwen4-35B-A3B-engram-IQ4_NL.gguf_file
- Runtime Strata: https://github.com/Niko1221/Strata
- llama.cpp: https://github.com/ggml-org/llama.cpp

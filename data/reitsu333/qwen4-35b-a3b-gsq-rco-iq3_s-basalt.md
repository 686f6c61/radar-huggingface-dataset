# reitsu333/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-Basalt

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por el equipo Qwen de Alibaba, con 35.000 millones de parametros totales y 3.000 millones activos por token. Esta ficha concreta, publicada por el usuario reitsu333, es un empaquetado en formato Basalt v2 que combina la cuantizacion GSQ-RCO de ISTA-DASLab (nivel IQ3_S, 3,50 bits por peso) con una tabla de embeddings n-gram PLE en Q8_0, un drafter MTP oficial actualizado y un drafter DFlash 2, todo ello para decodificacion especulativa conmutable.

El modelo resuelve el problema de desplegar un MoE de 35B con capacidades multimodales (image-text-to-text) en hardware de gama consumer Blackwell, manteniendo una calidad de cuantizacion alta gracias a las tecnicas GSQ (Grouped Scaling Quantization) y RCO (Rotation-based Calibration Optimization). El pack incluye proyector de vision en BF16, lo que habilita entrada de imagen y video, y conserva el protocolo de chat nativo de Qwen4 con sus parametros de muestreo oficiales.

La relevancia actual radica en que es un empaquetado autocontenido y verificado (19 secciones con checksum SHA-256) que integra cuantizacion de expertos, tabla PLE de gran tamano y doble drafter especulativo en un unico fichero de 38,99 GiB, orientado a inferencia local en GPUs NVIDIA Blackwell con CUDA 13.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (capas full-attention y QSA), vision projector qwen3vl_merger, MTP y DFlash 2 drafters |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B), top-8 de 256 expertos enrutados |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S (3,50 bpw) para expertos con mezcla por tensor (IQ3_S, IQ3_XXS, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M); Q8_0 para PLE y attn_k/attn_v; Q2_0 para expertos MTP; BF16 para proyector de vision y routers |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt v2 (.basalt), derivado de GGUF; secciones internas en formatos i-quant, Q8_0, Q2_0 y BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas principales, 256 expertos enrutados por capa y activacion top-8, lo que resulta en 3B parametros activos sobre 35B totales. Incorpora atencion hibrida: 10 capas de full-attention (con tensores attn_k/attn_v de dimension [2048, 512]) y capas QSA (Query-Sparse Attention), ademas de conexiones hipergrafo (hyper-connections) en las 40 capas principales. Dispone de una tabla de embeddings n-gram Per-Layer (PLE) de 160.003.584 filas por 128 dimensiones, almacenada en Q8_0 con 20,27 GiB.

El entrenamiento del modelo base no se detalla en la informacion proporcionada (numero de tokens, composicion del dataset, uso de RLHF/DPO). La innovacion tecnica de este pack reside en la combinacion de cuantizacion GSQ-RCO (paper arXiv 2604.18556 y arXiv 2605.00649) para expertos, la inclusion del drafter MTP oficial de diciembre de 2026 reconstruido desde tensores BF16 (31 tensores mtp.*, 1,60 GiB) y el drafter DFlash 2 con target_layers [19, 23, 27, 31, 35] y 81 tensores, permitiendo decodificacion especulativa conmutable entre ambos.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking (etiquetas think).
- Procesamiento de imagen y video mediante el proyector de vision BF16 (qwen3vl_merger), con pipeline image-text-to-text.
- Generacion de codigo y matematicas (capacidades esperadas del modelo base Qwen4, no verificadas en la informacion).
- Soporte de tool calling y function calling segun el protocolo de chat nativo Qwen4 (no detallado explicitamente en la model card).
- Decodificacion especulativa dual con drafter MTP o DFlash 2, conmutable en tiempo de ejecucion.
- Capacidades multilingues: no disponibles en la informacion.
- Lectura de tabla PLE desde NVMe (modo direct) o desde RAM (modo ram) para optimizar memoria.

## Casos de uso

- Asistente multimodal local: el modelo acepta imagen y texto, por lo que puede emplearse para describir capturas, responder preguntas sobre documentos escaneados o analizar fotogramas de video en un flujo image-text-to-text.
- Inferencia en estacion de trabajo Blackwell: al requerir sm_120 o sm_121, encaja en equipos con RTX 50-series o GB10/N1X para prototipado de agentes sin depender de la nube.
- Generacion de codigo asistida: con 3B parametros activos y decodificacion especulativa, puede integrarse en editores o pipelines de CI/CD para autocompletado y revision de parches.
- Razonamiento multi-paso con thinking mode: util para tareas de analisis que requieren cadena de razonamiento explicita, como depuracion o planificacion.
- Experimentacion con cuantizacion GSQ-RCO: sirve como referencia para investigadores que evaluan la calidad de IQ3_S frente a otras cuantizaciones en MoE de 35B.
- Despliegue con contexto largo y PLE en NVMe: el modo --ple-io direct permite servir el modelo en maquinas con RAM limitada leyendo la tabla de 20,27 GiB directamente desde SSD.
- Evaluacion de drafters especulativos: permite comparar MTP frente a DFlash 2 en el mismo pack para medir throughput y aceptacion de tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero completo ocupa 38,99 GiB; la seccion de expertos son 12,5 GiB y la de pesos no-expertos 23,6 GiB (incluyendo PLE de 20,27 GiB). Con PLE en modo direct (NVMe) la VRAM requerida baja considerablemente; con PLE en RAM se necesitan ~20,3 GiB de RAM del sistema adicionales.
- GPU recomendadas: NVIDIA Blackwell exclusivamente, sm_120 (RTX 50-series) o sm_121 (GB10/N1X), con CUDA 13.
- No cabe en GPUs consumer anteriores a Blackwell ni en GPUs sin soporte sm_120/sm_121.
- Opciones de despliegue: runtime Basalt v2 (libreria basalt); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (este pack) | 35B | 3B | no disponible | Apache 2.0 | Basalt (.basalt) | IQ3_S + Q8_0 PLE, vision, doble drafter |
| Qwen4-35B-A3B (base oficial) | 35B | 3B | no disponible | Apache 2.0 | BF16 | Referencia sin cuantizar |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B | 3B | no disponible | Apache 2.0 | GGUF | Cuantizacion GSQ-RCO sin empaquetar |
| reitsu333/Qwen4-35B-A3B-GSQ-RCO-Abliterated-IQ3_S-Q8PLE-Basalt | 35B | 3B | no disponible | Apache 2.0 | Basalt (.basalt) | Variante abliterated del mismo pack |

## Limitaciones y advertencias

- Requiere hardware muy especifico: solo GPUs NVIDIA Blackwell (sm_120/sm_121) con CUDA 13; no es portable a arquitecturas anteriores.
- La tabla PLE en Q8_0 ocupa 20,27 GiB; en modo ram exige ~20,3 GiB de RAM adicional, lo que puede ser prohibitivo en equipos modestos.
- Riesgo de alucinacion inherente al modelo base; no se documentan evaluaciones de fidelidad en la informacion.
- Sesgos conocidos: no disponibles en la informacion.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los artefactos derivados (drafters, cuantizaciones) antes de uso comercial.
- El pack tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria publica.
- La seccion de vision usa BF16, lo que anade ~871 MiB y puede afectar al rendimiento si no se necesita entrada multimodal.
- El modelo se distribuye como fichero unico verificado por SHA-256, pero depende del runtime Basalt para su carga; no es compatible con herramientas GGUF estandar.

## Enlaces

- Hugging Face: https://huggingface.co/reitsu333/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizacion GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Pack Basalt de referencia: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Variante abliterated: https://huggingface.co/reitsu333/Qwen4-35B-A3B-GSQ-RCO-Abliterated-IQ3_S-Q8PLE-Basalt
- Runtime Basalt: https://github.com/jesdga95/basalt
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649

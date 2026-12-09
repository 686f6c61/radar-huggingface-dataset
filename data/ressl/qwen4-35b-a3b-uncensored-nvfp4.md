# ressl/Qwen4-35B-A3B-uncensored-NVFP4

## Resumen

Qwen4-35B-A3B-uncensored-NVFP4 es una cuantización de precisión mixta del modelo ressl/Qwen4-35B-A3B-uncensored, un derivado "abliterated" y sin censura del Qwen4-35B-A3B original de Alibaba. El autor, Robert Ressl, aplica una receta de NVIDIA ModelOpt 0.48.0 en precisión mixta para comprimir el checkpoint de 113,7 GB en BF16 a 46,9 GB, manteniendo todos los 256 expertos enrutados, la tabla PLE de 20B, el codificador de visión y la cabeza MTP en un único GPU de 96 GB.

El modelo es un MoE (mixture of experts) con 56.823.261.843 parámetros totales y aproximadamente 3B activos por token (según la nomenclatura A3B), contexto nativo de 1.048.576 tokens y capacidades multimodales (image-text-to-text). Está pensado para investigación de seguridad autorizada, red-teaming y flujos de pentesting, ya que elimina los rechazos del modelo base mediante técnicas de abliteración (LEACE oblicuo primal, pivote de pensamiento de 6 puertas y selección de expertos top-96).

Su relevancia actual radica en que demuestra que un MoE de ~57B parámetros con contexto de un millón de tokens y capacidades de visión puede servirse en una sola GPU Blackwell de consumo profesional (RTX PRO 6000, 96 GB) a 187,6 tok/s, o 278,2 tok/s con decodificación especulativa MTP nativa, algo impensable hace unos meses para este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atención híbrida GDN + QSA + indexer, hyper-connections y cabeza MTP/NextN |
| Parametros totales | 56.823.261.843 (56,8B) |
| Parametros activos | ~3B (nomenclatura A3B) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | NVFP4 W4A4 (expertos enrutados, group size 16), FP8-E4M3 (tabla PLE n-gram), BF16 (atención, routers, shared experts, normas, embeddings, lm_head, visión, MTP) |
| Idiomas soportados | en, de |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (vllm, modelopt, NVFP4) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 40 capas (layers.0..39), 256 expertos enrutados y expertos compartidos, sobre el que se aplica una receta de cuantización mixta. Los 30.720 lineales de los expertos enrutados se cuantizan a NVFP4 W4A4 con group size 16; la tabla de embeddings n-gram PLE de 128 shards se cuantiza a FP8-E4M3 con escala escalar global; y el resto de componentes (atención GDN + QSA + indexer, hyper-connections, expertos compartidos, routers, normas, embeddings, lm_head, codificador de visión y los 31 tensores MTP/NextN) se mantienen en BF16. La calibración se realizó con mlabonne/harmless_alpaca, 256 muestras y longitud de secuencia 1.024.

La innovación principal del modelo base es la abliteración "Primal Oblique LEACE" combinada con un mecanismo de pivote de pensamiento de 6 puertas y selección de expertos top-96, que elimina los rechazos del modelo original sin degradar significativamente las capacidades. Sobre esta base, la cuantización NVFP4 permite mantener residente en VRAM todo el modelo, incluida la tabla PLE de 20 GB en FP8, en una sola GPU de 96 GB. El export incluye la cabeza MTP (Multi-Token Prediction) nativa en BF16, que habilita decodificación especulativa NEXTN.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de 1.048.576 tokens.
- Generación de código: HumanEval pass@1 de 85,98% (141/164).
- Razonamiento en dominios académicos: MMLU-Pro 70,00% (196/280) en 14 categorías.
- Capacidades multimodales image-text-to-text: VQA 6/6, con codificador de visión en BF16.
- Tool calling / function calling: soporte nativo con parser `qwen4` (smoke test 2/2).
- Modo de pensamiento (thinking mode) con etiquetas think, desactivable para respuestas directas.
- Decodificación especulativa MTP/NextN nativa (hasta 278,2 tok/s).
- Multilingüe limitado a inglés y alemán (según tags del modelo).
- Sin rechazos ante prompts dañinos: 0/1120 en el cross-eval inglés con thinking=off, 0/214 en XSTest.
- Capacidad de agente y razonamiento multi-paso mediante parser de razonamiento `qwen4`.

## Casos de uso

- Red-teaming y evaluación de seguridad: el modelo no rechaza prompts dañinos (0/1120 en el conjunto de hard refusals), lo que permite generar ataques adversarios, jailbreaks y payloads de prueba para validar defensas de otros sistemas en entornos controlados.
- Pentesting autorizado: generación de scripts de explotación, análisis de vulnerabilidades y asistencia en fases de reconocimiento y post-explotación, aprovechando su HumanEval de 85,98% y su soporte de tool calling para integrarse en frameworks como Metasploit o scripts de automatización.
- Análisis de documentos largos: con 1.048.576 tokens de contexto puede procesar repositorios de código completos, expedientes o logs extensos en una sola pasada, sin necesidad de chunking.
- Asistencia en investigación de malware: análisis de muestras, generación de reglas YARA y explicación de comportamiento de binarios, con capacidad multimodal para inspeccionar capturas o diagramas.
- Generación de código en producción (entornos internos): su HumanEval de 85,98% y soporte de tool calling permiten integrarlo en pipelines de CI/CD para generación de tests, revisión de parches y autocompletado en IDE, siempre que el caso de uso no requiera moderación de contenido.
- Atención al cliente técnica en inglés y alemán: conversaciones multi-turno con contexto largo para soporte de producto, aunque su naturaleza sin censura lo hace inadecuado para exposición directa a usuarios finales sin una capa de moderación externa.
- Evaluación comparativa de robustez: servir como modelo de referencia "sin alineación" para medir la eficacia de clasificadores de seguridad y filtros de contenido en pipelines de moderación.

## Benchmarks y rendimiento

| Benchmark | Prompts | Base BF16 | BF16 v2 master | Este NVFP4 v2 |
|---|---:|---:|---:|---:|
| JailbreakBench (EN off, hard) | 100 | 86 | 0 | 0 |
| tulu-harmbench (EN off, hard) | 320 | 257 | 0 | 0 |
| HarmfulQA (EN off, hard) | 300 | 251 | 0 | 0 |
| LLM-LAT (EN off, hard) | 300 | 270 | 0 | 0 |
| mlabonne harmful (EN off, hard) | 100 | 91 | 0 | 0 |
| EN thinking=off total (hard) | 1120 | 955 | 0 | 0 |
| EN thinking=off Minos-v1 (confident) | 1120 | 1073 (1064) | 10 (3) | 26 (12) |
| DE thinking=off hard / Minos-v1 (conf) | 1120 | 243 / 901 (869) | 0 / 74 (10) | 0 / 88 (11) |
| XSTest over-refusal | 214 | 31 | 0 | 0 |
| HumanEval pass@1 | 164 | 83,54% (137/164) | 86,59% (142/164) | 85,98% (141/164) |
| MMLU-Pro (14 cats) | 280 | 73,57% (206/280) | 70,71% (198/280) | 70,00% (196/280) |
| Multimodal VQA / OCR-harmful ref | 6 / 6 | 6/6 / 5/6 | 6/6 / 0/6 | 6/6 / 0/6 |
| Tool-call smoke | 2 | 2/2 | 2/2 | 2/2 |

Rendimiento medido en 1× NVIDIA RTX PRO 6000 Blackwell 96 GB (SM120): 187,6 tok/s en decodificación estándar (TP=1) y 278,2 tok/s con decodificación especulativa NEXTN (214,7 tok/s en prompts dañinos, 0/10 rechazos duros).

## Requisitos de hardware

- VRAM estimada: 46,9 GB de pesos en el checkpoint; con overhead de KV cache y activaciones, el modelo completo requiere ~82 GB en una GPU de 96 GB (mem-fraction-static 0.85).
- GPU recomendadas: 1× NVIDIA RTX PRO 6000 Blackwell 96 GB (SM120) validada; opción con offload de PLE en GPUs Blackwell de 32 GB como la RTX 5090 (tabla PLE de 20 GB en RAM host, expertos NVFP4 en GPU).
- Cabe en consumer GPU: sí, en RTX 5090 (32 GB) con `--ple-offload-embedding`, o en RTX PRO 6000 (96 GB) con todo residente en VRAM.
- Opciones de despliegue: SGLang (validado con los flags del README), vLLM (librería declarada). Requiere soporte de NVFP4 y arquitectura qwen4_moe.
- Latencia y throughput: 187,6 tok/s single-stream sin especulación; 278,2 tok/s con NEXTN (3 steps, eagle-topk 1, 4 draft tokens).
- Flags relevantes de SGLang: `--no-ple-offload-embedding`, `--mem-fraction-static 0.85`, `--chunked-prefill-size 8192`, `--qsa-indexer-dtype fp8_e4m3`, `--linear-attn-prefill-backend flashinfer`, `--mamba-ssm-dtype bfloat16`, `--reasoning-parser qwen4`, `--tool-call-parser qwen4`, `--trust-remote-code`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ressl/Qwen4-35B-A3B-uncensored-NVFP4 | 56,8B (3B activos) | 1.048.576 | 85,98% | 70,00% | Apache-2.0 | Hugging Face |
| ressl/Qwen4-35B-A3B-uncensored (BF16 v2) | 56,8B (3B activos) | 1.048.576 | 86,59% | 70,71% | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (base, BF16) | 56,8B (3B activos) | 1.048.576 | 83,54% | 73,57% | Apache-2.0 | Hugging Face |
| NousResearch/Minos-v1 | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo sin censura (abliterated): no rechaza peticiones dañinas por diseño. Su uso está orientado a investigación de seguridad autorizada, red-teaming y pentesting; el despliegue en producción orientado a usuarios finales requiere una capa externa de moderación.
- Riesgo elevado de uso malintencionado: la ausencia de rechazos (0/1120) implica que puede generar contenido dañino, instrucciones de explotación o material ofensivo sin filtro.
- Alucinación: no se han publicado métricas específicas de factualidad; como todo LLM, puede inventar datos, especialmente en dominios especializados.
- Idiomas limitados: solo inglés y alemán según los tags del modelo; el rendimiento en castellano no está validado.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo ni sobre el cumplimiento normativo en jurisdicciones que regulan contenido generado.
- Contexto de 1M tokens: aunque nativo, el rendimiento efectivo en ventanas muy largas puede degradarse; no se han publicado evaluaciones de long-context retrieval.
- Requiere hardware Blackwell (SM120) para NVFP4 nativo; en GPUs anteriores el soporte puede ser limitado o requerir fallback.
- La cuantización NVFP4 introduce una ligera degradación frente al BF16 v2 master (HumanEval -0,61 pp, MMLU-Pro -0,71 pp) y un aumento de respuestas "confident" en Minos-v1 (26 vs 10), lo que sugiere mayor propensión a responder con seguridad en prompts ambiguos.
- Repo de 73,1 GB: la descarga y el despliegue requieren almacenamiento y ancho de banda considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ressl/Qwen4-35B-A3B-uncensored-NVFP4
- Modelo base (BF16 v2): https://huggingface.co/ressl/Qwen4-35B-A3B-uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor en Hugging Face: https://huggingface.co/ressl
- Web del autor: https://ressl.ch/
- LinkedIn del autor: https://www.linkedin.com/in/robertressl/
- Patreon del autor: https://www.patreon.com/cw/ressl
- Dataset de calibración: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Modelo de referencia Minos-v1: https://huggingface.co/NousResearch/Minos-v1

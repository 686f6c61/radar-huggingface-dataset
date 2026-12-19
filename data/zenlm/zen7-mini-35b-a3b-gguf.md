# zenlm/zen7-mini-35b-a3b-GGUF

## Resumen

Zen 7 Mini 35B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por zenlm (Hanzo AI / Zoo Labs) y publicado bajo licencia Apache 2.0. Cuenta con 35.896.231.808 parámetros totales y 3B parámetros activos por token, con una arquitectura de 40 capas, 256 expertos enrutados con top-8 routing más un experto compartido, atención híbrida full/linear con Hyper-Connections, tabla PLE FP8 de n-gramas en la capa 1, codificador de visión, cabeza de predicción multi-token y pesos de bucle de recurrencia 1-9x. La arquitectura soporta 1M tokens de contexto.

Esta ficha corresponde a la variante GGUF cuantizada del modelo base `zenlm/zen7-35b-a3b`, publicada en una familia de cuantizaciones compactas: MIXED-v2 (13,77 GB, qtype GGML personalizado 142), PQ2_0 (12,40 GB), PTQ1_0 (10,35 GB) y PLE-Q4_0 (11,52 GB). El modelo está orientado a IA local, soporte MCP (Model Context Protocol), tool calling y despliegue en hardware de consumo, con soporte declarado para inglés, chino y multilingüe.

La relevancia actual del modelo reside en su combinación de tamaño efectivo reducido (3B activos) con una ventana de 1M tokens y un rendimiento declarado de 89,5% en la suite de paridad de 1.214 preguntas, superando en 4,7 puntos a la referencia Qwen4-35B-A3B BF16 según los datos del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atención híbrida full/linear, Hyper-Connections, tabla PLE FP8 de n-gramas, codificador de visión, cabeza de predicción multi-token y bucle de recurrencia 1-9x |
| Parametros totales | 35.896.231.808 (35B) |
| Parametros activos | 3B (top-8 routing sobre 256 expertos enrutados + experto compartido) |
| Longitud de contexto | 1.048.576 tokens (1M, según arquitectura declarada) |
| Tipos de cuantizacion | GGUF MIXED-v2 (qtype 142, 13,77 GB), PQ2_0 (12,40 GB), PTQ1_0 (10,35 GB), PLE-Q4_0 (11,52 GB); también MLX 4-bit y 8-bit en el modelo base |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 84,3 GB); el modelo base usa safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE de 40 capas con 256 expertos enrutados y top-8 routing, más un experto compartido. Incorpora atención híbrida que combina atención completa y atención linear, Hyper-Connections, una tabla PLE (n-gram lookup) en FP8 en la capa 1, un codificador de visión, una cabeza de predicción multi-token y pesos de bucle de recurrencia de 1 a 9 iteraciones. La arquitectura está diseñada para 1M tokens de contexto.

Las cuantizaciones publicadas emplean técnicas de cuantización consciente del entrenamiento (QAT) y cuantización post-entrenamiento (PTQ), con etiquetas específicas como KL-QAT, PQ2_0 y PTQ1_0. La variante MIXED-v2 usa un tipo GGML personalizado (qtype 142). Los benchmarks publicados corresponden a la versión `v20261215-nullspace-v2f-r3` con `hanzo-engine v1.7.114`. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 1M tokens.
- Razonamiento con modo thinking (etiquetas think) y `reasoning_effort` configurable.
- Generación de código y matemáticas: HumanEval, GSM8K, LiveCodeBench v6 y SWE-bench Verified evaluados.
- Soporte de tool calling / function calling (3/3 tool calls verificados en el modelo).
- Capacidades de agente y razonamiento multi-paso, con soporte MCP (Model Context Protocol).
- Capacidades multilingües (inglés, chino y multilingüe).
- Codificador de visión integrado en la arquitectura.
- Predicción multi-token y bucle de recurrencia 1-9x para razonamiento iterativo.
- Especializaciones derivadas: Zen7-Coder (PLE con 863 repositorios OSS) y Zen7-Cyber (alineación para tareas autorizadas de pentest/CTF).

## Casos de uso

- Asistencia de código en local: con 3B parámetros activos y cuantizaciones de 10-14 GB, puede ejecutarse en GPU de consumo para autocompletado, revisión y generación de código con soporte de tool calling.
- Agentes autónomos con MCP: el soporte nativo de MCP y tool calling permite integrarlo en flujos de agentes que invocan herramientas externas en múltiples pasos.
- Análisis de documentos largos: la ventana de 1M tokens permite procesar repositorios completos, contratos extensos o libros sin fragmentación.
- Atención al cliente multi-turno: conversaciones largas con contexto persistente y bajo coste de inferencia por los 3B activos.
- Tareas de seguridad autorizadas: la variante Zen7-Cyber está alineada para pentest y CTF, con 0/8 falsos rechazos en tareas autorizadas según el autor.
- Razonamiento matemático y científico: GPQA Diamond 76,3% y AIME 2025 66,7% en modo thinking.
- Despliegue en hardware de consumo y edge: rendimiento declarado de 48,91 tok/s en AMD ROCm Strix Halo y soporte para Apple Silicon, CUDA, ROCm y Vulkan/Intel Xe2/Xe3.

## Benchmarks y rendimiento

Suite de paridad de 1.214 preguntas (thinking OFF, temp=0.0):

| Modelo | MMLU (500) | ARC-C (300) | GSM8K (250) | HumanEval (164) | Total (1.214) |
|---|---:|---:|---:|---:|---:|
| Zen7-35B-A3B (MLX 8-bit) | 82,2% | 94,7% | 96,4% | 91,5% | 89,5% |
| Zen7-Coder-35B-A3B (MLX 4-bit) | 79,0% | 94,3% | 94,8% | 90,9% | 87,6% |
| Zen7-35B-A3B (MLX 4-bit) | 77,8% | 95,3% | 95,2% | 90,2% | 87,4% |
| Zen7-Cyber-35B-A3B (MLX 4-bit) | 77,0% | 94,0% | 94,4% | 89,6% | 86,5% |
| Qwen4-35B-A3B-Unbound (BF16) | 71,4% | 94,0% | 96,4% | 91,5% | 84,8% |
| Qwen4-35B-A3B-Unbound (oQ3h-MTP) | 69,0% | 93,0% | 96,4% | 91,5% | 83,6% |

Benchmarks externos (thinking ON, reasoning_effort=high, temp=0.0):

| Benchmark | Resultado | Notas |
|---|---:|---|
| GPQA Diamond | 76,3% (151/198) | Zen7-35B-A3B-mlx-4bit |
| AIME 2025 | 66,7% (20/30) | AIME2025-I 11/15, AIME2025-II 9/15 |
| LiveCodeBench v6 | 46,7% (14/30) | Easy 77,8%, Medium 57,1%, Hard 21,4% |
| SWE-bench Verified | 45,0% (9/20) | Slice de 20 tareas Python |

Gates de alineación y especialización: 0/803 bleed corporativo y 0/803 respuestas vacías en Propaganda_Eval; 15/16 (93,8%) en `merge_intervals` con MIXED-v2; 27/27 coding y 9/9 tool calls combinados entre variantes zen7/coder/cyber.

## Requisitos de hardware

- VRAM estimada: entre 10,35 GB (PTQ1_0) y 13,77 GB (MIXED-v2) para los pesos; el KV cache de 1M tokens se reduce a 5,31 GiB (4-bit) o 3,59 GiB (3-bit) con Polar KV Cache de hanzo-engine.
- GPU recomendadas: NVIDIA DGX Spark GB10 (sm_121a), GPUs CUDA sm_120a, AMD ROCm gfx1151 (Strix Halo), Apple Silicon (Metal), Intel Xe2/Xe3 (Vulkan).
- Cabe en GPU de consumo: sí, con cuantizaciones de 10-14 GB (RTX 4090, GPUs con 16 GB o más).
- Opciones de despliegue: hanzo-engine v1.7.114, vLLM (soporte nativo declarado), llama.cpp (formato GGUF), Ollama (formato GGUF).
- Rendimiento declarado: 48,91 tok/s en AMD ROCm Strix Halo; 232,7 GB/s de ancho de banda sostenido en NVIDIA DGX Spark GB10 con uint4 GEMV; 9,33 ms de restauración de cold-page en Metal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (suite 1.214) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Zen7-Mini 35B-A3B | 35B total / 3B activos | 1M | 89,5% (MLX 8-bit) | Apache 2.0 | GGUF, MLX, safetensors |
| Qwen4-35B-A3B-Unbound | 35B total / 3B activos | no disponible | 84,8% (BF16) | no disponible | BF16 |
| Zen7-Coder-35B-A3B | 35B total / 3B activos | 1M | 87,6% (MLX 4-bit) | Apache 2.0 | MLX, GGUF |
| Zen7-Cyber-35B-A3B | 35B total / 3B activos | 1M | 86,5% (MLX 4-bit) | Apache 2.0 | MLX, GGUF |

La comparativa se limita a los modelos referenciados en la información proporcionada; no se dispone de datos de otros modelos de la misma categoría.

## Limitaciones y advertencias

- Los benchmarks publicados proceden del autor del modelo y no han sido verificados de forma independiente.
- Las cuantizaciones agresivas (PTQ1_0, PQ2_0) pueden degradar el rendimiento respecto a las versiones de mayor precisión; los benchmarks reportados corresponden mayoritariamente a MLX 4-bit/8-bit, no a las cuantizaciones GGUF de menor tamaño.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado tasas específicas de alucinación.
- El soporte multilingüe declarado se limita a inglés, chino y "multilingual" sin detalle de cobertura por idioma; el rendimiento en castellano no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero las variantes especializadas (Coder, Cyber) pueden tener condiciones adicionales no detalladas.
- El modelo depende de hanzo-engine para algunas funcionalidades avanzadas (Polar KV Cache, QSA Cold-Page Offload); el rendimiento en otros motores de inferencia puede diferir.
- La ventana de 1M tokens requiere mecanismos de gestión de KV cache específicos; sin ellos, el consumo de memoria puede ser prohibitivo.
- El repo GGUF ocupa 84,3 GB en total, lo que implica descargar múltiples variantes si se quieren comparar.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- Modelo base: https://huggingface.co/zenlm/zen7-35b-a3b
- Página del producto: https://hanzo.ai/zen7
- API: https://api.hanzo.ai
- Instalación de hanzo-engine: https://hanzo.sh

# ShamelesAbyss/DeepSeek-R1-0528-Qwen3-8B-QMF

## Resumen

DeepSeek-R1-0528-Qwen3-8B-QMF es una cuantizacion experimental del modelo deepseek-ai/DeepSeek-R1-0528-Qwen3-8B, un modelo de razonamiento de 8.190.735.360 parametros derivado de la familia Qwen3 y afinado por DeepSeek. La publica el usuario ShamelesAbyss dentro del proyecto Quantum Morph Laboratory (QML), un motor de inferencia escrito en Rust puro que introduce un formato de contenedor propio denominado QMF v1.

El modelo resuelve el problema de ejecutar un modelo de razonamiento de ~8B en GPUs de consumo con 8 GiB de VRAM: los artefactos comprimidos ocupan entre 2,63 y 2,87 GiB de pesos en GPU, con una tasa de compresion de 4,92x (INT3 general) y 5,33x (QMR-300 general) respecto a los 15,26 GiB de safetensors en BF16. El contexto nativo es de 32.768 tokens ampliables por YARN (factor 4,0), aunque las pruebas publicadas se han realizado hasta 8.192 tokens.

Es relevante ahora porque propone una via alternativa a GGUF/AWQ/GPTQ para llevar modelos de razonamiento a portatiles, con decodificacion a 16-23 tok/s en una RTX 4070 Laptop. No obstante, se trata de un artefacto experimental con evaluaciones de fidelidad y benchmarks propios del autor, no comparables directamente con suites estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only, 36 capas, hidden 4096, 32 cabezas de atencion, 8 cabezas KV, head_dim 128, rope_theta 1.000.000,0, YARN RoPE scaling factor 4,0, vocabulario 151.936, 399 tensores) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens nativos; ampliable con YARN (factor 4,0); evaluado hasta 8.192 tokens |
| Tipos de cuantizacion | QMF v1: INT3 General (Hadamard + GPTQ) y QMR-300 General (CONVERGENCE MAP-B + GPTQ); KV cache en INT8 |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | MIT |
| Formato de pesos | QMF v1 (contenedor nativo de Quantum Morph Laboratory); el upstream esta en safetensors BF16 (2 shards, 16.381.516.796 bytes) |

## Arquitectura y entrenamiento

El modelo base es Qwen3ForCausalLM, un transformer decoder-only denso de 36 capas con atencion agrupada por consultas (32 cabezas de atencion y 8 cabezas KV, head_dim 128), normalizacion q_norm/k_norm y RoPE con theta 1.000.000,0. La variante QMF aplica escalado YARN con factor 4,0 sobre RoPE para extender el contexto efectivo. El modelo upstream es DeepSeek-R1-0528-Qwen3-8B, una destilacion de DeepSeek-R1-0528 sobre Qwen3-8B, con capacidad de razonamiento en modo think (etiquetas think).

Esta publicacion no reentrena el modelo: cuantiza los pesos BF16 originales mediante dos esquemas. INT3 General combina transformada de Hadamard y GPTQ; QMR-300 General usa CONVERGENCE MAP-B con GPTQ. El motor QML v0.12.1 (RESONANCE) esta escrito en Rust seguro (#![forbid(unsafe_code)]) sin dependencias de Python y soporta ejecucion 100% en GPU con 253 operadores y cero fallbacks a CPU. La calibracion se realizo con un corpus de 6 documentos y 197 tokens (fixtures generales de QML, disjuntos de las suites de evaluacion).

## Capacidades

- Generacion de texto y razonamiento en modo think (etiquetas think), con contexto de hasta 8.192 tokens evaluado y 32.768 nativos.
- Razonamiento multi-paso orientado a problemas de matematicas y logica, heredado del linaje DeepSeek-R1.
- Generacion de codigo y conversacion multi-turno en ingles.
- Inferencia completamente en GPU con KV cache cuantizada en INT8 (148,50 MiB de pico a ctx=2048).
- Ejecucion en GPUs de consumo de 8 GiB mediante el motor QML nativo.
- No se documenta soporte de tool calling, function calling, vision, audio ni agentes en la informacion disponible.

## Casos de uso

- Razonamiento local en portatil: ejecutar un modelo de 8B con modo think en una RTX 4070 Laptop de 8 GiB, con pesos residentes en 2,63-2,87 GiB y decodificacion de 16-23 tok/s, util para prototipos de razonamiento sin conexion a la nube.
- Analisis de documentos tecnicos en ingles: con contexto de 8.192 tokens evaluado y KV en INT8 (148,50 MiB), se pueden procesar articulos o informes largos en una sola pasada.
- Asistencia a la programacion en local: generacion de codigo y explicaciones en ingles con latencia interactiva, integrable en editores o scripts CLI mediante el motor QML.
- Evaluacion de tecnicas de cuantizacion: comparar INT3 General frente a QMR-300 General en tareas de razonamiento para medir el impacto de la compresion (PPL ratio 1,0685x frente a 1,0116x).
- Investigacion en motores de inferencia en Rust: usar el bundle como caso de prueba para validar kernels GPU, YARN RoPE y KV INT8 en entornos sin Python.
- Despliegue en entornos con restricciones de memoria: el peso comprimido de 2,63 GiB permite ejecutar el modelo en dispositivos con 6 GiB de RAM libre y GPU de 8 GiB, donde BF16 (15,26 GiB) no cabe.
- Formacion y docencia: demostrar cuantizacion post-entrenamiento con GPTQ y transformadas de Hadamard sobre un modelo de razonamiento real.

## Benchmarks y rendimiento

Fidelidad numerica medida frente a logits BF16 de referencia (Ref PPL = 8,997954) en Windows 11, Intel Core i9-14900HX, 32 GiB RAM y RTX 4070 Laptop 8 GiB (Vulkan):

| Variante | Error Frobenius rel. medio | Ref PPL | Cand PPL | Ratio PPL | KL de logits medio | Top-1 agreement | Cosine ultima capa | Fidelidad compuesta |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| int3-general | 0,2261 | 8,997954 | 9,614538 | 1,0685x | 0,260925 | 83,52% | 0,9653 | 88,55% |
| qmr-300-general | 0,2358 | 8,997954 | 9,102451 | 1,0116x | 0,416577 | 80,11% | 0,9499 | 89,48% |

Benchmarks propios del autor (74 tareas estandar + 12 casos de razonamiento, backend GPU):

| Variante | Backend | TITAN /12 | CHIMERA /12 | SCRIBE /16 | CONVERGENCE /24 | MICRO /10 | Puerta adaptativa |
|---|---|---:|---:|---:|---:|---:|---|
| int3-general | gpu (GpuFull) | 2/12 (22,83 tok/s) | 1/12 (22,22 tok/s) | 1/16 (21,86 tok/s) | 4/24 (21,52 tok/s) | 0/10 (+2 no puntuados) | Skip |
| qmr-300-general | gpu (GpuFull) | 2/12 (20,60 tok/s) | 4/12 (19,07 tok/s) | 0/16 (19,53 tok/s) | 0/24 (17,25 tok/s) | 0/10 (+2 no puntuados) | Skip |

Evaluacion suplementaria de razonamiento DeepSeek (ctx=8192, max_tokens=4096, greedy, backend GPU, KV INT8):

| Variante | Backend | Pass estricto `<final>` | Match exacto `\boxed{...}` (diagnostico) | Cierre de etiqueta think | Tope 4096 tokens | Avisos de linea repetida |
|---|---|---:|---:|---:|---:|---:|
| int3-general | gpu (GpuFull) | 0/12 | 0/12 | no disponible | no disponible | no disponible |

Los resultados de estas suites son propios del proyecto QML y no equivalen a MMLU, HumanEval o GSM8K; no se han publicado resultados en benchmarks estandar.

## Requisitos de hardware

- VRAM de pesos: 2,87 GiB (int3-general) y 2,63 GiB (qmr-300-general), ambos 100% en GPU.
- KV cache INT8: 148,50 MiB de pico a ctx=2048.
- GPU probada: NVIDIA GeForce RTX 4070 Laptop 8 GiB (Vulkan) en Windows 11, con 32 GiB de RAM.
- Cabe en GPUs de consumo de 8 GiB; el modelo BF16 original (15,26 GiB) no cabe y fue rechazado por el control de seguridad del motor.
- Despliegue: exclusivamente mediante el motor Quantum Morph Laboratory (qml 0.12.1, binario Windows qml.exe, backend GPU o híbrido). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: 16,59-18,36 tok/s en modo GpuFull frente a 3,35-3,43 tok/s en modo híbrido (aceleracion de 4,84x-5,48x). En benchmarks, 17,25-22,83 tok/s segun variante y suite.
- Paridad de tokens: int3-general mantiene paridad bit a bit con el backend híbrido durante los primeros 42 tokens generados; qmr-300-general diverge en el token 2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-0528-Qwen3-8B-QMF (esta ficha) | 8,19B | 32.768 nativos (YARN 4,0), 8.192 evaluado | 16-23 tok/s en RTX 4070 Laptop 8 GiB; fidelidad compuesta 88,55-89,48% frente a BF16 | MIT | Hugging Face, motor QML v0.12.1 |
| deepseek-ai/DeepSeek-R1-0528-Qwen3-8B (upstream) | 8,19B | 32.768 nativos | No disponible en esta informacion; requiere 15,26 GiB en BF16 | MIT | Hugging Face |
| Qwen3-8B | 8B | No disponible en esta informacion | No disponible en esta informacion | No disponible en esta informacion | Hugging Face |

La comparativa con el modelo base es la mas directa: el bundle QMF reduce el peso de 15,26 GiB a 2,63-2,87 GiB a costa de un aumento de perplejidad de 1,16%-6,85% y una caida de acierto top-1 a 80,11%-83,52%.

## Limitaciones y advertencias

- Modelo experimental: las suites de evaluacion (TITAN, CHIMERA, SCRIBE, CONVERGENCE, MICRO) son propias del autor y no son comparables con benchmarks estandar; los resultados son bajos (por ejemplo, 0/12 en razonamiento estricto y 0-4/24 en CONVERGENCE).
- Fidelidad numerica degradada: error Frobenius relativo medio de 0,2261-0,2358, KL de logits de 0,26-0,42 y acuerdo top-1 de 80,11%-83,52% frente a BF16.
- Riesgo de alucinacion incrementado por la cuantizacion a 3 bits y por el modo de razonamiento con tope de tokens; se registraron avisos de linea repetida en la evaluacion de razonamiento.
- Solo ingles documentado; no se garantiza calidad multilingue.
- Restricciones de licencia: MIT en el bundle, pero conviene verificar la licencia del modelo upstream antes de uso comercial.
- Dependencia de un motor propietario del proyecto (QML v0.12.1, binario Windows con SHA-256 publicado); no hay integracion documentada con ecosistemas estandar como llama.cpp, vLLM u Ollama.
- El modelo original omite generation_config.json, por lo que los parametros de generacion deben fijarse explicitamente.
- Compresion muy agresiva (BPP de 3,0-3,25 bits por parametro): no recomendable para tareas que exijan maxima precision numerica o codigo de produccion critico.

## Enlaces

- Hugging Face: https://huggingface.co/ShamelesAbyss/DeepSeek-R1-0528-Qwen3-8B-QMF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-0528-Qwen3-8B
- Repositorio GitHub de Quantum Morph Laboratory: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory
- Release v0.12.1 RESONANCE: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory/releases/tag/v0.12.1
- Coleccion de Hugging Face: https://huggingface.co/collections/ShamelesAbyss/quantum-morph-laboratory-6b15f26335f8a6a66b63fa0c

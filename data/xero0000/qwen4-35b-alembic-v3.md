# xero0000/Qwen4-35B-Alembic-v3

## Resumen

Qwen4-35B-Alembic-v3 es un ajuste fino (post-entrenamiento) del modelo MoE Qwen4-35B-A3B, desarrollado por el usuario xero0000. El modelo parte de una arquitectura Mixture of Experts con 3B de parámetros activos y 56,4B totales (incluyendo PLE), y ha sido entrenado íntegramente en local sobre tres GPUs de consumo (RTX 3060 Ti 8 GB, RTX 2080 SUPER 8 GB y RTX 3080 10 GB, 26 GB de VRAM en total) mediante el motor open source ese-moe-trainer, con coste cero en la nube.

La propuesta diferencial de Alembic-v3 es su especialización en generación y reparación de kernels GPU (CUDA y Triton) evaluada sobre KernelBench L1+L2, donde alcanza un 82,5 % de compilación en 1-shot y un 61,5 % en precisión estricta FP32 1e-4, superando a su versión anterior (Alembic-v2) en 8 puntos porcentuales. Además, reduce el presupuesto de razonamiento (longitud de las etiquetas think) a una mediana de 3.788 caracteres, 5,3 veces menos que el modelo base.

Es relevante ahora porque demuestra que un ajuste fino de un MoE de 35B con 3B activos puede ejecutarse y cuantizarse por completo en hardware de consumo, publicando pesos en safetensors y GGUF (escalera dinámica de 8 niveles) y compitiendo en tareas de síntesis de kernels con modelos frontera en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Qwen4-35B-A3B |
| Parametros totales | 56,4B (incluyendo PLE) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (escalera Unsloth Dynamic 2.0 de 8 niveles, incluida UD-IQ4_XS); BF16/FP32 para merge |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B, con 56,4B parámetros totales y 3B activos por token, e incorpora PLE (Parameter-Level Experts). El post-entrenamiento se realizó al 100 % en local sobre tres GPUs heterogéneas de consumo (26 GB de VRAM combinados) usando ese-moe-trainer, un motor que implementa streaming de expertos congelados con doble buffer asimétrico multi-GPU, ejecución por microbatches con orden por capas (layer-major) y cálculo de pérdida FP32 troceado para un vocabulario de 248K.

El proceso de publicación incluyó un merge secuencial bit-exacto en FP32→BF16 (W_base + ΔW_v2 + ΔW_v3), cuantización GGUF en 8 niveles con Unsloth Dynamic 2.0, auditorías de salud con weight-xray y verificación de perplejidad mediante streaming con Expert Streaming Engine (ESE). El entrenamiento se orienta específicamente a la síntesis y reparación de kernels GPU (Triton y CUDA), con evaluaciones formales en KernelBench L1+L2 y reparación multi-archivo de repositorios.

## Capacidades

- Generación de código especializada en kernels GPU (Triton y CUDA) con verificación numérica estricta FP32 1e-4.
- Razonamiento con modo thinking (etiquetas think) comprimido: mediana de 3.788 caracteres en Pass@1, sin colapso del modo.
- Auto-reparación en dos turnos (2-Turn Self-Repair): 92,5 % de compilación y 72,0 % en precisión estricta.
- Reparación multi-archivo de repositorios (Repo-Orig): 6/6 casos resueltos.
- Capacidad de fusión de operadores (Level 2 fusion): 62,0 % fast_1_eager en 1-shot y 72,0 % en 2-turn.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: parcialmente demostradas mediante el bucle de auto-reparación en dos turnos.
- Capacidades multilingües: limitadas a inglés (en).
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Síntesis de kernels Triton para producción: el modelo genera kernels GPU funcionalmente correctos (82,5 % compilación en 1-shot, 61,5 % con tolerancia estricta 1e-4) que pueden integrarse en pipelines de entrenamiento o inferencia personalizados.
- Auto-reparación de kernels fallidos en CI/CD: con el modo de dos turnos, el modelo diagnostica y corrige kernels que no compilan o no pasan la verificación numérica, elevando la tasa de éxito al 92,5 %.
- Fusión de operadores (kernel fusion) para optimización de rendimiento: su 62 % en Level 2 fast_1_eager en 1-shot lo hace adecuado para reducir el número de lanzamientos de kernel en modelos de deep learning.
- Reparación de repositorios multi-archivo: el 6/6 en Repo-Orig permite usarlo para corregir errores que abarcan varios ficheros de un proyecto de código.
- Ajuste fino local reproducible: el propio flujo de entrenamiento (ese-moe-trainer sobre GPUs de consumo) sirve como caso de uso para equipos que quieran replicar post-entrenamientos sin coste de nube.
- Evaluación comparativa de modelos en tareas de kernel: su presupuesto de razonamiento reducido (3.788 caracteres de mediana) lo hace útil para benchmarks donde la latencia de generación importa.
- Despliegue en hardware de consumo con cuantización GGUF: la escalera de 8 niveles (incluida UD-IQ4_XS) permite ejecutar el modelo en GPUs con 10-24 GB de VRAM mediante streaming de expertos.

## Benchmarks y rendimiento

Resultados oficiales en KernelBench L1+L2 (n=200, backend Triton, FP32 1e-4, RTX PRO 6000 Blackwell):

| Modelo / Configuracion | Compiled | Strict 1e-4 fast_0 (L1 / L2) | fast_1_eager (L1 / L2) | Med Think Chars |
|---|---|---|---|---|
| Base Qwen4-35B-A3B (1-Shot) | 42,5 % | 29,5 % (17 % / 42 %) | 25,5 % (12 % / 39 %) | 20.047 |
| Alembic-v2 (1-Shot) | 76,0 % | 53,5 % (45 % / 62 %) | 34,5 % (19 % / 50 %) | 4.309 |
| Alembic-v3 (1-Shot) | 82,5 % | 61,5 % (53 % / 70 %) | 42,5 % (23 % / 62 %) | 3.788 |
| Alembic-v2 (2-Turn) | 92,0 % | 65,0 % (54 % / 76 %) | 45,0 % (24 % / 66 %) | 5.263 |
| Alembic-v3 (2-Turn) | 92,5 % | 72,0 % (64 % / 80 %) | 52,5 % (33 % / 72 %) | 4.307 |

Comparativa con modelos frontera (KernelBench L1+L2, n=200, Triton, FP32 1e-4, 1-shot):

| Modelo | Parametros activos | fast_0 (1e-4) | fast_1 overall | L1 fast_1 | L2 fast_1 |
|---|---|---|---|---|---|
| Alembic-v3 (1-Shot) | 3B | 61,5 % | 42,5 % | 23,0 % | 62,0 % |
| Alembic-v3 (2-Turn) | 3B | 72,0 % | 52,5 % | 33,0 % | 72,0 % |
| Fable 5.1 | Cloud Frontier | 70,0 % | 43,0 % | 31,0 % | 55,0 % |
| Claude Opus 5.5 | Cloud Frontier | 68,5 % | 47,5 % | 38,0 % | 57,0 % |
| GPT-6.1 Sol | Cloud Frontier | 85,0 % | 62,5 % | 44,0 % | 81,0 % |
| GPT-6 Astra | Cloud Frontier | 84,0 % | 63,5 % | 47,0 % | 80,0 % |
| Qwen3.8-27B SFT+RL + Think | 27B dense | 41,0 % | 10,5 % | 18,0 % | 3,0 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 288,3 GB en safetensors + GGUF, pero la cuantización UD-IQ4_XS reduce el peso en memoria. El modelo fue entrenado en 26 GB de VRAM combinados con streaming de expertos.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (97,9 GB) para evaluación completa; el entrenamiento se realizó en RTX 3060 Ti 8 GB, RTX 2080 SUPER 8 GB y RTX 3080 10 GB.
- Cabe en GPU de consumo: sí, mediante cuantización GGUF y Expert Streaming Engine (ESE), que permite ejecutar expertos desde disco/RAM.
- Opciones de despliegue: Expert Streaming Engine (ESE) v2.8.1; GGUF compatible con llama.cpp/Ollama (no confirmado explícitamente); vLLM y TGI no confirmados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros activos | Contexto | Rendimiento KernelBench (fast_0 1e-4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alembic-v3 | 3B | no disponible | 61,5 % (1-Shot) / 72,0 % (2-Turn) | Apache 2.0 | Hugging Face, GGUF |
| Alembic-v2 | 3B | no disponible | 53,5 % / 65,0 % | Apache 2.0 | Hugging Face |
| Base Qwen4-35B-A3B | 3B | no disponible | 29,5 % | Apache 2.0 | Hugging Face |
| Fable 5.1 | Cloud Frontier | no disponible | 70,0 % | propietaria | API en la nube |
| Claude Opus 5.5 | Cloud Frontier | no disponible | 68,5 % | propietaria | API en la nube |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; el modelo es un ajuste fino orientado a código de kernels, por lo que puede degradar en tareas generales de conversación.
- Limitaciones de idioma: solo inglés (en).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe cumplir también su propia licencia.
- El alcance del recuento de parámetros no está verificado; no se debe inferir tamaño de pesos ni VRAM a partir de él.
- Los benchmarks se centran exclusivamente en KernelBench L1+L2; no hay datos de MMLU, HumanEval ni otras tareas generales.
- El entrenamiento en GPUs de consumo con streaming de expertos puede introducir latencias altas en producción si no se dispone de hardware adecuado.
- El tamaño del repo (288,3 GB) implica requisitos de almacenamiento considerables.

## Enlaces

- Hugging Face: https://huggingface.co/xero0000/Qwen4-35B-Alembic-v3
- Versión anterior: https://huggingface.co/xero0000/Qwen4-35B-Alembic-v2
- Versión inicial: https://huggingface.co/xero0000/Qwen4-35B-Alembic-v1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del entrenador: https://github.com/xero00000/ese-moe-trainer
- Motor de inferencia: https://github.com/xero00000/expert-streaming-engine
- Herramienta de auditoría: https://github.com/aktor-lab/weight-xray
- Paper técnico: paper/PAPER.md (en el repositorio de Hugging Face)
- Baselines externos de Triton: https://www.g-ftech.com/blog/triton-kernels-27b-sft-rl-gpu-gym-kernelbench

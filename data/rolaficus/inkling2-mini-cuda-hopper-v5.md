# Rolaficus/inkling2-mini-cuda-hopper-v5

## Resumen

Rolaficus/inkling2-mini-cuda-hopper-v5 es un ajuste fino (post-entrenamiento) del modelo base thinkingmachines/Inkling-2-Mini, desarrollado por el usuario Rolaficus para la competición White Circle Halo (pista `ft-inkling`). Su especialidad no es la conversación general, sino la generación, el diagnóstico y la reparación iterativa de kernels GPU nativos para NVIDIA Hopper (`sm_90a`): WGMMA en C++ con CuTe, el DSL de Python `cutlass.cute` y kernels Triton. El modelo se entrena y evalúa contra un oráculo KernelBench endurecido con verificación de precisión emparejada.

El interés del modelo reside en su pipeline de entrenamiento, poco habitual: destilación auto-supervisada con profesor privilegiado (SDFT-v5) seguida de RLVR multi-turno con GRPO/DAPO-v5 sobre NVIDIA H200, usando diagnósticos reales de NVCC, Triton y NCU, y penalizando explícitamente los atajos que envuelven cuBLAS o PyTorch. La model card reporta resultados auditados sobre 40 tareas retenidas de KernelBench (20 de nivel L1 y 20 de L2).

La información disponible no detalla la arquitectura interna, el número de parámetros ni la longitud de contexto del modelo base; el repositorio ocupa 52,8 GB en formato safetensors. La licencia es Apache-2.0 y los idiomas declarados son inglés y código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base thinkingmachines/Inkling-2-Mini; el autor no detalla la arquitectura) |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como spec del modelo; en evaluación se usan 4096 tokens estrictos o 6144 + hasta 2×2048 de continuación de cola (máx. 10.240) |
| Tipos de cuantizacion | no disponible (el repo publica safetensors sin cuantizaciones declaradas) |
| Idiomas soportados | inglés y código |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El autor no documenta la arquitectura del modelo base (transformer, MoE u otra); la ficha se limita a lo declarado. El post-entrenamiento consta de tres fases sobre thinkingmachines/Inkling-2-Mini, ramificado directamente desde Base para evitar contaminación de SFT previo y sin filas AGPL-3.0 de `unsloth-kernels`. La fase P2 es un paquete dorado de 33 trayectorias de CuTe para Hopper validadas por longitud (≤ 12.288 tokens; 38 verificadas en vivo sobre H200), que cubren WGMMA TF32 con `GMMA::ss_op_selector`, `Layout_K_SW128_Atom<tfloat32_t>` y `cvt.rna.tf32.f32`, el DSL `cutlass.cute 4.6.2`, reparación multi-turno con Attempt-Ledger y NCU, y 15 anclas Triton no-GEMM sin fuga de datos.

La fase P3 aplica destilación auto-supervisada on-policy (SDFT-v5) con KL inversa y profesor privilegiado (`reference_kl_coef=0.05`) para adquirir sintaxis CuTe de Hopper y capacidad de reparación multi-turno sin olvido catastrófico de las capacidades Triton del base. La fase P4 es RLVR multi-turno de 3 turnos con GRPO/DAPO-v5 sobre H200: rollouts on-policy con diagnósticos NVCC/Triton sin truncar, perfilado NCU, verificación de precisión emparejada (GEMM TF32 frente a cuBLAS-TF32; FP32 IEEE estricto en no-GEMM), pruebas de perturbación de parámetros y pureza de kernel personalizado (recompensa cero para atajos con cuBLAS o wrappers de PyTorch). El autor garantiza cero solapamiento de task-ID entre las prompts de entrenamiento P2/P4 y las 40 tareas de evaluación retenidas.

## Capacidades

- Generación de kernels GPU en C++ con CuTe para Hopper (`sm_90a`), incluidos WGMMA TF32 con Tensor Cores.
- Generación de kernels con el DSL de Python `cutlass.cute` (versión 4.6.2 citada).
- Generación y reproducción de kernels Triton, incluidos los no-GEMM.
- Diagnóstico y reparación iterativa multi-turno de kernels a partir de errores de compilación de NVCC y Triton, y de perfiles NCU.
- Razonamiento de ingeniería de rendimiento: optimización de kernels guiada por benchmarks (`do_bench`) y verificaciones de corrección con múltiples semillas.
- Cumplimiento de restricciones de precisión: GEMM en TF32 frente a cuBLAS-TF32 y no-GEMM en FP32 IEEE estricto (`rtol=atol=1e-4`).
- Generación de texto y código en inglés; no se declaran capacidades multilingües adicionales.
- No se documentan tool calling, function calling, modo de razonamiento extendido, visión ni audio.

## Casos de uso

- Optimización de kernels GEMM en producción: el modelo escribe variantes WGMMA en CuTe C++ para Hopper y las valida contra un oráculo de precisión emparejada, lo que encaja en equipos que mantienen capas de álgebra lineal a medida sobre H100/H200.
- Migración de kernels Triton a CuTe: dado un kernel Triton existente, el modelo puede proponer una versión CuTe C++ o `cutlass.cute` equivalente y repararla a partir de los errores de compilación.
- Reparación automática en CI de kernels: integrado en un pipeline que compile con NVCC, ejecute pruebas de corrección y devuelva diagnósticos, el modelo itera hasta tres turnos por intento para corregir fallos de compilación o de precisión.
- Ingeniería de rendimiento asistida: el modelo interpreta perfiles NCU y propone cambios concretos (layouts, swizzling, selección de operadores) orientados a superar umbrales de speedup como 1,0x o 1,2x.
- Generación de kernels no-GEMM en FP32 estricto: útil para operadores de reducción, normalización o activación donde se exige IEEE FP32 y no se admite TF32.
- Evaluación y benchmarking de candidatos: sirve como generador de soluciones en arneses tipo KernelBench con verificación de pureza, descartando propuestas que solo envuelven cuBLAS o PyTorch.
- Formación interna de ingenieros de kernels: las trayectorias multi-turno con Attempt-Ledger y diagnósticos sirven como material de estudio de patrones CuTe para Hopper.

## Benchmarks y rendimiento

Resultados auditados sobre 40 tareas retenidas de KernelBench (20 L1 + 20 L2) en NVIDIA H200, con oráculo de precisión emparejada, 3 semillas y perturbaciones. La evaluación multi-turno persiste los 3 turnos; la de un solo disparo corresponde al turno 1.

| Modelo / brazo | Correct@3 | fast_1 (>1,0x) | fast_1.2 (≥1,2x) | Speedup medio (40) | Geomean (correctos) |
|---|---:|---:|---:|---:|---:|
| Base Inkling-2-Mini (estricto 4096) | 97,5% | 57,5% | 35,0% | 2,0856x | 1,1532x |
| Base Inkling-2-Mini (6144+cola) | 100,0% | 57,5% | 37,5% | 2,1330x | 1,1378x |
| Round 5 (grpo, 6144+cola) | 100,0% | 60,0% | 40,0% | 1,9155x | 1,0954x |

| Modelo / brazo (un solo disparo) | Compile@1 | Correct@1 | fast_1 | fast_1.2 | Speedup medio | Geomean |
|---|---:|---:|---:|---:|---:|---:|
| Base (estricto, 4096) | 80,0% | 75,0% | 32,5% | 17,5% | 1,6882x | 0,9883x |
| Round 5 (6144+cola) | 97,5% | 87,5% | 45,0% | 32,5% | 1,6999x | 0,9542x |

Auditoría de pureza de kernel personalizado (40 tareas): el base estricto pasa 39/40 con 25/40 puros y 11/40 puros con fast_1; el base con cola y Round 5 pasan 40/40 con 27/40 puros y 12/40 puros con fast_1. En GEMM/TC, Round 5 logra 16/29 puros y 2/29 puros con fast_1; los backends son `pytorch_fallback:3` y `triton:37`.

Auditoría FP32 IEEE estricto (`INKLING_ALLOW_TF32=0`, `rtol=atol=1e-4`): base estricto con correct 60,0%, fast_1 55,0%, fast_1.2 30,0% y geomean 1,6249x; base con cola 62,5%, 55,0%, 35,0% y 1,7220x; Round 5 62,5%, 55,0%, 27,5% y 1,4869x.

## Requisitos de hardware

- El repositorio ocupa 52,8 GB en safetensors; la VRAM necesaria no está publicada y no debe inferirse del recuento de parámetros.
- El entrenamiento y la evaluación se realizaron sobre NVIDIA H200; los kernels objetivo son de arquitectura Hopper (`sm_90a`), por lo que la generación está orientada a H100/H200.
- No se declara compatibilidad con GPU de consumo; no disponible.
- Opciones de despliegue: no disponibles en la información proporcionada (no se citan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput de inferencia: no disponibles. Los únicos tiempos publicados son los speedups de los kernels generados, no del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rolaficus/inkling2-mini-cuda-hopper-v5 | no disponible | no disponible (evaluado a 4096 o 6144+cola) | Kernels Hopper CuTe/Triton con RLVR | Apache-2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | Modelo generalista de partida | no disponible en la información | Hugging Face |
| Alternativas especializadas en generación de kernels | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante que publica el autor es contra su propio modelo base: Round 5 mejora la compilación en un solo disparo (97,5% frente a 80,0%) y la corrección (87,5% frente a 75,0%), a costa de un speedup medio ligeramente inferior en multi-turno (1,9155x frente a 2,1330x). No se dispone de datos de otros modelos de la misma categoría.

## Limitaciones y advertencias

- Especialización estrecha: está entrenado para kernels Hopper, CuTe y Triton; su rendimiento en conversación general, otros lenguajes o tareas ajenas al dominio no está evaluado.
- Idiomas limitados a inglés y código; no se declaran capacidades en castellano.
- Riesgo de alucinación en APIs y sintaxis: el modelo puede producir firmas CuTe o `cutlass.cute` plausibles pero incorrectas; la model card insiste en la verificación por ejecución y el oráculo de precisión.
- Dependencia de la arquitectura: los kernels objetivo son `sm_90a`; no se garantiza su utilidad para Ampere, Ada ni arquitecturas posteriores.
- El autor advierte de que las soluciones que envuelven cuBLAS o PyTorch reciben recompensa cero en entrenamiento; aun así, la auditoría muestra 3 casos con `pytorch_fallback` y solo 27/40 kernels puros.
- En la auditoría FP32 IEEE estricto, Round 5 empeora el geomean (1,4869x) respecto al base con cola (1,7220x) y baja fast_1.2 al 27,5%; conviene validar por régimen de precisión.
- El recuento de parámetros del repositorio no está verificado; no debe usarse para estimar tamaño ni VRAM.
- Sin descargas ni likes en el momento de la consulta y fecha de creación futura (2026-12-14) en los metadatos; tratar la trazabilidad y la reproducibilidad con cautela.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los datos de terceros pueden imponer condiciones adicionales no detalladas aquí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rolaficus/inkling2-mini-cuda-hopper-v5
- Dataset y artefactos: https://huggingface.co/datasets/Rolaficus/inkling2-mini-hopper-cute-rlvr-v5
- Write-up técnico: https://huggingface.co/spaces/Rolaficus/inkling2-mini-hopper-cute-writeup
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini

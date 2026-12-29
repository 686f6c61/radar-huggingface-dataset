# xero0000/Qwen4-35B-Alembic-v6

## Resumen

Qwen4-35B-Alembic-v6 es un ajuste fino del modelo Qwen/Qwen4-35B-A3B desarrollado por el usuario xero0000, publicado en Hugging Face. Se trata de un modelo de generacion de codigo con arquitectura MoE (Mixture of Experts) sobre la que se ha aplicado un esquema de "dynamic per-token looping" denominado mHC-LoopMoE v2, junto con aprendizaje por refuerzo verificable en linea (RLVR) en una etapa 3. El objetivo declarado es concentrar el calculo en los tokens dificiles (bugs de algoritmos, kernels GPU) y salir temprano en tokens triviales (sintaxis repetitiva), reduciendo el coste de decodificacion.

El autor afirma haber entrenado el modelo completamente en local sobre tres GPU de consumo heterogeneas (RTX 3060 Ti 8 GB, RTX 2080 SUPER 8 GB y RTX 3080 10 GB, 26 GB de VRAM total) mediante su herramienta ese-moe-trainer, y servirlo con su propio motor de inferencia, Expert Streaming Engine (ESE), con compresion de cache KV via unidades de textura (bc5_tmu).

Es relevante ahora porque es un ejemplo extremo de reproducibilidad en modelos open source: trainers, motor de inferencia, adaptadores LoRA y recibos de evaluacion se publican de forma abierta, y propone una tecnica poco habitual (enrutado delta consciente del estado con cabecera de parada aprendida) para reducir tokens generados y truncamientos en tareas de codigo y verificacion formal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con dynamic looping (mHC-LoopMoE v2) sobre modelo base Qwen4-35B-A3B; incluye capas de GatedDeltaNet SSM segun la model card |
| Parametros totales | No disponible con verificacion (la etiqueta del modelo indica 35B como parte del ID y del base model, pero el recuento no esta verificado) |
| Parametros activos | No disponible (el base model lleva sufijo A3B, pero no se detalla con cifras verificadas) |
| Longitud de contexto | No disponible en la informacion proporcionada (se menciona un escenario de despliegue con 4x64K slots, no una longitud de contexto oficial) |
| Tipos de cuantizacion | GGUF; se cita un adaptador LoRA F16 de 474 MiB y una version del modelo base cuantizada en UD-IQ4_XS (usada como brazo "Base v5" en las evaluaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, adaptadores LoRA en GGUF (F16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE, y es el sexto paso de una serie de adaptadores "Alembic" (v5 es el inmediatamente anterior). Sobre esa base se aplican dos piezas:

1. **RLVR en linea de etapa 3 (LoRA `epoch_0006`, 474 MiB F16):** seis rondas consecutivas de RL con verificador, filtradas por recompensa verificable, sobre kernels GPU, ingenieria inversa "clean-room", reparacion multiarchivo, sistemas en Rust/C++, SIMD/AVX2 y pruebas formales. La model card declara 6 de 6 rondas promocionadas sin regresiones.
2. **Dynamic looping por token (`mHC-LoopMoE v2`, 7,8 MiB, capas 28 a 32):** un enrutador delta consciente del estado (`z = W·x + D·(h_k - h_{k-1})`) y una cabecera de parada aprendida (HaltHead). El modelo sale temprano en aproximadamente el 80 % de los tokens faciles y entra en bucle hasta 3 pasos extra (K=4 en total) en tokens dificiles, sin corromper la cache KV ni los estados del SSM GatedDeltaNet. Existe una etapa 2.5 de co-adaptacion que realinea el adaptador de bucle sobre los estados ocultos producidos por el RLVR de etapa 3.

La model card detalla un historial de ejecucion de 121.952 tokens decodificados con el histograma `loop_hist[0..3] = [97982, 21059, 2782, 129]` y un 80,3 % de salida temprana en el paso 0.

## Capacidades

- Generacion de texto y codigo en ingles, con enfasis en kernels CUDA/Triton, C/C++/Rust, SIMD/AVX2 y reparacion de errores de compilacion.
- Razonamiento con modo razonamiento (se menciona `--reasoning-format deepseek` y etiquetas think en el motor ESE).
- Generacion de pruebas formales y trabajo con teoria de tipos cubical (tareas AnTT).
- Ingenieria inversa "clean-room" de ensamblador x86-64 y LLVM IR hacia C.
- Composicion con LoRA y adaptadores de bucle como artefactos separados y combinables.
- Despliegue multirranura: la model card cita escalado a 8 slots concurrentes y escenarios de 4x64K "swarm-ready".
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Soporte multilingue: limitado al ingles segun la etiqueta `language`.

## Casos de uso

- Generacion de kernels GPU: el modelo fue entrenado con RLVR verificado sobre KernelBench L2, por lo que puede proponer kernels CUDA o Triton cuya compilacion y correccion se validan automaticamente en un pipeline de CI antes de aceptarlos.
- Reparacion multiarchivo en produccion: con un bucle dinamico que dedica pasos extra a los tokens dificiles, encaja en flujos de arreglo de compilacion o de tests fallidos donde la mayor parte del codigo es boilerplate y solo unas regiones requieren esfuerzo extra.
- Ingenieria inversa asistida de binarios: las tareas clean-room de ASM/LLVM IR a C de la evaluacion muestran una tasa de compilacion reducida, pero util como asistente en tooling de analisis con revision humana obligatoria.
- Pruebas formales asistidas: ayudar a escribir borradores de pruebas para verificadores de teoria de tipos (el caso AnTT) con el verificador en bucle para descartar propuestas invalidas.
- Agentes de programacion locales con GPU de consumo: el entrenamiento y la inferencia se validaron sobre 26 GB de VRAM total en tarjetas de gama media, por lo que es un candidato para equipos de desarrollo sin cluster.
- Evaluacion comparativa de tecnicas de "dynamic compute": sirve como banco de pruebas reproducible (con recibos publicados en `evals/`) para estudiar el compromiso entre precision y ahorro de tokens en la decodificacion.
- Despliegue en motores no estandar: como depende de ESE para el bucle dinamico y la compresion bc5_tmu, el caso realista es usar ese motor, no los runners genericos de GGUF.

## Benchmarks y rendimiento

Los datos proceden de `minibench_60` (20 kernels KernelBench L2 verificados en RTX 3080, 16 pruebas AnTT, 24 tareas de ingenieria inversa clean-room), con `max_tokens=4096`, `temp=0.0`, `seed=42` y el motor ESE v2.14+.

| Brazo | pass@1 global | Compilado | KernelBench L2 | AnTT holdout | RE clean-room | Tokens medios | Truncados | Bucles de repeticion |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base v5 (UD-IQ4_XS) | 16/60 (26,67 %) | 20/60 (33,3 %) | 7/20 (35,0 %) | 8/16 | 1/24 (4,2 %) | 2.800 | 30 | 13 |
| v6 RLVR | 19/60 (31,67 %) | 29/60 (48,3 %) | 10/20 (50,0 %) | 7/16 | 2/24 (8,3 %) | 2.329 | 20 | 8 |
| v6 Loop (etapa 2.5 + RLVR) | 17/60 (28,33 %) | 31/60 (51,7 %) | 8/20 (40,0 %) | 7/16 | 2/24 (8,3 %) | 2.034 (-27,4 %) | 16 (-46,7 %) | 4 (-69,2 %) |
| v6 Loop (etapa 2 + RLVR) | 15/60 (25,00 %) | 32/60 (53,3 %) | 4/20 (20,0 %) | 7/16 | 4/24 (16,7 %) | 2.233 | 17 | 8 |

Notas de rendimiento declaradas por el autor: 172,9 tokens/s con 8 slots concurrentes; 68,7 tokens/s en flujo unico con el LoRA de 474 MiB activo; bucle medio de 1,222 pasos con un 19,7 % de tokens en bucle; tasa de compilacion global hasta 53,3 % en el brazo de etapa 2.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El autor entreno el modelo sobre 3 GPU de consumo con 26 GB de VRAM total (RTX 3060 Ti 8 GB, RTX 2080 SUPER 8 GB, RTX 3080 10 GB).
- El brazo base se evaluo con cuantizacion UD-IQ4_XS en GGUF; no se detalla la VRAM exacta de inferencia para el modelo completo en ningun brazo.
- El adaptador LoRA de RLVR ocupa 474 MiB en F16 y el adaptador de bucle 7,8 MiB, lo que anade sobrecarga minima sobre el modelo base.
- El motor de referencia es Expert Streaming Engine (ESE v2.15.0 o superior), con `--loop-adapter`, `--lora`, cache KV `bc5_tmu` y `--ssm-state-bf16`. La compatibilidad con vLLM, llama.cpp, Ollama o TGI no esta documentada; la dependencia de kernels CUDA/Triton y de las unidades de textura sugiere que el soporte en runners genericos es improbable o no disponible.
- Rendimiento declarado: 68,7 tokens/s por flujo con el LoRA activo y 172,9 tokens/s agregados en 8 slots concurrentes.
- El autor menciona escenarios de 4x64K "swarm-ready", pero no especifica la VRAM necesaria para ese despliegue.
- GPU recomendadas concretas (A100, H100, RTX 4090, etc.): no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Relacion | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| Qwen/Qwen4-35B-A3B | Base directo | No detallados | No disponible | No disponible | No disponible en la informacion proporcionada |
| xero0000/Qwen4-35B-Alembic-v5 | Version anterior de la serie | No detallados | No disponible | 16/60 global en minibench_60; 35 % KernelBench L2 | Apache 2.0 |
| Qwen4-35B-Alembic-v6 (RLVR) | Variante del mismo modelo | No detallados | No disponible | 19/60 global; 50 % KernelBench L2 | Apache 2.0 |
| Otros modelos de codigo comparables | No disponible | - | - | - | - |

La comparativa mas informativa disponible es la interna entre los cuatro brazos de la propia serie Alembic (v5, v6 RLVR, v6 Loop etapa 2.5 y v6 Loop etapa 2), mostrados en la seccion de benchmarks. No se proporcionan resultados frente a modelos externos.

## Limitaciones y advertencias

- El repo pesa 0,5 GB, lo que no es coherente con un modelo completo de decenas de miles de millones de parametros: lo publicado parecen ser adaptadores (LoRA y bucle) sobre Qwen4-35B-A3B, no pesos completos.
- Las cifras de rendimiento son autorreportadas por el autor y provienen de un minibench de 60 tareas con verificacion parcial; no hay evaluacion independiente ni benchmarks publicados de uso extendido.
- El recuento de parametros y la VRAM de inferencia no estan verificados y no deben inferirse del tamaño del repo ni del nombre.
- Las puntuaciones en ingenieria inversa clean-room son muy bajas (4,2 % a 16,7 %), incluso en el mejor brazo; no son aptas para uso autonomo sin revision humana.
- El soporte de idiomas se limita al ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La tecnica de bucle dinamico y la cache KV bc5_tmu dependen del motor ESE y de hardware con unidades de textura compatibles; la portabilidad a otros runners no esta demostrada.
- El propio autor senala que el brazo Loop de etapa 2.5 tiene menor precision global (28,33 %) que el brazo RLVR puro (31,67 %), aunque compila mas y consume menos tokens.
- Riesgo de alucinacion en tareas de pruebas formales y de generacion de codigo: no hay mediciones especificas de alucinacion en la informacion proporcionada.
- Licencia Apache 2.0, sin restricciones comerciales documentadas, pero las dependencias del motor de inferencia pueden llevar sus propias condiciones.
- Modelo recien publicado (29 de diciembre de 2026) con cero descargas y cero "likes"; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xero0000/Qwen4-35B-Alembic-v6
- Version anterior: https://huggingface.co/xero0000/Qwen4-35B-Alembic-v5
- Repositorio del motor de inferencia (ESE): https://github.com/xero00000/expert-streaming-engine
- Repositorio del entrenador local: https://github.com/xero00000/ese-moe-trainer
- Discord de la comunidad ESE: https://discord.gg/A7cHGupjKx
- Recibos de evaluacion: carpeta `evals/` dentro del repositorio del modelo (`evals/minibench60_3arm_base_rlvr_stage2.json`, `evals/minibench60_stage25_coadapt.json`)
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B

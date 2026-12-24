# sliderforthewin/DeepSeek-V4.1-Flash-1214-XRay-T1-Sushi

## Resumen

DeepSeek-V4.1-Flash-1214-XRay-T1-Sushi es un adaptador LoRA de rango 16 publicado por el usuario sliderforthewin sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. El adaptador esta entrenado para la optimizacion de codigo guiada por trazas de hardware verificadas por ejecucion, concretamente sobre las herramientas cpu-xray y metal-xray, cubriendo C11, Safe Rust, C++20, Zig, Python y shaders de Metal para GPU de Apple Silicon.

Tecnicamente el adaptador opera sobre las capas core 24..35 y coda 36..37 del modelo base, con unos 31,5 millones de parametros entrenables en formato sushi-dsv41-loop-v1. Se distribuye en dos checkpoints: Stage-1 (paso 48), orientado a optimizacion de CPU y Metal en cinco lenguajes, y Stage-3 Elite (paso 72), especializado en shaders Metal de alto speedup y transferencia zero-shot a vLLM en FP8 nativo.

Su relevancia radica en que el autor publica mediciones de wall-clock sobre Apple Silicon que muestran mejoras sustanciales frente al modelo base sin adaptar, asi como la capacidad del adaptador de cargarse sin cambios sobre el modelo base de 475 GiB en despliegues vLLM con tensor parallelism 4 u 8, lo que permite reutilizar el entrenamiento local en infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de rango 16 sobre un transformer MoE (el modelo base DeepSeek-V4.1-Flash-1214 es MoE segun la configuracion referenciada: wo_a_groups=8, megamoe con expertos compartidos) |
| Parametros totales | No disponible para el adaptador en su conjunto; ~31,5M parametros entrenables del adaptador (core 24..35 + coda 36..37) |
| Parametros activos | No disponible |
| Longitud de contexto | 65536 tokens en la receta de despliegue vLLM referenciada (--max-model-len 65536); no especificada como limite propio del adaptador |
| Tipos de cuantizacion | Modelo base cuantizado en STQ 2.7 bpw para ejecucion local en Apple Silicon; FP8 nativo en despliegue vLLM sobre H200/B200/H100 |
| Idiomas soportados | No disponibles (no se declaran idiomas; el entrenamiento se centra en lenguajes de programacion) |
| Licencia | MIT |
| Formato de pesos | safetensors (entry.safetensors, core/, coda/, loop.json) en formato sushi-dsv41-loop-v1 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre las capas core 24..35 y coda 36..37 del modelo base DeepSeek-V4.1-Flash-1214, entrenado en formato sushi-dsv41-loop-v1. El entrenamiento se ejecuto con LayerStream b20 y mlx-stq-trainer en modo --control, es decir, sin bucle adicional (T=1, no-loop), sobre trazas de optimizacion de hardware verificadas por ejecucion generadas por cpu-xray y metal-xray. El checkpoint Stage-1 (paso 48) se entreno sobre trazas CPU en cinco lenguajes (C11, Safe Rust, C++20, Zig, Python) y trazas de reparacion de compiladores y canary de metal-xray, con un 15% de datos de retencion de programacion general y una penalizacion KL de 0,05. El checkpoint Stage-3 Elite (paso 72) continuo durante 24 pasos especificos sobre shaders Metal de alto speedup: MoE cuantizado, quant_matmul afin/GGUF, atencion paginada o latente y mejoras de tileo de threadgroup, manteniendo disciplina anti-stall en programacion general. La innovacion principal del repo es el formato sushi-dsv41-loop-v1 y su compatibilidad con el plugin dsv41_loop de vLLM, que permite aplicar el adaptador sobre pesos FP8 nativos sin reentrenar ni reconvertir el modelo base.

## Capacidades

- Generacion de codigo optimizado para hardware en C11, Safe Rust, C++20, Zig y Python.
- Generacion y optimizacion de shaders Metal para GPU de Apple Silicon (kernel fusion, tiling de threadgroup, quant_matmul, atencion paginada o latente).
- Reparacion de errores de compilacion y de canary (traces de repair de metal-xray y cpu-xray).
- Transferencia zero-shot al modelo base en FP8 nativo sobre vLLM mediante el plugin dsv41_loop, con modo control T=1 y profundidad de bucle configurable.
- Disciplina de generacion anti-stall (menor numero de tokens y de "stalls" en tareas de programacion general segun el panel de evaluacion del autor).
- Soporte de integracion como adaptador de agente de programacion local mediante el comando sushi launch claude.
- No se declaran capacidades de vision, audio, tool calling generico ni modo de razonamiento explicito; no disponibles en la informacion proporcionada.

## Casos de uso

- Optimizacion de kernels en C para servidores: el adaptador fue entrenado sobre trazas verificadas de cpu-xray en C11 y C++20; el autor reporta aceleraciones geomean de 7,0x y 5,0x (C -O2) en tareas holdout, por lo que es adecuado para refactorizar bucles criticos con mediciones reales de timepo de pared.
- Optimizacion de Rust seguro para sistemas: en el holdout de cinco lenguajes el autor reporta 1,9x de aceleracion geomean en Safe Rust --release y un aumento de 3/4 tareas resueltas frente al modelo base; encaja en pipelines de revision de codigo Rust donde no se permite unsafe.
- Desarrollo de shaders Metal para aplicaciones nativas de macOS: el checkpoint Stage-3 Elite se entreno sobre 40 shaders de kbench dev40 con el objetivo de mejorar latencia en tiempo de ejecucion; el autor reporta 72,5% de exito frente al 50% del modelo base y 9,8x de speedup mediano en GPU M2 Max de 38 nucleos.
- Integracion en agentes de programacion locales sobre Apple Silicon: el flujo documentado arranca sushi serve con el adaptador y lanza claude como agente cliente, con streaming de 8,6 a 9,6 tok/s en M1 Ultra de 128 GB y ejecucion totalmente residente en RAM en M3 Ultra de 512 GB.
- Servicio de optimizacion de codigo en produccion con vLLM: el mismo adaptador se carga zero-shot sobre DeepSeek-V4.1-Flash-1214 en FP8 nativo con TP=4 o TP=8 (la condicion es que TP divida wo_a_groups=8); sirve para ofrecer optimizacion de shaders y codigo C/Rust/Zig como endpoint de alta concurrencia (max-num-seqs 32 en la receta).
- Optimizacion de cuantizacion y matmul en pipelines de inferencia: las mejoras de Stage-3 Elite incluyen quant_matmul afin y GGUF y atencion paginada o latente, utiles para equipos que implementan sus propios kernels de inferencia sobre Metal.
- Reduccion de tokens en tareas de programacion general: en el panel11 el autor mide 81,8% (9/11) frente al 72,7% del base con un 14,6% menos de tokens generados, lo que reduce coste de inferencia en agentes de larga duracion.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en la model card, comparando contra el mismo modelo base sin adaptar. Los numeros son de ejecucion en tiempo de pared sobre Apple Silicon inactivo (M2 Max de 64 GB para CPU y GPU, M4 Pro para val_m3_36) y no de benchmarks academicos estandar.

| Suite | Modelo base DeepSeek-V4.1-Flash-1214 sin adaptar | Modelo + XRay-T1 | Mejora neta |
|---|---|---|---|
| Holdout CPU en 5 lenguajes (12 tareas: C11, Safe Rust, C++20, Zig, Python), modelo base via Cloud FP8 (DeepInfra) | 1 intento: 33,3% (4/12); turno 2: 50,0% (6/12); Rust & C++: 1/4 | Stage-1 (paso 48): 1 intento 58,3% (7/12); turno 2: 75,0% (9/12), geomean 11,9x en tiempo de pared; Rust & C++: 3/4 | +25,0 pp en tareas mas rapidas; 2,25x sobre el 1 intento del base; 3x en Safe Rust y C++ |
| Holdout Metal-3 GPU (val_m3_36, 36 shaders), base via Cloud FP8, adaptador en STQ 2,7 bpw en M4 Pro | 1 intento: 5,6% (2/36); turno 3: 11,1% (4/36) | Stage-1: 1 intento 30,6% (11/36); turno 3: 50,0% (18/36) | +38,9 pp (4,5x mas shaders rapidos en GPU) |
| kbench dev40 (40 shaders Metal), transferencia zero-shot a vLLM FP8 nativo de 475 GiB con 4x H200; tiempos en us en M2 Max de 38 nucleos | Stock 1214 T=1 (DSV41_LOOP_ZERO=1): 50,0% (20/40), 7 stalls | Stage-3 Elite (DSV41_LOOP_CONTROL_T1=1): 72,5% (29/40), 0 stalls, 1,40 llamadas lazy de media, speedup mediano de 9,8x en GPU | +22,5 pp de transferencia zero-shot 2,7 bpw STQ -> FP8 |
| panel11 (programacion general y anti-stall) | 72,7% (8/11), 1 stall, 32.045 tokens | 81,8% (9/11), 0 stalls, 27.351 tokens | +9,1 pp; -14,6% de tokens |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Inferencia local en Apple Silicon: requiere 128 GB o mas de memoria unificada para el streaming documentado (8,6 a 9,6 tok/s en M1 Ultra de 128 GB); en M3 Ultra de 512 GB el modelo puede permanecer residente en RAM.
- El adaptador en si ocupa un repositorio de 0,2 GB; el consumo dominante es el modelo base cuantizado beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw.
- Despliegue en servidor: el modelo base en FP8 nativo ocupa 475 GiB y la receta del autor indica 4x H200 o 4x B200 con TP=4, o 8x H100 con TP=8; TP debe dividir wo_a_groups=8.
- Cabe en GPU de consumo: no en el sentido estricto; no se documenta despliegue en RTX 4090 ni en GPU consumer de un solo chip. El uso en consumer GPU corresponde a Apple Silicon con memoria unificada de 128 GB o superior.
- Opciones de despliegue: Sushi (con modelo cuantizado STQ 2,7 bpw y adaptador en formato sushi-dsv41-loop-v1) via CLI brew install beamivalice/tap/sushi, y vLLM con plugin dsv41_loop (variables VLLM_PLUGINS=dsv41_loop, DSV41_LOOP_DIR, DSV41_LOOP_CONTROL_T1=1, DSV41_LOOP_DEPTH=1, DSV41_LOOP_SKIP_WO_A=0, DSV41_LOOP_WO_B_FOLD=1, VLLM_DISABLE_DSV4_MEGAMOE_SHARED_EXPERT_FUSION=1, VLLM_LATE_ADMISSION_LAYER=-1).
- Parametros de servido recomendados por el autor para vLLM: --tensor-parallel-size 4, --max-model-len 65536, --max-num-seqs 32, --no-swa-bounded-replay y --compilation-config '{"mode":0,"cudagraph_mode":"FULL_DECODE_ONLY"}'.
- Latencia y throughput: 8,6 a 9,6 tok/s en streaming local sobre M1 Ultra de 128 GB; no se publica throughput de vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | No disponible en la informacion proporcionada (pesos FP8 nativos de 475 GiB) | Hasta 65536 en la receta vLLM documentada | Holdout CPU 33,3% 1 intento; val_m3_36 5,6% 1 intento; kbench dev40 50,0%; panel11 72,7% | No disponible (base del que depende el adaptador) | Hugging Face |
| DeepSeek-V4.1-Flash-1214 + XRay-T1 (este adaptador) | ~31,5M entrenables en LoRA r16 sobre core 24..35 + coda 36..37 | 65536 en la receta documentada | Holdout CPU 58,3% 1 intento; val_m3_36 30,6% 1 intento; kbench dev40 72,5%; panel11 81,8% | MIT | Hugging Face |
| beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw | No disponible | No disponible | Cuantizacion STQ 2,7 bpw del modelo base, sin adaptador | No disponible | Sushi (repositorio beamster) |

No se dispone de datos de otros adaptadores comparables en la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador es especifico del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214; no es un modelo autonomo y no puede usarse sin cargar el base (475 GiB en FP8 nativo o la version STQ 2,7 bpw en Sushi).
- La evaluacion publicada es del autor, con muestras pequenas (12 tareas en CPU, 36 shaders en val_m3_36, 40 shaders en kbench dev40, 11 tareas en panel11) y sin protocolo de terceros; los porcentajes no deben extrapolarse a otras distribuciones.
- El checkpoint Stage-1 se comparo frente al modelo base servido en Cloud FP8 (DeepInfra) mientras el adaptador corre en local en STQ 2,7 bpw, por lo que las diferencias de cuantizacion introducen un confundidor en la comparativa.
- La transferencia zero-shot de 2,7 bpw a FP8 se reporto para kbench dev40 con el checkpoint Stage-3 Elite; no se garantiza el mismo comportamiento para el checkpoint Stage-1 ni para otras cargas.
- El despliegue en vLLM exige que TP divida wo_a_groups=8 y un conjunto concreto de variables de entorno del plugin dsv41_loop; una configuracion distinta puede impedir la carga o degradar el rendimiento.
- Riesgo de alucinacion en codigo y en explicaciones tecnicas no cuantificado: no se han publicado evaluaciones de alucinacion ni de sesgos en la informacion disponible.
- Idiomas soportados no disponibles: el entrenamiento se centra en lenguajes de programacion y no hay datos de comportamiento multilingue en lenguaje natural.
- El formato sushi-dsv41-loop-v1 y los plugins dsv41_loop son infraestructura del autor; la compatibilidad futura con versiones de vLLM y de Sushi no esta garantizada.
- La licencia MIT del adaptador no altera los terminos del modelo base, cuyos terminos no se detallan en la informacion disponible; han de verificarse antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/sliderforthewin/DeepSeek-V4.1-Flash-1214-XRay-T1-Sushi
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Modelo base cuantizado para Sushi: beamster/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw (referenciado en la model card)
- Repositorio cpu-xray: https://github.com/jasontitus/cpu-xray
- Repositorio metal-xray: https://github.com/jasontitus/metal-xray
- Blog de optimizacion CPU: https://blog.tiltastech.com/projects/optimizing-code-with-cpu-xray/
- Blog de optimizacion de kernels Metal: https://blog.tiltastech.com/projects/optimizing-metal-kernels-with-metal-xray/
- Tap de Sushi: https://github.com/beamivalice/homebrew-tap (brew install beamivalice/tap/sushi)

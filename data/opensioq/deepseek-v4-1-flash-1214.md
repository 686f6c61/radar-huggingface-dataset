# OpenSiOQ/DeepSeek-V4.1-Flash-1214

## Resumen

DeepSeek-V4.1-Flash-1214 es un modelo de lenguaje de arquitectura MoE (Mixture of Experts) distribuido por el usuario OpenSiOQ bajo el formato de cuantizacion propietario SIOQ v0.9.7. El repositorio no contiene los pesos originales en precision completa, sino un conjunto de packs cuantizados de muy bajo peso (entre 1,35 y 2,9 bits por peso en la parte MoE) disenados especificamente para ejecutarse en hardware de memoria unificada o en configuraciones multi-GPU de gama alta: Apple Silicon con Metal 4.1 NAX (256 GiB o mas) y NVIDIA DGX Spark GB10 (sm_121a, en configuracion TP=1 o TP=2).

El modelo resuelve el problema de desplegar un modelo MoE de gran tamano en equipos con memoria limitada, ofreciendo packs que ocupan entre 103 y 195 GiB en disco mediante tecnicas de cuantizacion mixta (CPT-FP8, CPT-I8, MXFP4, FK3Q-v3) y un esquema de "hot pool" que mantiene en memoria solo una fraccion de los expertos. La relevancia actual radica en que permite inferencia local de un modelo de la familia DeepSeek V4.1 en estaciones de trabajo y nodos DGX Spark, con velocidades de prefill de hasta 2.799 tok/s en pp16K y calidad reportada de 206-214 sobre 228 en el suite de evaluacion del autor.

El tamano total del repositorio es de 2.151,6 GB, ya que incluye multiples packs alternativos, un adaptador LoRA y ficheros auxiliares. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), etiqueta `deepseek_v41`; detalles de capas y dimensiones no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se mencionan pruebas con pp8K, pp16K y pp32K, pero no se declara la ventana maxima) |
| Tipos de cuantizacion | CPT-FP8, CPT-I8, MXFP4, FK3Q-v3 (MixedK), ROW_U4_G128, ROT_H128; rangos de 1,35 a 2,9 bpw en MoE |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (packs SIOQ0001 v0.9.7); adaptador LoRA en formato propio |
| Tamano del repositorio | 2.151,6 GB (todos los packs) |
| Packs disponibles | DynaMoE-2.5bpw-nax (173,73 GiB cold), DynaMoE-2.3bpw-sm12x (161,07 GiB), DynaMoE-1.4bpw-sm12x (103,02 GiB), 2.8bpw-nax (194,82 GiB), 2.9bpw-nax (~195 GiB), DynaMoE-2.1bpw-nax (151 GiB), DynaMoE-2.1bpw-sm12x (153 GiB), DERISKED-lora (10,57 MiB) |
| Hardware objetivo | Apple Silicon Metal 4.1 NAX (256 GiB+), NVIDIA DGX Spark GB10 sm_121a (TP=1 o TP=2) |
| Fecha de creacion | 2026-12-16 |
| Ultima actualizacion | 2026-12-18 |

## Arquitectura y entrenamiento

La arquitectura es MoE, segun la etiqueta `deepseek_v41` y la nomenclatura DynaMoE empleada por el autor. El esquema DynaMoE combina una parte "cold" en disco con un "hot pool" opcional en memoria (hasta 269,07 GiB en `hot_mxfp4/`) que mantiene calientes un subconjunto de expertos, con un ratio fijado de 2:1 en el pack 2.5bpw-nax. La cuantizacion es mixta y calibrada por curvatura: el pack 1.4bpw-sm12x usa FK3Q-v3 con imatrix-ALS en FP64 y busqueda de escalas sobre 8 candidatos, logrando 1,35 bpw en MoE (1,62 bpw ponderado por router), con routers, `lm_head` y `eh_proj` mantenidos en BF16 exacto. El pack 2.8bpw-nax emplea una asignacion estatica MCKP con CPT-I8, ROW_U4_G128, ROT_H128 y SHARED_MOE_SEED, con tasas distintas por proyeccion (down 3,35b > gate 2,64b > up 2,31b).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Las innovaciones tecnicas documentadas son de inferencia y cuantizacion, no de entrenamiento: decodificacion con Tensor-Core en `sm_121a` (CPT-FP8) sin spills, `Gate-Q` con `TF_DSV41_DENSE_MXFP4=all`, `xbf_sgskip`, elision de `w2` con 4 GiB fijados, y un adaptador LoRA de rango 8 (`DERISKED-lora`, 26x `attn.wo_b`, 5,4 MiB en GPU) que permite TP=2 sin romper grafos CUDA (14 grafos CUDA) y cacheo de alias de etiquetas think en Metal.

## Capacidades

- Generacion de texto y razonamiento: el suite `quality_suite` incluye subconjuntos de razonamiento (16/16 en `sioq-bench lite` en el pack 1.4bpw-sm12x).
- Generacion de codigo: 12/12 en el subconjunto de codigo de `sioq-bench lite` en los packs 2.5bpw-nax, 2.3bpw-sm12x y 1.4bpw-sm12x.
- Tool calling / function calling: 16/16 en el subconjunto de herramientas de `sioq-bench lite`.
- Razonamiento multi-paso y agentes: soportado implicitamente por el subconjunto de razonamiento y herramientas; no se detallan capacidades de agente autonomo.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Modo de razonamiento con etiquetas think: el adaptador `DERISKED-lora` menciona cacheo de alias de etiquetas think en Metal, lo que indica soporte de modo thinking.
- Matematicas: no se menciona explicitamente; el suite `quality_suite` reporta 20/20 en uno de sus subconjuntos, pero no se especifica que tarea cubre.
- Vision y audio: no disponibles.

## Casos de uso

- Inferencia local en Apple Silicon de 256 GiB: el pack DynaMoE-2.5bpw-nax ocupa 173,73 GiB en frio y permite ejecutar el modelo en un Mac Studio o Mac Pro con memoria unificada de 256 GiB o mas, con 2.799 tok/s en prefill de 16K y 92-100 tok/s en decode con concurrencia 1. Es adecuado porque el pack esta calibrado para Metal 4.1 NAX y el hot pool de 48 GiB mantiene los expertos mas usados en memoria.
- Despliegue en 2x NVIDIA DGX Spark GB10 con TP=2: el pack DynaMoE-2.3bpw-sm12x (161,07 GiB en frio) se ejecuta en modo pure-cold (HOT=0) con 64,8-65,2 tok/s en decode c=1 y 2.610 tok/s en pp16K, sin spills ni errores Xid. Es adecuado para entornos de laboratorio o desarrollo que ya dispongan de dos nodos GB10 conectados por RoCE.
- Despliegue en un unico DGX Spark GB10 de 128 GiB: el pack DynaMoE-1.4bpw-sm12x (103,02 GiB) deja 4,5-7,0 GiB de RAM libre sin swap ni attic, con 760 tok/s en pp8K y 173-185 ms de ITL maximo en contexto mixto de 8K. Es adecuado cuando el presupuesto de memoria es el factor limitante y se acepta una perdida de calidad de aproximadamente 3,5 puntos porcentuales en `quality_suite` respecto al pack de 2.3bpw.
- Servicio de generacion de codigo con baja latencia: el pack 2.3bpw-sm12x reporta 64,8-65,2 tok/s en c=1 y 87,49 tok/s en c=4 en modo pure-cold, con 12/12 en el subconjunto de codigo. Es adecuado para asistentes de codigo en IDE o pipelines de CI/CD que requieran tool calling (16/16 en herramientas).
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye `compare_quality.py` con resultados de 31/31 empates Tier-2 y 29/31 en el pack 1.4bpw, lo que permite usar los packs como referencia para estudiar el impacto de bpw en calidad.
- Adaptacion ligera con LoRA en runtime: el adaptador `DERISKED-lora` (10,57 MiB, rango 8) se puede aplicar sobre los packs base en Apple Silicon Metal y NVIDIA CUDA, con aislamiento de base de 0 B y TP=2 sin rotura de grafo (54,0-54,7 tok/s, 14 grafos CUDA). Es adecuado para ajustes de dominio sin duplicar los pesos base.
- Investigacion sobre decodificacion especulativa y feeders disagregados: el pack 2.5bpw-nax menciona un feeder `SIQKV002` disagregado con aceleracion de 1,82-2,75x, util para experimentos de arquitecturas de serving separadas.

## Benchmarks y rendimiento

Los datos de benchmarks provienen del suite propio del autor (`quality_suite`, `sioq-bench lite`, `compare_quality.py`), no de benchmarks estandar publicos como MMLU, HumanEval o GSM8K, salvo una mencion aislada de MMLU 83/100 en el pack 1.4bpw-sm12x.

| Pack | quality_suite | sioq-bench lite | Repeticion 512 tok | pp8K / pp16K | Decode c=1 / c=4 |
|---|---|---|---|---|---|
| DynaMoE-2.5bpw-nax | 214/228 (93,9%) | 58/62 (93,5%) | no disponible | 2.626 / 2.799 tok/s | 92-100 / 103-122 tok/s |
| DynaMoE-2.3bpw-sm12x (FP8) | 213/228 (93,4%) | 58/62 (93,5%) | 0,0% | 2.342 (pp4K) / 2.610 tok/s | 64,8-65,2 / 87,49 tok/s |
| DynaMoE-2.3bpw-sm12x (DENSE_MXFP4=all) | 212/228 (93,0%) | 58/62 (93,5%) | 0,0% | no disponible | no disponible |
| DynaMoE-1.4bpw-sm12x | 206/228 (90,4%) | 57/62 (91,9%), 98,3% completados | 0,20% | 752-760 / 671-697 (pp32K) tok/s | 32,8-34,4 (c=4) |
| 2.8bpw-nax | 211/228 (92,5%) | no disponible | no disponible | 922 (pp4K) | 65,9 / 73,0 tok/s |
| 2.9bpw-nax | 210/228 (92,1%) | no disponible | no disponible | 2.142 | 167,9 (c=16) tok/s |
| DynaMoE-2.1bpw-nax | 211/228 (92,5%) | no disponible | no disponible | no disponible | 102,0 / 252,3 (c=16) tok/s |
| DynaMoE-2.1bpw-sm12x | 212/228 (93,0%) | no disponible | no disponible | 1.967 | 53,3 / 91,5 tok/s |

Otros datos reportados: MMLU 83/100 en el pack 1.4bpw-sm12x; 0,0% de bucles de repeticion en 2.3bpw-sm12x y 1.4bpw-sm12x; ITL maximo de 173-185 ms en contexto mixto de 8K en 1.4bpw-sm12x (8,5-11,1x menor que EXL3).

## Requisitos de hardware

- VRAM / memoria unificada estimada: entre 103,02 GiB (pack 1.4bpw-sm12x) y 194,82 GiB (pack 2.8bpw-nax) en frio, mas hasta 269,07 GiB opcionales de hot pool `hot_mxfp4/` en los packs DynaMoE.
- Apple Silicon: Mac con 256 GiB o mas de memoria unificada y Metal 4.1 NAX (los packs `-nax`). El pack 2.5bpw-nax recomienda 220 GiB wired con HOT_GIB=48.
- NVIDIA DGX Spark GB10: 1x GB10 de 128 GiB para el pack 1.4bpw-sm12x (TP=1); 2x GB10 en TP=2 por RoCE para el pack 2.3bpw-sm12x.
- GPU consumer (RTX 4090, etc.): no soportadas por los packs documentados; el adaptador LoRA menciona compatibilidad con NVIDIA CUDA y TP=2, pero no se detalla que GPU consumer puede ejecutar los pesos base.
- Opciones de despliegue: `gilby/TensorFold` en la rama `sioq`; descarga via `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill pp8K de 752-760 tok/s (1x GB10) a 2.626-2.799 tok/s (M5 Ultra 256 GiB o 2x GB10 en pp16K); decode c=1 de 32,8-100 tok/s segun pack y hardware; ITL maximo 173-185 ms en 8K mixto (pack 1.4bpw-sm12x).

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos de la misma categoria fuera de las referencias internas del autor a EXL3 (mencionado como baseline de ITL, 8,5-11,1x peor que el pack 1.4bpw-sm12x). No hay informacion sobre comparaciones con otros modelos DeepSeek, Llama, Qwen o Mistral en la documentacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (SIOQ) | no disponible | no disponible | MIT | Hugging Face, packs SIOQ |
| EXL3 (baseline citado) | no disponible | no disponible | no disponible | no disponible |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documenta evaluacion de sesgos.
- Riesgo de alucinacion: no se reportan tasas de alucinacion; el suite propio mide repeticion (0,0-0,20%) pero no factualidad.
- Limitaciones de contexto o idioma: no se declara la ventana maxima ni los idiomas soportados; las pruebas llegan a pp32K pero no confirman que sea el limite.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; sin embargo, el modelo base DeepSeek V4.1 puede tener su propia licencia que no se detalla en esta ficha.
- Caveats para produccion: los packs estan calibrados para hardware muy especifico (Apple Silicon Metal 4.1 NAX y NVIDIA DGX Spark GB10 sm_121a); no hay soporte documentado para GPU consumer ni para stacks de serving estandar (vLLM, TGI, llama.cpp). El repo pesa 2.151,6 GB, lo que exige descarga selectiva por subcarpeta. La calidad se mide con suites propietarios del autor, no con benchmarks estandar, lo que dificulta la comparacion externa. El pack 1.4bpw-sm12x pierde aproximadamente 3,5 puntos porcentuales en `quality_suite` respecto al 2.3bpw-sm12x. Los packs DynaMoE-2.1bpw estan marcados como superseded. El adaptador LoRA tiene aislamiento de base de 0 B y puede requerir verificacion de compatibilidad con versiones de TensorFold distintas de la rama `sioq`.

## Enlaces

- Hugging Face: https://huggingface.co/OpenSiOQ/DeepSeek-V4.1-Flash-1214
- Repositorio de inferencia citado: `gilby/TensorFold`, rama `sioq` (no se proporciona URL completa en la informacion disponible)
- Paper, blog o demo: no disponibles

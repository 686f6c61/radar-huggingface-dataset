# rexion-ai/rosetta-glm53-flash

## Resumen

Rosetta-GLM-5.3-Flash es un adaptador LoRA de rango 32 (r=32, alpha=32) entrenado sobre el modelo base zai-org/GLM-5.3-Flash (MoE de 320B parametros totales y 18B activos) por el usuario rexion-ai. Su proposito concreto es la descompilacion ciega de binarios: a partir de la salida de Ghidra 12.2 (x86-64 o ARM64, sin simbolos y opcionalmente con desensamblado), reescribe la funcion en C limpio que debe coincidir con el binario original bajo fuzzing diferencial con ASan/UBSan, incluidos los casos que provocan fallos.

El adaptador se entreno unicamente con el corpus Rosetta de 5,908 tareas auditadas contra filtraciones (sin datos de firmware) durante 90 pasos acumulativos de RLVR con GSPO + R3 sobre Fireworks Serverless Training (60 pasos de etapa 1 y 30 de pulido en etapa 2). Se distribuye como pesos PEFT en SafeTensors (5.1 GB en el repositorio, ~4.8 GB sin comprimir en 8 shards, 1,244 tensores) bajo licencia Apache 2.0, y requiere cargar el modelo base GLM-5.3-Flash para su uso.

Su relevancia radica en que mejora de forma medible al modelo base en una tarea de ingenieria inversa muy especializada: +3.81 puntos en Re-exe en Track B a esfuerzo `high` y +4.57 puntos a esfuerzo `max` frente a GLM-5.3-Flash (`high`), con ganancias tambien en el conjunto OOD-454 (+4.19 y +5.29 puntos respectivamente) y preservacion de 129/136 fallos en binarios que crashean bajo ASan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE GLM-5.3-Flash |
| Parametros totales | 320B en el modelo base; adaptador LoRA r=32 con 1,244 tensores |
| Parametros activos | 18B (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (PEFT/LoRA, 8 shards) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre zai-org/GLM-5.3-Flash, un modelo MoE de 320B parametros totales y 18B activos. El LoRA tiene rango 32, `lora_alpha=32`, `lora_dropout=0.0` y precision bfloat16, con 1,244 tensores distribuidos en 8 shards de SafeTensors (~4.8 GB sin comprimir).

El entrenamiento consistio en 90 pasos acumulativos de RLVR con el objetivo GSPO (`clip=[0.9997, 1.0004]`), MoE Router Replay (`r3_aligned_frac = 1.00` en todos los pasos), remuestreo dinamico DAPO y budget forcing en dos pasadas (`kl_coef=0.0`, `B=12 x G=8`). La etapa 1 (`s0 -> s60`) uso `lr=1.5e-5` con decaimiento coseno, `reasoning_effort=high`, `max_tokens=6144` y las recompensas `v5_reward + v5_hard_oracle`. La etapa 2 de pulido (`s60 -> s90`) selecciono el mejor checkpoint en `s30`. El corpus de entrenamiento fue el Rosetta decompilation corpus de 5,908 tareas, auditado contra filtraciones y sin datos de firmware, ejecutado en Fireworks Serverless Training.

## Capacidades

- Descompilacion ciega de funciones de binarios x86-64 y ARM64 sin simbolos a partir de la salida de Ghidra 12.2, con o sin desensamblado adicional.
- Generacion de C que compila y coincide semanticamente con el binario original bajo fuzzing diferencial con ASan/UBSan.
- Preservacion de paridad de fallos: reproduce el comportamiento de crasheo en entradas que provocan fallos (`129/136` fallos preservados a esfuerzo `max`).
- Razonamiento multi-paso con budget forcing de dos pasadas y esfuerzo de razonamiento configurable (`low`, `high`, `max`/`xhigh`).
- Generacion de texto y conversacion (pipeline `text-generation`, tags `conversational`).
- Capacidades multilingues: no disponible.
- Soporte de tool calling y vision/audio: no disponible en la informacion proporcionada.

## Casos de uso

- Descompilacion de funciones sueltas extraidas de binarios sin simbolos: el adaptador convierte la salida de Ghidra de una funcion concreta en C legible y compilable, reduciendo el trabajo manual del analista en tareas de ingenieria inversa.
- Analisis de vulnerabilidades en binarios propietarios: dado un binario con una CVE conocida (96 casos RealWorld-CVE con 94.79% de fuzzing a `max`), se puede reconstruir la logica afectada para entender el fallo y disenar mitigaciones.
- Auditoria de seguridad de binarios ARM64: el adaptador obtiene 92.22% de fuzzing en el split ARM64 (`high`), lo que permite reconstruir funciones de firmware movil o dispositivos embebidos sin el codigo fuente.
- Educacion e investigacion en reversing: con un corpus publico de 5,908 tareas y verificador open source, sirve para estudiar y comparar tecnicas de descompilacion asistida por modelos de lenguaje.
- Integracion en pipelines de analisis automatizado: el adaptador expone una salida en C que pasa un verificador de compilacion y fuzzing diferencial, lo que permite encadenar la descompilacion con herramientas de CI/CD y generar un informe de pruebas por funcion.
- Recuperacion de logica de negocio en migraciones de sistemas legacy: para funciones criticas sin fuente, el modelo produce una aproximacion en C que se puede validar frente al binario original antes de reimplementarla.

## Benchmarks y rendimiento

Resultados de `pass@1` ciego en una unica pasada greedy (`temperature=0.0`, `k=1`) con firmas reales ocultas, budget forcing (`bf_max_tokens=1600`) y Ghidra 12.2 libre. Track B anade desensamblado sin simbolos.

| Sistema | Track B (656) Re-exe / Fuzz (%) | Track A (656) Re-exe / Fuzz (%) | 8-Bench (1,481) Fuzz (%) | OOD-454 Fuzz (%) | OOD-454 Build (%) |
|---|---:|---:|---:|---:|---:|
| Base GLM-5.3-Flash (`low`, 0 RL) | 80.64 / 77.29 | 73.63 / 70.43 | 77.65 | 87.89 | 96.92 |
| Base GLM-5.3-Flash (`high`, 0 RL) | 90.40 / 88.11 | no disponible | no disponible | 88.33 | 95.81 |
| Stage-1 RLVR (`s60`, `high`) | 91.77 / 90.09 | 85.52 / 82.62 | 85.08 | 90.75 | 97.36 |
| Rosetta-GLM-5.3-Flash Stage-2 (`s90`, `high`) | 94.21 / 92.68 | 87.20 / 84.30 | 86.43 | 92.51 | 97.36 |
| Rosetta-GLM-5.3-Flash Stage-2 (`s90`, `max`) | 94.97 / 91.92 | no disponible | no disponible | 93.61 | 97.80 |
| Rosetta Inkling-2-Mini (`high`) | 86.59 / 83.54 | 78.20 / 74.09 | 81.09 | 91.41 | 97.60 |
| DeepSeek-V4.1-Flash (552B, `high`) | no disponible | no disponible | no disponible | 93.39 | no disponible |
| DeepSeek-V4-Pro (1.6T, `high`) | no disponible | no disponible | no disponible | 93.17 | no disponible |
| GLM-5.4 (~750B, `high`) | no disponible | no disponible | no disponible | 91.41 | no disponible |
| GPT-6 Astra (`medium`, raw / struct-dedup) | 96.65 / n/a | no disponible | no disponible | 88.55 / 91.41 | 95.4 / 98.2 |
| Claude Opus 5.5 (`medium`, raw / struct-dedup) | 99.85 / n/a | no disponible | no disponible | 82.82 / 94.93 | 87.4 / 100.0 |

Desglose de OOD-454 (N=454):

| Split | N | Base GLM-5.3 (`high`) | Stage-1 (`s60`, `high`) | Stage-2 (`s90`, `high`) | Stage-2 (`s90`, `max`) |
|---|---:|---:|---:|---:|---:|
| RealWorld-CVE | 96 | 78.12% | 87.50% | 89.58% | 94.79% |
| Zero-Contam | 118 | 93.22% | 95.76% | 93.22% | 93.22% |
| Crash-Parity | 60 | 91.67% | 91.67% | 96.67% | 98.33% |
| ARM64 | 180 | 89.44% | 88.89% | 92.22% | 91.67% |
| Pooled OOD-454 | 454 | 88.33% | 90.75% | 92.51% | 93.61% |
| Crashes kept | 136 | 118 | 124 | 127 | 129 |

Sobre el modelo base GLM-5.3-Flash (`high`), la etapa 2 anade +3.81 puntos en Track B Re-exe a `high` (IC 95% por clusters: [+1.37, +6.40], p=0.005) y +4.57 puntos a `max` ([+1.37, +7.93], p=0.0104), ademas de +4.19 puntos en OOD-454 a `high` y +5.29 a `max` (McNemar p=0.00039). En salidas con parada natural por debajo de 24.576 tokens, `max` alcanza 97.95% Re-exe en Track B y 97.44% en OOD-454.

## Requisitos de hardware

- El adaptador en si ocupa ~4.8 GB sin comprimir (5.1 GB en el repositorio), pero requiere cargar el modelo base GLM-5.3-Flash (320B totales, 18B activos) para inferencia: no es un modelo autonomo.
- VRAM estimada para el modelo base: no disponible. Por el tamano (320B totales, 18B activos), la inferencia en bfloat16 requiere hardware de clase centro de datos; cuantizaciones no documentadas en la informacion disponible.
- GPU recomendadas: no disponibles. El entrenamiento se ejecuto en Fireworks Serverless Training; el modelo publico se sirve como `accounts/rcx86/models/rosetta-glm53-s2-s90-best-s0030`.
- En consumer GPU: no disponible; con 320B parametros en el base no es viable en GPUs de consumo sin cuantizacion agresiva no documentada.
- Opciones de despliegue: PEFT (`library_name: peft`) para cargar el adaptador sobre el base; vLLM, llama.cpp o Ollama no estan documentados para este adaptador.
- Latencia y throughput: no disponibles. En los benchmarks se reportan medias de tokens de salida: 16,026.3 tokens en Track B (`max`) y 14,722.7 en OOD-454 (`max`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OOD-454 Fuzz (%) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Rosetta-GLM-5.3-Flash Stage-2 (`max`) | LoRA r=32 sobre 320B/18B activos | no disponible | 93.61 | Apache 2.0 | Hugging Face (adaptador PEFT) |
| DeepSeek-V4.1-Flash (`high`) | 552B | no disponible | 93.39 | no disponible | no disponible |
| DeepSeek-V4-Pro (`high`) | 1.6T | no disponible | 93.17 | no disponible | no disponible |
| GLM-5.4 (`high`) | ~750B | no disponible | 91.41 | no disponible | no disponible |
| Claude Opus 5.5 (`medium`, struct-dedup) | no disponible (cerrado) | no disponible | 94.93 | propietaria | API comercial |
| GPT-6 Astra (`medium`, struct-dedup) | no disponible (cerrado) | no disponible | 91.41 | propietaria | API comercial |

En Track B Re-exe, GPT-6 Astra (`medium`, raw) obtiene 96.65% y Claude Opus 5.5 (`medium`, raw) 99.85%, frente al 94.97% del adaptador a `max`; no obstante, esos datos provienen de configuraciones y granularidades distintas que no se detallan en la ficha.

## Limitaciones y advertencias

- Dependencia del modelo base: el adaptador no funciona por si solo; requiere GLM-5.3-Flash (320B) y la infraestructura para servirlo.
- Especializacion estrecha: el entrenamiento se limita a descompilacion de binarios; su comportamiento en tareas generales de texto o codigo no se ha documentado en esta ficha.
- La comparativa con modelos cerrados usa metricas parciales (raw vs struct-dedup) con configuraciones no equivalentes, por lo que las diferencias no son directamente atribuibles a la calidad del modelo.
- Riesgo de alucinacion: aunque se auditan construcciones prohibidas y AST (0 inventos AST en RealWorld-CVE y ARM64 a `max`), el modelo puede generar estructuras plausibles pero incorrectas en binarios fuera de distribucion.
- Trazas truncadas: en salidas que alcanzan el limite de 24.576 tokens, se pierden algunos aciertos (los 11 fallos de OOD-454 a `max` corresponden a truncamientos).
- Idiomas soportados: no disponibles; no se documenta el comportamiento multilingue.
- Uso comercial permitido bajo Apache 2.0, pero el modelo base GLM-5.3-Flash tiene su propia licencia que debe verificarse.
- Datos de despliegue, cuantizacion y contexto no documentados, lo que impide estimar costes de produccion a partir de la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/rexion-ai/rosetta-glm53-flash
- Codigo, verificador y scripts de entrenamiento: https://github.com/HACKE-RC/rosetta
- Datasets: https://huggingface.co/datasets/rexion-ai/rosetta-datasets
- Pagina del proyecto: https://rosetta.rcx86.me/
- Modelo publico en Fireworks: `accounts/rcx86/models/rosetta-glm53-s2-s90-best-s0030`
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Paper (referenciado en tags): arXiv:2612.12500

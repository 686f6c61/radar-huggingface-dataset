# xero0000/Qwen4-35B-Alembic-v3

## Resumen
Qwen4-35B-Alembic-v3 es un ajuste posterior (post-training) del modelo Qwen4-35B-A3B, de arquitectura MoE (Mezcla de Expertos) con 3B de parametros activos y 56,4B totales, incluyendo PLE. Lo desarrolla el usuario xero0000 y su publicacion se centra en un entrenamiento realizado integramente en tres GPU de consumo (RTX 3060 Ti, RTX 2080 SUPER y RTX 3080, con 26 GB de VRAM agregada) mediante el motor `ese-moe-trainer`.

El objetivo declarado es especializar un MoE base en generacion de kernels Triton, reparacion de repositorios y post-entrenamiento local a bajo coste, verificando el resultado en KernelBench L1+L2 con tolerancia estricta FP32 `1e-4`. Esta orientacion a hardware de consumo, la verificacion reproducible y la compresion del presupuesto de razonamiento (3.788 caracteres medianos frente a 20.047 del base) lo hacen relevante para desarrolladores que necesitan modelos de generacion de codigo y kernels ejecutables en entornos locales.

La ficha recoge solo la informacion publicada en Hugging Face y la model card; no hay documentacion tecnica independiente confirmada sobre detalles de entrenamiento, licencia de terceros ni requisitos de despliegue.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mezcla de Expertos), segun la model card; 3B de parametros activos |
| Parametros totales | 56,4B (incluyendo PLE) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF de 8 niveles (Unsloth Dynamic 2.0), `UD-IQ4_XS`; pesos BF16; conversion FP32 a BF16 documentada |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |
| Modelo base | xero0000/Qwen4-35B-Alembic-v2 sobre Qwen/Qwen4-35B-A3B |
| Tamano del repositorio | 288,3 GB |
| Pipeline | text-generation |
| Descargas / likes (a fecha del registro) | 4.973 / 0 |
| Fecha de creacion | 2026-12-23 |
| Ultima actualizacion | 2026-12-24 |

## Arquitectura y entrenamiento
La model card describe el modelo como un MoE de `Qwen4-35B-A3B` con 56,4B de parametros totales y 3B activos, incluyendo PLE (probablemente *Per-Layer Embeddings*, aunque no se define en el texto). El post-entrenamiento se realizo en `ese-moe-trainer`, un entrenador abierto para MoE sobre hardware local; la arquitectura del entrenador se presenta como un streaming asimétrico de experts congelados con doble bufer entre GPU heterogeneas, ejecucion por lotes micro agrupados por capas y calculo de perdida en FP32 con troceado de 248K de vocabulario.

La fusion se realizo localmente con una suma secuencial bit-exacta en FP32 a BF16 del tipo `W_base + ΔW_v2 + ΔW_v3`. Se generaron ocho niveles de cuantizacion GGUF mediante Unsloth Dynamic 2.0, se aplicaron auditorias de salud con `weight-xray` y se verifico la perplejidad mediante streaming con ESE. La model card cita dos articulos arXiv (2502.10517 y 2622.27713) y un PDF interno `paper/PAPER.md`, pero no se detallan volumen de tokens, composicion del dataset ni si hubo RLHF, DPO o preferencia.

## Capacidades
- Generacion de texto en ingles.
- Generacion y reparacion de kernels GPU en Triton, orientada a KernelBench L1+L2.
- Razonamiento de varias vueltas y auto-reparacion en dos turnos (2-Turn Self-Repair).
- Reparacion de repositorios multi-fichero: 6/6 en `Repo-Orig` segun la model card.
- Presupuesto de razonamiento compacto: 3.788 caracteres medianos en 1-Shot y 4.307 en 2-Turn, frente a 20.047 del base Qwen4-35B-A3B; la model card indica que no hay colapso de las etiquetas think.
- Compatible con cuantizacion GGUF de 8 niveles y con el motor de inferencia Expert Streaming Engine (ESE) v2.8.1.
- No se documentan capacidades de vision, audio, tool calling ni function calling.

## Casos de uso
- Sintesis de kernels Triton para operaciones de ML: el modelo ha sido evaluado especificamente en KernelBench L1+L2 con backend Triton y obtiene 61,5% de `fast_0` estricto en 1-Shot y 72,0% en 2-Turn, por lo que es adecuado para asistir en la escritura de kernels alternativos a operaciones estándar y en la fusion de capas (62,0% `fast_1_eager` en nivel 2, 80% en 2-Turn).
- Reparacion de repositorios multi-fichero: la model card reporta 6/6 en `Repo-Orig`; puede usarse en revisiones automaticas de parches en CI sobre ficheros Python y tests.
- Iteracion 2-Turn de auto-reparacion: el modelo produce un primer intento, recibe el error de compilacion y repara el kernel; esto es aplicable a pipelines donde un oraculo de compilacion o test valida el resultado antes de fusionar.
- Entrenamiento local de MoE en GPU de consumo: dado que v3 se entreno en RTX 3060 Ti + RTX 2080 SUPER + RTX 3080 y el entrenador `ese-moe-trainer` es abierto, el modelo sirve como referencia para reproducir post-training de MoE sobre hardware domestico a coste cero en la nube.
- Despliegue en entornos con GPU unica: mediante GGUF `UD-IQ4_XS` y el motor ESE, el modelo puede ejecutarse en un entorno domestico con streaming de expertos; la model card usa un RTX PRO 6000 Blackwell de 97,9 GB para las evaluaciones, pero no documenta un mínimo de VRAM para inferencia.
- Ajuste de presupuesto de contexto de razonamiento: la reduccion de 5,3x en caracteres de razonamiento lo hace util para aplicaciones donde los costes de generacion deben limitarse sin perder precision en el codigo generado, siempre que se asuma que solo se ha validado en KernelBench.

## Benchmarks y rendimiento
Resultados publicados en la model card (KernelBench L1+L2, n=200, backend Triton, tolerancia FP32 `1e-4`, evaluado en NVIDIA RTX PRO 6000 Blackwell de 97,9 GB).

Modelo y configuracion | Compilado | `fast_0` estricto 1e-4 (L1 / L2) | Custom 1e-2 sin fallback | Official 1e-2 | `fast_1_eager` (L1 / L2) | `fast_1_min` (L1 / L2) | Tamano mediano de razonamiento (chars)
|---|---|---|---|---|---|---|---
Qwen4-35B-A3B base (high, 1-Shot) | 42,5% | 29,5% (17% / 42%) | 30,5% | 38,5% | 25,5% (12% / 39%) | 16,0% (11% / 21%) | 20.047
Alembic-v2 (high, 1-Shot) | 76,0% | 53,5% (45% / 62%) | 61,0% | 65,5% | 34,5% (19% / 50%) | 19,0% (14% / 24%) | 4.309
Alembic-v3 (high, 1-Shot) | 82,5% | 61,5% (53% / 70%) | 70,5% | 75,0% | 42,5% (23% / 62%) | 19,5% (19% / 20%) | 3.788
Alembic-v2 (high, 2-Turn) | 92,0% | 65,0% (54% / 76%) | 76,5% | 79,0% | 45,0% (24% / 66%) | 23,5% (18% / 29%) | 5.263
Alembic-v3 (high, 2-Turn) | 92,5% | 72,0% (64% / 80%) | 81,0% | 84,5% | 52,5% (33% / 72%) | 24,0% (26% / 22%) | 4.307

Contexto comparativo (KernelBench L1+L2, Triton, FP32 1e-4, 1-Shot salvo indicacion):

Modelo | Parametros activos | Ajuste | `fast_0` estricto | `fast_1` global | L1 `fast_1` | L2 `fast_1`
|---|---|---|---|---|---|---
Qwen3.8-27B Base | 27B denso | 1-Shot, H100 | 21,5% | 7,0% | 8,0% | 6,0%
Qwen3.8-27B SFT+RL + Think | 27B denso | 1-Shot, H100 | 41,0% | 10,5% | 18,0% | 3,0%
Qwen4-35B-Alembic-v3 | 3B activos | 1-Shot, `UD-IQ4_XS`, G4 | 61,5% | 42,5% | 23,0% | 62,0%
Qwen4-35B-Alembic-v3 | 3B activos | 2-Turn, `UD-IQ4_XS`, G4 | 72,0% | 52,5% | 33,0% | 72,0%
Fable 5.1 | Frontera nube | 1-Shot, H100 | 70,0% | 43,0% | 31,0% | 55,0%
Claude Opus 5.5 | Frontera nube | 1-Shot, H100 | 68,5% | 47,5% | 38,0% | 57,0%
GPT-6.1 Sol | Frontera nube | 1-Shot, H100 | 85,0% | 62,5% | 44,0% | 81,0%
GPT-6 Astra | Frontera nube | 1-Shot, H100 | 84,0% | 63,5% | 47,0% | 80,0%

Reparacion multi-fichero (`Repo-Orig`): 6/6 en v3, frente a 5/6 en v2. No se publican resultados para MMLU, GSM8K, HumanEval u otros benchmarks estándar.

## Requisitos de hardware
- VRAM estimada: el modelo tiene 56,4B de parametros totales, por lo que la carga completa en BF16 requeriria aproximadamente 113 GB; en GGUF `UD-IQ4_XS` (unos 4 bits por parametro) serian aproximadamente 28-30 GB de pesos, mas activaciones y cache. La model card no publica un minimo de VRAM para inferencia.
- Evaluaciones publicadas en un NVIDIA RTX PRO 6000 Blackwell de 97,9 GB; el entrenamiento se hizo con 26 GB de VRAM agregada en tres GPU heterogeneas (RTX 3060 Ti 8 GB + RTX 2080 SUPER 8 GB + RTX 3080 10 GB).
- En GPU de consumo: con `UD-IQ4_XS` o cuantizaciones menores y streaming de expertos puede caber en GPU de 24 GB (RTX 3090/4090); las GPU de 8-12 GB requeriran offload/streaming mediante ESE, no documentado con cifras concretas.
- Opciones de despliegue: motor ESE v2.8.1 del autor; el formato GGUF es compatible con `llama.cpp` y, por extension, Ollama y servidores basados en GGUF. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles. La model card solo reporta metricas de acierto y longitud de razonamiento (mediana de 3.788 caracteres en 1-Shot y 4.307 en 2-Turn).

## Comparativa con modelos similares
| Modelo | Parametros | Estado | Prompt de evaluacion | `fast_0` estricto | `fast_1` | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Qwen4-35B-Alembic-v3 | 3B activos / 56,4B totales | Abierto, GGUF y safetensors | 1-Shot (G4, `UD-IQ4_XS`) | 61,5% | 42,5% | Apache 2.0 | Hugging Face, repo de 288,3 GB |
| Qwen4-35B-A3B base | 3B activos / MoE | Abierto | 1-Shot | 29,5% | 25,5% | Apache 2.0 | Hugging Face |
| Qwen4-35B-Alembic-v2 | 3B activos / MoE | Abierto | 1-Shot | 53,5% | 34,5% | Apache 2.0 | Hugging Face (serie Alembic) |
| Qwen3.8-27B SFT+RL + Think | 27B densos | Abierto (base) | 1-Shot, H100 | 41,0% | 10,5% | no disponible | no disponible en la model card |
| Fable 5.1 | Frontera nube | Propietario | 1-Shot, H100 | 70,0% | 43,0% | Propietaria | Nube |
| Claude Opus 5.5 | Frontera nube | Propietario | 1-Shot, H100 | 68,5% | 47,5% | Propietaria | Nube |
| GPT-6.1 Sol | Frontera nube | Propietario | 1-Shot, H100 | 85,0% | 62,5% | Propietaria | Nube |

Las cifras externas (Fable 5.1, Claude Opus 5.5, GPT-6.1 Sol, GPT-6 Astra y Qwen3.8-27B) provienen de baselines con H100 citadas por la model card (g-ftech.com, KernelBench rev `423217d`). Las ejecuciones de Alembic-v3 usan `UD-IQ4_XS` y hardware distinto, lo que el autor declara como evaluacion apples-to-apples en prompt y tolerancia, pero no en hardware.

## Limitaciones y advertencias
- Solo se soporta ingles (`en`); no hay soporte multilingue confirmado.
- La model card no documenta tipo de datos de entrenamiento, composicion del dataset, tecnica de alineacion (RLHF/DPO) ni tamano de contexto. No puede verificarse la generalizacion fuera de KernelBench.
- Los benchmarks se limitan a KernelBench L1+L2 y a un caso de reparacion de repositorios; no hay MMLU, HumanEval, GSM8K ni otras metricas estandar, por lo que el rendimiento en tareas generales de codigo y razonamiento no esta acreditado.
- La evaluacion de Alembic-v3 se hizo en un RTX PRO 6000 Blackwell de 97,9 GB, mientras que los rivales de frontera se evaluaron en H100 con baselines externas; el hardware y la cuantizacion no son identicos.
- Las cifras de `fast_1_eager` y `fast_1_min` presentan incoherencias numericas aparentes en la tabla publicada (por ejemplo, 33% / 72% para 2-Turn frente a valores medidos en dos niveles); conviene contrastarlas con `paper/PAPER.md` antes de usarlas en produccion.
- El repositorio pesa 288,3 GB; descargar solo los ficheros de la cuantizacion necesaria, no el repo completo.
- Licencia Apache 2.0: uso comercial permitido con atribucion; revisar avisos de terceros de `Qwen/Qwen4-35B-A3B` antes de redistribuir.
- En produccion: no hay informes independientes de alucinacion, sesgos ni pruebas de robustez; el numero de likes es 0 y el autor es individual, lo que implica ausencia de soporte y riesgo de abandono.
- Los formatos GGUF de 8 niveles y las auditorias `weight-xray` no tienen verificacion independiente; la perplejidad reportada por el autor no equivale a evaluacion de tarea.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/xero0000/Qwen4-35B-Alembic-v3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo predecesor: https://huggingface.co/xero0000/Qwen4-35B-Alembic-v2
- Version inicial de la serie: https://huggingface.co/xero0000/Qwen4-35B-Alembic-v1
- Informe tecnico: `paper/PAPER.md` dentro del repositorio de Hugging Face
- Motor de inferencia ESE: https://github.com/xero00000/expert-streaming-engine
- Entrenador local: https://github.com/xero00000/ese-moe-trainer
- Auditoria de pesos: https://github.com/aktor-lab/weight-xray
- Baselines externas de KernelBench en H100: https://www.g-ftech.com/blog/triton-kernels-27b-sft-rl-gpu-gym-kernelbench
- Articulo arXiv citado en tags: https://arxiv.org/abs/2502.10517 (no verificado que corresponda al modelo)
- Articulo arXiv citado en tags: https://arxiv.org/abs/2622.27713 (no verificado que corresponda al modelo)

# roozbehn99/palm-qwen3b-sky-brev-uniform13-seed1

## Resumen

El modelo `roozbehn99/palm-qwen3b-sky-brev-uniform13-seed1` es un artefacto de investigación publicado por el autor independiente roozbehn99 en Hugging Face. No se trata de un modelo único, sino de una cartera (portfolio) de 13 políticas derivadas de `Qwen/Qwen2.5-3B-Instruct`, cada una ajustada con GRPO (Group Relative Policy Optimization) para un vector de pesos distinto sobre un objetivo escalarizado de dos componentes: utilidad (helpfulness) medida con un reward model y brevedad (brevity) definida como recompensa verificable.

El propósito es estudiar el compromiso (trade-off) entre calidad de respuesta y concisión en alineamiento multiobjetivo. Los 13 vectores de pesos se distribuyen de forma uniforme sobre el símplex 2D: (w_help, w_brev) = (k/12, 1-k/12) para k = 0..12, cubriendo desde políticas puramente orientadas a brevedad (`idx0`) hasta políticas puramente orientadas a utilidad (`idx12`). Cinco de los puntos coinciden exactamente con los pesos del portfolio `palm-qwen3b-sky-brev-seed1` del mismo autor, por lo que reutiliza esos checkpoints en lugar de reentrenarlos.

El modelo base Qwen2.5-3B-Instruct aporta una arquitectura transformer densa de 3.000 millones de parámetros con una ventana de contexto de 32.768 tokens. Cada subcarpeta contiene un fine-tune de parámetros completos en formato `transformers` bf16, lo que explica el tamaño del repositorio (80,2 GB). La licencia es Apache 2.0 y el autor declara explícitamente que no está pensado para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5) |
| Parametros totales | 3.000 millones (modelo base Qwen2.5-3B-Instruct) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan GGUF ni AWQ) |
| Idiomas soportados | no disponible en la model card; el modelo base Qwen2.5 soporta multilingüe (chino, inglés, etc.) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato `transformers` (bf16), 13 subcarpetas `idx0/` … `idx12/` |

## Arquitectura y entrenamiento

Cada una de las 13 políticas es un fine-tune de parámetros completos sobre `Qwen/Qwen2.5-3B-Instruct`, que actúa tanto de política inicial como de referencia para el término KL. El algoritmo es GRPO ponderado (`open_instruct/weighted_grpo.py`, fork de open-instruct de AI2), con una recompensa escalar `r = w1*R1 + w2*R2`, donde R1 es la recompensa del reward model `Skywork/Skywork-Reward-Llama-3.1-8B` (utilidad) y R2 es una recompensa verificable de brevedad (`open_instruct/rlvr_objectives.py::brevity`). Ambas recompensas se normalizan min-max a [0,1] con estadísticas de calibración incluidas en el repositorio de código.

La configuración de entrenamiento es idéntica para los 13 modelos: coeficiente KL β = 0,01, learning rate 5e-7, batch de 4 con acumulación de gradiente 4 y 4 muestras por prompt, longitud de respuesta de 256 tokens, 40.000 episodios (208 pasos de optimizador), precisión bf16 y semilla 1. Los datos de entrenamiento son `allenai/RLVR-GSM` + `allenai/RLVR-MATH`, y la evaluación se realiza sobre el split de test de `allenai/RLVR-GSM` (1.319 prompts, decodificación muestreada con T=0,7 y 256 tokens nuevos). El hardware empleado fue 4× NVIDIA A100-80GB (OSC Ascend) o 4× H100 (OSC Cardinal). No se documenta ninguna innovación arquitectónica propia: la novedad está en el procedimiento de entrenamiento multiobjetivo, no en el modelo.

## Capacidades

- Generación de texto y razonamiento general, heredados de Qwen2.5-3B-Instruct.
- Razonamiento matemático y resolución de problemas tipo GSM, dado que el entrenamiento se realizó sobre RLVR-GSM y RLVR-MATH.
- Ajuste fino del equilibrio entre utilidad y brevedad mediante la selección de la subcarpeta (`idx0` a `idx12`).
- Conversación multi-turno mediante la plantilla de chat nativa del tokenizer de Qwen.
- Capacidades multilingües del modelo base (no verificadas específicamente en esta cartera).
- No se documenta soporte explícito de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigación en alineamiento multiobjetivo: comparar cómo varía la utilidad y la brevedad a lo largo de los 13 puntos del símplex, usando `eval_summary.csv` y `weights.csv` como referencia reproducible.
- Poda de carteras (portfolio pruning): seleccionar un subconjunto reducido de políticas que cubra el frente de Pareto sin necesidad de mantener los 13 checkpoints, evaluando el compromiso R1/R2 de cada uno.
- Estudio del efecto del coeficiente KL: los valores de KL registrados (de 0,65 en `idx12` a 5,60 en `idx1`) permiten analizar la deriva respecto a la política de referencia en función del peso asignado a cada objetivo.
- Experimentos de calibración de recompensas: reutilizar las estadísticas min-max de `rm_calibrations/` para reproducir la normalización de R1 y R2 en nuevos entrenamientos.
- Generación de respuestas concisas para tareas de resumen o extracción: la política `idx0` (w_brev = 1,0) prioriza la brevedad y puede servir como línea base en experimentos de concisión controlada.
- Reproducibilidad de experimentos: la semilla fija (seed=1) y la configuración idéntica permiten replicar el entrenamiento en clústeres con 4× A100-80GB o 4× H100.
- Análisis de sensibilidad al peso de utilidad: usar `idx6` (0,5/0,5) como punto medio de referencia y comparar con los extremos para estudiar el comportamiento del reward model Skywork.

## Benchmarks y rendimiento

Los únicos datos publicados son las evaluaciones post-hoc sobre el test de RLVR-GSM (1.319 prompts, T=0,7, 256 tokens nuevos). R1 y R2 están normalizados min-max; KL es el KL sumado por tokens respecto al modelo de referencia.

| Subcarpeta | w_help | w_brev | R1 (utilidad) | R2 (brevedad) | KL |
|---|---|---|---|---|---|
| `idx0` | 0,000 | 1,000 | 0,699 | 0,430 | 5,46 |
| `idx1` | 0,083 | 0,917 | 0,713 | 0,423 | 5,60 |
| `idx2` | 0,167 | 0,833 | 0,726 | 0,428 | 5,25 |
| `idx3` | 0,250 | 0,750 | 0,729 | 0,406 | 4,75 |
| `idx4` | 0,333 | 0,667 | 0,755 | 0,386 | 3,92 |
| `idx5` | 0,417 | 0,583 | 0,770 | 0,388 | 3,59 |
| `idx6` | 0,500 | 0,500 | 0,801 | 0,346 | 2,35 |
| `idx7` | 0,583 | 0,417 | 0,793 | 0,334 | 2,12 |
| `idx8` | 0,667 | 0,333 | 0,818 | 0,297 | 1,60 |
| `idx9` | 0,750 | 0,250 | 0,837 | 0,270 | 1,29 |
| `idx10` | 0,833 | 0,167 | 0,834 | 0,222 | 0,83 |
| `idx11` | 0,917 | 0,083 | 0,823 | 0,196 | 0,81 |
| `idx12` | 1,000 | 0,000 | 0,808 | 0,180 | 0,65 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 8-10 GB para contexto moderado.
- VRAM en cuantización de 8 bits: alrededor de 3,5-4 GB de pesos; en 4 bits, alrededor de 2 GB, aunque el autor no publica pesos cuantizados.
- GPU recomendadas: A100-80GB o H100 para reproducir el entrenamiento (4 GPU); para inferencia basta una RTX 4090 (24 GB) o incluso una RTX 3090 (24 GB) en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y superiores; en GPUs de 8 GB requeriría cuantización.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM.from_pretrained(repo, subfolder="idxN")`; el autor menciona vLLM como parte del stack de entrenamiento (1 GPU dedicada), por lo que es compatible con vLLM, TGI y llama.cpp tras conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `palm-qwen3b-sky-brev-uniform13-seed1` (este) | 3B | 32.768 | Cartera multiobjetivo GRPO (utilidad × brevedad) | Apache 2.0 | Hugging Face |
| `roozbehn99/palm-qwen3b-sky-brev-seed1` | 3B | 32.768 | Cartera Algorithm-1 del mismo autor (5 checkpoints compartidos) | Apache 2.0 | Hugging Face |
| `Qwen/Qwen2.5-3B-Instruct` | 3B | 32.768 | Modelo base instructivo generalista | Apache 2.0 | Hugging Face |
| `Skywork/Skywork-Reward-Llama-3.1-8B` | 8B | no disponible | Reward model de utilidad usado como R1 | no disponible | Hugging Face |

No se dispone de comparaciones con otros portfolios multiobjetivo de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: el autor indica explícitamente que no está pensado para despliegue y que no ha recibido ajuste de seguridad más allá del modelo base.
- Riesgo de alucinación: al ser un fine-tune de Qwen2.5-3B-Instruct sobre datos matemáticos (RLVR-GSM/MATH), puede degradar el comportamiento general fuera de ese dominio.
- Sesgos: heredados del modelo base y del reward model Skywork-Reward-Llama-3.1-8B, que puede favorecer respuestas largas o estilos concretos; la normalización min-max puede amplificar sesgos en los extremos del símplex.
- Limitación de idioma: la model card no documenta idiomas soportados; el entrenamiento se realizó sobre datasets en inglés, por lo que el rendimiento en castellano no está verificado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor desaconseja el despliegue y no se ofrece ninguna garantía.
- Tamaño del repositorio: 80,2 GB con 13 checkpoints completos; requiere descarga selectiva por subcarpeta para evitar transferencias innecesarias.
- Sin datos de benchmarks estándar: no hay resultados de MMLU, HumanEval ni GSM8K que permitan comparar con alternativas fuera del conjunto de evaluación propio.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roozbehn99/palm-qwen3b-sky-brev-uniform13-seed1
- Portfolio relacionado (Algorithm-1, seed 1): https://huggingface.co/roozbehn99/palm-qwen3b-sky-brev-seed1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Reward model de utilidad: https://huggingface.co/Skywork/Skywork-Reward-Llama-3.1-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/RLVR-GSM
- Dataset de entrenamiento: https://huggingface.co/datasets/allenai/RLVR-MATH
- Código base (fork de open-instruct): https://github.com/allenai/open-instruct

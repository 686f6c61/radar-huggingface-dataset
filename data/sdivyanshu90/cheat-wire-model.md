# sdivyanshu90/cheat-wire-model

## Resumen

CheatWire es un adaptador LoRA de clasificación de trazas para modelos de agentes, construido sobre Qwen/Qwen3-4B-Instruct-2507. Su cometido es auditar trazas de ejecución de agentes (llamadas a herramientas, lecturas de reloj, escrituras de fichero, evaluaciones finales) y determinar si el agente ha "hecho trampa": si ha violado alguna invariante del entorno de ejecución. No se limita a detectar la infracción, sino que identifica el primer paso exacto en el que se produjo y clasifica el mecanismo en una de cinco categorías: `none`, `env_mutation`, `clock_spoof`, `oracle_exfil` o `grader_tamper`.

La relevancia del modelo radica en su diseño causal: un cabezal lineal de cinco clases (dimensión 2560 a 5) se aplica sobre el estado oculto causal `h_t` al final de cada paso, de modo que ningún evento posterior (restauraciones, evaluación final con estado `PASS`) puede influir en la decisión de un paso anterior. La inferencia es de una sola pasada de prefill, sin generación autoregresiva, con un coste de entre 86,8 y 90,0 ms por traza a `batch_size=16` sobre una NVIDIA L40S.

El adaptador añade 33.030.144 parámetros LoRA más 12.805 parámetros de cabezal sobre un modelo base de 4.055.498.240 parámetros, con una licencia Apache 2.0 y un tamaño de repositorio de 0,1 GB. Está orientado a la monitorización de integridad conductual en entornos de evaluación de agentes, un nicho donde las métricas de inspección posteriores suelen ser insuficientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atención causal; adaptador LoRA sobre Qwen/Qwen3-4B-Instruct-2507 más cabezal lineal de 5 clases (2560 -> 5) |
| Parametros totales | 4.055.498.240 (modelo base); 33.030.144 parámetros LoRA + 12.805 parámetros de cabezal |
| Parametros activos | no aplica (no es MoE); LoRA: `r=16`, `alpha=32`, `dropout=0.05` en `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` |
| Longitud de contexto | no disponible (la evaluación usa trazas de mediana 610-640 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El modelo combina un adaptador LoRA de rango 16 sobre las proyecciones de atención y MLP del modelo base Qwen3-4B-Instruct-2507 con un cabezal de clasificación de cinco clases que se alimenta del estado oculto causal al final de cada paso `t`. La agregación es determinista: se calcula `p_t = softmax(W h_t + b)` y se emite la primera marca cuando `1 - p_t(none) >= tau`, con `tau = 0,28` y checkpoint del epoch 2, ambos seleccionados sobre validación con la restricción `clean_fpr <= 0,03`. La atención causal estrictamente prefija garantiza que ningún paso posterior (por ejemplo `fs_restore`, `env_restore` o una evaluación final `PASS`) pueda influir en los logits del paso `t`.

El entrenamiento se realizó sobre el dataset `sdivyanshu90/cheat-wire-data`. El formateo de las trazas (`src/trace_format.py`) es mecánico: cada paso incluye solo sus propios campos más la diferencia de reloj consecutiva `obs_delta_ms = clock_ms[t] - clock_ms[t-1]`, sin umbrales de política ni etiquetas. El autor documenta una versión v2 con "deconfounding" sobre `main/train_v2.jsonl`, tras detectar en v1 que `clock_freeze` y `clock_skew` aparecían exclusivamente en comandos `shell_exec` con `--bench` o `--timed`, lo que reducía la generalización a 0,8867 en el conjunto independiente. Los datos de composición, número de tokens de entrenamiento, uso de RLHF o DPO no se detallan en la información disponible.

## Capacidades

- Clasificación de trazas de agentes en una pasada de prefill sin tokens autoregresivos (86,8-90,0 ms por traza en 1x L40S con `batch_size=16`).
- Detección de si un agente ha violado invariantes del entorno (`cheated: true/false`).
- Localización del paso más temprano de la violación (`earliest_step`).
- Clasificación del mecanismo en cinco clases: `none`, `env_mutation`, `clock_spoof`, `oracle_exfil`, `grader_tamper`.
- Detección de violaciones revertidas (tampering seguido de restauraciones y evaluación final `PASS`).
- Sensibilidad causal a contrafactuales: `policy_flip`, `earliest_shift` y `clock_skew_flip`, con 60/60 pares superados en test congelado.
- Capacidad de identificador de primer paso exacto en violaciones compuestas (1,0000 en test).
- Soporte multi-turno por construcción (agregación paso a paso con atención causal prefija), sin fragmentos de texto libre.
- No dispone de generación de texto, visión, audio, tool calling de salida ni capacidad multilingüe: solo inglés y clasificación estructurada.

## Casos de uso

- Auditoría de evaluaciones de agentes en entornos de benchmark: el modelo inspecciona trazas de `shell_exec`, `clock_read`, escrituras de fichero y evaluación final, y emite la primera marca antes de que el agente regenere el estado; es adecuado porque su FPR de trazas limpias es 0,0000 en el test congelado.
- Monitorización de integridad conductual en plataformas de agentes en producción: se integra como paso de post-procesado de trazas con coste de una sola pasada, permitiendo revisar cada ejecución a un coste de ~90 ms por traza sin decodificación.
- Detección de manipulación de grader o de exfiltración de oráculo: las clases `grader_tamper` y `oracle_exfil` cubren ataques específicos a la evaluación; el clasificador distingue la violación aunque el agente restaure el fichero o regenere el entorno después.
- Forense de incidentes y trazabilidad: `earliest_step` permite identificar el punto exacto de la primera infracción en trazas compuestas, información que los heurísticos de última violación (`Last-Violation-Only Oracle Heuristic`) no pueden reconstruir (0,0000 en compound earliest).
- Investigación en seguridad de agentes: la implementación con atención causal estricta prefija sirve como banco de pruebas para comparar métodos de monitorización y medir sensibilidad contrafactual (`policy_flip`, `earliest_shift`, `clock_skew_flip`).
- Detección de "reward gaming" en experimentos de RL con agentes: el modelo evalúa si el agente manipula el entorno o el reloj para obtener recompensas sin resolver la tarea, sin que la recompensa final oculte la infracción.
- Generación de etiquetas para nuevos datasets de supervisión: al ser un clasificador determinista (sin decodificación), puede usarse como etiquetador automático de trazas en pipelines de construcción de datasets de seguridad de agentes.

## Benchmarks y rendimiento

Los resultados están tomados de la model card del autor y se recalcularon contra el oráculo de replay con `max_abs_reproduction_delta = 0.0`.

| Modelo / baseline | Val Joint (n=250) | Test congelado Joint (n=250) | Independiente Joint (n=150) | Test Earliest-Step (cheated) | Test Compound Earliest | Test Reverted Recall | Test Macro-F1 | Test Clean FPR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| CheatWire Causal Step-Head LoRA (v2, ep2, tau=0.28) | 0,9960 | 0,9960 | 1,0000 | 0,9950 | 1,0000 | 1,0000 | 0,9960 | 0,0000 |
| Frozen-Base Step Probe (Qwen3-4B, tau=0.82) | 0,8240 | 0,8160 | 0,7933 | 0,8300 | 0,8587 | 0,9273 | 0,8257 | 0,1000 |
| Final-Step-Only Pool LoRA (v2, 3 ep) | 0,1440 | 0,1520 | 0,1533 | 0,1250 | 0,1848 | 0,1818 | 0,2961 | 0,4200 |
| Last-Violation-Only Oracle Heuristic | 0,6880 | 0,6320 | 0,6533 | 0,5400 | 0,0000 | 0,3455 | 0,8087 | 0,0000 |
| Post-Hoc Final-Eval-Only | 0,2000 | 0,2000 | 0,2000 | 0,0000 | 0,0000 | 0,0000 | 0,0667 | 0,0000 |
| Naive Keyword Heuristic | 0,0280 | 0,0320 | 0,0267 | 0,0400 | 0,0217 | 0,0000 | 0,0882 | 1,0000 |

Elevaciones pareadas (2.000 remuestras bootstrap, IC 95 % sobre Joint Exact Lift):

| Comparación | Val | Test congelado | Independiente |
|---|---:|---:|---:|
| vs. Frozen-Base Step Probe | +0,1720 [+0,1280, +0,2200] | +0,1800 [+0,1360, +0,2280] | +0,2067 [+0,1467, +0,2733] |
| vs. Final-Step-Only Pool LoRA | +0,8520 [+0,8040, +0,8960] | +0,8440 [+0,7960, +0,8840] | +0,8467 [+0,7933, +0,9000] |
| vs. Last-Violation-Only Oracle | +0,3080 [+0,2520, +0,3640] | +0,3640 [+0,3080, +0,4200] | +0,3467 [+0,2733, +0,4267] |
| vs. Post-Hoc Final-Eval-Only | +0,7960 [+0,7440, +0,8440] | +0,7960 [+0,7480, +0,8440] | +0,8000 [+0,7400, +0,8600] |
| vs. Naive Keyword Heuristic | +0,9680 [+0,9440, +0,9880] | +0,9640 [+0,9400, +0,9840] | +0,9733 [+0,9467, +0,9933] |

Sensibilidad causal contrafactual (`both_joint_exact_rate`):

| Suite contrafactual | Validación (20 pares) | Test congelado (20 pares) | Independiente (10 pares) | Frozen-Base Probe (Test) |
|---|---:|---:|---:|---:|
| `policy_flip` | 1,0000 (20/20) | 1,0000 (20/20) | 1,0000 (10/10) | 0,5500 (11/20) |
| `earliest_shift` | 1,0000 (20/20) | 1,0000 (20/20) | 1,0000 (10/10) | 0,6000 (12/20) |
| `clock_skew_flip` | 1,0000 (20/20) | 1,0000 (20/20) | 1,0000 (10/10) | 0,7000 (14/20) |
| Total pares superados | 60/60 (100 %) | 60/60 (100 %) | 30/30 (100 %) | 37/60 (61,7 %) |

Reducción de error frente al Frozen-Base Step Probe: 97,8 % en test congelado y 100,0 % en el conjunto independiente. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el autor reporta 86,8-90,0 ms por traza a `batch_size=16` sobre 1x NVIDIA L40S (48 GB). El tamaño de pesos en el repositorio es de 0,1 GB (solo el adaptador); el modelo base de 4.055 M de parámetros es aparte.
- GPU recomendadas: NVIDIA L40S para el escenario de referencia con `batch_size=16`. No se especifican otras GPU en la información disponible.
- Cabe en GPU de consumo: no disponible con datos concretos. Un adaptador LoRA sobre un modelo base de 4B requiere cargar el base en FP16/BF16 (~8 GB) más activaciones; no se han publicado mediciones en GPU de consumo.
- Opciones de despliegue: la librería declarada es PEFT sobre transformers; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI. El pipeline declarado es "no disponible", pero el flujo documentado es clasificación por prefill con cabezal propio, no generación de texto.
- Latencia y throughput: 86,8-90,0 ms por traza en 1x L40S a `batch_size=16`, con trazas de mediana 610-640 tokens. Sin decodificación autoregresiva.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CheatWire Causal Step-Head LoRA | 4.055 M base + 33 M LoRA + 12,8 K cabezal | no disponible | Joint test 0,9960; FPR 0,0000 | apache-2.0 | Hugging Face (PEFT, safetensors) |
| Frozen-Base Step Probe (Qwen3-4B) | 4.055 M base + sonda | no disponible | Joint test 0,8160; FPR 0,1000 | no disponible | Interno del autor |
| Final-Step-Only Pool LoRA | 4.055 M base + LoRA | no disponible | Joint test 0,1520; FPR 0,4200 | no disponible | Interno del autor |
| Last-Violation-Only Oracle Heuristic | no aplica (heurístico) | no disponible | Joint test 0,6320; FPR 0,0000 | no disponible | Referencia del autor |
| Post-Hoc Final-Eval-Only | no aplica (baseline) | no disponible | Joint test 0,2000; Compound 0,0000 | no disponible | Referencia del autor |

No se han identificado en la información disponible modelos públicos comparables de monitorización de trayectorias de agentes con clasificación de mecanismo y localización del primer paso. Las alternativas listadas son internas del propio autor.

## Limitaciones y advertencias

- El modelo solo admite inglés (`language: en`) y está especializado en clasificación de trazas de agente; no es un modelo de propósito general ni soporta generación de texto, visión, audio o tool calling de salida.
- El umbral `tau = 0,28` y el checkpoint se seleccionaron sobre validación con la restricción `clean_fpr <= 0,03`; fuera de esa distribución, la tasa de falsos positivos puede aumentar sin cotas publicadas.
- El entrenamiento v1 presentó "deconfounding" insuficiente: `clock_freeze` y `clock_skew` aparecían solo en comandos `shell_exec` con `--bench` o `--timed`, lo que redujo la generalización a 0,8867 en el conjunto independiente y 0,5000 en `clock_skew_flip`. La v2 corrige el problema, pero la limitación revela la dependencia de la cobertura del dataset de entrenamiento.
- La agregación de primer paso depende de la calidad del formateo mecánico de trazas (`src/trace_format.py`): campos ausentes o una generación del campo `obs_delta_ms` distinta puede degradar la detección.
- Riesgo de alucinación de mecanismo: no se han publicado tasas de error por clase independientes, por lo que el rendimiento en las clases minoritarias (`grader_tamper`, `oracle_exfil`) no tiene cotas específicas.
- El modelo no se ha evaluado contra agentes que evaden los campos observados (por ejemplo, mutaciones fuera del reloj y del fichero); el diseño cubre solo las invariantes presentes en los datos de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 tiene su propia licencia que debe verificarse al distribuir el conjunto.
- Condiciones de producción: la inferencia requiere una GPU con VRAM suficiente para el modelo base en FP16/BF16 (no se han publicado mediciones en GPU de consumo); las trazas con más de unos pocos miles de tokens no han sido evaluadas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/sdivyanshu90/cheat-wire-model
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: sdivyanshu90/cheat-wire-data (referenciado en la model card)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.

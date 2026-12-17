# YYYyanYYY/blueflow-vla-pi05-gemini-real-v8

## Resumen

BlueFlow VLA `gemini-real-v8` es un modelo de vision-lenguaje-accion (VLA) para robotica, desarrollado por el usuario YYYyanYYY en el marco del proyecto BlueFlow. Se trata de un ajuste fino multi-dominio del modelo base OpenPI π₀.₅ sobre el robot humanoide Unitree G1 (brazo derecho de 7 grados de libertad mas mano BrainCo Revo2), especializado en la tarea de agarre de una botella de te verde a partir de la instruccion en lenguaje natural "Pick up the green tea bottle.".

El modelo combina un LoRA de rango 32 sobre el backbone con un Gemma Action Expert entrenado de forma conjunta, sumando 756.164.608 parametros entrenables. Se ha entrenado con 4.500 pasos acumulados sobre 5 GPU RTX 4090, mezclando datos reales, simulacion MuJoCo con randomizacion de dominio y trayectorias DAgger limpias, con una politica de muestreo 16% real / 24% simulacion / 60% DAgger.

Su relevancia radica en que documenta de forma exhaustiva la receta y la evaluacion en bucle cerrado (MuJoCo y holdout real), algo poco habitual en modelos VLA de robotica de codigo abierto, y publica pesos con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OpenPI π₀.₅ (VLA) con LoRA rango 32 + Gemma Action Expert; flow matching (`flow_sde`, `num_steps=5`) |
| Parametros totales | No disponible (756.164.608 parametros entrenables: 64.908.288 LoRA + 691.256.320 Action Expert) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (instrucciones de tarea en ingles en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch (`actor/model_state_dict/full_weights.pt`), mas `deployment.yaml`, `norm_stats.json`, `norm_metadata.json` |
| Horizonte de accion | 30 pasos a 30 Hz (`action_horizon=30`, `action_dim=8`) |
| Tarea | Agarre de botella de te verde ("Pick up the green tea bottle.") |
| Hardware de entrenamiento | 5x RTX 4090, `global_batch=40`, `micro_batch=8`, AdamW fp32 flat-sharded |

## Arquitectura y entrenamiento

El modelo parte de `pi05_unitree_g1_rgb_delta_30hz`, una variante de OpenPI π₀.₅ adaptada a observaciones RGB y acciones delta a 30 Hz para el Unitree G1. Sobre el backbone se aplica un LoRA de rango 32 y se entrena un Gemma Action Expert; la generacion de acciones usa flow matching con `flow_sde` y 5 pasos de integracion, con un horizonte de 30 acciones a 30 Hz y dimension de accion 8 (7 del brazo mas el estado de agarre de la mano BrainCo Revo2).

El entrenamiento se realizo con DDP sobre 5 GPU RTX 4090 en precision fp32, con AdamW flat-sharded, `micro_batch=8`, `global_batch=40`, LR coseno de 1.0e-5 a 1.0e-6 y warmup de 60 pasos. Se aplicaron aumentos de fotometria (ganancia y balance de blancos), jitter de estado y la augmentation `flip_st7` para robustez del umbral de cierre de la mano BrainCo, con pesos de post-cierre de 0.12 en real y 0.02 en simulacion. El corpus mezcla tres dominios con probabilidades `p_real=0.16`, `p_sim=0.24`, `p_dagger=0.60`: 28 episodios reales (15.043 frames), 28 episodios de simulacion MuJoCo alineados con el real con randomizacion de masa, friccion, iluminacion y posicion en +/-50% (11.312 frames), y 7.192 frames de DAgger v5 limpio con filtrado `[q01, q99]` sin recorte de acciones. El modelo parte del checkpoint `gemini_real_v7` y suma 3.180 pasos hasta alcanzar los 4.500 acumulados.

## Capacidades

- Generacion de acciones de control para un brazo robotico de 7 grados de libertad mas agarre de mano BrainCo Revo2 a 30 Hz.
- Comprension de instrucciones en lenguaje natural para la tarea de agarre ("Pick up the green tea bottle.").
- Politica visomotora basada en dos camaras RGB (entrada dual-camera del Unitree G1).
- Ejecucion en bucle cerrado con replanificacion por chunks (recomendado `ce=30`, equivalente a 1 Hz de ejecucion de chunk).
- Generalizacion a escenarios de simulacion con randomizacion de dominio (masa, friccion, iluminacion, posicion).
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento simbolico, vision general fuera de la tarea de robotica, ni soporte multilingue.

## Casos de uso

- Agarre de objetos en robot humanoide Unitree G1: el modelo genera las 30 acciones de brazo y mano a 30 Hz necesarias para aproximar, cerrar la mano y elevar una botella de te verde desde una estanteria, con 4/4 elevaciones correctas en evaluacion MuJoCo.
- Investigacion en VLA co-entrenamiento real+sim: sirve como referencia reproducible para estudiar el efecto de mezclar datos reales, simulacion con randomizacion de dominio y DAgger en una tarea de manipulacion concreta.
- Evaluacion de robustez a cambios de iluminacion y posicion: los escenarios `left_dark_light`, `right_bright_hvy` y `center_slippery` demuestran que el modelo mantiene elevacion vertical (6,08 a 12,40 cm) con inclinacion maxima de 9,3 grados y 0,00 mm de penetracion en la estanteria.
- Base para despliegue en robot fisico: los ficheros `deployment.yaml`, `norm_stats.json` y `norm_metadata.json` junto con los scripts del repositorio `BlueFlow-Project/blueflow-vla` permiten integrar el modelo en un pipeline de control del G1.
- Generacion de trayectorias de referencia para DAgger: el modelo puede usarse como politica inicial para recolectar trayectorias correctivas en simulacion y ampliar el dataset.
- Estudio de calibracion de horizonte de chunk: la model card documenta que `ce=30` (1 Hz) es estable mientras que `ce=10` (3 Hz sin suavizado) aumenta la excursion de sujecion a 5,38-24,07 mm y puede volcar la botella (90,2 grados), lo que lo convierte en un caso de estudio de frecuencia de replanificacion.

## Benchmarks y rendimiento

Evaluacion en bucle cerrado MuJoCo (`ce=30`, 450 frames), criterio `grade_grasp(..., lift_only=True)`:

| Escenario (`ce=30`) | Strict Pass | Elevacion botella | Inclinacion max. | Excursion sujecion | Penetracion estanteria | Held & Unsupported | Primer frame de cierre |
|---|---:|---:|---:|---:|---:|---:|---:|
| `nom_ce30` | True | 8,59 cm | 4,4 deg | 4,79 mm | 0,00 mm | True | f=191 |
| `left_dark_light_ce30` | True | 12,40 cm | 8,0 deg | 3,10 mm | 0,00 mm | True | f=216 |
| `right_bright_hvy_ce30` | True | 6,08 cm | 9,3 deg | 4,76 mm | 0,00 mm | True | f=191 |
| `center_slippery_ce30` | False (excursion) | 6,48 cm | 3,5 deg | 6,24 mm | 0,00 mm | True | f=165 |

Resumen: 4/4 elevaciones verticales (6,08-12,40 cm), 0/4 vuelcos, 0,00 mm de penetracion, 3/4 strict pass (`center_slippery` supera el limite de 5,0 mm de excursion en 1,24 mm).

Progresion en holdout estricto (`Real`: `episode_05`, `episode_22`; `Sim`: `sim_aligned_ep_07`, `sim_aligned_ep_22`):

| Checkpoint (paso final) | Real Arm MAE | Real f0 MAE | Real Reach / Close / Lift MAE | Real Pre-Close Grip Acc | Real Flipped st7=1 Close | Sim Arm MAE | Sim Close MAE | Sim Pre-Close Grip Acc |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `real_sft_v5` (+300) | 0,0289 rad | 0,0455 rad | 0,0337 / 0,0183 / 0,0301 rad | 82,22% | 85,97% | 0,0251 rad | 0,0116 rad | 94,58% |
| `real_sft_v6` (+420) | 0,0249 rad | 0,0345 rad | 0,0297 / 0,0145 / 0,0257 rad | 83,89% | 93,33% | 0,0239 rad | 0,0074 rad | 95,83% |
| `real_sft_v7` (+240) | 0,0217 rad | 0,0399 rad | 0,0249 / 0,0128 / 0,0246 rad | 89,44% | 93,33% | 0,0199 rad | 0,0080 rad | 94,17% |
| `gemini-real-v8` (+3180 -> 4500) | 0,0152 rad | 0,0340 rad | 0,0171 / 0,0072 / 0,0202 rad | 88,89% | 100,00% | 0,0173 rad | 0,0053 rad | 97,92% |

Verificacion adicional `eval_v3_reverse.py` sobre anclas holdout: Real ep_05 0,0185 rad (`pre=89,3%`, `near=97,8%`, `post=100,0%`); Real ep_22 0,0162 rad (`pre=98,7%`, `near=88,9%`, `post=100,0%`); Sim ep_07 0,0118 rad (`pre=95,3%`, `near=97,8%`, `post=100,0%`); Sim ep_22 0,0165 rad (`pre=98,0%`, `near=98,9%`, `post=100,0%`).

Metricas de entrenamiento en el paso 3180: `train_loss=0.01249`, `train_arm_mse=0.00371`, `train_grip_mse=0.01076`, `sim_val_f0_mae=0.01544 rad`, `sim_val_reach_mae=0.01833 rad`, `sim_val_flipped_st7_close_rate=100,00%`.

No se han publicado resultados de benchmarks estandar de lenguaje (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 8,7 GB, por lo que un despliegue en fp32 del conjunto completo requeriria del orden de esa cifra mas overhead de activaciones.
- GPU de entrenamiento documentadas: 5x RTX 4090 con `global_batch=40` y `micro_batch=8` en fp32.
- GPU recomendadas para inferencia: no disponibles de forma explicita; por el tamano del repo, cabe previsiblemente en una RTX 4090 o superior.
- Opciones de despliegue: el modelo se distribuye como checkpoint PyTorch (`full_weights.pt`) con `deployment.yaml` y estadisticas de normalizacion (`norm_stats.json`, `norm_metadata.json`), pensado para el stack de despliegue del repositorio `BlueFlow-Project/blueflow-vla`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gemini-real-v8` (este) | 756.164.608 entrenables | No disponible | Agarre botella Unitree G1 | apache-2.0 | Hugging Face |
| `blueflow-vla-pi05-gemini-sim-only-v4` | No disponible | No disponible | Agarre botella Unitree G1 (solo simulacion) | apache-2.0 | Hugging Face |
| OpenPI π₀.₅ (base) | No disponible | No disponible | VLA generalista | No disponible | OpenPI |

La comparativa mas directa es con el modelo companero `blueflow-vla-pi05-gemini-sim-only-v4`, que cubre la misma tarea pero entrenado exclusivamente en simulacion. No se dispone de datos de otros modelos VLA comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Tarea muy acotada: el modelo esta especializado en el agarre de una botella de te verde; no se documenta generalizacion a otros objetos, tareas o tareas de manipulacion distintas.
- Excursion de sujecion en escenario resbaladizo: `center_slippery_ce30` no supera el criterio estricto (6,24 mm frente al limite de 5,0 mm), lo que indica fragilidad en superficies de baja friccion.
- Sensibilidad al horizonte de chunk: con `ce=10` (3 Hz sin suavizado) la excursion de sujecion sube a 5,38-24,07 mm y `left_dark_light` puede volcar la botella (90,2 grados); la model card recomienda `ce=30` en simulacion.
- Pre-Close Grip Accuracy en real es 88,89%, por debajo del 89,44% de `real_sft_v7`, aunque mejora en MAE de brazo y en la tasa de cierre `flipped st7=1` (100,00%).
- No se documentan sesgos de idioma ni de otro tipo; los idiomas soportados figuran como no disponibles.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales documentadas, pero el modelo depende del modelo base OpenPI π₀.₅ cuyas condiciones no se detallan en la informacion disponible.
- No se han publicado resultados en benchmarks estandar de lenguaje; la evaluacion se limita a tareas de robotica en MuJoCo y holdout real.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que no hay evidencia de uso externo ni validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/YYYyanYYY/blueflow-vla-pi05-gemini-real-v8
- Modelo companero sim-only: https://huggingface.co/YYYyanYYY/blueflow-vla-pi05-gemini-sim-only-v4
- Repositorio de entrenamiento y despliegue: https://github.com/BlueFlow-Project/blueflow-vla/tree/feat/pi05-grasp-deployment/deployment/real_sim_training

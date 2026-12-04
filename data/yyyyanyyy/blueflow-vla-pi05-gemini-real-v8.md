# YYYyanYYY/blueflow-vla-pi05-gemini-real-v8

## Resumen

BlueFlow VLA es un modelo de visión-lenguaje-acción (VLA) especializado en robótica manipulativa, desarrollado por el usuario YYYyanYYY y publicado bajo el paraguas del proyecto BlueFlow. Se trata de un fine-tuning multi-dominio del modelo base OpenPI π0.5 sobre el robot humanoide Unitree G1, concretamente sobre su brazo derecho de 7 grados de libertad combinado con la mano BrainCo Revo2. El modelo resuelve una tarea muy concreta: el agarre de una botella de té verde a partir de la instrucción en lenguaje natural "Pick up the green tea bottle".

La relevancia de esta ficha radica en que ejemplifica un patrón de trabajo cada vez más común en robótica open source: partir de un VLA generalista (π0.5), aplicar LoRA de bajo rango más un experto de acción, y co-entrenar con datos reales, simulados y de DAgger para lograr políticas de manipulación robustas en hardware asequible (cinco RTX 4090). El bundle publicado pesa 8,7 GB e incluye pesos completos, estadísticas de normalización y metadatos de despliegue.

El modelo se publica bajo licencia Apache 2.0 y con fecha de creación de diciembre de 2026. No cuenta todavía con descargas ni likes, y la evaluación en bucle cerrado (MuJoCo y rollouts visuales) está pendiente según la propia model card, por lo que las métricas disponibles son de validación offline en bucle abierto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA basada en OpenPI π0.5 (transformer con Gemma Action Expert y adaptadores LoRA) |
| Parámetros totales | no disponible (el repo pesa 8,7 GB; se detallan 756.164.608 parámetros entrenables) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en fp32 según la receta de entrenamiento) |
| Idiomas soportados | no disponible (las instrucciones de tarea están en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`actor/model_state_dict/full_weights.pt`), más `deployment.yaml`, `norm_metadata.json` y `norm_stats.json` |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura π0.5 de OpenPI, un VLA que combina un backbone de visión-lenguaje con un "Action Expert" basado en Gemma. Sobre esta base se aplica un fine-tuning con LoRA de rango 32 (64.908.288 parámetros LoRA) y se entrena el Action Expert de Gemma (691.256.320 parámetros), sumando 756.164.608 parámetros entrenables. La configuración de acción es `pi05_unitree_g1_rgb_delta_30hz` con `flow_sde` de 5 pasos, `action_horizon=30` a 30 Hz y `action_dim=8`, es decir, salidas de acción a 30 Hz con horizonte de 30 pasos.

El entrenamiento se llevó a cabo con DDP sobre 5 GPU RTX 4090 en fp32 con AdamW flat-sharded, `micro_batch=8`, `global_batch=40`, LR coseno de 1.0e-5 a 1.0e-6 con warmup de 60 pasos, hasta 4.500 pasos acumulados (3.180 adicionales desde `gemini_real_v7`). El corpus mezcla tres dominios: real (`p_real=0.16`, 28 episodios, 15.043 frames), simulación alineada (`p_sim=0.24`, 28 episodios, 11.312 frames) y DAgger limpio (`p_dagger=0.60`, 7.192 frames). Se aplican aumentos de fotometría (ganancia y balance de blancos), jitter de estado y `flip_st7` para robustez del umbral de la mano BrainCo. Los pesos de post-cierre son 0.12 en real y 0.02 en sim.

## Capacidades

- Generación de acciones motoras de 8 dimensiones a 30 Hz para el brazo derecho de 7 DOF del Unitree G1 más la garra BrainCo Revo2.
- Comprensión de instrucciones en lenguaje natural para condicionar la política (por ejemplo, "Pick up the green tea bottle.").
- Percepción visual a partir de doble cámara RGB (capturas duales alineadas a 30 Hz).
- Ejecución de una secuencia de agarre completa: alcance (reach), cierre (close) y elevación (lift), con control del umbral de cierre de la garra.
- Robustez a variaciones de dominio mediante entrenamiento con randomización de simulación (±50% en masa, fricción, iluminación y posición).
- Capacidad de corrección en bucle cerrado mediante datos DAgger (aunque la evaluación cerrada está pendiente).
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo general ni visión más allá de la percepción para control motor.

## Casos de uso

- Manipulación robótica de laboratorio: el modelo sirve como política de referencia para agarrar objetos cilíndricos (botellas) en el Unitree G1, permitiendo a investigadores reproducir el pipeline completo de entrenamiento y despliegue con hardware asequible.
- Investigación en VLA y co-entrenamiento real-sim: el bundle incluye la mezcla exacta de datos, lo que permite estudiar el efecto de las proporciones `p_real`/`p_sim`/`p_dagger` en el rendimiento offline.
- Base para fine-tuning en nuevas tareas de agarre: dado que es un LoRA sobre π0.5, se puede reutilizar como punto de partida para otras instrucciones de manipulación con pocos datos.
- Despliegue en el humanoide Unitree G1: los scripts de despliegue del repositorio BlueFlow permiten llevar el modelo al robot real para pruebas de agarre.
- Evaluación de robustez de la garra BrainCo: el uso de `flip_st7` y pesos de post-cierre permite estudiar la fiabilidad del cierre de la mano en distintos umbrales.
- Benchmarking de políticas en MuJoCo: los splits `sim_aligned30` y los scripts `eval_ce30_all.py` / `eval_v3_reverse.py` permiten comparar checkpoints en simulación antes de pasar a real.

## Benchmarks y rendimiento

Los datos disponibles son métricas de validación offline en bucle abierto sobre episodios estrictamente reservados (`episode_05`, `episode_22` en real; `sim_aligned_ep_07`, `sim_aligned_ep_22` en sim). No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de modelo.

| Checkpoint | Real Arm MAE | Real f0 MAE | Real Reach/Close/Lift MAE | Real Pre-Close Grip Acc | Real Flipped st7=1 Close | Sim Arm MAE | Sim Close MAE | Sim Pre-Close Grip Acc |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `real_sft_v5` (+300) | 0.0289 rad | 0.0455 rad | 0.0337 / 0.0183 / 0.0301 rad | 82.22% | 85.97% | 0.0251 rad | 0.0116 rad | 94.58% |
| `real_sft_v6` (+420) | 0.0249 rad | 0.0345 rad | 0.0297 / 0.0145 / 0.0257 rad | 83.89% | 93.33% | 0.0239 rad | 0.0074 rad | 95.83% |
| `real_sft_v7` (+240) | 0.0217 rad | 0.0399 rad | 0.0249 / 0.0128 / 0.0246 rad | 89.44% | 93.33% | 0.0199 rad | 0.0080 rad | 94.17% |
| `gemini-real-v8` (+3180 → 4500) | 0.0152 rad | 0.0340 rad | 0.0171 / 0.0072 / 0.0202 rad | 88.89% | 100.00% | 0.0173 rad | 0.0053 rad | 97.92% |

Métricas de entrenamiento en el paso final 3180: `train_loss=0.01249`, `train_arm_mse=0.00371`, `train_grip_mse=0.01076`, `sim_val_f0_mae=0.01544 rad`, `sim_val_reach_mae=0.01833 rad`, `sim_val_flipped_st7_close_rate=100.00%`.

## Requisitos de hardware

- Entrenamiento: 5 GPU RTX 4090 en fp32 con DDP, `micro_batch=8` y `global_batch=40`, según la receta publicada.
- Inferencia: no se especifica VRAM exacta. Con 756 M parámetros entrenables más el backbone π0.5, un despliegue en fp32 requiere del orden de varias decenas de GB; en fp16/bf16 el peso del bundle de 8,7 GB sugiere que puede caber en una GPU de 24 GB (RTX 4090) o superior.
- GPU recomendadas: RTX 4090 para entrenamiento e inferencia; A100 o H100 para mayor throughput o fp32 sin cuantizar.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB) o RTX 3090 (24 GB) en precisión reducida; no confirmado para GPUs de 16 GB o menos.
- Despliegue: el repo incluye `deployment.yaml` y scripts de despliegue en el repositorio BlueFlow; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplican a un VLA de control).
- Latencia y throughput: no disponibles. La política opera a 30 Hz con `flow_sde` de 5 pasos, pero no se publican medidas de latencia en hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BlueFlow VLA (este) | 756 M entrenables (bundle 8,7 GB) | no disponible | Agarre de botella en Unitree G1 | Apache 2.0 | Hugging Face, 0 descargas |
| OpenPI π0.5 (base) | no disponible | no disponible | VLA generalista | según OpenPI | público |
| OpenVLA | ~7 B | no disponible | Manipulación generalista | según versión | público |
| RT-2 (Google DeepMind) | no disponible | no disponible | VLA generalista | propietaria | no público |

La comparación con OpenVLA y RT-2 es orientativa: este modelo es un fine-tuning especializado y no un VLA generalista, por lo que las métricas no son directamente comparables. No se dispone de datos de benchmarks comunes con estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado para una única instrucción ("Pick up the green tea bottle") y un único robot (Unitree G1, brazo derecho + BrainCo Revo2); no generaliza a otras tareas sin reentrenamiento.
- Evaluación en bucle cerrado pendiente: las métricas publicadas son de validación offline en bucle abierto; los rollouts en MuJoCo y las comprobaciones visuales están en cola según la model card.
- Sesgos de dominio: el corpus real es limitado (28 episodios, 15.043 frames) y proviene de dos sesiones de captura concretas (20261202 y 20261203), lo que puede introducir sesgo hacia condiciones de iluminación y posición específicas.
- Riesgo de sobreajuste a la simulación: aunque se aplica randomización (±50% en masa, fricción, iluminación y posición), la brecha real-sim sigue siendo un riesgo conocido en VLA.
- Idiomas: no se documenta soporte multilingüe; las instrucciones de tarea están en inglés.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base π0.5 y las dependencias de OpenPI pueden tener condiciones adicionales que conviene revisar.
- Sin descargas ni validación comunitaria: al tener 0 descargas y 0 likes, no hay evidencia externa de reproducibilidad.
- El repositorio incluye checksums SHA256 para verificar la integridad de los artefactos publicados.

## Enlaces

- Hugging Face: https://huggingface.co/YYYyanYYY/blueflow-vla-pi05-gemini-real-v8
- Repositorio de entrenamiento y despliegue: https://github.com/BlueFlow-Project/blueflow-vla/tree/feat/pi05-grasp-deployment/deployment/real_sim_training
- OpenPI (modelo base π0.5): no disponible en la información proporcionada
- Paper de π0.5: no disponible en la información proporcionada
- Demo o blog: no disponible

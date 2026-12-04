# YYYyanYYY/blueflow-vla-pi05-gemini-sim-only-v4

## Resumen

BlueFlow VLA es un modelo de visión-lenguaje-acción (VLA) desarrollado por el usuario YYYyanYYY dentro del proyecto BlueFlow, orientado al control de un brazo robótico Unitree G1 (7 grados de libertad) equipado con una mano BrainCo Revo2. Se trata de un bundle de adaptadores LoRA y un Action Expert construidos sobre OpenPI π0.5, especializados en una única tarea: agarrar una botella de té verde a partir de la instrucción de lenguaje natural "Pick up the green tea bottle".

La característica principal del modelo es que ha sido entrenado con un 0% de datos de robot real: todo el corpus proviene de simulación MuJoCo con aleatorización de dominio y trayectorias correctivas generadas mediante DAgger v5. Aun así, el autor reporta métricas de evaluación zero-shot en robot real, lo que lo convierte en un caso de estudio interesante sobre transferencia sim-a-real en manipulación robótica.

El modelo se distribuye como pesos completos (full_weights.pt) más metadatos de normalización y configuración de despliegue, con licencia Apache 2.0. Su relevancia actual reside en la tendencia hacia pipelines de entrenamiento puramente simulados para políticas VLA, que reducen drásticamente el coste de recolección de datos reales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | OpenPI π0.5 con LoRA y Gemma Action Expert (VLA, flow matching / flow_sde) |
| Parámetros totales | no disponible (pesos completos en full_weights.pt) |
| Parámetros activos | no aplica (no es MoE) |
| Parámetros entrenables | 756.164.608 (64.908.288 LoRA rank=32 + 691.256.320 Action Expert) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en fp32 según receta de entrenamiento) |
| Idiomas soportados | no disponible (instrucciones en inglés en la tarea entrenada) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt), con deployment.yaml, norm_metadata.json y norm_stats.json |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura π0.5 de OpenPI: un backbone de visión-lenguaje combinado con un Action Expert basado en Gemma que genera acciones mediante flow matching con `flow_sde` y `num_steps=5`. La configuración concreta es `pi05_unitree_g1_rgb_delta_30hz`, con `action_horizon=30` a 30 Hz y `action_dim=8` (7 articulaciones del brazo más la pinza). Se aplica LoRA de rango 32 sobre el modelo base, sumando 64.908.288 parámetros, más 691.256.320 parámetros del Action Expert, para un total de 756.164.608 parámetros entrenables.

El entrenamiento se realizó con DDP sobre 5 GPUs RTX 4090 en fp32 con AdamW flat-sharded, `micro_batch=8`, `global_batch=40`, LR coseno de 1.0e-5 a 1.0e-6 con warmup de 60 pasos, alcanzando 4.500 pasos acumulados de simulación pura (3.590 adicionales respecto a `gemini_sim_only_v2`) a 2,38 s/paso. El corpus es 100% simulación: `p_real=0.00`, `p_sim=0.38`, `p_dagger=0.62`, con peso post-close de 0.02. Incluye 28 episodios de `sim_aligned30` (11.312 frames) con aleatorización de masa, fricción, iluminación y posición en ±50%, y 3.638 frames de DAgger v5 limpio generados desde rollouts del propio policy en simulación con oráculo físico `fast45_z72` y filtrado zero-clip `[q01, q99]`.

## Capacidades

- Control robótico de manipulación: genera acciones de 8 dimensiones a 30 Hz para el brazo derecho del Unitree G1 y la mano BrainCo Revo2.
- Ejecución de instrucciones de lenguaje natural acotadas a la tarea entrenada ("Pick up the green tea bottle").
- Percepción visual RGB: procesa observaciones de cámara para guiar el agarre.
- Razonamiento multi-paso implícito en el horizonte de acción de 30 pasos (1 segundo a 30 Hz).
- Generalización a condiciones de dominio aleatorizadas (masa, fricción, iluminación, posición) dentro de simulación.
- Transferencia zero-shot a robot real sin datos reales de entrenamiento (según métricas del autor).
- No se documenta soporte de tool calling, function calling, agentes generales ni capacidades multilingües.

## Casos de uso

- Investigación en transferencia sim-a-real: sirve como referencia reproducible de un pipeline 100% simulado que reporta métricas zero-shot en hardware real, útil para estudiar la brecha de dominio en manipulación.
- Agarre de objetos en entornos de laboratorio: el modelo está especializado en botellas cilíndricas sobre estantería, adecuado para tareas de pick-and-place controladas con condiciones de iluminación y fricción variables.
- Benchmark de políticas VLA: al publicar checksums SHA256 y métricas detalladas por escenario, permite comparar variantes (`sim_only_v2`, `v3`, `v4`) en igualdad de condiciones.
- Prototipado de despliegue robótico: el bundle incluye `deployment.yaml` y estadísticas de normalización, lo que facilita integrarlo en el stack BlueFlow para pruebas en simulador MuJoCo antes de pasar a hardware.
- Docencia y divulgación: caso práctico de DAgger, aleatorización de dominio y LoRA aplicados a robótica, con receta de entrenamiento completa y scripts públicos.
- Evaluación de estabilidad de agarre: los criterios `grade_grasp` (lift > 5 cm, penetración ≤ 2,5 mm, hold excursion ≤ 5 mm) permiten usar el modelo como banco de pruebas de métricas de calidad de agarre.
- Base para fine-tuning en tareas de manipulación relacionadas: al ser LoRA sobre π0.5, puede adaptarse a otros objetos o configuraciones con coste de entrenamiento moderado.

## Benchmarks y rendimiento

Evaluación closed-loop en MuJoCo (`ce=30`, 450 frames, 4 escenarios con aleatorización de dominio):

| Escenario | Strict pass | Elevación botella | Tilt máx. | Hold excursion | Penetración estante | Held & unsupported | Primer frame de cierre |
|---|---|---:|---:|---:|---:|---|---:|
| `nom_ce30` | True | 9,43 cm | 5,3° | 3,85 mm | 0,00 mm | True | f=215 |
| `left_dark_light_ce30` | True | 11,29 cm | 8,2° | 3,14 mm | 0,00 mm | True | f=221 |
| `right_bright_hvy_ce30` | False (exc) | 6,29 cm | 4,5° | 11,20 mm | 0,00 mm | True | f=174 |
| `center_slippery_ce30` | False (exc) | 6,95 cm | 3,4° | 7,39 mm | 0,00 mm | True | f=209 |

Resumen: 4/4 elevaciones verticales por encima de 6,2 cm, 0/4 vuelcos, 0,00 mm de penetración en estante, 2/4 strict pass.

Métricas de error de acción (MAE en radianes):

| Split | `sim_only_v2` | `sim_only_v3` | `gemini-sim-only-v4` (4.500 pasos) |
|---|---:|---:|---:|
| Sim train `sim_val_arm_mae` | 0,0189 | 0,0167 | 0,0130 |
| Sim train `f0 / reach / close` | 0,0134 / 0,0330 / 0,0065 | 0,0147 / 0,0271 / 0,0070 | 0,0119 / 0,0123 / 0,0060 |
| Sim holdout `ep_07` / `ep_22` | 0,0164 / 0,0176 | 0,0144 / 0,0151 | 0,0113 / 0,0127 |
| Zero-shot real `ep_05` / `ep_22` | 0,0459 / 0,0433 | 0,0416 / 0,0475 | 0,0327 / 0,0412 |

Métricas del paso final 3590: `train_loss=0,00624`, `train_arm_mse=0,00174`, `train_grip_mse=0,00561`, `sim_val_preclose_grip_acc=97,92%`, `sim_val_flipped_st7_close_rate=100,00%`.

No se han publicado comparaciones con modelos VLA de terceros en la información disponible.

## Requisitos de hardware

- El entrenamiento se realizó en 5× RTX 4090 con fp32 y DDP, lo que indica que el modelo cabe en GPUs de consumo para fine-tuning con esa configuración.
- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repo es de 8,7 GB, lo que sugiere que los pesos completos en fp32 caben en una GPU de 24 GB (RTX 4090, A10G, L4 con margen ajustado).
- GPU recomendadas: RTX 4090 para entrenamiento e inferencia; A100 o H100 para mayor throughput o despliegue multi-entorno.
- Cabe en GPU de consumo: sí, según la receta de entrenamiento con RTX 4090.
- Opciones de despliegue: el bundle incluye `deployment.yaml` y scripts en el repositorio BlueFlow-Project/blueflow-vla; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un VLA con Action Expert).
- Latencia y throughput: 2,38 s/paso en entrenamiento DDP con 5 GPUs; no se publica latencia de inferencia en hardware real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BlueFlow VLA `gemini-sim-only-v4` | 756 M entrenables (LoRA + Action Expert) | no disponible | Agarre Unitree G1 | Apache 2.0 | Hugging Face |
| OpenPI π0.5 (base) | no disponible | no disponible | VLA generalista | no disponible | OpenPI |
| BlueFlow VLA `gemini-real-v8` (modelo hermano) | no disponible | no disponible | Agarre Unitree G1 con datos real+sim | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de terceros para comparar rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado para una única instrucción y un único objeto (botella de té verde); no generaliza a otras tareas sin fine-tuning.
- Corpus 100% simulado: aunque reporta métricas zero-shot en real, la brecha sim-a-real sigue siendo el principal riesgo; los MAE en real (0,0327–0,0412 rad) son aproximadamente 2,5–3 veces superiores a los de holdout simulado.
- Estabilidad de agarre limitada: solo 2/4 escenarios superan el criterio estricto de hold excursion ≤ 5 mm; los escenarios con masa alta y superficie deslizante fallan ese criterio.
- Sensibilidad al horizonte de control: el autor advierte que el replanning a 3 Hz (`ce=10`) degrada la estabilidad del agarre (excursion 7,28–20,64 mm, tilt 16,7–41,0°); se recomienda ejecución open-loop a 1 Hz (`ce=30`).
- Riesgo de alucinación en la interpretación de instrucciones: al ser un VLA, instrucciones fuera de distribución pueden producir acciones erráticas o inseguras en hardware real.
- Sesgos de dominio: la aleatorización cubre masa, fricción, iluminación y posición en ±50%, pero no otros factores (oclusiones, objetos deformables, fondos no vistos).
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende de OpenPI π0.5 y Gemma; conviene verificar las licencias de los componentes base antes de producción.
- Sin datos de benchmarks frente a terceros ni evaluación en hardware real más allá de dos episodios (`ep_05`, `ep_22`).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YYYyanYYY/blueflow-vla-pi05-gemini-sim-only-v4
- Modelo hermano real+sim: https://huggingface.co/YYYyanYYY/blueflow-vla-pi05-gemini-real-v8
- Repositorio de entrenamiento y despliegue: https://github.com/BlueFlow-Project/blueflow-vla/tree/feat/pi05-grasp-deployment/deployment/real_sim_training
- OpenPI (framework base): no disponible en la información proporcionada
- Paper de π0.5: no disponible en la información proporcionada

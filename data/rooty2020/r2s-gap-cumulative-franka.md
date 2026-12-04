# rooty2020/r2s-gap-cumulative-franka

## Resumen

r2s-gap-cumulative-franka es una colección de políticas robóticas student derivadas de NVIDIA GR00T N1.5-3B, un modelo visión-lenguaje-acción (VLA) de 3.000 millones de parámetros. El autor, rooty2020, las publica como parte de un bucle real-to-sim-to-real: una única demostración teleoperada se convierte en un simulador, un programa teacher escrito por un LLM genera demostraciones en ese simulador y con ellas se entrena un estudiante VLA; cada ronda revisa el simulador y el teacher y continúa el entrenamiento del estudiante. El repositorio contiene, para cada brazo del experimento en tres tareas con brazo Franka (straw, banana_basket y chilgyo), el estudiante de la última ronda terminada en el momento de la subida (25 de noviembre de 2026).

El interés de esta ficha no reside en un modelo de lenguaje generalista, sino en un artefacto de investigación sobre aprendizaje robótico acumulativo: compara variantes de harness (con y sin gap ledger de 7 capas, con y sin continuación desde el estado del estudiante, con y sin peticiones de malla) frente a un control que solo añade pasos de entrenamiento sobre los datos de la ronda 0. Los pesos son fine-tunes de GR00T N1.5-3B, con 83,4 GB de repositorio repartidos en shards safetensors y artefactos de evaluación.

La relevancia es metodológica: ofrece checkpoints intermedios por ronda y por brazo, junto con los resultados por escena de un conjunto de evaluación held-out (set D) en un mundo proxy, lo que permite reproducir y auditar el efecto de cada decisión de diseño del bucle. No se trata de un modelo listo para producción ni de resultados en robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (visión-lenguaje-acción) basada en NVIDIA GR00T N1.5-3B; transformer multimodal con cabezas de acción, fine-tune |
| Parametros totales | 3.000 millones (modelo base GR00T N1.5-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente fp32/bf16 según el entrenamiento) |
| Idiomas soportados | no disponible (modelo orientado a instrucciones y acciones robóticas, no a texto general) |
| Licencia | gr00t-n1.5-base-model-terms (hereda los términos del modelo base NVIDIA GR00T N1.5-3B) |
| Formato de pesos | safetensors (dos shards + índice), más config.json, experiment_cfg/metadata.json, groot15_spec.json y trainer_state.json |

## Arquitectura y entrenamiento

El modelo es un fine-tune del VLA GR00T N1.5-3B de NVIDIA. La configuración de percepción y acción se describe en `model/groot15_spec.json`: tres vistas de cámara a resolución 180x320, estado y acción compuestos por 7 articulaciones más gripper, acciones articulares absolutas y horizonte de acción de 16 pasos. El entrenamiento se organiza por rondas: la ronda 0 parte del checkpoint `nvidia/GR00T-N1.5-3B` y entrena 30.000 pasos sobre las demostraciones de esa ronda (compartidas por todos los brazos de una tarea); cada ronda posterior añade 30.000 pasos partiendo del checkpoint de la ronda anterior del mismo brazo, con batch 64, learning rate 1e-4, 8 GPUs, parámetros en fp32 con autocast bf16. El fichero `student.json` de cada estudiante lista los ficheros de datos usados en su ronda.

La innovación metodológica es el bucle real-to-sim-to-real con "gap ledger" de 7 capas: se mide la brecha entre simulación y realidad, se busca en el simulador con una puerta de validación por resultado (outcome gate) y se ejecutan sondas de despliegue. Los brazos comparados son `ours` (harness anterior), `ours_gap_deploy` (harness actual), `ours_gap_deploy_state` (el teacher continúa desde el estado donde se detuvo el estudiante), `ours_gap_deploy_model` (añade peticiones de malla) y `ours_steps_only` (control sin nuevas demostraciones ni cambios de simulador, solo +30k pasos por ronda sobre los datos de la ronda 0). No se documentan detalles del dataset de entrenamiento más allá de las demostraciones generadas por el teacher en el simulador.

## Capacidades

- Control robótico de brazo Franka mediante políticas VLA: genera acciones articulares absolutas (7 joints + gripper) con horizonte de 16 pasos a partir de tres vistas de cámara y del estado.
- Ejecución de tareas de manipulación específicas: straw, banana_basket y chilgyo, cada una con su propio conjunto de estudiantes.
- Aprendizaje acumulativo por rondas: los checkpoints incorporan datos de rondas sucesivas generados por un teacher LLM en simulador.
- Evaluación reproducible: incluye resultados por escena en el conjunto held-out set D (96 escenas) en un mundo proxy.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo, visión general, audio ni modo de razonamiento; el alcance es exclusivamente robótico.

## Casos de uso

- Investigación en real-to-sim-to-real: usar los checkpoints por ronda para estudiar cómo evoluciona la política al revisar el simulador y el teacher, comparando brazos con y sin gap ledger.
- Reproducción de experimentos de aprendizaje acumulativo: el repositorio incluye `student.json` y `eval/set_D_proxy.json`, lo que permite replicar la comparación entre brazos y verificar el efecto de cada componente del harness.
- Estudio de la brecha sim-real: el protocolo sim2sim con mundo proxy y las sondas de despliegue sirven para cuantificar la transferencia antes de probar en robot físico.
- Desarrollo de harness de evaluación para VLA: el outcome gate y el gap ledger de 7 capas pueden reutilizarse como plantilla para evaluar políticas en otras tareas de manipulación.
- Benchmarking de fine-tunes de GR00T N1.5: comparar variantes de entrenamiento (state continuation, peticiones de malla, solo pasos) sobre las mismas tareas Franka.
- Docencia y divulgación: ilustrar un bucle completo de generación de datos sintéticos con teacher LLM y entrenamiento de estudiantes VLA con checkpoints intermedios auditables.

## Benchmarks y rendimiento

Resultados del conjunto held-out set D (96 escenas) evaluado en el mundo proxy, sim2sim, no en robot real. Una semilla por brazo; diferencias inferiores a unas 12 escenas entre brazos están dentro del ruido.

| Tarea | Brazo | Ronda | Pasos totales | Set D (proxy) |
|---|---|---|---|---|
| straw | ours | r4 | 150k | 23/96 |
| straw | ours_gap_deploy | r3 | 120k | 38/96 |
| straw | ours_gap_deploy_state | r4 | 150k | 45/96 |
| straw | ours_steps_only | r3 | 120k | 34/96 |
| banana_basket | ours | r3 | 120k | 92/96 |
| banana_basket | ours_gap_deploy | r3 | 120k | 93/96 |
| banana_basket | ours_gap_deploy_model | r3 | 120k | 94/96 |
| chilgyo | ours | r3 | 120k | 57/96 |
| chilgyo | ours_gap_deploy | r3 | 120k | 64/96 |
| chilgyo | ours_gap_deploy_state | r3 | 120k | 57/96 |
| chilgyo | ours_steps_only | r2 | 90k | 40/96 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo base tiene 3.000 millones de parámetros y el repositorio ocupa 83,4 GB, lo que incluye pesos y artefactos de evaluación.
- GPU recomendadas: el entrenamiento se realizó con 8 GPUs en fp32 con autocast bf16; para inferencia se requiere una GPU con memoria suficiente para un modelo de 3B más las tres vistas de cámara y el estado, aunque no se especifican modelos concretos.
- Cabe en GPU consumer: no confirmado; no se documentan requisitos mínimos ni configuraciones probadas en RTX 4090 u otras.
- Opciones de despliegue: no disponible; el repositorio no menciona vLLM, llama.cpp, Ollama ni TGI, y al ser un VLA robótico requeriría el stack de GR00T N1.5 y el entorno de simulación correspondiente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| r2s-gap-cumulative-franka | 3B (base GR00T N1.5-3B) | no disponible | Set D proxy: 23-94/96 según tarea y brazo | gr00t-n1.5-base-model-terms | Hugging Face, 0 descargas, 0 likes |
| nvidia/GR00T-N1.5-3B | 3B | no disponible | no disponible | términos GR00T N1.5 | Hugging Face (modelo base) |
| Otros fine-tunes de GR00T N1.5 | 3B | no disponible | no disponible | heredada del base | no disponible |

La comparativa se limita al modelo base y a otros fine-tunes del mismo; no se dispone de datos de benchmarks de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de set D son en el mundo proxy (sim2sim), no en robot real; el autor lo indica explícitamente.
- Una sola semilla por brazo: diferencias inferiores a unas 12 escenas entre brazos están dentro del ruido y no deben interpretarse como mejoras significativas.
- Solo se incluye el estudiante de la última ronda terminada en el momento de la subida; las rondas en curso no están disponibles.
- El repositorio no incluye estado del optimizador ni logs de tensorboard, lo que limita la reproducción exacta del entrenamiento.
- Licencia `gr00t-n1.5-base-model-terms`: el uso comercial y la redistribución están sujetos a los términos de NVIDIA GR00T N1.5-3B, que deben consultarse antes de cualquier despliegue.
- No se documentan sesgos, riesgo de alucinación ni limitaciones de idioma; al ser un modelo de control robótico, el riesgo relevante es de ejecución física incorrecta, no de generación de texto.
- El modelo está especializado en tres tareas Franka concretas; no se debe esperar generalización a otras tareas o morfologías sin reentrenamiento.
- 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso externo ni validación independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rooty2020/r2s-gap-cumulative-franka
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.5-3B
- Términos de licencia del modelo base: https://huggingface.co/nvidia/GR00T-N1.5-3B
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.

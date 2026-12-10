# YukiHSun/dqn-SpaceInvadersNoFrameskip-v4

## Resumen

DQN aplicado a SpaceInvadersNoFrameskip-v4 es un agente de aprendizaje por refuerzo profundo entrenado con la librería Stable Baselines3 y el framework RL Zoo, ambos mantenidos por el grupo DLR-RM. El modelo resuelve una tarea concreta de control desde píxeles: jugar al clásico Space Invaders de Atari con observaciones de imagen sin preprocesado de frameskip manual, aprendiendo una política que maximiza la recompensa acumulada del entorno.

Técnicamente no es un modelo de lenguaje ni un transformer generativo, sino una red convolucional (CnnPolicy) que aproxima la función Q de un agente Deep Q-Network. La entrada es una pila de 4 frames en escala de grises y la salida es un valor Q por cada una de las 6 acciones discretas del entorno. El entrenamiento se realizó durante 2 millones de pasos con 8 entornos paralelos, un buffer de repetición de 100.000 transiciones y una exploración epsilon-greedy que decae durante el 10% inicial del entrenamiento.

Su relevancia es fundamentalmente educativa y de referencia: sirve como ejemplo reproducible de un pipeline completo de RL con SB3, permite validar instalaciones de RL Zoo y constituye una línea base para comparar variantes de DQN (Double DQN, Dueling DQN, distribucional) sobre el mismo entorno. El autor reporta una recompensa media de 417,50 con desviación de 172,44, un resultado modesto que deja margen claro de mejora frente a agentes DQN mejor ajustados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Deep Q-Network (DQN) con CnnPolicy (CNN sobre pila de 4 frames) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL, no modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (agente de control, sin capacidad lingüística) |
| Licencia | no disponible |
| Formato de pesos | no disponible (artefacto de Stable Baselines3, típicamente .zip) |

## Arquitectura y entrenamiento

El agente sigue la formulación clásica de DQN: una red convolucional que procesa una observación de 4 frames apilados (84x84 en escala de grises tras el wrapper AtariWrapper) y emite un vector de valores Q para las 6 acciones del entorno. La actualización usa la pérdida de error de Bellman con una red objetivo actualizada cada 1.000 pasos (target_update_interval) y un buffer de repetición de 100.000 transiciones. El batch size es de 32, la tasa de aprendizaje de 1e-4 y se realizan 2 pasos de gradiente por cada paso de entorno (gradient_steps=2) con train_freq=1.

El entrenamiento se ejecutó con 8 entornos paralelos durante 2.000.000 de pasos totales, con 100.000 pasos de calentamiento (learning_starts) antes de empezar a optimizar y una fracción de exploración del 10% con epsilon final de 0,01. El preprocesado incluye el wrapper AtariWrapper de SB3 (recorte, escala de grises, frame skip y max-pooling de frames) y el apilado de 4 frames. No se aplicó normalización de observaciones (normalize=False) ni optimización de memoria (optimize_memory_usage=False). No se documenta uso de RLHF, DPO ni innovaciones adicionales como decodificación especulativa; es un DQN estándar sin Double DQN ni Dueling.

## Capacidades

- Control de política discreta sobre el entorno SpaceInvadersNoFrameskip-v4: selecciona entre 6 acciones (no hacer nada, disparar, derecha, izquierda, derecha+disparar, izquierda+disparar).
- Procesamiento de observaciones visuales: entrada de imágenes en escala de grises apiladas en 4 frames.
- Aprendizaje por refuerzo offline: los pesos entrenados pueden cargarse y evaluarse sin reentrenamiento.
- Integración con RL Zoo: carga desde el Hub, evaluación y generación de vídeo mediante `rl_zoo3.enjoy`.
- Reproducibilidad: hiperparámetros y entorno documentados permiten replicar el entrenamiento.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento extendido; no es un modelo de lenguaje.

## Casos de uso

- Línea base en investigación de RL: sirve como referencia DQN estándar para comparar contra variantes (Double DQN, Dueling, Rainbow, distribucional) sobre el mismo entorno y presupuesto de pasos.
- Validación de instalaciones de Stable Baselines3 y RL Zoo: cargar este agente y ejecutarlo confirma que el pipeline de dependencias, wrappers y renderizado funciona correctamente.
- Docencia y formación: ejemplo reproducible de un pipeline completo de RL (entrenamiento, subida al Hub, evaluación) para cursos de aprendizaje por refuerzo.
- Pruebas de integración en CI/CD: verificar que cambios en SB3 o en el wrapper Atari no rompen la carga ni la inferencia de agentes preentrenados.
- Evaluación de técnicas de exploración: comparar el efecto de distintas políticas epsilon-greedy o de recocido de exploración partiendo de este agente como punto de partida.
- Generación de demostraciones y vídeos: usar `rl_zoo3.enjoy` con render_mode rgb_array para producir clips del agente jugando, útil en materiales divulgativos.
- Benchmarking de hardware para RL: medir throughput de inferencia y de entrenamiento con un agente pequeño y bien definido antes de escalar a entornos más costosos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Modelo | Entorno | Métrica | Valor |
|---|---|---|---|
| DQN (YukiHSun) | SpaceInvadersNoFrameskip-v4 | mean_reward | 417,50 +/- 172,44 |

No se han publicado otros resultados de benchmarks en la información disponible. La desviación estándar elevada (172,44) indica una varianza considerable entre episodios, típica de agentes DQN con presupuesto de entrenamiento limitado (2M pasos).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB; la red convolucional es pequeña y procesa imágenes de 84x84 con 4 canales.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060 o superior ofrece margen amplio. Para entrenamiento, una RTX 4090 o A100 acelera los 2M pasos, pero el cuello de botella suele ser la simulación del entorno en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650, RTX 3050, RTX 4060, etc.) e incluso en CPU para inferencia.
- Opciones de despliegue: Stable Baselines3 (carga con `DQN.load`), RL Zoo (`rl_zoo3.load_from_hub` y `rl_zoo3.enjoy`), y exportación a ONNX o TorchScript si se requiere integración en producción.
- Latencia y throughput estimados: no disponibles de forma oficial; en la práctica, la inferencia por paso es del orden de milisegundos en GPU y de decenas de milisegundos en CPU, suficiente para tiempo real en el entorno.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Recompensa media | Pasos de entrenamiento | Licencia |
|---|---|---|---|---|---|
| DQN (YukiHSun) | DQN estándar | SpaceInvadersNoFrameskip-v4 | 417,50 +/- 172,44 | 2.000.000 | no disponible |
| DQN de referencia RL Zoo | DQN estándar | SpaceInvadersNoFrameskip-v4 | no disponible en esta ficha | no disponible | MIT (RL Zoo) |
| Double DQN / Dueling DQN (variantes) | DQN mejorado | SpaceInvadersNoFrameskip-v4 | no disponible | variable | MIT (SB3) |

No se dispone de cifras comparativas verificadas de otros agentes sobre este mismo entorno en la información proporcionada. Como referencia cualitativa, los agentes DQN publicados en la literatura original de DeepMind sobre Atari superan habitualmente las 500-600 puntos en Space Invaders con presupuestos de entrenamiento mayores (decenas de millones de frames), por lo que este agente se sitúa en un rango bajo-medio para el entorno.

## Limitaciones y advertencias

- Rendimiento modesto: la recompensa media de 417,50 con desviación de 172,44 indica alta varianza y margen claro de mejora; no es un agente competitivo frente a variantes modernas.
- Entrenamiento corto: 2M pasos es un presupuesto limitado para Atari; los resultados mejorarían con más pasos o con Double/Dueling DQN.
- Específico de un entorno: solo funciona en SpaceInvadersNoFrameskip-v4; no generaliza a otros juegos ni tareas.
- Sin capacidades lingüísticas ni de razonamiento simbólico: no debe evaluarse como modelo de lenguaje.
- Licencia no especificada: la ausencia de licencia explícita impide asumir permisos de uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Sesgos y alucinación: no aplican en el sentido habitual, pero el agente puede explotar comportamientos degenerados del entorno (por ejemplo, quedarse en una esquina disparando) si la política converge a un óptimo local.
- Dependencia de versiones: requiere versiones compatibles de Stable Baselines3, RL Zoo y Gymnasium; cambios de API pueden romper la carga.
- Resultados no verificados: la métrica del model-index está marcada como `verified: false`; no ha sido reproducida de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YukiHSun/dqn-SpaceInvadersNoFrameskip-v4
- Stable Baselines3: https://github.com/DLR-RM/stable-baselines3
- RL Zoo: https://github.com/DLR-RM/rl-baselines3-zoo
- SB3 Contrib: https://github.com/Stable-Baselines-Team/stable-baselines3-contrib
- SBX (SB3 + Jax): https://github.com/araffin/sbx

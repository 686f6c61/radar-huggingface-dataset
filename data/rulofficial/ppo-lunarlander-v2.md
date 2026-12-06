# RulOfficial/ppo-LunarLander-v2

## Resumen

`ppo-LunarLander-v2` es un agente de aprendizaje por refuerzo entrenado con el algoritmo Proximal Policy Optimization (PPO) de la librería Stable-Baselines3 para resolver el entorno `LunarLander-v2` de Gymnasium. No es un modelo de lenguaje: es una política neuronal que controla la nave del simulador de aterrizaje lunar, aprendiendo a posarse de forma estable sobre la plataforma objetivo. Lo publica el usuario RulOfficial en Hugging Face como parte de una asignación de un curso de deep reinforcement learning.

El agente emplea una política de tipo `MlpPolicy` (perceptrón multicapa) sobre el vector de observación de 8 dimensiones del entorno y se entrenó durante 1.001.472 pasos de interacción con el simulador. El resultado declarado es una recompensa media de 275,67 con desviación estándar de 20,74 sobre 10 episodios de evaluación, lo que arroja una puntuación de leaderboard de 254,93, por encima del umbral de certificación de 200 fijado por la asignación.

Su relevancia es fundamentalmente didáctica y de referencia: sirve como ejemplo reproducible de un pipeline completo de RL (entrenamiento, evaluación, publicación en el Hub y carga mediante `huggingface_sb3`) y como línea base para comparar variantes de PPO en entornos de control continuo con recompensa densa. No debe confundirse con un modelo generativo ni usarse fuera del entorno para el que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal MLP (política de actor-crítico) entrenada con PPO sobre observaciones vectoriales |
| Parametros totales | no disponible (no declarados; típicamente del orden de decenas de miles en `MlpPolicy` por defecto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL con observación de 8 dimensiones por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ZIP de Stable-Baselines3 (`ppo-LunarLander-v2.zip`) |

## Arquitectura y entrenamiento

El agente combina PPO (Proximal Policy Optimization) con una política `MlpPolicy` de Stable-Baselines3, que por defecto implementa dos redes separadas (actor y crítico) con dos capas ocultas de 64 unidades y activación tangente hiperbólica. La entrada es el vector de observación de 8 dimensiones de `LunarLander-v2` (posición, velocidad lineal y angular, ángulo, contacto con el suelo y estado de las patas) y la salida es una distribución categórica sobre las 4 acciones discretas del entorno (no hacer nada, encender motor principal, encender orientación izquierda, encender orientación derecha).

El entrenamiento se realizó durante 1.001.472 timesteps, sin que la model card detalle hiperparámetros de PPO (tasa de aprendizaje, `clip_range`, `n_steps`, `gae_lambda`, épocas por actualización, tamaño de lote) ni la composición del dataset de interacción (que en RL se genera en línea por el propio entorno). No se menciona uso de RLHF, DPO ni técnicas de decodificación especulativa, ya que no son aplicables a este tipo de modelo. La evaluación declarada se hizo sobre 10 episodios; la model card reconoce una discrepancia entre la evaluación del notebook (275,67 ± 20,74) y la evaluación remota almacenada por la librería (249,44 ± 50,76), conservando la primera como evidencia oficial.

## Capacidades

- Control de política discreta en el entorno `LunarLander-v2`: selecciona una de 4 acciones por paso a partir de la observación de 8 dimensiones.
- Aprendizaje de una política de aterrizaje estable con recompensa densa (penalizaciones por velocidad, ángulo, consumo de combustible y contacto con el suelo).
- Inferencia determinista o estocástica mediante `model.predict(obs, deterministic=True)`.
- Carga reproducible desde el Hub con `huggingface_sb3.load_from_hub` y `PPO.load`.
- Compatible con el ecosistema Stable-Baselines3 (evaluación con `evaluate_policy`, grabación de vídeo con `VecVideoRecorder`, etc.).
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento extendido: no es un modelo de lenguaje.
- No incluye visión, audio ni procesamiento de texto.

## Casos de uso

- Docencia y tutoriales de reinforcement learning: sirve como ejemplo completo y reproducible de un pipeline PPO con Stable-Baselines3, desde el entrenamiento hasta la publicación en el Hub y la carga posterior, útil en cursos y talleres.
- Línea base para comparativas de algoritmos: permite contrastar PPO con A2C, DQN o SAC sobre el mismo entorno y medir el efecto de hiperparámetros y número de timesteps en la recompensa media.
- Pruebas de integración de `huggingface_sb3`: valida el flujo de descarga, carga y predicción de checkpoints de RL alojados en Hugging Face en un pipeline de CI.
- Evaluación de robustez y varianza: con una desviación estándar declarada de 20,74 (y 50,76 en la evaluación remota), es útil para estudiar la estabilidad de la política bajo distintas semillas y condiciones iniciales del entorno.
- Generación de demostraciones y vídeos de replay: el propio repo incluye `replay.mp4`, y el agente puede usarse para producir visualizaciones de aterrizajes para materiales divulgativos.
- Punto de partida para *fine-tuning* o *curriculum learning*: el checkpoint puede reutilizarse como inicialización para variantes del entorno (por ejemplo, `LunarLanderContinuous-v2` o modificaciones de la recompensa) y estudiar la transferencia entre tareas.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Métrica | Valor |
|---|---|
| Tarea | reinforcement-learning |
| Entorno | LunarLander-v2 |
| Recompensa media (evaluación del notebook) | 275,67 |
| Desviación estándar | 20,74 |
| Puntuación leaderboard (`mean_reward - std_reward`) | 254,93 |
| Recompensa media (evaluación remota de la librería) | 249,44 |
| Desviación estándar (evaluación remota) | 50,76 |
| Puntuación remota | 198,68 |
| Umbral de certificación | 200 |
| Episodios de evaluación | 10 |
| Timesteps de entrenamiento | 1.001.472 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB; la red MLP es de tamaño muy reducido y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU sin penalización apreciable de latencia para inferencia paso a paso.
- Cabe en cualquier GPU consumer (GTX 1050, RTX 2060, RTX 4090, etc.) e incluso en entornos sin GPU.
- Opciones de despliegue: `stable-baselines3` con `PPO.load` (vía Python), carga desde el Hub con `huggingface_sb3`. No es compatible con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles de forma oficial; por la arquitectura MLP, la inferencia por paso es del orden de microsegundos a milisegundos en CPU, sin que se hayan publicado mediciones.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Recompensa media declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RulOfficial/ppo-LunarLander-v2 | PPO | LunarLander-v2 | 254,93 (leaderboard) | no disponible | Hugging Face |
| Agentes PPO de referencia de Stable-Baselines3 RL Zoo | PPO | LunarLander-v2 | no disponible en la información proporcionada | MIT (según la librería) | GitHub / RL Zoo |
| Agentes DQN o A2C sobre LunarLander-v2 | DQN / A2C | LunarLander-v2 | no disponible en la información proporcionada | MIT (según la librería) | Repositorios comunitarios |

No se dispone de datos de benchmarks comparables publicados en la información proporcionada para establecer una comparación cuantitativa fiable con alternativas concretas.

## Limitaciones y advertencias

- Especialización absoluta: la política solo funciona en `LunarLander-v2` con observaciones de 8 dimensiones y 4 acciones discretas; no generaliza a otros entornos ni a texto.
- Discrepancia en la evaluación: la model card reconoce dos evaluaciones distintas (254,93 frente a 198,68 de puntuación), y la remota queda por debajo del umbral de 200, lo que sugiere varianza alta y posible sobreajuste a la semilla de evaluación del notebook.
- Varianza elevada: la desviación estándar remota (50,76) es más del doble que la del notebook (20,74), lo que indica que el rendimiento puede fluctuar significativamente entre episodios.
- Resultados no verificados: el `model-index` marca `verified: false`; las cifras provienen del propio autor.
- Licencia no especificada: no se declara licencia, lo que impide asumir permisos de uso comercial o redistribución; conviene contactar con el autor antes de reutilizarlo en producción.
- Sin sesgos lingüísticos ni de alucinación en el sentido habitual, pero sí puede exhibir comportamientos subóptimos (aterrizajes inestables, consumo excesivo de combustible) fuera de la distribución de estados vista durante el entrenamiento.
- No apto para producción: se trata de un artefacto didáctico de una asignación, sin garantías de robustez, mantenimiento ni soporte.
- No se detallan hiperparámetros ni semillas de entrenamiento, lo que dificulta la reproducción exacta del resultado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RulOfficial/ppo-LunarLander-v2
- Stable-Baselines3 (librería): https://github.com/DLR-RM/stable-baselines3
- Documentación de PPO en Stable-Baselines3: https://stable-baselines3.readthedocs.io/en/master/modules/ppo.html
- `huggingface_sb3` (utilidad de carga): https://github.com/huggingface/huggingface_sb3
- Entorno LunarLander-v2 en Gymnasium: https://gymnasium.farama.org/environments/box2d/lunar_lander/
- Stable-Baselines3 RL Zoo (agentes de referencia): https://github.com/DLR-RM/rl-baselines3-zoo
- Evidencias del repo (relativas a la model card): `evidencia_entrenamiento.png`, `evidencia_unit1_passed.png`, `replay.mp4`, `ppo-LunarLander-v2.zip`, `train.py`, `push.py`

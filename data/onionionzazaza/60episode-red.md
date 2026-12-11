# onionionZazaza/60episode-red

## Resumen

El modelo `onionionZazaza/60episode-red` es una política de robótica entrenada con el método Action Chunking with Transformers (ACT), un algoritmo de aprendizaje por imitación presentado en el paper arXiv:2304.13705. Lo desarrolla el usuario onionionZazaza y se ha publicado a través de LeRobot, la librería de Hugging Face para robótica. ACT predice secuencias cortas de acciones (chunks) en lugar de pasos individuales, lo que reduce el error acumulado en tareas de manipulación y suele lograr tasas de éxito elevadas a partir de datos de teleoperación.

El modelo tiene 13.129.117 parámetros y se distribuye en formato safetensors con un tamaño de repositorio de aproximadamente 0,1 GB. Está pensado para controlar robots tipo SO-100 (el ejemplo de la model card usa `so100_follower`) y se ha entrenado sobre el dataset `onionionZazaza/60episode-red`, que por el nombre sugiere 60 episodios de demostración de una tarea concreta. La licencia es Apache 2.0.

Es relevante como ejemplo de política de imitación ligera y desplegable en hardware modesto, dentro del ecosistema LeRobot, que estandariza entrenamiento, evaluación y publicación de políticas robóticas. No obstante, se trata de un modelo muy específico de una tarea y un robot, con cero descargas y cero likes en el momento de la consulta, por lo que debe evaluarse como artefacto experimental más que como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer de política visomotora |
| Parametros totales | 13.129.117 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Dataset de entrenamiento | onionionZazaza/60episode-red |
| Tamano del repositorio | ~0,1 GB |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un codificador visual (típicamente ResNet) con un transformer que modela la secuencia de acciones. En lugar de predecir una única acción por paso, el modelo predice un chunk de acciones futuras, lo que aporta coherencia temporal y mitiga el problema de la acumulación de errores en políticas reactivas. La implementación corresponde a LeRobot, que envuelve el modelo en una política con normalización de observaciones y acciones y configuración de entrenamiento estandarizada.

El entrenamiento se realiza sobre teleoperación: el dataset `onionionZazaza/60episode-red` contiene las demostraciones (presumiblemente 60 episodios) y el modelo se ajusta por imitación supervisada, sin RLHF ni DPO. No se dispone de información sobre el número de tokens, la composición exacta del dataset, la resolución de las cámaras ni la configuración de hiperparámetros usada. La model card solo documenta los comandos de entrenamiento y evaluación con `lerobot.scripts.train` y `lerobot.record`.

## Capacidades

- Control robótico visomotor: genera comandos de acción a partir de observaciones de cámara y estado del robot.
- Predicción de chunks de acción, lo que mejora la estabilidad en tareas de manipulación de corta duración.
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Integración con el ecosistema LeRobot para entrenamiento, evaluación y registro de episodios.
- Compatible con robots SO-100 (según el ejemplo de evaluación de la model card).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del control robótico.

## Casos de uso

- Manipulación de objetos en laboratorio: la política puede ejecutar la tarea concreta para la que fue entrenada (aparentemente asociada a un objeto rojo, por el nombre del dataset) sobre un SO-100, usando las 60 demostraciones como base.
- Prototipado rápido de políticas con LeRobot: sirve como referencia para validar el pipeline de entrenamiento y evaluación antes de escalar a datasets mayores.
- Investigación en aprendizaje por imitación: útil para comparar ACT frente a otras políticas (Diffusion Policy, VQ-BeT) en la misma tarea y robot.
- Docencia y demostraciones: el tamaño reducido (13 M de parámetros, 0,1 GB) permite desplegarlo en estaciones de trabajo modestas para clases o talleres de robótica.
- Evaluación de robustez ante variaciones de iluminación o posición: al ser una política específica, permite medir la degradación fuera de la distribución de entrenamiento.
- Base para fine-tuning: puede servir como inicialización para tareas similares con más episodios o con un robot del mismo tipo.
- Reproducción de experimentos: los comandos de la model card permiten replicar el entrenamiento y la evaluación de forma directa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia en precisión original, dado el tamaño de 13,1 M de parámetros y el codificador visual asociado; el repositorio ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU con CUDA, incluidas GTX 1060 o superiores; para entrenamiento se recomienda al menos una RTX 3060 o superior.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer actuales.
- Opciones de despliegue: LeRobot (`lerobot.record` con `--policy.path`), con soporte de ejecución en CPU o CUDA según la configuración del script.
- Latencia y throughput: no disponibles; dependen del robot, la frecuencia de control y el hardware de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| onionionZazaza/60episode-red (ACT) | 13,1 M | no aplica | no disponible | Apache 2.0 | Hugging Face (LeRobot) |
| Diffusion Policy (LeRobot) | variable según configuración | no aplica | no disponible en esta ficha | MIT/Apache según implementación | Hugging Face (LeRobot) |
| VQ-BeT (LeRobot) | variable según configuración | no aplica | no disponible en esta ficha | según implementación | Hugging Face (LeRobot) |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a categoría, licencia y disponibilidad.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una tarea y un robot concretos; no generaliza a otras tareas sin reentrenamiento.
- Sin datos de evaluación publicados: no hay tasas de éxito ni métricas que respalden su funcionamiento.
- Sesgos de los datos de teleoperación: hereda las condiciones de iluminación, posiciones de cámara y estilo de demostración del dataset, y fallará fuera de esa distribución.
- Riesgo de alucinación en sentido figurado: puede generar acciones plausibles pero incorrectas cuando la observación se aleja de lo visto en entrenamiento.
- Sin soporte multilingüe ni de texto: no es un modelo de lenguaje y no debe usarse como tal.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Cero descargas y cero likes: artefacto sin validación por la comunidad; tratar como experimental.
- Fecha de creación futura en los metadatos (2026-12-11): conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/onionionZazaza/60episode-red
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
- Dataset de entrenamiento: https://huggingface.co/datasets/onionionZazaza/60episode-red

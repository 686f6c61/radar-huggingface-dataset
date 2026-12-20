# vasquez-66/act-cup-stacking-v2

## Resumen

`vasquez-66/act-cup-stacking-v2` es una política de robótica entrenada con el método Action Chunking with Transformers (ACT), un enfoque de aprendizaje por imitación que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales. El modelo se ha entrenado sobre el conjunto de datos `faikur/cup-stacking-v2.1`, orientado a la tarea de apilar vasos, y se ha publicado en el Hub de Hugging Face mediante la librería LeRobot.

Con 51.673.736 parámetros y un tamaño de repositorio de 0,2 GB, se trata de una política compacta de tipo transformer diseñada para control robótico en tiempo real, no para generación de texto. Su relevancia radica en que ejemplifica el flujo completo de LeRobot para entrenar y desplegar políticas de imitación en robots tipo SO-100, con pesos en formato safetensors y licencia Apache 2.0.

El modelo no es un modelo de lenguaje: no procesa ni genera texto, no tiene ventana de contexto lingüístico y no soporta idiomas. Es una política de acción condicionada por observaciones (imágenes y estado del robot) que produce comandos motores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action Chunking with Transformers (ACT), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política condicionada por observaciones, no por texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705. La política combina un codificador visual tipo ResNet con un transformer que fusiona las características de la imagen con el estado propioceptivo del robot y genera un chunk de acciones futuras (típicamente decenas de pasos) en una sola pasada. Predecir chunks en lugar de acciones individuales reduce el error de composición acumulado y mejora la estabilidad del control.

El entrenamiento se realiza a partir de datos de teleoperación del dataset `faikur/cup-stacking-v2.1`, que contiene episodios de la tarea de apilar vasos. El pipeline de entrenamiento es el estándar de LeRobot (`lerobot-train --policy.type=act`), con checkpoints guardados en disco y registro opcional en Weights & Biases. No se dispone de información sobre el número de episodios, la composición exacta del dataset, el número de épocas ni si se aplicó algún tipo de aumento de datos o regularización adicional.

## Capacidades

- Control robótico por imitación: genera comandos de acción para el robot a partir de observaciones visuales y del estado del robot.
- Predicción de action chunks: produce secuencias cortas de acciones en una sola inferencia, lo que reduce el error acumulado.
- Ejecución en robots tipo SO-100: el flujo de evaluación documentado emplea `lerobot-record` con `--robot.type=so100_follower`.
- Integración con el ecosistema LeRobot: entrenamiento, evaluación y registro de episodios mediante la CLI de LeRobot.
- No soporta generación de texto, razonamiento lingüístico, código, matemáticas, visión general, tool calling, agentes conversacionales ni capacidades multilingües.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Apilado de vasos en entorno de laboratorio: el modelo ejecuta la tarea para la que fue entrenado sobre el robot SO-100, reproduciendo la política aprendida de los episodios de teleoperación del dataset `faikur/cup-stacking-v2.1`.
- Evaluación de políticas de imitación: sirve como checkpoint de referencia para comparar el rendimiento de ACT frente a otras políticas de LeRobot (por ejemplo, Diffusion Policy) en la misma tarea.
- Reproducción de experimentos: permite reproducir el pipeline de entrenamiento y evaluación de LeRobot con un caso concreto y un dataset público.
- Base para fine-tuning: al ser una política compacta (51,7 M de parámetros) y con licencia Apache 2.0, puede reentrenarse con datos propios de tareas similares de manipulación.
- Integración en pipelines de robótica educativa: adecuado para demostraciones de aprendizaje por imitación en cursos y talleres con robots de bajo coste.
- Validación de infraestructura de despliegue: útil para probar el flujo `lerobot-record` con `--policy.path` apuntando a un checkpoint del Hub antes de desplegar políticas más grandes.
- Benchmark interno de latencia: al ser un modelo pequeño, permite medir el coste de inferencia en GPU consumer para políticas ACT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de evaluación ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 M de parámetros en safetensors (0,2 GB de repositorio), la huella en memoria es reducida y cabe holgadamente en GPU consumer.
- GPU recomendadas: no disponible; el flujo de entrenamiento documentado usa `--policy.device=cuda`, por lo que se espera una GPU NVIDIA con CUDA.
- Cabe en GPU consumer: sí, por el tamaño del modelo (51,7 M de parámetros); no se especifican modelos concretos.
- Opciones de despliegue: LeRobot (`lerobot-train` para entrenamiento y `lerobot-record` para inferencia/evaluación). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vasquez-66/act-cup-stacking-v2 | 51.673.736 | no aplica | no disponible | apache-2.0 | Hugging Face Hub |
| Otras políticas ACT de LeRobot | no disponible | no aplica | no disponible | no disponible | Hugging Face Hub |
| Diffusion Policy (LeRobot) | no disponible | no aplica | no disponible | no disponible | Hugging Face Hub |

No se dispone de datos comparativos publicados en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El modelo está entrenado específicamente para la tarea de apilar vasos del dataset `faikur/cup-stacking-v2.1`; no generaliza a otras tareas sin reentrenamiento.
- No es un modelo de lenguaje: no procesa texto, no tiene contexto lingüístico y no soporta idiomas.
- No se han publicado métricas de éxito ni benchmarks, por lo que el rendimiento real en el robot no está verificado en la información disponible.
- No se documentan sesgos, pero al ser una política de imitación hereda los sesgos y la distribución de los datos de teleoperación utilizados.
- Riesgo de fallo fuera de la distribución de observaciones del dataset de entrenamiento (iluminación, posiciones de los vasos, fondo, etc.).
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; no se especifican restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se documentan requisitos de versión de LeRobot ni compatibilidad con versiones concretas del firmware del robot SO-100.

## Enlaces

- Hugging Face: https://huggingface.co/vasquez-66/act-cup-stacking-v2
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Dataset: https://huggingface.co/datasets/faikur/cup-stacking-v2.1

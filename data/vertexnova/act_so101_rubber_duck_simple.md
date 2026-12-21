# vertexnova/act_so101_rubber_duck_simple

## Resumen

`vertexnova/act_so101_rubber_duck_simple` es una política de robótica entrenada mediante aprendizaje por imitación con el método Action Chunking with Transformers (ACT), publicado en el paper arXiv:2304.13705. En lugar de predecir una acción individual por paso, el modelo predice fragmentos cortos de acciones (action chunks), lo que reduce el error de acumulación y suele mejorar las tasas de éxito en tareas de manipulación real. Lo publica el usuario `vertexnova` en Hugging Face usando la librería LeRobot.

El modelo está especializado en una única tarea: coger un pato de goma y colocarlo en un objetivo ("Pick up the rubber duck and place it in the target."). Se entrenó con 80 episodios y 30.811 fotogramas a 30 FPS grabados con un robot `so_follower` y dos cámaras (`wrist` y `top`). Es relevante como ejemplo reproducible de un pipeline completo de imitación en LeRobot, desde la recogida de datos hasta el despliegue en hardware real.

El checkpoint tiene 51.668.614 parámetros y ocupa 0,2 GB en el repositorio. No es un modelo de lenguaje: consume estado del robot e imágenes y produce comandos de acción de 6 dimensiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con action chunking (ACT) |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada fija por observación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que combina un codificador visual con un transformer que predice secuencias de acciones de longitud fija en lugar de pasos individuales. La entrada del modelo son las observaciones del robot: el estado articular `observation.state` con forma `(6,)` y dos imágenes RGB de 480x640 píxeles procedentes de las cámaras `wrist` y `top`. La salida es un vector de acción de forma `(6,)` por paso.

El entrenamiento se realizó con LeRobot 0.7.2 sobre el dataset `vertexnova/so101_rubber_duck_simple`, compuesto por 80 episodios y 30.811 fotogramas a 30 FPS de la tarea de recoger y colocar el pato de goma. La configuración registrada es de 19.260 pasos de entrenamiento, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documenta en la model card si hubo aumentos de datos, regularización específica u otras innovaciones técnicas más allá del propio mecanismo de action chunking.

## Capacidades

- Control robótico por imitación para una tarea concreta de manipulación (pick-and-place de un pato de goma).
- Predicción de fragmentos de acción (action chunks) a partir de observaciones multimodales: estado articular e imágenes de dos cámaras.
- Fusión de información visual de cámara de muñeca y cámara cenital para localizar el objeto y el objetivo.
- Generación de comandos de acción de 6 dimensiones compatibles con el robot `so_follower`.
- Integración con el ecosistema LeRobot para entrenamiento, evaluación y despliegue (`lerobot-rollout`, `lerobot-train`).
- No dispone de capacidades de lenguaje, razonamiento simbólico, tool calling ni agentes multi-paso.

## Casos de uso

- Automatización de una celda pick-and-place de laboratorio: el modelo ejecuta la tarea de recoger el pato y depositarlo en el objetivo sobre un robot `so_follower`, usando las dos cámaras como entrada y emitiendo acciones a 30 FPS. Es adecuado porque está entrenado exactamente para esa tarea y ese robot.
- Banco de pruebas para validar el pipeline de LeRobot: sirve como política de referencia para comprobar la instalación, la calibración de cámaras y el flujo `lerobot-rollout` antes de entrenar políticas propias.
- Punto de partida para fine-tuning con datos adicionales: al estar en formato safetensors y con la configuración de entrenamiento documentada, se puede reentrenar con más episodios o variaciones de la tarea usando `lerobot-train --policy.type=act`.
- Investigación en aprendizaje por imitación: permite reproducir el método ACT con un dataset pequeño (80 episodios) y comparar curvas de entrenamiento o hiperparámetros frente a otras políticas.
- Demostraciones educativas de robótica: el repositorio incluye los comandos exactos de despliegue, lo que facilita usarlo en talleres o cursos para mostrar un ciclo completo de imitación.
- Evaluación de robustez ante cambios de iluminación o posiciones: aunque no hay resultados publicados, el modelo puede emplearse como base para medir la degradación de la política al variar el entorno, comparando con el dataset original.
- Integración en un sistema mayor de automatización: las acciones de 6 dimensiones pueden enviarse a un controlador de robot para tareas de clasificación simple en cinta o mesa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que todavía no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 0,2 GB en disco y tiene 51,7 M de parámetros; en fp32 serían aproximadamente 0,2 GB de pesos, más el coste de las dos imágenes de entrada (3x480x640 cada una) y las activaciones del transformer. En la práctica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; se puede ejecutar en RTX 3060, RTX 4090, A100 o H100 sin problemas. El cuello de botella real es la latencia de las cámaras y del robot, no la GPU.
- Cabe en GPU consumer: sí, en modelos como RTX 3050, RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=vertexnova/act_so101_rubber_duck_simple`), y entrenamiento con `lerobot-train`. No se documentan exportaciones a ONNX, TensorRT ni otros runtimes.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El control se ejecuta a 30 FPS según la tasa del dataset, pero no se publican medidas de latencia por paso.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia cualitativa, dentro del ecosistema LeRobot existen otras políticas de imitación como Diffusion Policy o TDMPC, pero no se han encontrado métricas comparativas publicadas para este checkpoint concreto.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vertexnova/act_so101_rubber_duck_simple | 51,7 M | no aplica | sin evaluación publicada | no disponible | Hugging Face |
| Otras políticas ACT en LeRobot | no disponible | no aplica | no disponible | variable | Hugging Face |
| Diffusion Policy (referencia) | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Especialización extrema: el modelo solo está entrenado para la tarea "Pick up the rubber duck and place it in the target." y el robot `so_follower`; no generaliza a otras tareas ni a otros robots sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que no se puede garantizar su rendimiento en producción.
- Dependencia de la configuración de cámaras: las claves de observación (`wrist`, `top`) y las resoluciones (480x640) deben coincidir exactamente con las usadas en el entrenamiento; cualquier cambio de montaje o resolución puede degradar el comportamiento.
- Dataset pequeño: 80 episodios y 30.811 fotogramas son una base limitada, lo que aumenta el riesgo de sobreajuste a posiciones, iluminación y condiciones concretas de la recogida de datos.
- Licencia no especificada: la model card marca la licencia como "More Information Needed", por lo que no se puede asumir uso comercial sin consultar al autor.
- Sin soporte multilingüe ni de lenguaje: no es un modelo de texto y no debe evaluarse con benchmarks de NLP.
- Riesgo de alucinación en el sentido de acciones incorrectas: como toda política de imitación, puede producir comandos fuera de la distribución entrenada ante entradas anómalas; se recomienda supervisión y límites de seguridad en el robot.
- Dependencia de la versión de LeRobot: el entrenamiento se hizo con LeRobot 0.7.2; versiones distintas pueden requerir ajustes en el formato de configuración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vertexnova/act_so101_rubber_duck_simple
- Dataset de entrenamiento: https://huggingface.co/datasets/vertexnova/so101_rubber_duck_simple
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=vertexnova/so101_rubber_duck_simple
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference

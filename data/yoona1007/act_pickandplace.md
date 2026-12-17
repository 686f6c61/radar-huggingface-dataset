# yoona1007/act_pickandplace

## Resumen

`yoona1007/act_pickandplace` es una política de imitación para robótica basada en ACT (Action Chunking with Transformers), el método presentado en el paper arXiv:2304.13705. El modelo ha sido entrenado y publicado en el Hub mediante LeRobot, la librería de Hugging Face para aprendizaje automático en robótica del mundo real. Su tarea concreta es "pick a thing and place it into the box": recoger un objeto y colocarlo dentro de una caja, usando observaciones de estado del robot y dos cámaras (frontal y de muñeca).

El modelo cuenta con 51.674.761 parámetros y un tamaño de repositorio de 0,2 GB. No es un modelo de lenguaje: es un transformer de política visomotora que consume observaciones de estado de 9 dimensiones y dos imágenes RGB de 3x480x640, y produce acciones de 9 dimensiones. Su relevancia radica en que ejemplifica el flujo completo de entrenamiento y despliegue de políticas robóticas con LeRobot, desde la recogida de datos teleoperados hasta la ejecución en un robot `lekiwi_client`.

La información disponible es la de la model card del autor; no se han publicado resultados de evaluación en robot real ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.674.761 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política visomotora, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales. La política combina un codificador visual con un transformer que modela la secuencia de observaciones y acciones; el chunking reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. El modelo consume `observation.state` (shape `(9,)`) y dos imágenes `observation.images.front` y `observation.images.wrist` (shape `(3, 480, 640)`), y produce `action` (shape `(9,)`).

El entrenamiento se realizó con LeRobot 0.6.0 sobre el dataset `yoona1007/box_box`, compuesto por 40 episodios y 14.456 frames a 30 FPS de la tarea "pick a thing and place it into the box". La configuración de entrenamiento fue: 50.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se indica en la información disponible si hubo aumento de datos, RLHF/DPO u otras técnicas adicionales; al tratarse de aprendizaje por imitación supervisado, no aplica RLHF.

## Capacidades

- Predicción de acciones robóticas de 9 dimensiones a partir de estado y dos vistas de cámara.
- Aprendizaje por imitación a partir de datos teleoperados (40 episodios, 14.456 frames).
- Action chunking: predice fragmentos de acción en lugar de pasos individuales, lo que reduce el error acumulado.
- Integración nativa con LeRobot para entrenamiento, rollout y despliegue en robots `lekiwi_client`.
- Consumo de dos cámaras simultáneas (`front` y `wrist`) a 480x640 y 30 FPS.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, multilingüismo, visión general, audio ni modo de pensamiento.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la tarea "pick a thing and place it into the box" sobre un robot `lekiwi_client` usando las cámaras frontal y de muñeca, adecuado porque fue entrenado específicamente para esa tarea y esa configuración de robot.
- Prototipado rápido de políticas robóticas con LeRobot: sirve como ejemplo reproducible del flujo `lerobot-rollout` y `lerobot-train` para equipos que quieren validar su pipeline de imitación antes de entrenar con sus propios datos.
- Base para fine-tuning en tareas de manipulación similares: al estar entrenado con 40 episodios y 14.456 frames, puede reentrenarse con un dataset propio de pick-and-place para adaptar la política a nuevos objetos o posiciones.
- Evaluación de infraestructura de inferencia robótica: permite medir latencia y throughput de una política ACT de 51,7 M de parámetros en un robot real o en simulación antes de escalar a modelos mayores.
- Docencia y formación en aprendizaje por imitación: el repositorio incluye comandos completos de rollout y entrenamiento, lo que lo hace útil para demostrar el ciclo teleoperación-datos-entrenamiento-despliegue.
- Integración en pipelines de robótica con LeRobot: el modelo se carga con `--policy.path=yoona1007/act_pickandplace` y puede combinarse con estrategias de rollout base para ejecuciones de duración configurable (por ejemplo, 60 segundos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito en robot real, ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 51,7 M de parámetros en safetensors (repo de 0,2 GB), la huella de pesos es pequeña, pero no se especifica el consumo real de memoria en GPU.
- GPU recomendadas: no disponible. El comando de entrenamiento de la model card usa `--policy.device=cuda`, lo que indica soporte para GPU NVIDIA, pero no se detallan modelos concretos.
- Cabe en GPU consumer: no disponible; no se confirma ni se descarta.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base` y `--policy.path=yoona1007/act_pickandplace`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible. La model card no reporta cifras de latencia ni de frecuencia de control efectiva.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos comparables de la misma categoría (políticas ACT para pick-and-place) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No hay resultados de evaluación en robot real: la model card declara que no se han proporcionado resultados, por lo que la tasa de éxito de la tarea es desconocida.
- Entrenamiento con datos limitados: 40 episodios y 14.456 frames de una única tarea ("pick a thing and place it into the box"); la generalización a nuevos objetos, posiciones, iluminación o distracciones no está verificada.
- Dependencia de la configuración de hardware: el modelo está asociado a un robot `lekiwi_client` y a dos cámaras (`front`, `wrist`) con shapes concretos; los nombres de cámara deben coincidir con las claves de observación del entrenamiento.
- Sin capacidades de lenguaje: no es un modelo de texto ni multimodal general; no debe usarse para tareas fuera de la política robótica.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios; no se indican restricciones adicionales.
- Sesgos conocidos: no disponible; no se documentan sesgos específicos.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo equivalente es la ejecución de acciones incorrectas fuera de la distribución de entrenamiento.
- Caveat de producción: al no haber evaluación publicada, cualquier despliegue en producción debería ir precedido de una evaluación propia en el robot y entorno objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yoona1007/act_pickandplace
- Dataset de entrenamiento: https://huggingface.co/datasets/yoona1007/box_box
- Visualización del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=yoona1007/box_box
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference

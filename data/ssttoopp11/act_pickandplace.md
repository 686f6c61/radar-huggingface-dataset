# ssttoopp11/act_pickandplace

## Resumen

`act_pickandplace` es una política de imitación para robótica entrenada con el método Action Chunking with Transformers (ACT), publicado en arXiv:2304.13705. El modelo lo ha subido el usuario `ssttoopp11` a Hugging Face utilizando la librería LeRobot de Hugging Face, y está especializado en una única tarea: coger un dado rojo y depositarlo en una caja ("Pick the red dice and place it in the box"). No es un modelo de lenguaje, sino un controlador visomotor que consume el estado articular del robot y dos cámaras (frontal y de muñeca) para predecir comandos de acción.

El modelo tiene 51.674.761 parámetros (unos 51,7 millones) y un tamaño de repositorio de 0,2 GB en formato safetensors. Se entrenó durante 50.000 pasos con un batch de 8 sobre un dataset de 45 episodios y 14.617 fotogramas a 30 FPS, grabados con un robot de tipo `lekiwi_client`. Su relevancia es la de un ejemplo reproducible de aprendizaje por imitación en robótica real con LeRobot: una política pequeña, entrenable en una GPU de consumo, que ilustra el flujo completo de grabación de datos, entrenamiento y despliegue sobre hardware físico.

La licencia es Apache 2.0, lo que permite uso comercial y modificación, aunque el alcance práctico del modelo está limitado a la tarea y al robot concretos con los que se entrenó.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): transformer con codificador visual y decodificador de acciones que predice chunks de acciones |
| Parametros totales | 51.674.761 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la "ventana" es el horizonte de chunking de acciones, no especificado en la información disponible) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no aplica (modelo de robótica; no procesa lenguaje natural como entrada) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice trozos cortos de acciones (action chunks) en lugar de un único paso, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. La política consume como entradas `observation.state` (vector de 9 dimensiones), `observation.images.front` y `observation.images.wrist` (ambas imágenes RGB de 3×480×640) y produce una acción de 9 dimensiones. El entrenamiento se realizó con LeRobot 0.6.0, optimizador AdamW, learning rate 1e-5, batch size 8, semilla 1000 y 50.000 pasos.

El dataset de entrenamiento es `ssttoopp11/pick_and_place`, con 45 episodios, 14.617 fotogramas a 30 FPS y una única tarea: "Pick the red dice and place it in the box". No se documenta en la información disponible el número de tokens de entrenamiento (no aplica), la composición del dataset más allá de los episodios indicados, ni si se aplicó RLHF o DPO (no procede en aprendizaje por imitación). Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Control visomotor para manipulación robótica: predice acciones de 9 dimensiones a partir del estado articular y dos vistas de cámara.
- Aprendizaje por imitación a partir de datos de teleoperación.
- Predicción de chunks de acciones, lo que aporta estabilidad frente a la predicción paso a paso.
- Ejecución de una tarea concreta de pick-and-place: coger un dado rojo y colocarlo en una caja.
- Integración con el ecosistema LeRobot para entrenamiento, evaluación y despliegue.
- No soporta tool calling, function calling ni agentes multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (thinking) ni de entrada de audio.

## Casos de uso

- Automatización de una celda de pick-and-place: el modelo ejecuta la tarea "Pick the red dice and place it in the box" sobre un robot `lekiwi_client` con cámara frontal y de muñeca, replicando la política entrenada en 45 episodios de teleoperación.
- Prototipado de aprendizaje por imitación con LeRobot: sirve como ejemplo reproducible para validar el flujo `lerobot-train` y `lerobot-rollout` antes de escalar a tareas propias.
- Investigación en manipulación robótica: permite estudiar el comportamiento de ACT con dos vistas de cámara y un espacio de acción de 9 dimensiones en un entorno controlado.
- Docencia y formación en robótica: el modelo y su dataset asociado (45 episodios, 14.617 fotogramas) son un caso de estudio completo de un pipeline de imitación de principio a fin.
- Benchmark interno de hardware: al tener 51,7 millones de parámetros y un repo de 0,2 GB, permite medir latencia y throughput de inferencia en GPU de consumo antes de invertir en modelos mayores.
- Base para fine-tuning en tareas similares: partiendo de esta política y de datos propios de pick-and-place, se puede reentrenar con `lerobot-train` cambiando el dataset y el tipo de política.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política ("No evaluation results have been provided for this policy yet").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 millones de parámetros en safetensors (0,2 GB de repo), la huella en memoria es reducida y cabe holgadamente en GPU de consumo.
- GPU recomendadas: no se especifican en la información disponible; el entrenamiento se realizó con `--policy.device=cuda`, por lo que se asume una GPU NVIDIA.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (51,7 M de parámetros); no se detalla el modelo concreto de GPU utilizado.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución sobre robot, `lerobot-train` para entrenamiento). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados de benchmarks ni comparaciones con otras políticas de robótica (por ejemplo, otras políticas ACT o Diffusion Policy de LeRobot), por lo que no es posible establecer una comparativa cuantitativa rigurosa.

## Limitaciones y advertencias

- El modelo está entrenado para una única tarea ("Pick the red dice and place it in the box") y un robot concreto (`lekiwi_client`); no generaliza a otras tareas ni a otros robots sin reentrenamiento.
- No hay resultados de evaluación publicados, por lo que se desconoce la tasa de éxito real en el robot.
- Depende de la correspondencia exacta de las claves de observación (`observation.state`, `observation.images.front`, `observation.images.wrist`) y de las resoluciones 480×640 a 30 FPS; un cambio de cámaras o de calibración puede degradar el rendimiento.
- El dataset de entrenamiento es pequeño (45 episodios, 14.617 fotogramas), lo que limita la robustez frente a variaciones de iluminación, posiciones de objetos o distractores.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de acciones erróneas o inseguras en el robot; se recomienda supervisión y límites de seguridad en el entorno físico.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación; no obstante, el alcance práctico del modelo está acotado a la tarea entrenada.
- Caveat para producción: al no haber evaluación publicada ni datos de latencia, no se recomienda su uso en producción sin una validación previa en el robot objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ssttoopp11/act_pickandplace
- Dataset de entrenamiento: https://huggingface.co/datasets/ssttoopp11/pick_and_place
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ssttoopp11/pick_and_place
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference

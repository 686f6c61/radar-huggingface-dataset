# WY1007/smolvla_so101_red_cube

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Hugging Face para robótica, presentado en el artículo arXiv:2506.01844. Este repositorio concreto, `WY1007/smolvla_so101_red_cube`, es un fine-tuning del modelo base `lerobot/smolvla_base` realizado por un usuario independiente para una tarea específica de manipulación robótica: coger y colocar un cubo rojo con un robot SO-101 (variante `so_follower`). El modelo consume el estado de las articulaciones y tres cámaras (superior y muñeca) y produce acciones de 6 dimensiones.

El modelo resuelve el problema de control robótico mediante imitación: a partir de 60 episodios teleoperados (23.864 fotogramas a 30 FPS), aprende una política que mapea observaciones visuales y propioceptivas a comandos motores. Su relevancia radica en que demuestra que un VLA de ~450 millones de parámetros puede entrenarse y desplegarse en hardware de consumo, siguiendo el enfoque de SmolVLA de reducir costes computacionales frente a VLA de mayor tamaño.

Es un artefacto de investigación de nicho: un fine-tuning de una sola tarea, con cero descargas y sin resultados de evaluación publicados. No es un modelo de propósito general, sino una política robótica especializada lista para ejecutarse con LeRobot sobre el robot SO-101.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) compacta, basada en SmolVLA |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de política robótica, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; LeRobot no documenta cuantizaciones para este repo) |
| Idiomas soportados | no disponible (la tarea se especifica en inglés: "Pick up and place the red cube") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura VLA compacta que combina un codificador visual, un modelo de lenguaje y un decodificador de acciones para producir comandos motores a partir de observaciones multimodales. En este caso, la política recibe `observation.state` con forma `(6,)` y tres flujos visuales de `(3, 256, 256)` etiquetados como `camera1`, `camera2` y `camera3` (cámaras superior y de muñeca según la model card), y emite una acción de `(6,)`. El modelo base es `lerobot/smolvla_base`, fine-tuneado con la librería LeRobot 0.7.1.

El entrenamiento se realizó por imitación supervisada sobre el dataset `WY1007/so101_cube_red_v1_20261210_132957` (60 episodios, 23.864 fotogramas a 30 FPS) durante 20.000 pasos, con batch size 2, optimizador AdamW, learning rate 1e-4 y semilla 1000. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación; es un entrenamiento de comportamiento clonado puro sobre una única tarea. No se dispone de información sobre la composición exacta del dataset de preentrenamiento del modelo base.

## Capacidades

- Control robótico de manipulación: genera acciones de 6 grados de libertad para el robot SO-101 (`so_follower`).
- Percepción multimodal: procesa estado propioceptivo de 6 dimensiones y tres cámaras RGB a 256x256.
- Ejecución de una tarea concreta: "Pick up and place the red cube" (coger y colocar el cubo rojo).
- Integración con LeRobot: ejecutable mediante `lerobot-rollout` y reentrenable con `lerobot-train`.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento textual ni capacidades multilingües: es una política de imitación, no un modelo generativo de lenguaje.
- No dispone de modo thinking, visión general, audio ni otras capacidades más allá del control motor.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la tarea de coger y colocar un cubo rojo sobre un SO-101, útil como banco de pruebas para experimentos de imitación robótica con hardware de bajo coste.
- Investigación en aprendizaje por imitación: sirve como referencia de fine-tuning de SmolVLA con 60 episodios, permitiendo reproducir el pipeline completo de LeRobot y comparar hiperparámetros.
- Prototipado de políticas VLA en hardware de consumo: al tener ~450 M de parámetros, puede desplegarse en una estación de trabajo con GPU consumer para validar flujos de teleoperación y rollout.
- Docencia y formación en robótica: ejemplo didáctico de cómo grabar un dataset, entrenar una política y ejecutarla con `lerobot-rollout` sobre un robot SO-101.
- Base para fine-tuning en tareas similares: punto de partida para adaptar la política a otros objetos o posiciones mediante nuevos datasets, reutilizando los pesos entrenados.
- Evaluación de robustez visual: al usar tres cámaras, permite estudiar cómo afectan cambios de iluminación, oclusión o posición de cámara al éxito de la tarea en un montaje controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de éxito, número de ensayos ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 M de parámetros en safetensors (fp32), los pesos ocupan aproximadamente 1,8 GB, y en fp16 unos 0,9 GB, a lo que hay que sumar el coste de los tres flujos de imagen a 256x256.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en GPUs consumer tipo RTX 3060/4060/4090; el modelo base SmolVLA se describe como desplegable en hardware de consumo.
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño del modelo y el diseño de SmolVLA orientado a hardware asequible.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia, `lerobot-train` para entrenamiento). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. La captura de datos se realizó a 30 FPS, pero no se publica la latencia de inferencia en el robot.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WY1007/smolvla_so101_red_cube | 450.046.176 | no disponible | Pick-and-place cubo rojo en SO-101 | Apache 2.0 | Hugging Face (0 descargas) |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | VLA base para fine-tuning | no disponible en la informacion | Hugging Face (modelo base) |
| Otras políticas VLA de gran tamano (p. ej. familias tipo OpenVLA) | no disponible en la informacion | no disponible | Manipulación robótica general | no disponible en la informacion | no disponible |

La comparación cuantitativa con alternativas no es posible con la información disponible: no hay benchmarks publicados para este fine-tuning ni datos de rendimiento del modelo base en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: entrenado solo para "Pick up and place the red cube"; no generaliza a otras tareas, objetos o entornos sin reentrenamiento.
- Sin evaluación: no hay tasas de éxito publicadas, por lo que se desconoce su fiabilidad real en el robot.
- Dataset pequeño: 60 episodios y 23.864 fotogramas son una base limitada; probable sobreajuste a posiciones, iluminación y montaje concretos del autor.
- Dependencia del hardware: requiere un robot SO-101 (`so_follower`) y cámaras con los nombres e índices exactos usados en el entrenamiento (`camera1`, `camera2`, `camera3`); cualquier cambio de montaje puede degradar el rendimiento.
- Sesgos: no documentados, pero al ser un modelo de imitación hereda los sesgos de las demostraciones humanas (posiciones, velocidades y estrategias del teleoperador).
- Riesgo de alucinación: no aplica en el sentido textual, pero sí existe riesgo de acciones erráticas o inseguras fuera de la distribución de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; el uso en producción requeriría validación propia.
- Idiomas: la tarea se define en inglés; no se documenta soporte multilingüe.
- Cero tracción: 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación comunitaria.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/WY1007/smolvla_so101_red_cube
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/WY1007/so101_cube_red_v1_20261210_132957
- Artículo SmolVLA: https://huggingface.co/papers/2506.01844
- Guía LeRobot SmolVLA: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout/inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=WY1007/so101_cube_red_v1_20261210_132957

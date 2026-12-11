# WY1007/act_so101_red_cube

## Resumen

`WY1007/act_so101_red_cube` es una política de imitación entrenada con el método Action Chunking with Transformers (ACT), publicado en el paper arXiv 2304.13705, y empaquetada con la librería LeRobot de Hugging Face. No es un modelo de lenguaje: es un controlador visomotor que, a partir del estado de las articulaciones de un robot y de dos cámaras (superior y de muñeca), predice directamente comandos de acción de 6 dimensiones para un brazo SO-101 de tipo `so_follower`. El autor es el usuario WY1007 y el modelo se publicó en diciembre de 2026.

El modelo resuelve una tarea concreta y acotada: "Pick up and place the red cube" (coger y colocar el cubo rojo). Se entrenó sobre un dataset propio de 60 episodios y 23.864 fotogramas a 30 FPS, con 20.000 pasos de entrenamiento, batch de 8, optimizador AdamW y tasa de aprendizaje de 1e-05. Su relevancia es práctica: es un ejemplo reproducible de un pipeline completo de aprendizaje por imitación en robótica de bajo coste, desde la teleoperación hasta el despliegue en hardware real.

El modelo tiene 51.668.614 parámetros (unos 51,7 millones) y ocupa 0,4 GB en el repositorio. La arquitectura es un transformer que predice trozos de acción (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y suaviza el control. No dispone de licencia declarada ni de idiomas soportados, ya que no procesa lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; procesa observaciones por fotograma) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no procesa lenguaje natural; la tarea se especifica como cadena de texto fija) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tipo de robot | `so_follower` (SO-101) |
| Camaras | `top`, `wrist` (3x480x640 cada una) |
| Entrada de estado | `observation.state` con forma (6,) |
| Salida de accion | `action` con forma (6,) |
| Dataset de entrenamiento | WY1007/so101_cube_red_v1_20261210_132957 (60 episodios, 23.864 fotogramas, 30 FPS) |
| Version de LeRobot | 0.7.0 |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un codificador visual (que procesa las imágenes de las cámaras superior y de muñeca) con un transformer que genera secuencias de acciones en forma de chunks. En lugar de predecir un único comando por fotograma, el modelo emite un bloque de acciones futuras, lo que mitiga el problema de la acumulación de errores típico de los controladores paso a paso y produce movimientos más suaves. La entrada combina el estado de las 6 articulaciones con las dos vistas de cámara a resolución 480x640.

El entrenamiento se realizó con 20.000 pasos, batch size de 8, optimizador AdamW, learning rate de 1e-05 y semilla 1000, sobre 60 episodios teleoperados que suman 23.864 fotogramas a 30 FPS. No se documenta el uso de RLHF, DPO ni técnicas de refuerzo: es aprendizaje supervisado puro a partir de demostraciones humanas. No se especifica el número total de tokens ni la composición detallada del dataset más allá de la tarea y las métricas citadas.

## Capacidades

- Control visomotor de un brazo robótico SO-101 (`so_follower`) para la tarea de coger y colocar un cubo rojo.
- Predicción de chunks de acción de 6 dimensiones a partir de estado articular y dos cámaras.
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Ejecución autónoma de la política en bucle mediante `lerobot-rollout`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni planificación simbólica.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras modalidades fuera de las dos cámaras del robot.

## Casos de uso

- **Automatización de una tarea de pick-and-place en laboratorio:** el modelo ejecuta de forma autónoma la secuencia de coger y colocar el cubo rojo sobre un SO-101, útil como banco de pruebas para validar hardware, calibración y cámaras antes de escalar a tareas más complejas.
- **Reproducción de un pipeline completo de imitación:** sirve como referencia reproducible para equipos que quieran recorrer el flujo teleoperación → dataset → entrenamiento → despliegue con LeRobot, usando exactamente la misma configuración (20.000 pasos, batch 8, lr 1e-05).
- **Docencia y formación en robótica de bajo coste:** al tratarse de un brazo SO-101 y un dataset pequeño (60 episodios), es adecuado para cursos y talleres donde se enseña aprendizaje por imitación sin necesidad de grandes recursos de cómputo.
- **Base para fine-tuning en tareas similares:** el checkpoint puede reentrenarse con nuevos datasets (por ejemplo, otros objetos o posiciones) usando `lerobot-train --policy.type=act`, aprovechando la receta de entrenamiento ya validada.
- **Evaluación de robustez ante cambios de iluminación y posición:** al ser una política entrenada en un entorno concreto, permite medir empíricamente cómo degrada su éxito al variar condiciones, un paso previo habitual antes de invertir en más datos.
- **Integración en un banco de pruebas de control visomotor:** puede compararse contra otros métodos de imitación (Diffusion Policy, VQ-BeT) sobre el mismo robot y dataset para seleccionar la arquitectura adecuada en un proyecto real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una sección de evaluación vacía y declara explícitamente que no se han proporcionado resultados de éxito en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 millones de parámetros el modelo es muy ligero, pero no se documenta una cifra concreta.
- GPU recomendadas: no disponible. El comando de entrenamiento de la model card usa `--policy.device=cuda`, sin especificar modelo de GPU.
- ¿Cabe en GPU de consumo? Por tamaño (51,7 M de parámetros, repo de 0,4 GB) es compatible con GPUs de consumo, pero no se confirma con datos oficiales.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución y `lerobot-train` para reentrenamiento), con soporte de CUDA.
- Latencia y throughput estimados: no disponible. La política opera a 30 FPS según el dataset, pero no se publican métricas de latencia en el robot.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados comparativos con otras políticas de imitación (Diffusion Policy, VQ-BeT, π0 u otras) sobre el mismo robot o dataset, por lo que no es posible establecer una comparación rigurosa con datos.

## Limitaciones y advertencias

- **Licencia no declarada:** la model card indica "More Information Needed" en el campo de licencia, por lo que no se garantiza el uso comercial. Es imprescindible contactar con el autor antes de cualquier despliegue productivo.
- **Tarea única y muy acotada:** el modelo solo se ha entrenado para "Pick up and place the red cube"; no generaliza a otros objetos, posiciones o tareas sin reentrenamiento.
- **Dataset pequeño:** 60 episodios y 23.864 fotogramas son una base limitada, lo que aumenta el riesgo de sobreajuste al entorno concreto de grabación.
- **Sin evaluación publicada:** no hay resultados de tasa de éxito en robot real, por lo que se desconoce su fiabilidad efectiva.
- **Sensibilidad al entorno:** al depender de dos cámaras, cambios de iluminación, fondo, posición de las cámaras o del propio robot pueden degradar el rendimiento.
- **Dependencia de hardware específico:** requiere un SO-101 (`so_follower`) con la configuración de cámaras `top` y `wrist` a 640x480 y 30 FPS; no es portable a otros robots sin adaptación.
- **Riesgo de alucinación en sentido figurado:** como política de control, puede generar acciones incorrectas o inseguras ante observaciones fuera de distribución; se recomienda supervisión y límites de seguridad en el robot.
- **Sin soporte de lenguaje natural:** la tarea se pasa como cadena fija; no interpreta instrucciones variables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WY1007/act_so101_red_cube
- Dataset de entrenamiento: https://huggingface.co/datasets/WY1007/so101_cube_red_v1_20261210_132957
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=WY1007/so101_cube_red_v1_20261210_132957
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference

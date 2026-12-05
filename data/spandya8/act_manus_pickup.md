# spandya8/act_manus_pickup

## Resumen

`spandya8/act_manus_pickup` es una política de robótica entrenada con el método Action Chunking with Transformers (ACT), una técnica de aprendizaje por imitación que predice secuencias cortas de acciones (chunks) en lugar de pasos individuales. El modelo lo publica el usuario spandya8 en Hugging Face y se ha entrenado y subido con la librería LeRobot de Hugging Face. Está pensado para controlar un robot seguidor de tipo `so_follower` equipado con una cámara de muñeca, y resuelve una tarea concreta: recoger un bloque.

La política consume el estado de las articulaciones (vector de 6 dimensiones) y una imagen RGB de 480x640 procedente de la cámara de muñeca, y produce un vector de acción de 6 dimensiones. El entrenamiento se ha realizado sobre un dataset propio de 7 episodios y 3070 fotogramas a 30 FPS, con 10 000 pasos de optimización. El modelo tiene 51 668 614 parámetros y un tamaño de repositorio de 0,2 GB en formato safetensors.

Es relevante como ejemplo práctico de flujo completo de imitación robótica con LeRobot: grabación de datos con teleoperación, entrenamiento de una política ACT y despliegue en hardware real. No obstante, se trata de un modelo de nicho, con dataset muy pequeño, sin resultados de evaluación publicados y sin licencia declarada, por lo que su utilidad fuera de ese montaje experimental concreto es limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), aprendizaje por imitación |
| Parámetros totales | 51 668 614 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; ventana de observación definida por la política) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo de robótica, no lingüístico) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tipo de robot | `so_follower` |
| Cámaras | `wrist` (muñeca) |
| Entrada de estado | `observation.state`, forma `(6,)` |
| Entrada visual | `observation.images.wrist`, forma `(3, 480, 640)` |
| Salida de acción | `action`, forma `(6,)` |
| Dataset de entrenamiento | `ndoroz/manus_pickup_20261204_152224` |
| Episodios | 7 |
| Fotogramas | 3070 a 30 FPS |
| Pasos de entrenamiento | 10 000 |
| Tamaño de lote | 16 |
| Optimizador | AdamW |
| Tasa de aprendizaje | 1e-05 |
| Semilla | 1000 |
| Versión de LeRobot | 0.7.1 |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación basado en transformers que predice chunks de acciones, es decir, secuencias cortas de comandos futuros en una sola pasada, en lugar de un único paso por inferencia. Esta formulación reduce el error de acumulación típico de las políticas paso a paso y suaviza el comportamiento en tareas de manipulación. La política combina la observación visual de la cámara de muñeca con el estado de las articulaciones para generar el vector de acción de 6 dimensiones que controla el robot `so_follower`.

El entrenamiento se ha realizado con LeRobot 0.7.1 sobre el dataset `ndoroz/manus_pickup_20261204_152224`, compuesto por 7 episodios teleoperados y 3070 fotogramas a 30 FPS para la tarea "Pick up the block". Se han ejecutado 10 000 pasos con AdamW, lote de 16 y tasa de aprendizaje 1e-05. No se documenta en la model card el uso de RLHF, DPO ni ninguna otra fase de ajuste posterior; tampoco se detalla la composición del dataset más allá del número de episodios y fotogramas.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 6 dimensiones para un robot `so_follower`.
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Predicción de chunks de acciones para reducir el error acumulado en secuencias largas.
- Percepción visual monocámara: procesa imágenes RGB de 480x640 de la cámara de muñeca.
- Fusión de estado propioceptivo (6 dimensiones) con la observación visual.
- Ejecución de una tarea concreta de pick: "Pick up the block".
- Integración con el ecosistema LeRobot para entrenamiento, rollout y evaluación.
- No dispone de tool calling, function calling, razonamiento multi-paso simbólico ni capacidades multilingües.

## Casos de uso

- Recogida de bloques en un banco de trabajo: la política se ejecuta con `lerobot-rollout` sobre un `so_follower` y realiza la tarea "Pick up the block" en bucle durante la duración configurada; es adecuada porque está entrenada exactamente para esa tarea con esa configuración de cámara y robot.
- Prototipado de pipelines de imitación robótica: sirve como referencia para validar el flujo completo de LeRobot (grabación, entrenamiento, despliegue) antes de escalar a datasets mayores.
- Pruebas de integración de hardware: permite verificar la calibración del robot, la colocación de la cámara de muñeca y la latencia del bucle de control con una política ya entrenada.
- Docencia y demostraciones de ACT: útil para explicar en un curso o taller cómo funciona el action chunking con un modelo pequeño (51,7 M de parámetros) y un repositorio ligero (0,2 GB).
- Base para fine-tuning con datos propios: se puede partir de estos pesos y reentrenar con un dataset mayor del mismo tipo de robot y tarea para mejorar la robustez.
- Evaluación comparativa de métodos de imitación: sirve como línea base ACT frente a otros métodos de LeRobot (por ejemplo, diffusion policy) en la misma tarea y montaje.
- Automatización de una celda de pick-and-place simple: en entornos controlados con posiciones e iluminación estables, puede encadenar ciclos de recogida con la supervisión de un operador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política y deja la tabla de evaluación vacía.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamaño del modelo (51,7 M de parámetros, 0,2 GB en safetensors), la huella de pesos es muy reducida y cabe holgadamente en cualquier GPU consumer actual.
- GPU recomendadas: no especificadas por el autor; cualquier GPU con soporte CUDA es suficiente para el tamaño del modelo. Para el bucle de control en tiempo real conviene una GPU dedicada, aunque el cuello de botella habitual será la captura de cámara y la comunicación con el robot, no el modelo.
- GPU consumer: sí, cabe en tarjetas de gama media y baja; el autor no detalla modelos concretos.
- Opciones de despliegue: LeRobot con `lerobot-rollout` (estrategia `base`), tal como documenta la model card; el ecosistema LeRobot es la vía oficial.
- Latencia y throughput: no disponibles. La model card no publica medidas de latencia ni de frecuencia efectiva de control.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de la misma categoría con datos comparables (parámetros, contexto, rendimiento, licencia). Como referencia cualitativa, dentro del ecosistema LeRobot existen otras políticas de imitación (por ejemplo, diffusion policy) entrenables con el mismo flujo, pero no se dispone de cifras de este modelo ni de aquellas para establecer una comparación rigurosa.

## Limitaciones y advertencias

- Dataset de entrenamiento muy pequeño: 7 episodios y 3070 fotogramas, lo que limita la generalización a posiciones, iluminación y objetos distintos de los vistos.
- Sin resultados de evaluación publicados: no hay tasas de éxito medidas, por lo que no se puede afirmar su fiabilidad en producción.
- Tarea única: entrenada exclusivamente para "Pick up the block"; no es una política generalista.
- Dependencia del montaje: asume un robot `so_follower` con una cámara de muñeca a 480x640 y 30 FPS; cambios de cámara, resolución o calibración pueden degradar el comportamiento.
- Licencia no declarada: la model card marca la licencia como pendiente ("More Information Needed"), por lo que no se puede confirmar el uso comercial.
- Riesgo de sobreajuste al entorno de grabación: con tan pocos episodios, es probable que la política falle ante distractores, cambios de fondo o nuevas posiciones de objeto.
- Sin información sobre sesgos: no se documentan sesgos, pero al derivarse de teleoperación humana puede heredar sesgos del operador en la ejecución.
- Idiomas: no aplica; el modelo no procesa lenguaje natural más allá de la etiqueta de tarea.
- Advertencia de seguridad: es un modelo de control físico; debe operarse con límites de par, paradas de emergencia y supervisión, especialmente durante las primeras ejecuciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spandya8/act_manus_pickup
- Dataset de entrenamiento: https://huggingface.co/datasets/ndoroz/manus_pickup_20261204_152224
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ndoroz/manus_pickup_20261204_152224
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference

# ROA157/readorstop_1208_v3_hj_model

## Resumen

`ROA157/readorstop_1208_v3_hj_model` es una política de robótica basada en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación que predice bloques de acciones en lugar de pasos individuales. Lo publica el usuario ROA157 en Hugging Face dentro del ecosistema LeRobot, y se ha entrenado sobre el dataset `ROA157/readorstop_v2_hj` (85 episodios, 152.319 fotogramas a 30 FPS).

El modelo está pensado para controlar un robot de tipo `omx_follower` equipado con tres cámaras (`wrist_cam`, `side_cam`, `top_cam`) y un estado propio de 6 dimensiones, produciendo como salida un vector de acción también de 6 dimensiones. Su relevancia es limitada: es una política específica de un conjunto de datos y un robot concretos, con 0 descargas y 0 likes en el momento de la consulta, y sin resultados de evaluación publicados.

Los pesos ocupan 0,2 GB y suman 51.668.614 parámetros según los metadatos del Hub. No es un modelo de lenguaje: no genera texto, no tiene ventana de contexto en el sentido habitual y no soporta tool calling ni razonamiento multi-paso. Es una política de imitación para control robótico de bajo nivel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer de política para imitación |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones; pesos en safetensors) |
| Idiomas soportados | no disponible (no aplica: no procesa ni genera lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 0,2 GB) |

Datos adicionales de entrada y salida:

| Elemento | Tipo | Forma |
|---|---|---|
| `observation.state` | STATE | `(6,)` |
| `observation.images.wrist_cam` | VISUAL | `(3, 480, 640)` |
| `observation.images.side_cam` | VISUAL | `(3, 480, 640)` |
| `observation.images.top_cam` | VISUAL | `(3, 480, 640)` |
| `action` | ACTION | `(6,)` |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705. En lugar de predecir una acción por paso, el modelo predice un bloque corto de acciones futuras (action chunking), lo que reduce el error de acumulación y suele mejorar las tasas de éxito en tareas de manipulación teleoperada. La política combina un backbone transformer con codificadores visuales para las tres cámaras de entrada y un decodificador que emite el vector de acción de 6 dimensiones.

El entrenamiento se realizó con LeRobot 0.5.2 sobre el dataset `ROA157/readorstop_v2_hj`: 85 episodios, 152.319 fotogramas a 30 FPS, con el campo de tarea vacío. La configuración registrada es de 2000 pasos de entrenamiento, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta el número de tokens ni composición de dataset en el sentido de un LLM, ni si hubo RLHF o DPO; en imitación supervisada estos mecanismos no aplican de forma estándar.

## Capacidades

- Control robótico por imitación: genera vectores de acción de 6 dimensiones a partir de estado propio y tres vistas de cámara.
- Predicción de bloques de acción (action chunking), orientada a tareas de manipulación teleoperada.
- Fusión multimodal de tres cámaras RGB de 480x640 más el estado del robot.
- Integración con el flujo de LeRobot: `lerobot-rollout` para ejecución y `lerobot-train` para reentrenamiento.
- No soporta generación de texto, razonamiento, código, matemáticas ni capacidades multilingües.
- No soporta tool calling, function calling ni agentes multi-paso.
- No dispone de modo de razonamiento (thinking) ni de entrada de audio.

## Casos de uso

- Ejecución de una política entrenada en un robot `omx_follower` real: mediante `lerobot-rollout --policy.path=ROA157/readorstop_1208_v3_hj_model` se puede desplegar la política en el robot con las tres cámaras configuradas a 640x480 y 30 FPS, siempre que los nombres de cámara coincidan con las claves de observación del entrenamiento.
- Replicación de una tarea de manipulación teleoperada: el modelo aprende de 85 episodios y 152.319 fotogramas; es adecuado para reproducir la tarea concreta grabada en `readorstop_v2_hj`, no para tareas nuevas.
- Punto de partida para reentrenamiento: el checkpoint sirve como base para afinar con `lerobot-train --policy.type=act` sobre un dataset propio, aprovechando la configuración de entrenamiento documentada (AdamW, lr 1e-5, batch 8).
- Investigación en aprendizaje por imitación: útil para comparar el efecto del action chunking frente a políticas que predicen acción por paso en un montaje con tres cámaras.
- Validación de pipelines de datos robóticos: el modelo permite comprobar de extremo a extremo el flujo de grabación, visualización del dataset y despliegue en LeRobot.
- Prototipado de control visual con múltiples vistas: las tres cámaras (muñeca, lateral y superior) permiten estudiar fusión de observaciones visuales en una política transformer de tamaño moderado (51,7 M de parámetros).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros y pesos de 0,2 GB, la inferencia cabe holgadamente en GPUs de consumo, aunque el coste real lo dominan los codificadores visuales de tres cámaras a 480x640.
- GPU recomendadas: no disponibles en la documentación; el comando de entrenamiento de ejemplo usa `--policy.device=cuda`.
- Cabe en GPU de consumo: sí, por tamaño de pesos; no se especifica el modelo mínimo probado.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de cámaras OpenCV a 640x480 y 30 FPS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo ni de políticas comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Como referencia cualitativa, ACT (arXiv:2304.13705) es el método base frente a enfoques de imitación que predicen una acción por paso, pero no hay números publicados para esta política concreta.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ROA157/readorstop_1208_v3_hj_model | 51.668.614 | no aplica | sin evaluación publicada | no disponible | Hugging Face, 0 descargas |
| Otras políticas ACT en LeRobot | no disponible | no aplica | no disponible | variable | Hub de Hugging Face |
| Políticas de imitación paso a paso | no disponible | no aplica | no disponible | variable | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con 85 episodios de un único montaje, la política probablemente sobreajusta a las condiciones de ese dataset.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero sí existe riesgo de generalización pobre fuera de las posiciones, iluminación y objetos vistos en entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el campo de tarea está vacío y no hay soporte lingüístico.
- Restricciones de licencia: la licencia figura como "no disponible", por lo que no se puede asumir uso comercial sin consultar al autor.
- Caveat para producción: no hay resultados de evaluación real en robot; el despliegue en un robot físico conlleva riesgos de seguridad y requiere supervisión.
- Dependencia fuerte del hardware: los nombres de cámara y el tipo de robot (`omx_follower`) deben coincidir exactamente con los del entrenamiento.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad.
- Entrenamiento corto (2000 pasos, batch 8): puede ser insuficiente para converger en tareas complejas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ROA157/readorstop_1208_v3_hj_model
- Dataset de entrenamiento: https://huggingface.co/datasets/ROA157/readorstop_v2_hj
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ROA157/readorstop_v2_hj
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference

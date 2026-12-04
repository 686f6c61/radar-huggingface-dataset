# ParkTaedong/act_so101_two_camera_v1

## Resumen

`ParkTaedong/act_so101_two_camera_v1` es una política de imitación para robótica entrenada con el método Action Chunking with Transformers (ACT), publicado en el paper arXiv:2304.13705. En lugar de predecir una acción por paso de control, el modelo predice fragmentos cortos de acciones (action chunks), lo que reduce el error de acumulación y suele mejorar las tasas de éxito en tareas de manipulación aprendidas a partir de demostraciones teleoperadas. El modelo lo desarrolla el usuario ParkTaedong y está empaquetado con la librería LeRobot de Hugging Face.

La política está especializada en un robot concreto: el `so_follower` (SO-101) con dos cámaras (`wrist` y `top`). Consume el estado de las articulaciones (vector de 6 dimensiones) y dos imágenes RGB de 480x640, y produce un vector de acción de 6 dimensiones. Con 51.668.614 parámetros y un repo de 0,4 GB, es un modelo compacto pensado para ejecutarse en tiempo real sobre hardware de consumo.

Es relevante ahora porque ejemplifica el flujo completo de LeRobot: grabación de datos, entrenamiento con ACT y despliegue en un robot real mediante `lerobot-rollout`. Su utilidad es acotada: resuelve una única tarea ("record task with teleoperation") y no es un modelo de propósito general. Para quien quiera replicar el pipeline de imitación robótica, sirve como referencia reproducible con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política por paso con historial de observaciones) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | `so_follower` (SO-101) |
| Camaras | `wrist`, `top` |
| Entrada `observation.state` | STATE, shape (6,) |
| Entrada `observation.images.wrist` | VISUAL, shape (3, 480, 640) |
| Entrada `observation.images.top` | VISUAL, shape (3, 480, 640) |
| Salida `action` | ACTION, shape (6,) |
| Frecuencia de datos | 30 FPS |
| Libreria | lerobot 0.5.2 |
| Pipeline | robotics |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para imitación visomotora. El modelo procesa dos flujos visuales (cámara de muñeca y cámara superior) junto con el estado de las articulaciones, y un decodificador genera un chunk de acciones futuras en lugar de una sola acción. Esta predicción por chunks es la innovación central del método: mitiga el error de compounding que aparece en políticas paso a paso y estabiliza el control. La componente de chunking temporal es lo que el paper original reporta como clave para altas tasas de éxito en tareas de manipulación fina.

El entrenamiento se realizó sobre el dataset `ParkTaedong/record_two_camera`, con 65 episodios y 27.743 frames a 30 FPS, todos de la tarea "record task with teleoperation". La configuración reportada es de 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000, ejecutado con LeRobot 0.5.2. No se documenta la composición exacta del dataset más allá de la tarea, ni si hubo aumentos de datos o regularización adicional. No se reporta RLHF, DPO ni ningún ajuste por preferencias: es imitación supervisada pura sobre demostraciones teleoperadas.

## Capacidades

- Control robótico visomotor para el robot SO-101 (`so_follower`) con dos cámaras.
- Predicción de chunks de acciones de 6 dimensiones a partir de estado articular de 6 dimensiones e imágenes de 480x640.
- Ejecución en tiempo real vía `lerobot-rollout` con `--strategy.type=base`.
- Aprendizaje por imitación a partir de demostraciones teleoperadas (no requiere recompensa explícita).
- Integración con el ecosistema LeRobot para grabación, entrenamiento y evaluación.
- Soporte de tool calling / function calling: no aplica (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingües: no aplica.
- Capacidades especiales: no disponible (no hay thinking mode, visión general, audio ni otras).

## Casos de uso

- Replicación de tareas de recogida y colocación: la política ejecuta la tarea "record task with teleoperation" sobre el SO-101; sirve como base para clonar el comportamiento teleoperado de un operador humano en el mismo robot y con la misma disposición de cámaras.

- Referencia de pipeline de imitación con LeRobot: un equipo que quiera montar su propio flujo de grabación, entrenamiento y despliegue puede usar este repo como plantilla funcional, sustituyendo el dataset por sus propias demostraciones y reentrenando con `lerobot-train --policy.type=act`.

- Evaluación de hardware y calibración: al estar entrenado para un robot y cámaras concretos, permite validar la calibración del SO-101, la colocación de las cámaras `wrist` y `top` y la latencia del bucle de control antes de invertir en datasets propios.

- Docencia y formación en robótica de imitación: el modelo y su dataset asociado son reproducibles con comandos documentados, lo que lo hace adecuado para talleres donde se enseña ACT, chunking de acciones y evaluación en robot real.

- Base para fine-tuning específico de tarea: partiendo de estos pesos y del dataset de 65 episodios, se puede ajustar la política a variantes de la misma tarea (nuevas posiciones de objeto, iluminación distinta) con un coste de cómputo bajo dado el tamaño de 51,7 M de parámetros.

- Pruebas de integración en producción robótica: permite ensayar el despliegue con `lerobot-rollout`, medir throughput y estabilidad del control, y definir criterios de aceptación (tasa de éxito por número de ensayos) antes de escalar a una política propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tabla de ensayos, éxitos ni tasas de éxito por tarea, ni comparación con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 51,7 M de parámetros en FP32, el peso ronda los 0,2 GB; sumando activaciones de dos flujos visuales de 480x640, la huella es pequeña y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; una RTX 3060 o superior es más que adecuada. Para entrenamiento con batch size 8 y 100.000 pasos, se recomienda al menos 8-12 GB de VRAM.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs NVIDIA modernas.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia, `lerobot-train` para entrenamiento). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. La política está pensada para operar a 30 FPS, la frecuencia de los datos de entrenamiento, pero no se reportan medidas de latencia del bucle de control.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ParkTaedong/act_so101_two_camera_v1 | 51,7 M | no aplica | Imitación visomotora SO-101, dos cámaras | Apache 2.0 | Hugging Face |
| Políticas ACT de referencia en LeRobot | no disponible | no aplica | Imitación visomotora genérica | Apache 2.0 | Hugging Face / LeRobot |
| Políticas Diffusion Policy | no disponible | no aplica | Imitación visomotora con difusión | no disponible | Hugging Face / LeRobot |
| Políticas VLA (p. ej. familias abiertas) | cientos de M a miles de M | variable | Control guiado por lenguaje | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad. Las políticas VLA de mayor tamaño ofrecen generalización a instrucciones en lenguaje natural, capacidad que este modelo no tiene.

## Limitaciones y advertencias

- Especialización extrema: entrenado para una única tarea ("record task with teleoperation"), un robot concreto (`so_follower`) y una disposición de cámaras concreta (`wrist`, `top`). Fuera de ese montaje, el rendimiento no está garantizado.
- Sin evaluación publicada: no hay tasa de éxito medida, por lo que no se puede afirmar su fiabilidad en producción.
- Dataset pequeño: 65 episodios y 27.743 frames son una base limitada; la política puede sobreajustar a posiciones, iluminación y objetos vistos en las demostraciones.
- Sensibilidad a cambios de dominio: variaciones en iluminación, fondo, posición de objetos o calibración de cámaras pueden degradar el comportamiento.
- Sin capacidades de lenguaje: no acepta instrucciones en lenguaje natural ni soporta tool calling; la tarea está fijada en el entrenamiento.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de acciones erráticas o inseguras ante observaciones fuera de distribución.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene revisar las dependencias de LeRobot y del dataset asociado antes de desplegar.
- Para producción: se recomienda validar con múltiples ensayos por tarea, definir paradas de seguridad y monitorizar el bucle de control a 30 FPS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ParkTaedong/act_so101_two_camera_v1
- Dataset de entrenamiento: https://huggingface.co/datasets/ParkTaedong/record_two_camera
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ParkTaedong/record_two_camera
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference

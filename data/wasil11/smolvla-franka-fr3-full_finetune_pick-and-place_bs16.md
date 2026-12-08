# wasil11/smolvla-franka-fr3-full_finetune_pick-and-place_bs16

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, diseñado para controlar robots manipuladores a partir de observaciones visuales e instrucciones en lenguaje natural. Esta ficha concreta corresponde a un ajuste fino del checkpoint base `lerobot/smolvla_base` realizado por el usuario wasil11 para una tarea específica de pick-and-place sobre un robot Franka FR3 simulado en Unity3D.

El modelo resuelve el problema de la imitación de políticas robóticas end-to-end: a partir de tres cámaras (dos de 256x256 y una de 480x640), el estado articular del robot (6 dimensiones) y una instrucción textual, predice directamente un vector de acción de 8 dimensiones. Con 450 millones de parámetros y un repositorio de 0,9 GB, está pensado para desplegarse en hardware de consumo, lo que lo hace accesible para laboratorios con presupuesto limitado.

Es relevante ahora porque demuestra el flujo completo de LeRobot: recogida de datos, entrenamiento por imitación y despliegue de políticas VLA ligeras sobre robots reales o simulados. La tarea entrenada es "pick up the red ball and place it on the green platform", con 306 episodios y 45.922 fotogramas a 15 FPS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) compacta, basada en SmolVLA |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones en ingles en la tarea entrenada) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | franka_fr3 |
| Camaras | image, wrist_image (entradas visuales: camera1, camera2, camera3, empty_camera_0) |
| Entrada de estado | observation.state, shape (6,) |
| Salida de accion | action, shape (8,) |
| Tamano del repositorio | 0,9 GB |
| Descargas | 39 |
| Fecha de creacion | 2026-12-04 |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura VLA compacta que combina un codificador visual, un codificador de lenguaje y un cabezal de política que produce acciones continuas. El modelo consume múltiples vistas de cámara junto con el estado propioceptivo del robot y una instrucción textual, y emite un vector de acción de 8 dimensiones por paso. Está diseñado explícitamente para reducir el coste computacional frente a VLA de mayor tamaño manteniendo un rendimiento competitivo.

Este checkpoint se obtuvo por ajuste fino completo del modelo base `lerobot/smolvla_base` sobre el dataset `wasil11/Franka-FR3-Unity3d-Simulation-Ball-Pick-And-Place-v1.1` (306 episodios, 45.922 fotogramas, 15 FPS). La configuración de entrenamiento fue: 10.000 pasos, batch size 16, optimizador AdamW, learning rate 1e-4, semilla 1000 y LeRobot 0.7.1. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación posteriores al entrenamiento por imitación.

## Capacidades

- Generación de acciones motoras continuas para un robot Franka FR3 a partir de observaciones visuales y estado articular.
- Comprensión de instrucciones en lenguaje natural para condicionar la política (la tarea entrenada es "pick up the red ball and place it on the green platform").
- Fusión multimodal de tres cámaras (dos de 256x256 y una de 480x640) más el estado del robot (6 dimensiones).
- Ejecución de tareas de manipulación tipo pick-and-place en un entorno simulado Unity3D.
- Despliegue en hardware de consumo gracias a su tamaño reducido (450M parámetros).
- Integración nativa con el ecosistema LeRobot para entrenamiento, evaluación y rollout.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento general, visión general, audio ni modo de pensamiento; es un modelo especializado en control robótico.

## Casos de uso

- Manipulación pick-and-place en simulación: el modelo ejecuta la tarea de recoger una bola roja y colocarla en una plataforma verde en un entorno Unity3D, sirviendo como referencia para validar pipelines de imitación antes de transferir a un robot real.
- Prototipado rápido de políticas VLA: investigadores pueden partir de este checkpoint y reentrenarlo con sus propios datos para nuevas tareas de manipulación, gracias a que LeRobot expone los comandos `lerobot-train` y `lerobot-rollout`.
- Docencia y formación en robótica: el tamaño reducido (0,9 GB) y la licencia Apache 2.0 permiten usarlo en cursos y talleres sin infraestructura de GPU de gama alta.
- Benchmarking de imitación visual: al estar entrenado sobre un dataset público concreto (306 episodios, 45.922 fotogramas), sirve como línea base reproducible para comparar variantes de arquitectura o hiperparámetros.
- Despliegue en robots Franka FR3 reales: la política consume las mismas claves de observación (`observation.state`, `observation.images.camera1/2/3`) que un Franka FR3 instrumentado, por lo que puede probarse en hardware físico tras calibrar cámaras y puerto.
- Integración en pipelines de investigación con LeRobot: el modelo se carga directamente con `--policy.path=wasil11/smolvla-franka-fr3-full_finetune_pick-and-place_bs16`, lo que facilita la experimentación con estrategias de rollout (`--strategy.type=base`) y la recogida de nuevas trayectorias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política ("No evaluation results have been provided for this policy yet").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450M parámetros en safetensors y un repositorio de 0,9 GB, la inferencia en FP32 requeriría del orden de 2 GB de VRAM, y en FP16/BF16 alrededor de 1 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: el modelo está diseñado para "consumer-grade hardware" según la model card; se puede ejecutar en GPUs de consumo como RTX 3060, RTX 4060 o superiores. Para entrenamiento se recomienda al menos una GPU con 8-12 GB de VRAM.
- Cabe en GPU de consumo: sí, según la propia model card de SmolVLA.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), integración con el stack de Hugging Face. No se documentan soportes específicos para vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de generación de texto.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wasil11/smolvla-franka-fr3-full_finetune_pick-and-place_bs16 | 450M | no disponible | Pick-and-place Franka FR3 (simulado) | apache-2.0 | Hugging Face (39 descargas) |
| lerobot/smolvla_base | no disponible en esta ficha | no disponible | VLA base para fine-tuning | apache-2.0 | Hugging Face |
| Otros VLA de gran tamano (p. ej. RT-2, OpenVLA) | no disponible en esta ficha | no disponible | Control robótico general | varía | varía |

La comparación cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada. SmolVLA se posiciona frente a VLA de mayor tamaño por su eficiencia computacional y despliegue en hardware de consumo, pero no se aportan cifras comparativas de rendimiento.

## Limitaciones y advertencias

- El modelo está entrenado para una única tarea ("pick up the red ball and place it on the green platform") y un único tipo de robot (Franka FR3); no generaliza a otras tareas sin reentrenamiento.
- El dataset de entrenamiento es una simulación Unity3D; el rendimiento en un robot físico no está validado y puede degradarse por diferencias de dominio (iluminación, calibración, dinámica real).
- No se han publicado resultados de evaluación (tasas de éxito, número de ensayos), por lo que no hay evidencia cuantitativa de su fiabilidad.
- Riesgo de sobreajuste a las posiciones, colores y condiciones del entorno simulado; cambios en la posición del objeto o distractores pueden afectar al comportamiento.
- Las cámaras de entrada deben coincidir con las claves de observación del entrenamiento (`observation.images.camera1/2/3`, `observation.images.empty_camera_0`); un desajuste de nombres o resoluciones provoca fallos en el rollout.
- La instrucción de la tarea está en inglés; no se documenta soporte multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo se distribuye "tal cual".
- Solo 39 descargas y 0 likes en el momento de la ficha: ecosistema de validación muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wasil11/smolvla-franka-fr3-full_finetune_pick-and-place_bs16
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/wasil11/Franka-FR3-Unity3d-Simulation-Ball-Pick-And-Place-v1.1
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=wasil11/Franka-FR3-Unity3d-Simulation-Ball-Pick-And-Place-v1.1
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference

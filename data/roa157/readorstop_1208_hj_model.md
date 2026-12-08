# ROA157/readorstop_1208_hj_model

## Resumen

readorstop_1208_hj_model es una política de robótica entrenada con el método Action Chunking with Transformers (ACT), un enfoque de aprendizaje por imitación que predice secuencias cortas de acciones en lugar de pasos individuales. Lo desarrolla el usuario ROA157 y se distribuye a través de Hugging Face Hub con la librería LeRobot, el framework de Hugging Face para aprendizaje automático en robótica real. El modelo está diseñado para controlar un robot de tipo `omx_follower` equipado con tres cámaras (muñeca, lateral y superior).

El modelo resuelve una tarea concreta de manipulación robótica aprendida a partir de 45 episodios de teleoperación (92.871 fotogramas a 30 FPS). Con 51,7 millones de parámetros y un tamaño de repositorio de 0,2 GB, es un modelo compacto pensado para inferencia en tiempo real sobre hardware modesto. La tarea entrenada no está especificada en la model card (el campo de tarea aparece vacío).

Es relevante como ejemplo de política ACT lista para desplegar con LeRobot 0.5.2: el repositorio incluye la configuración exacta de entrenamiento (20.000 pasos, batch de 8, AdamW con learning rate 1e-5), lo que facilita la reproducibilidad. No obstante, se trata de un modelo de autor individual, sin resultados de evaluación publicados y con cero descargas y likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de horizonte de acciones, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un backbone transformer con un mecanismo de chunking de acciones: en lugar de predecir una única acción por paso, el modelo genera un bloque de acciones futuras, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. La política consume el estado del robot (vector de 6 dimensiones) y tres imágenes RGB de 480x640 píxeles procedentes de las cámaras `wrist_cam`, `side_cam` y `top_cam`, y produce un vector de acción de 6 dimensiones. El paper de referencia es arXiv:2304.13705.

El entrenamiento se realizó con LeRobot 0.5.2 sobre el dataset ROA157/readorstop_v2_hj, compuesto por 45 episodios y 92.871 fotogramas capturados a 30 FPS. La configuración fue de 20.000 pasos de entrenamiento, batch size 8, optimizador AdamW con learning rate 1e-5 y semilla 1000. No se documenta el uso de RLHF, DPO ni aumentos de datos adicionales; se trata de aprendizaje supervisado puro a partir de demostraciones teleoperadas.

## Capacidades

- Control robótico de manipulación mediante predicción de chunks de acciones de 6 dimensiones.
- Percepción visual multimodal a partir de tres cámaras simultáneas (muñeca, lateral y superior).
- Aprendizaje por imitación a partir de datos teleoperados, sin necesidad de recompensas explícitas.
- Ejecución en tiempo real compatible con el robot `omx_follower` a través de `lerobot-rollout`.
- Integración con el ecosistema LeRobot para entrenamiento, evaluación y despliegue.
- No soporta tool calling, function calling, razonamiento multi-paso, generación de texto, código, matemáticas ni capacidades multilingües: es una política de robótica, no un modelo de lenguaje.

## Casos de uso

- Automatización de tareas de pick-and-place: la política puede ejecutar agarres y colocaciones aprendidas de las demostraciones, usando las tres cámaras para localizar objetos y el estado articular para corregir la trayectoria.
- Manipulación en línea de montaje: con 51,7 M de parámetros y un repositorio de 0,2 GB, el modelo puede ejecutarse en un PC con GPU consumer junto al robot, reduciendo el coste de despliegue frente a políticas más grandes.
- Investigación en aprendizaje por imitación: sirve como punto de partida reproducible para comparar variantes de ACT, ya que la configuración de entrenamiento está documentada al detalle.
- Prototipado rápido con LeRobot: el comando `lerobot-rollout` permite lanzar la política en minutos sobre un `omx_follower` calibrado, útil para validar hardware y cámaras antes de invertir en entrenamientos más largos.
- Reentrenamiento con datos propios: la receta (20.000 pasos, batch 8, lr 1e-5) es una base razonable para adaptar la política a una tarea nueva con un dataset de tamaño similar (decenas de episodios).
- Docencia y demostraciones de robótica: el modelo ilustra el flujo completo de LeRobot (grabación, entrenamiento, despliegue) con un coste computacional bajo.
- Benchmark interno de políticas ACT: permite medir éxito en tareas de manipulación frente a otras políticas del mismo método y calibrar expectativas de rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye explícitamente la sección de evaluación vacía con la nota "No evaluation results have been provided for this policy yet", por lo que no existen tasas de éxito medidas en robot real ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros en precisión FP32 el peso ronda los 0,2 GB, por lo que la inferencia cabe holgadamente en cualquier GPU con 4 GB o más, incluyendo las cámaras y el preprocesado.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA es suficiente; una RTX 3060, RTX 4060 o superior permite inferencia en tiempo real. Para entrenamiento, una RTX 3090 o A100 acelera los 20.000 pasos, aunque el modelo es lo bastante pequeño para entrenar en GPUs consumer.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU dedicada moderna e incluso en algunas integradas para inferencia.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) es la vía oficial; el formato safetensors es compatible con PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas de robótica.
- Latencia y throughput estimados: no disponibles; dependen del robot, las cámaras y el hardware de control. La captura de datos se realizó a 30 FPS, lo que sugiere que la política debe operar en ese orden de frecuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| readorstop_1208_hj_model (ACT) | 51,7 M | Aprendizaje por imitación con chunking de acciones | Chunks de acciones, 3 cámaras | apache-2.0 | Hugging Face, 0 descargas |
| Políticas ACT de referencia en LeRobot | ~50 M (típico) | ACT | Similar | apache-2.0 | Hub de LeRobot |
| Diffusion Policy | no disponible | Política generativa por difusión | Chunks de acciones | no disponible | Repositorios de investigación |
| OpenVLA | ~7 B | VLA basado en LLM | Contexto multimodal amplio | no disponible | Hugging Face |

La comparación con Diffusion Policy y OpenVLA es cualitativa: no se dispone de datos de rendimiento de este modelo que permitan una comparación cuantitativa justa. Frente a políticas VLA de miles de millones de parámetros, este modelo es dos órdenes de magnitud más pequeño y está especializado en una única tarea y un único robot.

## Limitaciones y advertencias

- Ausencia total de evaluación: no hay tasas de éxito publicadas, por lo que se desconoce su fiabilidad real en la tarea entrenada.
- Especialización extrema: la política está entrenada para un robot `omx_follower` concreto con tres cámaras específicas; no generaliza a otros robots, configuraciones de cámara ni tareas.
- Tarea no documentada: el campo de tarea aparece vacío, lo que dificulta saber qué habilidad concreta ha aprendido el modelo.
- Dataset pequeño: 45 episodios y 92.871 fotogramas son una base limitada; es probable que el modelo sea sensible a cambios de iluminación, posición de objetos y distractores.
- Sin idiomas ni capacidades lingüísticas: no es un modelo de lenguaje y no debe usarse para generación de texto, código o razonamiento.
- Licencia apache-2.0: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; conviene verificar la procedencia de los datos de entrenamiento antes de un despliegue comercial.
- Riesgo de sobreajuste a las condiciones de grabación: al no haber evaluación con variaciones controladas, no se puede descartar un sobreajuste a la disposición exacta del entorno de captura.
- Cero tracción comunitaria (0 descargas, 0 likes): no hay evidencia de uso independiente que valide el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ROA157/readorstop_1208_hj_model
- Dataset de entrenamiento: https://huggingface.co/datasets/ROA157/readorstop_v2_hj
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- LeRobot en GitHub: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ROA157/readorstop_v2_hj

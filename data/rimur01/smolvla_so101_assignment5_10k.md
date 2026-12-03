# rimur01/smolvla_so101_assignment5_10k

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado originalmente por Hugging Face, diseñado para controlar robots manipuladores a partir de observaciones visuales e instrucciones en lenguaje natural. Esta ficha concreta corresponde a un ajuste fino (fine-tuning) del modelo base `lerobot/smolvla_base`, publicado por el usuario rimur01, orientado a una tarea específica de manipulación con el robot SO-101 (variante `so_follower`) de LeRobot. El modelo aprende una política de imitación que convierte observaciones multimodales (estado de las articulaciones e imágenes de varias cámaras) en comandos de acción de 6 grados de libertad.

Con 450 millones de parámetros, SmolVLA se posiciona como una alternativa ligera frente a los VLA de gran escala (como OpenVLA o π0), buscando un equilibrio entre rendimiento y coste computacional para que pueda ejecutarse en hardware de consumo. La arquitectura combina un codificador visual-lenguaje preentrenado con un cabezal de acciones, y se entrena mediante aprendizaje por imitación sobre demostraciones teleoperadas. La relevancia actual radica en la accesibilidad: permite a desarrolladores e investigadores entrenar y desplegar políticas robóticas reales con datasets pequeños y GPUs asequibles.

Este ajuste concreto se entrenó sobre el dataset `rimur01/so101-assignment1-50-new`, compuesto por 50 episodios y 15.000 fotogramas a 15 FPS para la tarea "recoger un objeto y colocarlo en una zona objetivo". Es un ejemplo típico de política de imitación de propósito acotado, no un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en transformer; codificador visual-lenguaje preentrenado con cabezal de acciones (SmolVLA) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (política de imitación; no es un modelo de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo no publica variantes GGUF/cuantizadas) |
| Idiomas soportados | no disponible (las instrucciones de tarea se proporcionan como texto en el pipeline; no se declaran idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

SmolVLA es un modelo de visión-lenguaje-acción que integra un codificador visual y de lenguaje con un módulo de generación de acciones, siguiendo el enfoque descrito en el paper arXiv:2506.01844. El modelo consume observaciones estructuradas: el estado de las articulaciones (`observation.state`, vector de 6 dimensiones) e imágenes de varias cámaras (`observation.images.camera1`, `camera2`, `camera3` a 256x256 y `empty_camera_0` a 480x640), y produce un vector de acción de 6 dimensiones. Está pensado para aprendizaje por imitación a partir de demostraciones teleoperadas.

Este ajuste concreto parte de `lerobot/smolvla_base` y se entrenó durante 8.000 pasos con batch size 2, optimizador AdamW, learning rate 5e-05 y semilla 1000, usando LeRobot 0.6.0. El dataset de entrenamiento contiene 50 episodios y 15.000 fotogramas a 15 FPS para una única tarea de pick-and-place. No se documentan detalles sobre el preentrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) en la información disponible.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 6 dimensiones para el robot SO-101 (`so_follower`) a partir de observaciones visuales y de estado.
- Percepción visual multimodal: procesa simultáneamente varias cámaras (hasta cuatro flujos visuales en la configuración de entrenamiento).
- Condicionamiento por instrucción en lenguaje natural: la tarea se especifica como texto (por ejemplo, "Pick up an object and place it in a target area").
- Aprendizaje por imitación: ejecuta políticas entrenadas sobre demostraciones teleoperadas.
- Despliegue en hardware de consumo: el tamaño compacto (450 M de parámetros) permite inferencia en GPUs asequibles.
- No se documentan capacidades de tool calling, razonamiento multi-paso, generación de texto general ni otras modalidades (audio); es un modelo específico de robótica.

## Casos de uso

- Manipulación pick-and-place en laboratorio: el modelo ejecuta la tarea de recoger un objeto y colocarlo en una zona objetivo, replicando las demostraciones del dataset de entrenamiento; es adecuado por su ajuste específico a esa tarea y robot.
- Prototipado rápido de políticas robóticas: sirve como punto de partida para nuevos ajustes finos sobre el modelo base `smolvla_base` con datasets propios, usando el flujo `lerobot-train`.
- Docencia e investigación en aprendizaje por imitación: permite reproducir el pipeline completo (grabación de datos, entrenamiento, despliegue) con recursos limitados gracias a sus 450 M de parámetros.
- Validación de hardware SO-101: se puede usar para verificar la calibración de cámaras y articulaciones ejecutando la política en el robot real con `lerobot-rollout`.
- Benchmark de referencia para comparar estrategias de entrenamiento: al ser un ajuste pequeño y reproducible (semilla y configuración documentadas), sirve para medir el efecto de cambios en datos o hiperparámetros.
- Automatización de tareas repetitivas de recogida y colocación en entornos controlados: adecuado cuando la tarea y las condiciones visuales se asemejan al dataset de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 M de parámetros en safetensors (fp32/bf16) el modelo ocupa del orden de 1-2 GB en memoria, aunque no se documenta la cifra oficial.
- GPU recomendadas: no disponible; el modelo base está pensado para hardware de consumo según la descripción de SmolVLA.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño compacto, aunque no se especifican modelos concretos.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia en robot, `lerobot-train` para entrenamiento). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla_so101_assignment5_10k | 450 M | no aplica (política) | sin evaluación publicada | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no aplica (política) | no disponible | no disponible | Hugging Face |
| OpenVLA | no disponible | no aplica (política) | no disponible | no disponible | no disponible |
| π0 | no disponible | no aplica (política) | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: la política está entrenada para una única tarea ("Pick up an object and place it in a target area") y un robot concreto (`so_follower`); no generaliza a otras tareas sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito ni resultados de benchmarks, por lo que se desconoce su fiabilidad en el robot real.
- Dependencia de las condiciones de entrenamiento: cambios en iluminación, posiciones de objetos, distracciones o un robot distinto del mismo tipo pueden degradar el rendimiento.
- Configuración de cámaras rígida: las claves de observación (nombres y resoluciones de cámara) deben coincidir con las del entrenamiento; una cámara aparece como `empty_camera_0`, lo que sugiere un flujo sin datos útiles.
- Dataset pequeño: 50 episodios y 15.000 fotogramas limitan la diversidad de experiencias y pueden favorecer el sobreajuste.
- Sesgos: no documentados; al ser un modelo robótico, los sesgos relevantes serían los del dataset de demostraciones (posiciones, objetos y entorno concretos).
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No apto para generación de texto, razonamiento general ni otras tareas de NLP.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rimur01/smolvla_so101_assignment5_10k
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/rimur01/so101-assignment1-50-new
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=rimur01/so101-assignment1-50-new
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA de LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference

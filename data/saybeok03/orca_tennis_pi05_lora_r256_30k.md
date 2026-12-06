# saybeok03/orca_tennis_pi05_lora_r256_30k

## Resumen

El modelo `saybeok03/orca_tennis_pi05_lora_r256_30k` es un fine-tuning mediante LoRA del modelo visión-lenguaje-acción (VLA) π₀.₅ (Pi05) de Physical Intelligence, adaptado al framework LeRobot de Hugging Face. Se trata de una política robótica entrenada para una tarea específica de manipulación: recoger y mover una pelota de tenis. El modelo parte de la base `lerobot/pi05_base` y ha sido ajustado sobre un dataset propio de 61 episodios y 36.395 fotogramas grabados a 30 FPS.

La relevancia de esta ficha radica en que ilustra el flujo típico de adaptación de un modelo VLA de propósito general a una tarea concreta mediante imitación, con un coste de entrenamiento contenido (30.000 pasos, batch 32) y un tamaño de repositorio de 3,0 GB. El modelo consume tres cámaras (bottom, wrist y realsense) junto con el estado del robot de 20 dimensiones, y produce un vector de acción de 20 dimensiones.

Se distribuye bajo licencia Apache 2.0 y está pensado para ejecutarse en robots reales mediante la CLI `lerobot-rollout`. No obstante, el autor no ha publicado resultados de evaluación en robot real, por lo que su rendimiento efectivo en producción no está validado empíricamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en π₀.₅ (Pi05), fine-tuning LoRA |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/pi05_base |
| Librería | LeRobot 0.6.1 |
| Rango LoRA | r256 (según nombre del repositorio) |
| Pasos de entrenamiento | 30.000 |
| Batch size | 32 |
| Optimizador | AdamW |
| Learning rate | 2,5e-05 |
| Seed | 1000 |
| Entradas | `observation.state` (20,), 3 imágenes RGB 480×640×3 (bottom, wrist, realsense) |
| Salidas | `action` (20,) |
| Tamaño del repositorio | 3,0 GB |

## Arquitectura y entrenamiento

El modelo se basa en π₀.₅ (Pi05), un modelo visión-lenguaje-acción desarrollado por Physical Intelligence que evoluciona π₀ para generalizar a entornos y situaciones no vistos durante el entrenamiento. La implementación utilizada proviene del repositorio OpenPI de Physical Intelligence, adaptada al ecosistema LeRobot de Hugging Face. La arquitectura concreta (transformer, mezcla de expertos, etc.) no se detalla en la model card; únicamente se confirma que se trata de un modelo VLA que procesa observaciones multimodales (estado + tres cámaras) y emite acciones continuas.

El entrenamiento consiste en un fine-tuning LoRA (rango 256) sobre `lerobot/pi05_base` usando el dataset `saybeok03/tennis_ball`, compuesto por 61 episodios y 36.395 fotogramas a 30 FPS para la tarea "Pick up and move the tennis ball". Se emplearon 30.000 pasos con batch 32, optimizador AdamW, learning rate 2,5e-05 y semilla 1000. No se especifican el número de tokens de entrenamiento, la composición del dataset más allá de la tarea, ni si hubo RLHF o DPO; al tratarse de aprendizaje por imitación, lo habitual es que no se apliquen estas técnicas, pero no se confirma en la información disponible.

## Capacidades

- Manipulación robótica de precisión: recoger y mover una pelota de tenis mediante control de acciones de 20 dimensiones.
- Percepción multimodal: integra tres flujos de cámara (bottom, wrist, realsense) a 480×640 junto con el estado propioceptivo del robot.
- Aprendizaje por imitación: reproduce políticas entrenadas a partir de demostraciones humanas.
- Ejecución en robot real mediante `lerobot-rollout` con estrategia base.
- Generalización limitada al dominio de la tarea entrenada (recogida y traslado de pelota de tenis).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento explícito.
- No se documentan capacidades de visión general, audio ni generación de texto libre; el modelo está especializado en acción robótica.

## Casos de uso

- Recogida y traslado de pelotas de tenis en entornos controlados: el modelo ejecuta la política entrenada para detectar la pelota mediante las cámaras y generar las acciones de agarre y desplazamiento adecuadas.
- Prototipado de pipelines de imitación con LeRobot: sirve como ejemplo reproducible de fine-tuning LoRA sobre π₀.₅ para validar la cadena de entrenamiento, grabación y despliegue.
- Investigación en aprendizaje por imitación: permite estudiar cómo afecta el rango LoRA (r256) y el número de pasos (30.000) al rendimiento en tareas de manipulación con pocos datos (61 episodios).
- Benchmark interno de hardware robótico: útil para comparar latencia y estabilidad de políticas VLA en distintas configuraciones de robot y cámaras.
- Docencia y formación: caso práctico de adaptación de un modelo VLA de propósito general a una tarea concreta con un dataset pequeño.
- Base para fine-tunings posteriores: al estar bajo Apache 2.0, puede reutilizarse como punto de partida para tareas similares de manipulación de objetos.
- Automatización de tareas repetitivas de pick-and-place en laboratorio: adecuado cuando el objeto y el entorno coinciden con los del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio (3,0 GB) sugiere que los pesos en safetensors ocupan ese orden de magnitud, pero no se especifica el consumo en GPU.
- GPU recomendadas: no disponible. Al tratarse de un modelo VLA con procesamiento de tres cámaras a 480×640, se requiere una GPU con capacidad suficiente para visión y control en tiempo real, pero no se documentan modelos concretos.
- ¿Cabe en GPU de consumo? No confirmado. No se indica si el modelo cabe en tarjetas como RTX 4090 o similares.
- Opciones de despliegue: LeRobot mediante `lerobot-rollout` con `--strategy.type=base`; el entrenamiento se realiza con `lerobot-train` usando `--policy.device=cuda`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| saybeok03/orca_tennis_pi05_lora_r256_30k | no disponible | no disponible | Recoger y mover pelota de tenis | Apache 2.0 | Hugging Face |
| lerobot/pi05_base | no disponible | no disponible | VLA de propósito general | no disponible en la información | Hugging Face |
| π₀ (Pi0) de Physical Intelligence | no disponible | no disponible | VLA de propósito general | no disponible en la información | OpenPI |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; los modelos citados son la base directa o el predecesor arquitectónico, no alternativas equivalentes evaluadas con los mismos benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con 61 episodios de una única tarea, la política puede sobreajustarse a las condiciones específicas de ese dataset (posiciones, iluminación, fondo).
- Riesgo de alucinación: en el contexto de políticas VLA, el riesgo se traduce en acciones incorrectas o inseguras cuando el entorno difiere del de entrenamiento.
- Limitaciones de contexto e idioma: no se documenta ventana de contexto ni soporte multilingüe; la tarea está definida en inglés ("Pick up and move the tennis ball.").
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `lerobot/pi05_base` y la arquitectura π₀.₅ pueden tener condiciones adicionales que no se detallan en esta ficha.
- Ausencia de evaluación: no hay resultados de éxito en robot real, por lo que no se puede garantizar su fiabilidad en producción.
- Dependencia de hardware específico: requiere un robot con tres cámaras configuradas con los nombres exactos (`bottom`, `wrist`, `realsense`) y un estado de 20 dimensiones; cualquier desviación invalida la política.
- Dataset pequeño: 61 episodios limitan la generalización a nuevas posiciones de objeto o entornos.
- Sin información sobre cuantización: no se indica si existen versiones GGUF u otras para despliegue ligero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saybeok03/orca_tennis_pi05_lora_r256_30k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/saybeok03/tennis_ball
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=saybeok03/tennis_ball
- Blog de π₀.₅ (Physical Intelligence): https://www.physicalintelligence.company/blog/pi05
- Repositorio OpenPI: https://github.com/Physical-Intelligence/openpi
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Guía de π₀.₅ en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference

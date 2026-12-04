# plukplay/act_1apple_2positions

## Resumen

`plukplay/act_1apple_2positions` es una política de imitación para robótica basada en el método Action Chunking with Transformers (ACT), publicado en el artículo arXiv:2304.13705. El modelo ha sido entrenado y publicado con la librería LeRobot de Hugging Face por el usuario plukplay, y está especializado en una tarea concreta de manipulación sobre un brazo robótico MechArm 270 equipado con una única cámara frontal (`standing_cam`).

A diferencia de los modelos de lenguaje, esta política no genera texto: consume el estado articular del robot (vector de 7 dimensiones) y una imagen RGB de 480x640 píxeles, y produce un chunk de acciones de 7 dimensiones. El modelo tiene 51.670.663 parámetros y un tamaño de repositorio de 6,2 GB, lo que refleja el peso de los checkpoints de entrenamiento más que el de los pesos finales.

Su relevancia es acotada: se trata de un artefacto de investigación reproducible para una tarea específica ("set1white2" y "set3"), útil como referencia de flujo de trabajo con LeRobot (grabación de datos, entrenamiento con ACT, despliegue con `lerobot-rollout`) pero sin evaluación publicada y sin licencia declarada, por lo que no debe considerarse un componente listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parámetros totales | 51.670.663 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de imitación, no modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje natural como entrada principal) |
| Licencia | no disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors |
| Tipo de robot | MechArm 270 (`mecharm270`) |
| Cámaras | `standing_cam` (1 cámara) |
| Entrada de observación | `observation.state` (7,), `observation.images.standing_cam` (3, 480, 640) |
| Salida de acción | `action` (7,) |
| Dataset de entrenamiento | `plukplay/set1white2_set4_qa41` (41 episodios, 34.791 frames, 30 FPS) |
| Tareas entrenadas | "set1white2", "set3" |
| Pasos de entrenamiento | 10.000 |
| Batch size | 8 |
| Optimizador | AdamW |
| Learning rate | 1e-05 |
| Semilla | 1000 |
| Versión de LeRobot | 0.7.1 |
| Librería | lerobot |
| Pipeline | robotics |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice chunks de acciones (varias acciones futuras de una vez) en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. La arquitectura combina un codificador visual (típicamente ResNet) con un transformer que integra el estado propioceptivo y las observaciones visuales, y una cabeza de decodificación que emite el chunk de acciones. El artículo original reporta altas tasas de éxito en tareas de manipulación aprendidas a partir de datos de teleoperación.

El entrenamiento se realizó sobre el dataset `plukplay/set1white2_set4_qa41`, con 41 episodios, 34.791 frames a 30 FPS y dos tareas etiquetadas ("set1white2" y "set3"). La configuración es modesta: 10.000 pasos, batch de 8, AdamW con learning rate 1e-05 y semilla 1000, sobre LeRobot 0.7.1. No se documenta el número de tokens ni composición del dataset más allá de los episodios y frames indicados, ni si hubo etapas de RLHF o DPO (no aplicables en este paradigma). Tampoco se especifican innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Predicción de chunks de acciones de 7 dimensiones para control de un brazo MechArm 270.
- Percepción visual a partir de una única cámara frontal (`standing_cam`) a resolución 480x640.
- Integración de estado propioceptivo de 7 dimensiones con la observación visual.
- Ejecución de tareas de manipulación aprendidas por imitación ("set1white2" y "set3").
- Despliegue mediante `lerobot-rollout` con `--strategy.type=base` para ejecución en robot real.
- Reentrenamiento con `lerobot-train` sobre datasets propios en formato LeRobot.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbólico: es una política reactiva de imitación.
- No dispone de capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá de la cámara especificada.

## Casos de uso

- Reproducción de la tarea "set1white2": desplegar la política con `lerobot-rollout` sobre un MechArm 270 calibrado para recoger y colocar objetos según la secuencia aprendida, usando la cámara `standing_cam` como única fuente visual.
- Referencia de flujo de trabajo con LeRobot: usar el repositorio como ejemplo completo de grabación de datos, entrenamiento ACT y despliegue, útil para equipos que se inician en aprendizaje por imitación.
- Reentrenamiento sobre un dataset propio: partir de la configuración de entrenamiento (10.000 pasos, batch 8, AdamW, lr 1e-05) y sustituir el dataset por uno propio para adaptar la política a nuevas tareas de manipulación.
- Evaluación comparativa de métodos de imitación: emplear la política como línea base ACT frente a otros métodos (Diffusion Policy, VQ-BeT) en el mismo robot y tarea.
- Docencia y formación: ilustrar el ciclo completo de un pipeline de robótica con LeRobot, desde la teleoperación hasta la inferencia en robot real.
- Pruebas de integración de hardware: validar la cadena cámara-robot-control con una política conocida antes de desarrollar políticas propias, verificando calibración, puerto y nombres de cámara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política ("No evaluation results have been provided for this policy yet").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,67 M de parámetros, la inferencia en FP32 requiere del orden de 200 MB de pesos, más el codificador visual y los buffers de activación. En la práctica, una GPU consumer moderna es suficiente.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para inferencia (RTX 3060, RTX 4060, RTX 4090); para entrenamiento, se recomienda una GPU con 8 GB o más (RTX 3070/4070 o superior) y `--policy.device=cuda`.
- Cabe en GPU consumer: sí, con amplia holgura para inferencia; el entrenamiento con batch 8 y 10.000 pasos es asequible en GPUs de gama media.
- Opciones de despliegue: `lerobot-rollout` (inferencia en robot real), `lerobot-train` (reentrenamiento), y el ecosistema LeRobot en general. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. La política opera a 30 FPS según el dataset, pero no se publican medidas de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Paradigma | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `plukplay/act_1apple_2positions` | ACT (imitación) | 51,67 M | no aplica | no disponible | Hugging Face |
| ACT original (arXiv:2304.13705) | ACT (imitación) | no disponible | no aplica | según paper | Paper y código de referencia |
| Diffusion Policy | Difusión para políticas | no disponible | no aplica | según implementación | Repositorios públicos |
| VQ-BeT | Discretización de acciones | no disponible | no aplica | según implementación | Repositorios públicos |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada; la comparación se limita a paradigma y disponibilidad.

## Limitaciones y advertencias

- No se han publicado resultados de evaluación: se desconoce la tasa de éxito real de la política en robot.
- Entrenada para un robot concreto (MechArm 270) y una cámara concreta (`standing_cam`); no es transferible sin reentrenamiento.
- Solo cubre las tareas "set1white2" y "set3"; fuera de ese dominio se espera un comportamiento no fiable.
- Dataset pequeño (41 episodios, 34.791 frames), lo que limita la generalización ante cambios de posición de objetos, iluminación o distracciones.
- Licencia no declarada ("More Information Needed"): no se puede asumir uso comercial sin consultar al autor.
- Riesgo de sobreajuste a las condiciones de grabación y de fallo ante variaciones del entorno no presentes en el dataset.
- No es un modelo de lenguaje: no procesa instrucciones en lenguaje natural ni mantiene conversaciones; la tarea se especifica mediante el parámetro `--task`.
- No se documentan sesgos específicos más allá de los inherentes a los datos de teleoperación del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/plukplay/act_1apple_2positions
- Dataset de entrenamiento: https://huggingface.co/datasets/plukplay/set1white2_set4_qa41
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=plukplay/set1white2_set4_qa41
- Paper ACT: https://huggingface.co/papers/2304.13705
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot: https://github.com/huggingface/lerobot

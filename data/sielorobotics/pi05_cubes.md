# SieloRobotics/pi05_cubes

## Resumen

pi05_cubes es un modelo de visión-lenguaje-acción (VLA) para robótica, desarrollado por SieloRobotics como un ajuste fino del modelo base lerobot/pi05_base, que a su vez implementa la arquitectura π₀.₅ (Pi05) de Physical Intelligence. El modelo resuelve el problema del control robótico de manipulación mediante imitación: recibe el estado articular del robot (7 dimensiones) y dos cámaras (muñeca y superior, a 480x640) y produce directamente las 7 acciones de control para ejecutar la tarea "recoger los cubos y colocarlos en la caja".

El modelo es relevante como ejemplo práctico del flujo de trabajo de LeRobot para el ajuste fino de políticas VLA en hardware real. Con 4.143.404.816 parámetros y licencia Apache 2.0, se entrena sobre un dataset propio de 512 episodios y 616.589 fotogramas a 30 FPS, capturados con el robot rebot_b601_follower. No se especifican la longitud de contexto ni los idiomas soportados en la información disponible.

Se trata de un modelo de nicho orientado a una tarea concreta de pick-and-place, no a propósito general; su utilidad principal es servir de referencia reproducible para quien quiera entrenar o desplegar políticas π₀.₅ con LeRobot en un robot Rebot B601.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) π₀.₅ (Pi05), implementación LeRobot |
| Parámetros totales | 4.143.404.816 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura π₀.₅ (Pi05) de Physical Intelligence, un modelo VLA diseñado para generalización en entornos abiertos, adaptado a la implementación de LeRobot a partir del repositorio OpenPI. La política consume observaciones compuestas por el estado articular (`observation.state`, shape (7,)) y dos flujos visuales (`observation.images.wrist` y `observation.images.top`, ambos (3, 480, 640)), y emite un vector de acción de 7 dimensiones (`action`, shape (7,)). No se detalla en la información disponible la composición interna del transformer, el número de tokens de contexto ni si emplea mecanismos de atención lineal o decodificación especulativa.

El ajuste fino se realizó sobre el dataset SieloRobotics/rebot_pick_place, compuesto por 512 episodios y 616.589 fotogramas a 30 FPS para la tarea "pick up the cubes and place them into the box". La configuración de entrenamiento fue de 90.000 pasos, batch size 16, optimizador AdamW, learning rate 2.5e-05 y semilla 1000, con LeRobot 0.6.2. No se especifica el número total de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Control robótico de manipulación pick-and-place: genera acciones de 7 dimensiones a partir de estado articular y dos cámaras.
- Percepción visual multimodal con dos vistas simultáneas (muñeca y superior) a resolución 480x640.
- Ejecución de la tarea específica "recoger los cubos y colocarlos en la caja" en el robot rebot_b601_follower.
- Integración con el ecosistema LeRobot mediante los comandos `lerobot-rollout` y `lerobot-train`.
- Ajuste fino adicional sobre el modelo base lerobot/pi05_base con datasets propios.
- No se documentan capacidades de tool calling, agentes multi-paso, multilingüismo ni modos de razonamiento explícito.

## Casos de uso

- Automatización de pick-and-place en línea de montaje: el modelo ejecuta la tarea de recogida y colocación de cubos en caja sobre el robot Rebot B601, adecuado para prototipos de manipulación repetitiva en laboratorio.
- Base para ajuste fino en tareas de clasificación de objetos: partiendo de este checkpoint, se puede reentrenar con un dataset propio para nuevas categorías de piezas usando `lerobot-train` con `--policy.path=lerobot/pi05_base`.
- Validación de pipelines de imitación en robótica: sirve como referencia reproducible para comprobar la integración de LeRobot 0.6.2 con hardware Rebot y cámaras OpenCV a 30 FPS.
- Investigación en generalización visual: al emplear dos cámaras (muñeca y superior), permite estudiar la robustez de políticas VLA ante cambios de iluminación, posición de objetos o distractores.
- Despliegue en entornos educativos: la licencia Apache 2.0 y la disponibilidad del dataset permiten usar el modelo en cursos y talleres de aprendizaje por imitación sin restricciones comerciales.
- Evaluación comparativa de políticas VLA: al derivar de π₀.₅, permite contrastar el rendimiento de la implementación LeRobot frente a la de OpenPI en una misma tarea de manipulación.
- Generación de datos sintéticos de control: las trayectorias de acción producidas pueden registrarse con `lerobot-rollout` para ampliar datasets de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 4.143 millones de parámetros, una estimación orientativa en FP16 rondaría los 8-9 GB solo para pesos, más el coste de las activaciones visuales, pero este dato no está confirmado por el autor.
- GPU recomendadas: no especificadas. Por tamaño, cabría esperar compatibilidad con GPUs de consumo de gama alta (RTX 4090, 24 GB) y GPUs de datacenter (A100, H100), pero no hay confirmación oficial.
- Cabe en GPU de consumo: probable según el recuento de parámetros, aunque no verificado.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=SieloRobotics/pi05_cubes`), integración con el robot rebot_b601_follower y cámaras OpenCV a 640x480 y 30 FPS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SieloRobotics/pi05_cubes | 4.143.404.816 | no disponible | Pick-and-place de cubos (Rebot B601) | Apache 2.0 | Hugging Face |
| lerobot/pi05_base | no disponible | no disponible | Base VLA π₀.₅ para ajuste fino | no disponible | Hugging Face |
| π₀.₅ original (Physical Intelligence, OpenPI) | no disponible | no disponible | VLA de propósito general | no disponible | Repositorio OpenPI |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en una única tarea ("pick up the cubes and place them into the box") y un único robot (rebot_b601_follower); no es un modelo de propósito general.
- No se han publicado resultados de evaluación, por lo que se desconoce la tasa de éxito real de la política.
- El dataset de entrenamiento es reducido (512 episodios), lo que puede limitar la generalización a posiciones, iluminaciones u objetos distintos de los vistos.
- Riesgo de alucinación de acciones o comportamientos erráticos fuera de la distribución de entrenamiento; se recomienda supervisión humana durante el despliegue.
- No se documentan sesgos conocidos, idiomas soportados ni limitaciones de contexto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de origen deben verificarse por separado.
- El repositorio ocupa 1101.8 GB, lo que implica requisitos de almacenamiento considerables para su descarga y despliegue.
- Las cámaras deben coincidir con los nombres de observación entrenados (`wrist`, `top`) y con la resolución 480x640 y 30 FPS; cualquier desviación puede degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SieloRobotics/pi05_cubes
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/SieloRobotics/rebot_pick_place
- Blog de π₀.₅ (Physical Intelligence): https://www.physicalintelligence.company/blog/pi05
- Guía de LeRobot para pi05: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SieloRobotics/rebot_pick_place

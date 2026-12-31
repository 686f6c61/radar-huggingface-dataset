# SFAgen/robotwin_dump_bin_bigbin_recorded_1_sfagen_49_3cam_setB_smolvla_b32

## Resumen

Este repositorio contiene una política de visión-lenguaje-acción (VLA) basada en SmolVLA, un modelo compacto desarrollado originalmente por Hugging Face (paper arXiv:2506.01844) que combina un modelo de lenguaje pequeño con un codificador visual para generar acciones robóticas directamente desde observaciones multimodales. Se trata de un fine-tuning de `lerobot/smolvla_base` realizado por el usuario SFAgen mediante la librería LeRobot (versión 0.6.2).

El modelo está especializado en una única tarea de manipulación robótica: "Take the simple tabletop trashbin using arm, pour contents inside", entrenada sobre un dataset propio con 50 episodios, 10.075 frames y tres cámaras (muñeca izquierda, muñeca derecha y vista superior), a 30 FPS. Con 450 millones de parámetros, el objetivo de SmolVLA es ofrecer rendimiento competitivo en robótica de imitación con costes computacionales reducidos, de modo que pueda desplegarse en hardware de consumo.

Su relevancia radica en que demuestra el flujo completo de fine-tuning de políticas VLA en LeRobot: desde la grabación de datos con un brazo robótico real hasta el despliegue con `lerobot-rollout`, sirviendo como ejemplo reproducible para investigadores que quieran adaptar SmolVLA a sus propias tareas de manipulación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SmolVLA (visión-lenguaje-acción, transformer multimodal) |
| Parámetros totales | 450.046.176 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; el repo pesa 0,9 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

SmolVLA es una política VLA que consume observaciones multimodales —estado del robot de dimensión 6 y tres imágenes RGB de 256×256 píxeles— y produce un vector de acción de dimensión 14. La arquitectura combina un codificador visual con un modelo de lenguaje pequeño y un cabezal de acciones, siguiendo el diseño descrito en el paper arXiv:2506.01844 orientado a reducir coste computacional manteniendo competitividad en tareas de manipulación.

El fine-tuning se realizó sobre `lerobot/smolvla_base` con 20.000 pasos de entrenamiento, batch size 32, optimizador AdamW, learning rate 1e-4 y semilla 1000, usando LeRobot 0.6.2. El dataset de entrenamiento (`SFAgen/robotwin_dump_bin_bigbin_recorded_1_sfagen_49_3cam_setB`) contiene 50 episodios y 10.075 frames grabados a 30 FPS con un brazo robótico y tres cámaras (`cam_high`, `cam_left_wrist`, `cam_right_wrist`). No se documenta el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Generación de acciones robóticas de 14 dimensiones a partir de estado del robot e imágenes de tres cámaras.
- Ejecución de una tarea específica de manipulación: coger un cubo de basura de sobremesa y verter su contenido.
- Política de imitación entrenada mediante aprendizaje por imitación (behavior cloning) sobre demostraciones humanas.
- Integración nativa con el ecosistema LeRobot para entrenamiento, evaluación y despliegue.
- Soporte de ejecución en bucle cerrado con `lerobot-rollout` a 30 FPS.
- No dispone de capacidades de generación de texto, razonamiento general, código, matemáticas, tool calling, agentes ni multilingüismo: es un modelo puramente orientado a control robótico.

## Casos de uso

- Automatización de tareas de recogida y vertido en entornos de laboratorio: el modelo ejecuta la política entrenada sobre un brazo robótico con tres cámaras, reproduciendo la tarea de coger un cubo de basura y verter su contenido en un entorno de sobremesa.
- Base para fine-tuning en nuevas tareas de manipulación: al partir de `lerobot/smolvla_base` y documentar todo el pipeline de entrenamiento, sirve como plantilla para adaptar SmolVLA a otras tareas con datasets propios de 50 episodios o similares.
- Investigación en aprendizaje por imitación: permite reproducir experimentos de VLA compactos con 450 M de parámetros y comparar curvas de entrenamiento con configuraciones conocidas (20.000 pasos, batch 32, lr 1e-4).
- Benchmarking de políticas robóticas en hardware de consumo: al ser un modelo pequeño, se puede desplegar en GPUs consumer para medir latencia y tasa de éxito en tareas de manipulación.
- Evaluación de pipelines de datos robóticos: el dataset asociado (50 episodios, 10.075 frames, 3 cámaras) y la herramienta de visualización de LeRobot permiten validar la calidad de grabaciones antes de entrenar.
- Integración en sistemas de robótica educativa: el flujo `lerobot-rollout` con configuración declarativa por CLI facilita montar demostraciones reproducibles en cursos y talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que todavía no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 M de parámetros en safetensors (repo de 0,9 GB), la inferencia en fp32 requeriría aproximadamente 1,8 GB de VRAM y en fp16/bf16 alrededor de 0,9 GB, sin contar el codificador visual y los buffers de imagen.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 4 GB de VRAM debería ser suficiente, incluyendo RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna con 4 GB o más de VRAM.
- Opciones de despliegue: `lerobot-rollout` (CLI oficial de LeRobot) con `--strategy.type=base` y `--policy.path` apuntando al repo; el entrenamiento se realiza con `lerobot-train` en dispositivo `cuda`.
- Latencia y throughput estimados: no disponible; la política está pensada para ejecutarse a 30 FPS, coincidiendo con la tasa de grabación del dataset.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (SmolVLA fine-tuned) | 450 M | no disponible | Manipulación robótica específica (cubo de basura) | apache-2.0 | Hugging Face (lerobot) |
| lerobot/smolvla_base | no disponible | no disponible | VLA base para fine-tuning | apache-2.0 | Hugging Face (lerobot) |
| Otros modelos VLA de manipulación | no disponible | no disponible | Robótica | no disponible | no disponible |

La comparativa se limita al modelo base `lerobot/smolvla_base`, del que este repositorio es un fine-tuning; no se dispone de datos de benchmarks ni de otros modelos VLA comparables en la información proporcionada.

## Limitaciones y advertencias

- Política especializada en una única tarea y un único tipo de robot (`arm`): no generaliza a otras tareas ni a configuraciones de robot distintas sin reentrenamiento.
- Requiere que los nombres y la disposición de las cámaras coincidan exactamente con los usados en entrenamiento (`cam_high`, `cam_left_wrist`, `cam_right_wrist`), así como la dimensión de estado (6) y de acción (14).
- Sin resultados de evaluación publicados: no se conoce la tasa de éxito real de la política en el robot.
- Riesgo de alucinación en el sentido de acciones incorrectas o inseguras fuera de la distribución de entrenamiento; no hay mecanismos de seguridad documentados.
- El dataset de entrenamiento es pequeño (50 episodios, 10.075 frames), lo que limita la robustez ante variaciones de iluminación, posiciones de objetos o distractores.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No soporta texto, diálogo ni otras modalidades más allá de las observaciones robóticas definidas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SFAgen/robotwin_dump_bin_bigbin_recorded_1_sfagen_49_3cam_setB_smolvla_b32
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/SFAgen/robotwin_dump_bin_bigbin_recorded_1_sfagen_49_3cam_setB
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SFAgen/robotwin_dump_bin_bigbin_recorded_1_sfagen_49_3cam_setB
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference

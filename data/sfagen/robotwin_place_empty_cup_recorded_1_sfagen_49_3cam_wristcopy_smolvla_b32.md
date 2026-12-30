# SFAgen/robotwin_place_empty_cup_recorded_1_sfagen_49_3cam_wristcopy_smolvla_b32

## Resumen
Este checkpoint es una política robótica de tipo visión-lenguaje-acción (VLA) entrenada con LeRobot y publicada por el usuario SFAgen en Hugging Face. Se trata de un fine-tuning del modelo base `lerobot/smolvla_base` (SmolVLA), descrito en el paper arXiv:2506.01844, orientado a una tarea concreta de manipulación: levantar una taza azul de base redondeada y depositarla sobre un posavasos de madera gris.

El modelo consume el estado del brazo (vector de 6 componentes) y tres cámaras RGB de 256x256 (cámara alta y dos cámaras de muñeca) y produce una acción de 14 dimensiones. Está entrenado sobre el dataset `SFAgen/robotwin_place_empty_cup_recorded_1_sfagen_49_3cam_wristcopy`, con 50 episodios, 11.880 fotogramas a 30 FPS y 20.000 pasos de entrenamiento con batch 32.

Su relevancia es práctica para la comunidad de robótica open source: demuestra el flujo completo de imitación con SmolVLA y LeRobot 0.6.2 sobre hardware de tipo `arm`, con licencia Apache-2.0 y pesos en safetensors (450.046.176 parámetros, 0,9 GB de repositorio), lo que facilita reproducir y adaptar políticas compactas en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (modelo vision-lenguaje-accion, fine-tuning de `lerobot/smolvla_base`) |
| Parametros totales | 450.046.176 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo es un fine-tuning de SmolVLA, una política visión-lenguaje-acción compacta presentada en el paper arXiv:2506.01844 y diseñada para ejecutarse en hardware de consumo. La entrada combina observación proprioceptiva (`observation.state`, forma `(6,)`) y tres flujos visuales de `(3, 256, 256)` correspondientes a `cam_high`, `cam_left_wrist` y `cam_right_wrist`; la salida es un vector de acción de forma `(14,)`. El checkpoint está etiquetado con el tipo de robot `arm`.

El entrenamiento se realizó con LeRobot 0.6.2 sobre el dataset `SFAgen/robotwin_place_empty_cup_recorded_1_sfagen_49_3cam_wristcopy`: 50 episodios, 11.880 fotogramas a 30 FPS, tarea "Lift the rounded base blue cup up and drop it on the flat surface gray wooden coaster." La configuración fue de 20.000 pasos, batch size 32, optimizador AdamW, learning rate 0,0001 y semilla 1000. No se documenta en la información disponible el número de tokens, la composición del dataset, ni si hubo RLHF o DPO.

## Capacidades
- Control robótico por imitación para una única tarea: coger una taza azul y colocarla sobre un posavasos de madera gris.
- Fusión de tres vistas de cámara (alta y ambas muñecas) con estado proprioceptivo de 6 dimensiones.
- Generación de acciones continuas de 14 dimensiones a partir de observaciones multimodales.
- Ejecución en bucle con el comando `lerobot-rollout` de LeRobot.
- Condicionamiento por instrucción textual de tarea (`--task`), limitado a la tarea entrenada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales adicionales (visión general, audio, modo thinking): no disponible.

## Casos de uso
- Automatización de una celda de pick-and-place con brazo robótico: el modelo ejecuta la secuencia de coger la taza y dejarla en el posavasos usando las tres cámaras y el estado articular, adecuado porque fue entrenado específicamente para esa tarea con 50 episodios a 30 FPS.
- Reproducción y validación de pipelines de imitación con LeRobot: sirve como punto de partida verificado para ejecutar `lerobot-rollout` con `--strategy.type=base` y medir el comportamiento en un brazo propio.
- Base para fine-tuning adicional en tareas de manipulación de objetos pequeños: al ser un checkpoint derivado de `lerobot/smolvla_base`, se puede continuar el entrenamiento con un dataset propio mediante `lerobot-train`.
- Investigación en políticas VLA compactas: el tamaño de 450 millones de parámetros y 0,9 GB de repo permite experimentar con arquitecturas MoE/VLA en entornos académicos con presupuesto limitado.
- Evaluación de robustez visión-acción: al usar tres cámaras (alta y muñecas), permite estudiar cómo contribuye cada vista a la precisión del agarre y la colocación.
- Integración como referencia en benchmarks internos de robótica: se puede comparar la tasa de éxito de esta política en la tarea de la taza frente a otras políticas entrenadas con el mismo dataset o con el modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible explícitamente; con 450.046.176 parámetros en safetensors (0,9 GB de repo), el peso en memoria ronda el rango de 1–2 GB en precisión nativa, sin contar buffers de visión y estado.
- GPU recomendadas: no disponible. La model card afirma que SmolVLA está diseñado para hardware de consumo, sin especificar modelos.
- GPU de consumo: no se indica compatibilidad concreta; el tamaño del checkpoint es compatible con GPUs de consumo típicas de 8 GB o superiores, aunque no está confirmado en la documentación.
- Opciones de despliegue: LeRobot (`lerobot-rollout`, `lerobot-train`) como vía documentada. vLLM, llama.cpp, Ollama o TGI no están soportados ni mencionados para este pipeline de robótica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SFAgen/...smolvla_b32 (este) | 450.046.176 | no disponible | Manipulación de taza sobre posavasos (brazo) | apache-2.0 | Hugging Face, LeRobot |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | Modelo base VLA para fine-tuning | no disponible en la informacion | Hugging Face, LeRobot |
| Otras políticas LeRobot del mismo dataset | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El modelo está entrenado para una única tarea y un único tipo de robot (`arm`); no generaliza a otras instrucciones ni a otros objetos sin reentrenamiento.
- La model card no reporta resultados de evaluación en robot real, por lo que la tasa de éxito es desconocida.
- Las entradas están fijadas a tres cámaras concretas (`cam_high`, `cam_left_wrist`, `cam_right_wrist`) y a un estado de 6 dimensiones; cualquier cambio en la configuración de sensores invalida la política.
- Los nombres de cámara usados en `lerobot-rollout` deben coincidir con las claves de observación del entrenamiento; de lo contrario, la ejecución fallará.
- No hay información sobre sesgos, alucinación o comportamiento fuera de distribución; en robótica esto se traduce en riesgo de acciones erráticas ante cambios de iluminación, posiciones de objetos o distractores.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso comunitario ni validación externa.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el dataset pueden tener condiciones propias que conviene revisar antes de producción.
- El enlace web devuelto por la búsqueda (Megarama France) no guarda relación con el modelo y no se ha usado como fuente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SFAgen/robotwin_place_empty_cup_recorded_1_sfagen_49_3cam_wristcopy_smolvla_b32
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/SFAgen/robotwin_place_empty_cup_recorded_1_sfagen_49_3cam_wristcopy
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SFAgen/robotwin_place_empty_cup_recorded_1_sfagen_49_3cam_wristcopy
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference

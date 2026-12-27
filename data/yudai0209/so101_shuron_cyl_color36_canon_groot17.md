# yudai0209/so101_shuron_cyl_color36_canon_groot17

## Resumen

`yudai0209/so101_shuron_cyl_color36_canon_groot17` es un checkpoint de política robótica entrenado con LeRobot sobre la base del modelo fundacional GR00T N1.7 de NVIDIA, orientado a razonamiento y habilidades generalizadas en robots humanoides. Se trata de un ajuste específico para el robot `so_follower` (LeRobot SO-101) que aprende una única tarea de manipulación: coger un objeto verde y depositarlo en un compartimento marcado, condicionando la acción en visión (dos cámaras), estado propioceptivo y consigna lingüística.

El modelo emplea el backbone Cosmos-Reason2/Qwen3-VL (de ahí la referencia "Qwen3" en el nombre del checkpoint) junto con un transformador de acciones por flow matching, la arquitectura característica de GR00T N1.7. Según los metadatos del Hub, el repositorio contiene 3.144.016.000 parámetros y ocupa 12,6 GB, lo que indica que se publica el checkpoint con el backbone de visión-lenguaje incluido, no solo la cabeza de acción.

Es relevante porque muestra el flujo actual de la robótica open source: partir de un modelo fundacional grande (GR00T N1.7) y hacer fine-tuning de imitación con un conjunto de datos propio y pequeño (36 episodios, 15.977 fotogramas) para especializarlo en una tarea concreta, todo reproducible con la herramienta `lerobot-train` y desplegable con `lerobot-rollout`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7: backbone vision-lenguaje Cosmos-Reason2/Qwen3-VL + transformador de acciones por flow matching |
| Parametros totales | 3.144.016.000 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (consigna de tarea en inglés en el dataset) |
| Licencia | no disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de GR00T N1.7: un backbone de visión-lenguaje Cosmos-Reason2/Qwen3-VL que procesa las observaciones visuales y la instrucción textual, y un transformador de acciones que predice las acciones mediante flow matching condicionado por visión, lenguaje y propiocepción. El modelo consume dos cámaras (`observation.images.overhead` y `observation.images.wrist`, ambas a 480x640 RGB) y el estado del robot (`observation.state`, vector de 6 componentes), y produce un vector de acción de 6 dimensiones, correspondiente a los grados de libertad del `so_follower`.

El entrenamiento se ha realizado por imitación sobre el dataset `yudai0209/so101_shuron_cyl_color36_canon`, compuesto por 36 episodios y 15.977 fotogramas a 30 FPS, con la tarea "Pick up the green object and put it in the marked compartment.". La configuración registrada en la model card indica 20.000 pasos de entrenamiento, tamaño de lote 32, optimizador AdamW, tasa de aprendizaje 1e-4, semilla 42 y LeRobot 0.7.2. No se documenta uso de RLHF, DPO ni técnicas de alineación adicionales.

## Capacidades

- Política de manipulación robótica de imitación entrenada para una única tarea: coger el objeto verde y colocarlo en el compartimento marcado.
- Control visuomotor: predicción de acciones de 6 componentes a partir de dos vistas de cámara (muñeca y cenital) y del estado propioceptivo del robot.
- Condicionamiento por lenguaje: la acción se predice condicionada por la instrucción textual de la tarea.
- Soporte de herramientas de LeRobot para despliegue con `lerobot-rollout` y reentrenamiento con `lerobot-train`.
- No se declara soporte de tool calling, agentes, capacidades multilingües ni modos de razonamiento explícitos.

## Casos de uso

- Automatización de picking and placing de laboratorio: el modelo ejecuta la tarea de coger un objeto verde y depositarlo en un compartimento marcado sobre el robot SO-101, usando las dos cámaras como entrada y el estado articular como contexto propioceptivo.
- Banco de pruebas de imitación con LeRobot: sirve como referencia reproducible para validar el pipeline completo (`lerobot-train`, `lerobot-rollout`, `lerobot` 0.7.2) con un dataset pequeño de 36 episodios y 15.977 fotogramas.
- Clasificación y separación de objetos por color: al estar entrenado con un objeto verde y un compartimento marcado, es aplicable a tareas de selección por color en entornos controlados, aunque limitado a la distribución del dataset.
- Demostración de ajuste fino de un modelo fundacional GR00T N1.7: permite evaluar el coste y los resultados de especializar el backbone Cosmos-Reason2/Qwen3-VL en una tarea concreta con datos propios.
- Investigación en políticas visuomotoras con flow matching: el checkpoint permite comparar la predicción de acciones por flow matching frente a otras cabezas de política disponibles en LeRobot sobre el mismo robot y dataset.
- Reentrenamiento y extensión: el checkpoint puede servir como punto de partida o línea base para nuevas tareas sobre el mismo robot y configuración de cámaras, reutilizando la configuración de entrenamiento documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que todavía no se han proporcionado resultados de evaluación en robot real (ni tasa de éxito, ni número de ensayos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 12,6 GB en safetensors y contiene 3.144.016.000 parámetros (aproximadamente 6 GB en fp16 solo de pesos, más memoria de activaciones y buffers del backbone visual).
- GPU recomendadas: no disponible. La documentación de LeRobot para el entrenamiento de GR00T usa `--policy.device=cuda`; no se especifica un modelo de GPU concreto para este checkpoint.
- Encaje en GPU de consumo: no disponible. Dado el tamaño de 3.144 millones de parámetros y el backbone multimodal, se requiere una GPU con capacidad suficiente para inferencia en fp16/bf16; no hay datos que confirmen cual.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=yudai0209/so101_shuron_cyl_color36_canon_groot17`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint de robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos suficientes en la información proporcionada para comparar este checkpoint con alternativas concretas en parámetros, contexto, rendimiento, licencia y disponibilidad. Se trata de un ajuste específico de GR00T N1.7 para el robot SO-101, por lo que la comparación natural sería con el GR00T N1.7 base de NVIDIA y con otros checkpoints de políticas LeRobot para SO-101, pero no se dispone de sus especificaciones ni de resultados de evaluación.

## Limitaciones y advertencias

- Licencia no disponible: la model card marca "More Information Needed", por lo que no puede confirmarse el uso comercial.
- Entrenado para una única tarea y un único robot: la tarea "Pick up the green object and put it in the marked compartment." y el robot `so_follower` definen el alcance; no hay evidencia de generalización a otras tareas, objetos o robots.
- Dataset pequeño: 36 episodios y 15.977 fotogramas, lo que limita la cobertura de posiciones, iluminación y distractores.
- Sin evaluación publicada: no existe tasa de éxito medida en robot real.
- Dependencia de la configuración de entrada: las cámaras deben llamarse exactamente `overhead` y `wrist` y capturar a 480x640 para coincidir con las claves de observación del entrenamiento.
- Riesgo de sobreajuste a la configuración experimental del autor (posición de cámaras, iluminación, tipo de objeto); no se han documentado sesgos pero sí una cobertura muy estrecha de la distribución.
- Idiomas: no disponible; la consigna textual usada en el entrenamiento está en inglés.
- Sin datos de cuantización: no se documentan versiones cuantizadas para despliegue en hardware limitado.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/yudai0209/so101_shuron_cyl_color36_canon_groot17
- Dataset de entrenamiento: https://huggingface.co/datasets/yudai0209/so101_shuron_cyl_color36_canon
- Visualizador del dataset (LeRobot Space): https://huggingface.co/spaces/lerobot/visualize_dataset?path=yudai0209/so101_shuron_cyl_color36_canon
- Repositorio GR00T de NVIDIA: https://github.com/NVIDIA/Isaac-GR00T
- Guía de GR00T en LeRobot: https://huggingface.co/docs/lerobot/main/en/groot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference

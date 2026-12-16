# robosta-tr02/act_so101_pick_place

## Resumen

`robosta-tr02/act_so101_pick_place` es una política de imitación para robótica basada en ACT (Action Chunking with Transformers), un método publicado en el paper arXiv:2304.13705 que predice bloques cortos de acciones en lugar de pasos individuales. El modelo lo ha entrenado y publicado el usuario `robosta-tr02` utilizando LeRobot, la librería de Hugging Face para aprendizaje automático en robótica del mundo real.

La política está especializada en una única tarea: coger un vial y colocarlo en una gradilla ("Pick up the vial and place it in the rack"). Consume el estado articular del robot (vector de 6 dimensiones) y dos cámaras (frontal y de muñeca, 480x640 RGB) y produce un vector de acción de 6 dimensiones. El entrenamiento se realizó sobre 10 episodios teleoperados (5948 fotogramas a 30 FPS) del dataset `robosta-tr02/so101_pick_place`.

Es relevante como ejemplo reproducible de un pipeline completo de imitación con LeRobot: incluye configuración de entrenamiento, comandos de despliegue (`lerobot-rollout`) y de reentrenamiento (`lerobot-train`), con pesos en formato safetensors de 51,7 millones de parámetros y un tamaño de repositorio de 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): transformer con codificador visual y decodificador de acciones por chunks |
| Parametros totales | 51.668.614 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (política de imitación por fotograma, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de robótica; sin capacidades lingüísticas) |
| Licencia | Apache-2.0 (según metadatos del Hub; la model card indica "More Information Needed") |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un backbone de visión (codificador de imágenes) con un transformer que genera "chunks" de acciones futuras (típicamente decenas de pasos) en lugar de una sola acción por inferencia. Esta predicción por bloques reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. El modelo recibe como entrada `observation.state` (6 valores) y dos imágenes RGB de 480x640 (`front` y `wrist`), y devuelve `action` (6 valores), correspondiente a un robot `so_follower`.

El entrenamiento se realizó con LeRobot 0.7.0 sobre el dataset `robosta-tr02/so101_pick_place`: 10 episodios, 5948 fotogramas a 30 FPS, tarea "Pick up the vial and place it in the rack". La configuración fue de 2000 pasos de entrenamiento, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta en la información disponible el uso de RLHF, DPO ni aumentos de datos adicionales.

## Capacidades

- Control robótico por imitación para una tarea concreta de pick-and-place (coger un vial y colocarlo en una gradilla).
- Entrada multimodal: estado articular del robot (6 dimensiones) más dos cámaras RGB (`front` y `wrist`) a 480x640.
- Salida de acciones continuas de 6 dimensiones por chunk, adecuada para robots `so_follower` (SO-101).
- Ejecución en bucle con `lerobot-rollout` sobre hardware real, con duración configurable.
- Reentrenamiento reproducible con `lerobot-train` usando el mismo pipeline y dataset.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Automatización de laboratorio: la política ejecuta la tarea de coger un vial y depositarlo en una gradilla, replicando una operación manual repetitiva de manipulación de muestras.
- Banco de pruebas de imitación con LeRobot: sirve como referencia reproducible para validar instalación, calibración de hardware y pipeline de entrenamiento antes de abordar tareas propias.
- Prototipado rápido de pick-and-place: con solo 10 episodios y 2000 pasos de entrenamiento, demuestra el coste mínimo para obtener una política funcional en una tarea acotada.
- Investigación en Action Chunking: permite reproducir el comportamiento de ACT (predicción por chunks) y comparar contra políticas que predicen acciones paso a paso.
- Integración en celdas robotizadas de bajo coste: al ejecutarse con LeRobot y un robot `so_follower`, encaja en montajes con hardware económico y cámaras USB estándar.
- Evaluación de robustez en manipulación: base para medir tasas de éxito ante cambios de posición del vial, iluminación o distractores, aunque el autor no haya publicado aún resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tabla de tasas de éxito por tarea ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 51,7 millones de parámetros y pesos safetensors de 0,2 GB, la huella en memoria es reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: el comando de entrenamiento de la model card usa `--policy.device=cuda`; no se especifican modelos concretos de GPU.
- GPU de consumo: por el tamaño de los pesos (0,2 GB), es viable en GPUs de consumo actuales, aunque no se documenta una lista concreta.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución en robot, `lerobot-train` para reentrenamiento). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otras políticas de imitación (por ejemplo, Diffusion Policy u otras variantes de ACT) ni datos de rendimiento que permitan establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una única tarea y un único tipo de robot (`so_follower`); no generaliza a otras tareas ni morfologías sin reentrenamiento.
- Dataset muy pequeño: 10 episodios y 5948 fotogramas; la robustez ante variaciones de posición, iluminación o distractores no está evaluada.
- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que no se puede garantizar su fiabilidad en producción.
- Dependencia de las cámaras: los nombres y la resolución de las cámaras deben coincidir exactamente con las claves de observación del entrenamiento (`front`, `wrist`, 480x640, 30 FPS).
- Licencia: los metadatos del Hub indican Apache-2.0, pero la model card marca la licencia como "More Information Needed"; conviene confirmar antes de uso comercial.
- Sin capacidades lingüísticas ni de razonamiento: no debe emplearse como modelo de lenguaje ni para tareas fuera de la manipulación robótica.
- Riesgo de sobreajuste al entorno de grabación: al provenir de teleoperación en un entorno concreto, el comportamiento fuera de ese contexto es incierto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/robosta-tr02/act_so101_pick_place
- Dataset de entrenamiento: https://huggingface.co/datasets/robosta-tr02/so101_pick_place
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=robosta-tr02/so101_pick_place
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference

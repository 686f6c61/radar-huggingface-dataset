# purpleoak/orange_cube_pick_place_box_5pos_50ep_v1_pc_diffusion

## Resumen

El modelo `orange_cube_pick_place_box_5pos_50ep_v1_pc_diffusion` es una política de control visuomotor entrenada con el método Diffusion Policy y empaquetada en el formato de LeRobot. Lo desarrolla el usuario `purpleoak` y resuelve una tarea robótica muy concreta de manipulación: coger un cubo naranja y depositarlo dentro de una caja. No es un modelo de lenguaje ni un modelo fundacional generalista, sino una política de imitación específica para un robot `so_follower` (familia SO-100/SO-101 de bajo coste) equipado con dos cámaras, una en la muñeca y otra frontal.

La arquitectura sigue el planteamiento de Diffusion Policy (Chi et al., 2023), que trata el control visuomotor como un proceso generativo de difusión: en lugar de predecir una única acción, el modelo genera una secuencia de acciones (chunk) de forma iterativa y suavizada, lo que mejora el comportamiento en tareas con contacto físico rico. El checkpoint contiene 277.840.246 parámetros y ocupa 1,1 GB en formato safetensors.

Es relevante en el contexto de la robótica open source de bajo coste: demuestra el flujo completo de LeRobot (grabación de datos, entrenamiento de políticas y despliegue en hardware real) con un dataset pequeño de 50 episodios y 14.936 frames a 30 FPS. Su utilidad práctica está acotada a replicar exactamente la tarea y configuración de cámara con las que fue entrenado; no se han publicado evaluaciones en robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política visuomotora generativa basada en difusión, empaquetada con LeRobot) |
| Parametros totales | 277.840.246 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje; consume observaciones por frame) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo robótico; la tarea se especifica con un prompt de texto fijo) |
| Licencia | no disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

La política emplea el enfoque Diffusion Policy: un modelo generativo que aprende la distribución de trayectorias de acción condicionada a las observaciones (estado del robot de 6 dimensiones y dos imágenes RGB de 3x480x640, una de muñeca y otra frontal) y produce acciones de 6 dimensiones. La salida es una secuencia de acciones suavizada, lo que reduce el ruido y mejora la estabilidad en tareas de manipulación con contacto.

El entrenamiento se realizó con LeRobot 0.7.1 durante 100.000 pasos, con batch size 8, optimizador Adam, learning rate 1e-4 y semilla 1000. El dataset de entrenamiento (`purpleoak/orange_cube_pick_place_box_5pos_v1_pc`) contiene 50 episodios, 14.936 frames a 30 FPS y una única tarea: "Pick up the orange cube and place it in the box". No se documenta el uso de RLHF, DPO ni ninguna técnica de refinamiento posterior; es aprendizaje por imitación puro supervisado sobre demostraciones.

## Capacidades

- Generación de trayectorias de acción de 6 dimensiones para un robot `so_follower` a partir de observaciones visuales y de estado.
- Manipulación visuomotora con contacto físico: agarre y colocación de un objeto en un contenedor.
- Control multimodal de entrada: combina estado propioceptivo (6 valores) con dos flujos de imagen (muñeca y frontal) a 480x640.
- Ejecución de una única tarea definida por el prompt "Pick up the orange cube and place it in the box".
- Despliegue mediante la CLI de LeRobot (`lerobot-rollout`) con estrategia base o de grabación de episodios.
- No soporta tool calling, function calling, razonamiento multi-paso simbólico, capacidades multilingües ni modo thinking; es una política de control, no un modelo generativo de texto.

## Casos de uso

- Replicación de la tarea pick-and-place: desplegar la política en un SO-100/SO-101 con la misma disposición de cámaras (muñeca y frontal a 640x480, 30 FPS) para coger un cubo naranja y meterlo en una caja, sirviendo como referencia de funcionamiento del pipeline Diffusion Policy.
- Base para fine-tuning con más episodios: partir de este checkpoint y entrenar con un dataset ampliado (más posiciones, iluminación variable, distractores) para mejorar la generalización, dado que el autor documenta el comando `lerobot-train` con `--policy.type=diffusion`.
- Docencia y formación en imitation learning: usar el par dataset + política como ejemplo mínimo reproducible (50 episodios, 14.936 frames) para enseñar el ciclo completo de LeRobot desde la grabación hasta el rollout.
- Benchmark interno de hardware de bajo coste: medir latencia de inferencia y tasa de éxito en un SO-100/SO-101 real para caracterizar el rendimiento de Diffusion Policy en GPUs de consumo.
- Evaluación de robustez ante variaciones de cámara: probar el mismo checkpoint con cambios de posición de cámara o de iluminación para cuantificar la sensibilidad de la política a la distribución de entrenamiento.
- Punto de partida para comparativas de métodos: contrastar Diffusion Policy frente a ACT o VQ-BeT sobre el mismo dataset y robot, usando esta política como baseline entrenado.
- Automatización de una celda de pick-and-place sencilla en laboratorio: integrar el rollout en un script que ejecute ciclos repetidos de la tarea para pruebas de fiabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito en robot real, ni comparaciones con otras políticas sobre el mismo dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 277,8 M de parámetros en fp32 el peso ronda 1,1 GB, por lo que en fp32 la inferencia cabe holgadamente en GPUs con 4-6 GB de VRAM, y aún menos en fp16/bf16 (estimación a partir del tamaño del checkpoint, no dato del autor).
- GPU recomendadas: no especificadas por el autor; el comando de entrenamiento usa `--policy.device=cuda`, por lo que se asume GPU NVIDIA. Para entrenamiento con batch 8 y dos cámaras a 480x640 conviene una GPU con al menos 8-12 GB de VRAM (estimación, no dato oficial).
- Cabe en GPU de consumo: sí, por tamaño de parámetros (RTX 3060 12 GB, RTX 4060 Ti, RTX 4090, etc.), aunque el cuello de botella real será el preprocesado de imagen a 480x640 y la latencia de control a 30 FPS.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=purpleoak/orange_cube_pick_place_box_5pos_50ep_v1_pc_diffusion`), y el stack de entrenamiento `lerobot-train`. No se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. El dataset está grabado a 30 FPS, lo que fija la frecuencia de control objetivo, pero el autor no publica latencias medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entradas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| orange_cube_pick_place_box_5pos_50ep_v1_pc_diffusion (este) | Diffusion Policy (LeRobot) | 277,8 M | Estado (6,) + 2 imágenes 3x480x640 | no disponible | Hugging Face |
| Políticas ACT de LeRobot (p. ej. `lerobot/act_*`) | Action Chunking Transformer | del orden de decenas de millones (variable por checkpoint) | Estado + imágenes | normalmente Apache-2.0 en los repos oficiales de LeRobot | Hugging Face |
| Políticas VQ-BeT de LeRobot | VQ-BeT (discretización + transformer) | variable por checkpoint | Estado + imágenes | normalmente Apache-2.0 en los repos oficiales de LeRobot | Hugging Face |
| Diffusion Policy original (Chi et al., 2023) | Diffusion Policy (referencia académica) | variable | Estado + imágenes | código de referencia público | Repos académicos |

La comparación cuantitativa de rendimiento no está disponible: este checkpoint no publica tasas de éxito ni métricas, y las alternativas citadas se entrenan sobre datasets distintos, por lo que no son directamente comparables sin reevaluación sobre el mismo conjunto de prueba.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una única tarea y un único objeto (cubo naranja) con cinco posiciones de colocación; no generaliza a otras tareas sin reentrenamiento.
- Sin evaluación publicada: no hay evidencia de tasa de éxito en robot real; el rendimiento en producción es desconocido.
- Dependencia de la configuración de cámara: los nombres de cámara (`wrist`, `front`) y las resoluciones (480x640, 30 FPS) deben coincidir exactamente con los del entrenamiento; cualquier cambio invalida la política.
- Dependencia del robot: diseñada para `so_follower`; usarla en otro robot requiere recalibración y probablemente reentrenamiento.
- Dataset pequeño: 50 episodios y 14.936 frames implican poca diversidad; se espera sobreajuste a posiciones, iluminación y fondo del entorno de grabación.
- Riesgo de fallo en contacto: aunque Diffusion Policy está pensada para tareas con contacto, no hay datos que cuantifiquen la robustez en agarres.
- Licencia no especificada: la model card deja la licencia como "More Information Needed", por lo que el uso comercial no está autorizado de forma explícita; conviene contactar con el autor antes de cualquier despliegue productivo.
- Sin datos de sesgos, alucinación o multilingüismo: no aplican en el sentido habitual de los modelos de lenguaje, pero sí la advertencia de que el modelo no razona ni interpreta instrucciones variables; el prompt de tarea es fijo.
- Fecha de creación futura en los metadatos (2026-12-07): conviene verificar la integridad y procedencia del repositorio antes de confiar en él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/purpleoak/orange_cube_pick_place_box_5pos_50ep_v1_pc_diffusion
- Dataset de entrenamiento: https://huggingface.co/datasets/purpleoak/orange_cube_pick_place_box_5pos_v1_pc
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=purpleoak/orange_cube_pick_place_box_5pos_v1_pc
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference

# WY1007/act_so101_green_cube

## Resumen

`WY1007/act_so101_green_cube` es una política de robótica basada en Action Chunking with Transformers (ACT), un método de aprendizaje por imitación publicado por Zhao et al. (2023) que predice secuencias cortas de acciones (chunks) en lugar de pasos individuales. El modelo lo ha entrenado el usuario WY1007 y se distribuye a través del Hub de Hugging Face con la librería LeRobot, el framework de Hugging Face para aprendizaje por imitación en robótica real.

La política está especializada en una única tarea: coger y colocar un cubo verde ("Pick up and place the green cube") con un robot SO-101 (variante `so_follower`). Consume el estado articular de 6 dimensiones y dos cámaras RGB de 480x640 (vista superior y vista de muñeca), y produce un vector de acción de 6 dimensiones. Con 51,7 millones de parámetros y un repositorio de 0,2 GB, es un modelo compacto pensado para ejecutarse en tiempo real a 30 FPS sobre hardware de consumo.

Es relevante como ejemplo reproducible de un pipeline completo de LeRobot: dataset de 50 episodios y 21.762 fotogramas, configuración de entrenamiento documentada (20.000 pasos, batch 8, AdamW, lr 1e-5) y comandos de despliegue listos para usar. No obstante, se trata de un artefacto de investigación sin evaluación publicada ni licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decoder de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control robótico) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT combina un backbone visual (típicamente ResNet) que procesa las dos cámaras de 3x480x640 con un transformer encoder-decoder que fusiona las características visuales, el estado articular de 6 dimensiones y una representación de la tarea. La salida es un chunk de acciones de dimensión 6 por paso, lo que reduce el error de compounding y suaviza el control. El modelo tiene 51,7 M de parámetros, coherente con la configuración estándar de ACT en LeRobot.

El entrenamiento se realizó sobre el dataset `WY1007/so101_cube_green_v1_20261204_003922`: 50 episodios, 21.762 fotogramas a 30 FPS, una única tarea de pick-and-place. Se ejecutaron 20.000 pasos con batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000, usando LeRobot 0.7.0. No se documenta aumento de datos, RLHF, DPO ni ninguna innovación adicional más allá del propio método ACT.

## Capacidades

- Control robótico de imitación para una tarea específica de pick-and-place de un cubo verde.
- Fusión multimodal de dos cámaras RGB (superior y de muñeca) con el estado articular del robot.
- Predicción de chunks de acción de 6 dimensiones para control a 30 FPS.
- Ejecución autónoma en bucle mediante `lerobot-rollout` con `--strategy.type=base`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Demostración docente de aprendizaje por imitación: sirve para ilustrar el pipeline completo de LeRobot (grabación, entrenamiento, rollout) en cursos y talleres de robótica.
- Prototipado rápido de pick-and-place: con 50 episodios y 20.000 pasos se obtiene una política funcional para validar la cadena hardware-software antes de escalar a tareas más complejas.
- Benchmark interno de referencia: útil como línea base de éxito en la tarea del cubo verde para comparar con políticas nuevas (Diffusion Policy, VQ-BeT, pi0) sobre el mismo robot SO-101.
- Investigación en manipulación con cámaras múltiples: permite estudiar el efecto de la vista de muñeca frente a la vista superior en el éxito de la tarea.
- Automatización de laboratorio de bajo coste: el tamaño del modelo (0,2 GB) y sus 51,7 M de parámetros permiten ejecutarlo en una GPU de consumo junto al robot.
- Recogida de datos activa: al ejecutarse con `lerobot-rollout` sin grabación, se puede usar para generar episodios de evaluación o para comparar distribuciones de acciones frente a las teleoperadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real ni tasas de éxito.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para 51,7 M de parámetros; holgadamente por debajo de 2 GB incluyendo buffers de las dos cámaras a 480x640.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA (RTX 3060, RTX 4090, A100, H100); también es viable en CPU para inferencia a baja frecuencia.
- Cabe en GPU de consumo: sí, en cualquier RTX o GTX moderna con al menos 4 GB de VRAM.
- Opciones de despliegue: `lerobot-rollout` (CLI oficial) con `--policy.path=WY1007/act_so101_green_cube`; integración en scripts Python mediante la API de LeRobot.
- Latencia y throughput: no disponibles; el control opera a 30 FPS según la configuración del dataset, pero no se documenta latencia medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WY1007/act_so101_green_cube | 51,7 M | no aplica | Pick-and-place cubo verde (SO-101) | no disponible | Hugging Face Hub |
| ACT original (Zhao et al., 2023) | ~80 M (config. paper) | no aplica | Varias tareas ALOHA | MIT (código) | Paper + código |
| Diffusion Policy (Chi et al., 2023) | variable | no aplica | Manipulación diversa | MIT (código) | Paper + código |
| Políticas LeRobot ACT genéricas | ~51 M | no aplica | Tareas específicas por dataset | variable | Hugging Face Hub |

La comparación con el ACT original es aproximada: la configuración exacta del paper no coincide con la de LeRobot, y este modelo está especializado en una sola tarea frente a los conjuntos multi-tarea de ALOHA.

## Limitaciones y advertencias

- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que se desconoce su fiabilidad fuera del dataset de entrenamiento.
- Licencia no declarada: no se puede asumir uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Especialización extrema: solo funciona con el robot `so_follower`, dos cámaras concretas (`top`, `wrist`) y la tarea del cubo verde; cualquier cambio de objeto, iluminación o posición requiere reentrenamiento.
- Dataset pequeño: 50 episodios y 21.762 fotogramas son insuficientes para generalizar a variaciones de fondo, distractores o posiciones no vistas.
- Sin información sobre sesgos: al ser un modelo de control, los sesgos se manifiestan como fallos sistemáticos de agarre o aproximación, no documentados.
- Riesgo de sobreajuste al entorno de grabación: la política puede fallar si cambian las cámaras, la calibración o la mesa.
- No es un modelo de lenguaje: no admite prompts textuales libres, tool calling ni razonamiento; la única entrada textual es la etiqueta de tarea usada en el entrenamiento.
- Dependencia de la versión de LeRobot: entrenado con 0.7.0; versiones distintas pueden requerir ajustes en la carga de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WY1007/act_so101_green_cube
- Dataset de entrenamiento: https://huggingface.co/datasets/WY1007/so101_cube_green_v1_20261204_003922
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=WY1007/so101_cube_green_v1_20261204_003922
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference

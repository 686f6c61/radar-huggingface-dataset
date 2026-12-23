# rliao569/act50

## Resumen

`rliao569/act50` es una política de imitación robótica basada en Action Chunking with Transformers (ACT), un método de aprendizaje por imitación que predice secuencias cortas de acciones ("action chunks") en lugar de pasos individuales. El modelo ha sido entrenado y publicado en el Hub mediante LeRobot, la librería de Hugging Face para aprendizaje automático en robótica del mundo real, y está asociado al paper arXiv:2304.13705.

Con 51.668.614 parámetros y un tamaño de repositorio de 0,2 GB, la política está especializada en una única tarea: "Pick up the bird and put it in the bowl". Consume el estado del robot (vector de 6 dimensiones) y dos cámaras (vista superior y de muñeca, 480x640) para producir un vector de acción de 6 dimensiones. Es relevante porque muestra el flujo completo de entrenamiento y despliegue de LeRobot sobre un robot `so_follower`, y sirve como referencia práctica para quienes trabajan en manipulación robótica con datos de teleoperación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de política robótica, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Tipo de robot | so_follower |
| Camaras | top, wrist |
| Entradas | observation.state (6,), observation.images.top (3, 480, 640), observation.images.wrist (3, 480, 640) |
| Salidas | action (6,) |
| Dataset de entrenamiento | rliao569/so101_bird (100 episodios, 51.262 frames, 30 FPS) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un codificador de observaciones (procesa el estado del robot y las imágenes de dos cámaras) con un transformer que predice un "chunk" de acciones futuras en lugar de una sola acción. Esta predicción por bloques reduce el error de acumulación típico de las políticas paso a paso y mejora la estabilidad en tareas de manipulación. El modelo sigue el esquema estándar ACT implementado en LeRobot.

El entrenamiento se realizó sobre el dataset `rliao569/so101_bird`, con 100 episodios, 51.262 frames a 30 FPS y la tarea "Pick up the bird and put it in the bowl". La configuración fue: 90.000 pasos de entrenamiento, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000, usando LeRobot 0.7.2. No se especifica en la información disponible si hubo aumento de datos, regularización o entrenamiento con datos sintéticos.

## Capacidades

- Política de imitación robótica para manipulación: predice acciones de 6 dimensiones a partir del estado del robot y dos cámaras.
- Predicción de chunks de acciones (no paso a paso), lo que aporta estabilidad en la ejecución.
- Procesamiento visual con dos vistas simultáneas (cámara superior y de muñeca).
- Ejecución de una única tarea entrenada: "Pick up the bird and put it in the bowl".
- Integración con LeRobot para despliegue en robot `so_follower` mediante `lerobot-rollout`.
- No dispone de tool calling, agentes, razonamiento textual, capacidades multilingües ni modo de pensamiento (no es un modelo de lenguaje).
- No se reportan capacidades de generalización a otras tareas u objetos distintos de los del dataset de entrenamiento.

## Casos de uso

- Manipulación robótica pick-and-place en laboratorio: el modelo ejecuta la tarea de recoger un pájaro y colocarlo en un cuenco sobre un robot `so_follower`, usando las dos cámaras para localizar el objeto y el estado articular para controlar el brazo. Es adecuado porque fue entrenado específicamente para esa tarea con 100 episodios de teleoperación.
- Reproducción de referencia para validar un pipeline LeRobot: sirve para verificar que la instalación de LeRobot, la calibración del robot y las cámaras funcionan correctamente antes de entrenar políticas propias, ejecutando `lerobot-rollout` con `--strategy.type=base`.
- Base para fine-tuning en tareas similares: el checkpoint puede reentrenarse con `lerobot-train --policy.type=act` sobre un dataset propio de manipulación, partiendo de una configuración de hiperparámetros ya validada (90k pasos, lr 1e-5, batch 8).
- Investigación en aprendizaje por imitación: permite reproducir el método ACT del paper arXiv:2304.13705 en un entorno real con datos abiertos, comparando tasas de éxito con otras políticas.
- Benchmarking de hardware de inferencia robótica: con 51,7 M de parámetros y 0,2 GB de pesos, es un modelo ligero para medir latencia de inferencia en GPUs de consumo o en el propio robot.
- Demostración educativa de flujos end-to-end en robótica: desde la grabación de datos teleoperados hasta el despliegue, usando la documentación oficial de LeRobot como guía.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que aún no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors (0,2 GB de repo), la inferencia cabe holgadamente en GPUs de consumo (por debajo de 1-2 GB en FP32, menos aún en FP16/BF16).
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; el entrenamiento se realizó con `--policy.device=cuda`, pero no se especifica el modelo de GPU usado.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (RTX 3060 o superior) e incluso en hardware embebido con aceleración adecuada, aunque no se aportan medidas concretas.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), con soporte de cámaras OpenCV a 640x480 y 30 FPS. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles. El modelo se ejecuta a 30 FPS según la tasa del dataset, pero no se reportan medidas de latencia real.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia cualitativa, otras políticas de imitación del ecosistema LeRobot (por ejemplo, Diffusion Policy o SmolVLA) cubren tareas similares, pero no se aportan datos de parámetros, contexto ni rendimiento para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rliao569/act50 | 51.668.614 | no aplica | sin evaluación publicada | no disponible | Hugging Face Hub |
| Alternativas LeRobot (Diffusion Policy, SmolVLA) | no disponible | no aplica | no disponible | no disponible | Hugging Face Hub |

## Limitaciones y advertencias

- La licencia no está especificada en la model card ("More Information Needed"), por lo que el uso comercial queda sin garantía legal hasta que el autor la defina.
- El modelo está entrenado para una única tarea y un único tipo de robot (`so_follower`); no se espera generalización a otras tareas, objetos o morfologías sin reentrenamiento.
- No hay resultados de evaluación publicados: se desconoce la tasa de éxito real en robot.
- Depende de la configuración exacta de cámaras (nombres `top` y `wrist`, resolución 480x640, 30 FPS); un cambio en la disposición o calibración de las cámaras puede degradar el rendimiento.
- La política consume el estado articular de 6 dimensiones del robot; diferencias en la cinemática o en la calibración del `so_follower` pueden invalidar las acciones predichas.
- Riesgo de sobreajuste al dataset de 100 episodios y a las condiciones de iluminación, posiciones de objeto y fondo presentes en la grabación.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni capacidades multilingües.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rliao569/act50
- Dataset de entrenamiento: https://huggingface.co/datasets/rliao569/so101_bird
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=rliao569/so101_bird
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference

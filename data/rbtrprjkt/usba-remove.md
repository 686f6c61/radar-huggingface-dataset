# rbtrprjkt/usba-remove

## Resumen

`rbtrprjkt/usba-remove` es una política de imitación basada en ACT (Action Chunking with Transformers) entrenada con LeRobot para una tarea robótica concreta: manipular un conector USB-A y colocarlo en un contenedor de plástico. El modelo predice fragmentos de acción (*action chunks*) de dimensión 7 a partir de observaciones compuestas por el estado del robot (21 valores) y cuatro cámaras RGB de 480x640 (vista superior, vista inferior y dos muñecas). El autor es `rbtrprjkt` y el repositorio tiene 51.736.199 parámetros en formato safetensors, con un tamaño total de 0,2 GB.

Es relevante porque ejemplifica el flujo actual de *imitation learning* de bajo coste: un dataset pequeño (120 episodios, 28.437 fotogramas a 30 FPS) y 100.000 pasos de entrenamiento producen una política desplegable en un robot `widowxai_follower_robot` mediante la CLI de LeRobot. No es un modelo de lenguaje: es un controlador visual-motor específico de tarea, con licencia Apache 2.0 y sin resultados de evaluación publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer de imitación con codificador visual |
| Parametros totales | 51.736.199 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación por paso de control) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin entrada/salida de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Especificaciones adicionales de entrada y salida:

| Feature | Tipo | Forma |
|---|---|---|
| `observation.state` | STATE | (21,) |
| `observation.images.cam_high` | VISUAL | (3, 480, 640) |
| `observation.images.cam_low` | VISUAL | (3, 480, 640) |
| `observation.images.cam_left_wrist` | VISUAL | (3, 480, 640) |
| `observation.images.cam_right_wrist` | VISUAL | (3, 480, 640) |
| `action` | ACTION | (7,) |

Cámaras declaradas en la model card (incluye variantes de profundidad, aunque las features de entrada listadas solo incluyen RGB): `cam_high`, `cam_high_depth`, `cam_low`, `cam_low_depth`, `cam_left_wrist`, `cam_left_wrist_depth`, `cam_right_wrist`, `cam_right_wrist_depth`.

## Arquitectura y entrenamiento

ACT es un método de *imitation learning* presentado en el paper arXiv:2304.13705 que predice secuencias cortas de acciones en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad del control. La política combina un codificador visual (procesa las cuatro vistas de 480x640) con un transformer que fusiona las representaciones de imagen con el vector de estado del robot de 21 dimensiones y emite un vector de acción de 7 dimensiones. La model card no detalla el número de capas, dimensión de embedding ni tamaño de los *chunks* de acción.

El entrenamiento se realizó con LeRobot 0.6.2 sobre el dataset `rbtrprjkt/usba-remove120`: 120 episodios, 28.437 fotogramas a 30 FPS, con dos tareas descritas ("Pick the USB-A connector and place in the plastic container" y "Remove the USB_A connector and place in the plastic container"). Configuración: 100.000 pasos, batch size 32, optimizador AdamW, learning rate 1e-5, semilla 1000. No se indica si hubo aumento de datos, normalización de acciones ni refuerzo posterior; tampoco se documenta la composición exacta de las trayectorias de teleoperación.

## Capacidades

- Control robótico por imitación visual-motor para el robot `widowxai_follower_robot`.
- Predicción de *action chunks* de 7 dimensiones (posición/orientación y pinza, según la convención del robot).
- Fusión de cuatro vistas RGB simultáneas (superior, inferior y dos muñecas) con el estado proprioceptivo de 21 valores.
- Ejecución de dos tareas de manipulación: recoger el conector USB-A y retirarlo, colocándolo en un contenedor de plástico.
- Despliegue mediante `lerobot-rollout` con estrategia `base` y control de duración en segundos.
- Reentrenamiento con `lerobot-train` usando `--policy.type=act`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No se documenta modo de pensamiento ni procesamiento de audio.

## Casos de uso

- Automatización de una celda de ensamblaje USB: la política ejecuta la secuencia de agarre y depósito sobre el robot `widowxai_follower_robot` a 30 FPS, usando las cuatro cámaras para localizar el conector y el contenedor.
- Reciclaje o clasificación de conectores: el modelo puede integrarse en una estación que retire conectores USB-A de una bandeja y los deposite en un contenedor, con la tarea "Remove the USB_A connector and place in the plastic container".
- Base para *fine-tuning* en tareas de manipulación similares: con 51,7 M de parámetros y 0,2 GB de pesos, se puede reentrenar con `lerobot-train` sobre un dataset propio de pocos centenares de episodios.
- Validación de pipelines de imitación en laboratorio: sirve como referencia reproducible (semilla 1000, AdamW, lr 1e-5, 100.000 pasos) para comparar configuraciones de ACT con LeRobot 0.6.2.
- Demostración de teleoperación a política: permite grabar episodios con las cámaras `cam_high`, `cam_low`, `cam_left_wrist` y `cam_right_wrist` y desplegar inmediatamente con `lerobot-rollout --strategy.type=base`.
- Investigación en *action chunking*: el modelo permite estudiar el efecto de predecir fragmentos de acción frente a pasos individuales en una tarea de pick-and-place con contacto físico.
- Prototipado de robótica de bajo coste: al caber en 0,2 GB y ejecutarse con LeRobot en CUDA, es viable en estaciones de trabajo con GPU consumer para pruebas de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito, número de ensayos ni métricas de latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 M de parámetros y pesos en safetensors de 0,2 GB, la huella de pesos es inferior a 1 GB en fp32, pero el consumo real depende del codificador visual y del *batch* de cámaras.
- GPU recomendadas: no disponible; el ejemplo de entrenamiento usa `--policy.device=cuda`, sin especificar modelo de GPU.
- Cabe en GPU consumer: previsiblemente sí por tamaño de pesos, aunque no hay confirmación del autor ni datos de memoria pico.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia, `lerobot-train` para entrenamiento). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible. La única referencia temporal es la tasa de captura del dataset, 30 FPS, y la duración de ejecución configurable con `--duration=60`.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia cualitativa, ACT (arXiv:2304.13705) es la arquitectura base frente a alternativas de imitación como Diffusion Policy o VQ-BeT, pero esta ficha no incluye métricas de esas alternativas ni resultados de este checkpoint concreto, por lo que no se presenta tabla comparativa con números.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rbtrprjkt/usba-remove (ACT) | 51.736.199 | no aplica | sin evaluación publicada | apache-2.0 | Hugging Face |
| Alternativas de imitación (Diffusion Policy, VQ-BeT) | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con 120 episodios de teleoperación de un único operador y robot, la política hereda las posiciones, iluminación y objetos presentes en ese dataset.
- Riesgo de fallo por generalización limitada: la tarea está acotada a un conector USB-A y un contenedor de plástico concretos; cambios de posición, iluminación, distractores o un robot distinto del `widowxai_follower_robot` pueden degradar el éxito.
- Sin evaluación: no hay tasa de éxito publicada, por lo que no se puede garantizar fiabilidad en producción.
- Dependencia de hardware y calibración: el despliegue exige que los nombres e índices de cámara coincidan con las claves de observación (`cam_high`, `cam_low`, `cam_left_wrist`, `cam_right_wrist`) y que el robot esté calibrado.
- Discrepancia en cámaras: la model card declara ocho cámaras (incluyendo variantes `_depth`), pero las features de entrada listadas solo incluyen cuatro RGB; conviene verificar qué entradas consume realmente el checkpoint.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantía; no hay cláusulas adicionales documentadas.
- No es un modelo de lenguaje: no admite prompts de texto libre, tool calling ni razonamiento; la única entrada textual es el parámetro `--task` de la CLI.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay señales de mantenimiento ni de soporte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rbtrprjkt/usba-remove
- Dataset de entrenamiento: https://huggingface.co/datasets/rbtrprjkt/usba-remove120
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=rbtrprjkt/usba-remove120
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference

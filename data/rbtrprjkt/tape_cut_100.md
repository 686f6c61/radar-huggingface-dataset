# rbtrprjkt/tape_cut_100

## Resumen

`rbtrprjkt/tape_cut_100` es una política de imitación basada en ACT (Action Chunking with Transformers) entrenada con LeRobot 0.6.2 sobre el dataset `rbtrprjkt/tape_cut_100`. No es un modelo de lenguaje: es un modelo de robótica que consume observaciones multimodales (estado articular y cuatro cámaras, dos de ellas con profundidad) y predice acciones de 7 dimensiones para un robot `widowxai_follower_robot`. La tarea aprendida es coger una herramienta de corte personalizada y cortar cinta negra sobre una caja.

El modelo tiene 51.736.199 parámetros y un tamaño de repositorio de 0.2 GB en formato safetensors. ACT predice "chunks" de acciones cortas en lugar de pasos individuales, lo que reduce el error de acumulación en tareas de manipulación y suele lograr tasas de éxito altas con datos de teleoperación. Es relevante porque ejemplifica el flujo actual de políticas robóticas open source: dataset + entrenamiento + política publicados en el Hub con licencia Apache 2.0 y reproducibles mediante la CLI de LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.736.199 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación por chunk de acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice secuencias cortas de acciones (action chunks) en lugar de una acción por paso. La política recibe como entrada `observation.state` con forma `(21,)` y cuatro imágenes RGB de `(3, 480, 640)` —`cam_high`, `cam_low`, `cam_left_wrist` y `cam_right_wrist`—, además de sus versiones de profundidad (`cam_high_depth`, `cam_low_depth`, `cam_left_wrist_depth`, `cam_right_wrist_depth`). La salida es `action` con forma `(7,)`, correspondiente a los grados de libertad del robot `widowxai_follower_robot`.

El entrenamiento se realizó sobre el dataset `rbtrprjkt/tape_cut_100`: 100 episodios, 68.048 frames a 30 FPS, con las tareas "Pick the custom knife tool, and cut black tape on box" y "Pick the custom knife tool, and cut the black tape on box". La configuración fue de 100.000 pasos, batch size 32, optimizador AdamW, learning rate 1e-5 y semilla 1000, usando LeRobot 0.6.2. No se documenta el número total de tokens ni composición del dataset más allá de los episodios y frames indicados.

## Capacidades

- Generación de acciones de manipulación robótica de 7 dimensiones a partir de observaciones visuales y de estado.
- Predicción por chunks de acciones, lo que reduce el error acumulado frente a políticas paso a paso.
- Fusión de cuatro vistas de cámara (alta, baja y dos muñecas) con información de profundidad.
- Ejecución de una tarea concreta de corte de cinta sobre caja con una herramienta personalizada.
- Integración nativa con el ecosistema LeRobot (`lerobot-rollout` y `lerobot-train`).
- No dispone de capacidades de lenguaje, tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Automatización de tareas de corte en línea de montaje: la política ejecuta la secuencia de coger la herramienta y cortar la cinta sobre la caja usando las cuatro cámaras como entrada, adecuada para celdas donde la tarea está acotada y el objeto es siempre el mismo.
- Prototipado rápido de políticas de imitación: sirve como referencia reproducible para validar el pipeline de LeRobot (grabación de datos, entrenamiento y despliegue) antes de escalar a tareas propias.
- Investigación en action chunking: permite comparar el efecto de distintos tamaños de chunk y configuraciones de cámara sobre la tasa de éxito en una tarea de manipulación concreta.
- Benchmark interno de hardware robótico: al estar entrenada para un `widowxai_follower_robot` concreto, se puede usar para medir latencia y estabilidad del lazo de control en ese robot.
- Generación de datos sintéticos o aumentados: las trayectorias predichas por la política pueden servir como base para ampliar el dataset con variaciones de posición o iluminación.
- Docencia en robótica de imitación: el repositorio incluye comandos completos de rollout y entrenamiento, lo que facilita usarlo como ejemplo práctico en cursos y talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 M de parámetros y cuatro cámaras de 480x640 más mapas de profundidad, el cuello de botella previsible es el procesamiento visual más que el peso de los parámetros.
- GPU recomendadas: no disponible; el comando de entrenamiento de la model card usa `--policy.device=cuda`, por lo que se asume GPU NVIDIA con CUDA.
- Cabe en GPU de consumo: no disponible de forma explícita, aunque el tamaño del repositorio (0,2 GB) sugiere que sí en GPUs consumer con suficiente VRAM para las cuatro cámaras.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución en robot, `lerobot-train` para reentrenamiento); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otras políticas ACT, Diffusion Policy ni otros modelos de robótica del ecosistema LeRobot.

## Limitaciones y advertencias

- La política está entrenada para un robot concreto (`widowxai_follower_robot`) y un conjunto exacto de cámaras (`cam_high`, `cam_high_depth`, `cam_low`, `cam_low_depth`, `cam_left_wrist`, `cam_left_wrist_depth`, `cam_right_wrist`, `cam_right_wrist_depth`); cambiar el robot o las cámaras invalida el modelo.
- La tarea está acotada a "Pick the custom knife tool, and cut black tape on box"; no generaliza a otras tareas sin reentrenamiento.
- No hay resultados de evaluación publicados, por lo que no se conoce la tasa de éxito real en robot.
- El dataset de entrenamiento es pequeño (100 episodios, 68.048 frames), lo que puede limitar la robustez ante cambios de iluminación, posiciones de objetos o distractores.
- Riesgo de sobreajuste a las condiciones de captura del dataset; no se documentan variaciones de dominio.
- Licencia Apache 2.0: permite uso comercial con atribución, pero no se ofrecen garantías sobre el comportamiento del modelo en producción.
- No dispone de capacidades de lenguaje ni de razonamiento simbólico; cualquier requisito de interpretación textual o tool calling queda fuera de su alcance.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rbtrprjkt/tape_cut_100
- Dataset de entrenamiento: https://huggingface.co/datasets/rbtrprjkt/tape_cut_100
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=rbtrprjkt/tape_cut_100
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference

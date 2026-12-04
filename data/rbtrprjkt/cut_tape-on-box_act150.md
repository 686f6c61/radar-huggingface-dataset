# rbtrprjkt/cut_tape-on-box_act150

## Resumen

`cut_tape-on-box_act150` es una política de aprendizaje por imitación entrenada con el método Action Chunking with Transformers (ACT), publicado en el paper arXiv:2304.13705, y empaquetada con la librería LeRobot de Hugging Face. El modelo resuelve una única tarea robótica de manipulación: coger un cúter de utilidad y cortar la cinta negra de una caja de cartón. Lo desarrolla el usuario rbtrprjkt y se distribuye con licencia Apache 2.0.

A diferencia de los modelos de lenguaje, no es un modelo generativo de texto: es una política visomotora que consume el estado articular del robot (7 dimensiones) y cuatro cámaras RGB de 480x640 y produce un vector de acción de 7 dimensiones. El checkpoint tiene 51.721.863 parámetros y un tamaño de repositorio de 0,2 GB, lo que lo sitúa en el rango de políticas ligeras ejecutables en tiempo real.

Su relevancia es acotada: es un ejemplo práctico de flujo de trabajo LeRobot de extremo a extremo (grabación de datos, entrenamiento de 150.000 pasos y despliegue con `lerobot-rollout`) sobre un robot WidowX AI follower. No se han publicado resultados de evaluación en robot real, por lo que su utilidad como referencia es metodológica más que de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decoder de acciones |
| Parametros totales | 51.721.863 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de horizonte de acción por chunk) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | WidowX AI follower (`widowxai_follower_robot`) |
| Entradas | `observation.state` (7,), 4 cámaras RGB (3, 480, 640) |
| Salidas | `action` (7,) |
| Frecuencia de datos | 30 FPS |
| Framework | LeRobot 0.6.2 |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice trozos de acción (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y estabiliza el control. La política combina un encoder visual para cada una de las cuatro cámaras (`cam_high`, `cam_low`, `cam_left_wrist`, `cam_right_wrist`), un encoder del estado articular de 7 dimensiones y un transformer que genera la secuencia de acciones. El paper original de ACT introduce además una estrategia de entrenamiento con ruido temporal (temporal ensembling) para suavizar las predicciones.

El entrenamiento se realizó sobre el dataset `rbtrprjkt/cut-tape-on-box`, con 60 episodios, 53.826 fotogramas a 30 FPS y una única tarea: "Pick the custom utility knife and cut the black tape on the cardboard box". La configuración fue de 150.000 pasos, batch size 32, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta uso de RLHF, DPO ni datos sintéticos; es aprendizaje supervisado puro a partir de teleoperación.

## Capacidades

- Control visomotor para una tarea de manipulación concreta: coger un cúter y cortar cinta en una caja.
- Fusión de cuatro vistas de cámara (alta, baja y dos muñecas) con el estado articular del robot.
- Predicción de chunks de acción para control continuo a 30 FPS.
- Ejecución en bucle cerrado sobre el robot mediante `lerobot-rollout`.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera de la política robótica.

## Casos de uso

- Automatización de una celda de empaquetado: la política puede ejecutar de forma autónoma la secuencia de coger el cúter y cortar la cinta de una caja, sustituyendo la teleoperación en tareas repetitivas de preparación de pedidos.
- Referencia para entrenar políticas ACT propias: el repositorio sirve como plantilla de configuración (dataset, hiperparámetros, formato de observaciones) para equipos que quieran replicar el flujo con sus propios datos.
- Prueba de integración de LeRobot en un WidowX AI: permite validar el pipeline completo de grabación, entrenamiento y despliegue antes de invertir en datasets mayores.
- Investigación en aprendizaje por imitación: útil para estudiar la sensibilidad de ACT al número de episodios (60 en este caso) y al número de cámaras.
- Docencia y demos de robótica: ejemplo reproducible de política visomotora ligera (0,2 GB) que cabe en un portátil con GPU consumer para inferencia.
- Benchmark interno de tareas de corte: sirve como línea base para comparar variantes de ACT con más datos o con aumentos de datos en la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB con los pesos en safetensors; el cuello de botella es el procesamiento de cuatro cámaras a 480x640 y 30 FPS.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; una RTX 3060, RTX 4060 o RTX 4090 son suficientes para inferencia en tiempo real.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas de gama media.
- Opciones de despliegue: `lerobot-rollout` (CLI oficial), integración con el stack LeRobot; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput: no disponibles; dependen de la GPU, del driver de las cámaras y de la frecuencia de control del robot (los datos se grabaron a 30 FPS).

## Comparativa con modelos similares

| Modelo | Parametros | Entradas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cut_tape-on-box_act150 | 51,7 M | estado 7D + 4 cámaras | cortar cinta en caja | Apache 2.0 | Hugging Face |
| Políticas ACT de LeRobot (genéricas) | variable | estado + cámaras | múltiples tareas | Apache 2.0 | Hugging Face / LeRobot |
| Políticas Diffusion Policy | no disponible | estado + cámaras | manipulación | variable | Hugging Face |
| Políticas VLA (p. ej. OpenVLA) | miles de millones | imágenes + instrucción textual | manipulación general | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo para este checkpoint concreto; la comparación se limita a parámetros, entradas y licencia.

## Limitaciones y advertencias

- Sin resultados de evaluación publicados: no hay evidencia cuantitativa de tasa de éxito en robot real.
- Dataset muy pequeño: 60 episodios para una única tarea, lo que limita la generalización a posiciones, iluminación o distracciones distintas.
- Especialización extrema: la política solo sabe ejecutar la tarea de cortar cinta; no es reutilizable para otras manipulaciones sin reentrenamiento.
- Dependencia del hardware: requiere un WidowX AI follower y exactamente las cuatro cámaras con los nombres `cam_high`, `cam_low`, `cam_left_wrist` y `cam_right_wrist`.
- Riesgo de sobreajuste al entorno de grabación; no se documentan aumentos de datos ni variaciones.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación hace recomendable validar en el entorno de destino antes de producción.
- No aplica sesgo lingüístico ni alucinación textual, pero sí puede fallar de forma silenciosa ante objetos o condiciones fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rbtrprjkt/cut_tape-on-box_act150
- Dataset de entrenamiento: https://huggingface.co/datasets/rbtrprjkt/cut-tape-on-box
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=rbtrprjkt/cut-tape-on-box

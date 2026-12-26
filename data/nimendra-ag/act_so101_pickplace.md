# nimendra-ag/act_so101_pickplace

## Resumen

`nimendra-ag/act_so101_pickplace` es una política de imitación entrenada con el método Action Chunking with Transformers (ACT), publicado en el artículo arXiv:2304.13705 y distribuida a través de la librería LeRobot de Hugging Face. El modelo toma el estado articular de un brazo robot `so_follower` (vector de 6 componentes) junto con dos cámaras RGB de 640x480 (muñeca y vista superior) y produce comandos de acción también de 6 componentes. En lugar de predecir un único paso, predice trozos cortos de acciones, lo que reduce el error de acumulación en tareas de manipulación.

El autor es el usuario `nimendra-ag` y el modelo está especializado en una única tarea: «Pick up the black block and place it in the bowl». Se entrenó sobre el conjunto de datos `nimendra-ag/so101_stemlink_pickplace`, con 50 episodios y 29 142 fotogramas a 30 FPS, durante 25 000 pasos con AdamW y una tasa de aprendizaje de 1e-5. El repositorio ocupa 0,2 GB y los metadatos del Hub indican 51 668 614 parámetros en los pesos completos.

Su relevancia es acotada pero práctica: es un ejemplo reproducible y ligero de extremo a extremo de una política de robótica del mundo real en el ecosistema LeRobot, con el que se puede ejecutar directamente `lerobot-rollout` sobre hardware SO-101. No es un modelo de lenguaje ni multimodal de propósito general; es un controlador de política entrenado para una tarea concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de acción con chunking (ACT) |
| Parametros totales | 51 668 614 (metadatos del Hub, pesos completos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación por fotograma; sin ventana textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors a precisión de entrenamiento) |
| Idiomas soportados | no disponible (no aplica: entrada visual y de estado, salida de acciones) |
| Licencia | no disponible (la model card indica «More Information Needed») |
| Formato de pesos | safetensors (librería `lerobot`) |
| Pipeline | robotics |
| Tipo de robot | `so_follower` |
| Cámaras | `wrist`, `top` (640x480, RGB, 3 canales) |
| Entrada de estado | `observation.state`, forma `(6,)` |
| Salida de acción | `action`, forma `(6,)` |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de un único paso. La arquitectura combina un codificador de observaciones visuales con un transformer que modela la secuencia de acciones, de modo que la política integra la historia reciente de imágenes y estado antes de emitir un chunk. Esta formulación reduce el problema de horizonte largo y mitiga el error de composición que aparece cuando se encadenan predicciones paso a paso.

El entrenamiento se realizó íntegramente sobre teleoperación del robot `so_follower`: 50 episodios, 29 142 fotogramas a 30 FPS, una única tarea («Pick up the black block and place it in the bowl») y 25 000 pasos de optimización con AdamW a 1e-5, lote de 32, semilla 1000 y LeRobot 0.7.1. El conjunto de datos es `nimendra-ag/so101_stemlink_pickplace`. No se indica en la información disponible si hubo fases de RLHF, DPO ni ningún otro ajuste posterior; tampoco se detallan los datos de preentrenamiento del backbone visual más allá de lo que implica el uso de ACT dentro de LeRobot.

## Capacidades

- Control robótico de manipulación por imitación: genera comandos de acción de 6 componentes a partir de estado articular y dos vistas de cámara.
- Predicción de chunks de acción: emite secuencias cortas de acciones en lugar de pasos individuales, lo que estabiliza la ejecución.
- Fusión de dos cámaras RGB (muñeca y vista superior) con el estado propioceptivo del brazo.
- Ejecución de una tarea concreta de pick-and-place: recoger un bloque negro y depositarlo en un cuenco.
- Integración directa con LeRobot: `lerobot-rollout` para ejecución en robot y `lerobot-train` para reentrenamiento o ajuste.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, tool calling, agentes ni capacidades multilingües: no es un modelo de lenguaje.
- No hay modo de razonamiento interno ni etiquetas think: la salida es tensorial de acciones.

## Casos de uso

- Automatización de una celda de pick-and-place con robot SO-101: la política se ejecuta con `lerobot-rollout --policy.path=nimendra-ag/act_so101_pickplace --task="Pick up the black block and place it in the bowl."` y controla el brazo a 30 FPS con dos cámaras. Es adecuado porque está entrenado específicamente para esa tarea y ese tipo de robot.
- Prototipado de flujos de imitación en laboratorio: sirve como referencia para validar una canalización LeRobot completa (calibración, grabación, entrenamiento y despliegue) antes de invertir en datasets propios.
- Punto de partida para ajuste con datos propios: el repositorio incluye los hiperparámetros (25 000 pasos, AdamW, 1e-5, lote 32) y el comando `lerobot-train --policy.type=act`, lo que permite reentrenar sobre un dataset nuevo del mismo formato.
- Evaluación de infraestructura de inferencia robótica: con 51,7 millones de parámetros y 0,2 GB de pesos, el modelo cabe en una GPU de consumo y permite medir latencia de política en tiempo real antes de escalar a modelos mayores.
- Reproducción de experimentos de ACT: útil para comparar curvas de aprendizaje y estabilidad con el artículo arXiv:2304.13705 en un caso concreto con dos cámaras y 50 episodios.
- Docencia y demostraciones de aprendizaje por imitación: el modelo y su dataset asociado (50 episodios, 29 142 fotogramas) se pueden visualizar con el visor de datasets de LeRobot y sirven para explicar el ciclo completo de datos teleoperados a política desplegada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye la sección de evaluación con la plantilla vacía y la nota explícita de que todavía no se han proporcionado resultados de evaluación para esta política. No hay tasas de éxito por tarea, ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51 668 614 parámetros y pesos en safetensors (aproximadamente 0,2 GB en el repositorio) el modelo es muy ligero, pero el consumo real depende del tamaño de lote, del backbone visual y de la resolución de las dos cámaras (640x480).
- GPU recomendadas: no se indica ninguna en la documentación. La guía de LeRobot usa `--policy.device=cuda` para entrenamiento, lo que presupone una GPU NVIDIA con CUDA.
- GPU de consumo: por el tamaño de pesos (0,2 GB) es razonable esperar que quepa en cualquier GPU de consumo moderna con varios GB de VRAM, pero no hay datos oficiales que lo confirmen.
- Opciones de despliegue: `lerobot-rollout` (estrategia `base`) para ejecución en robot y `lerobot-train` para entrenamiento; el despliegue está orientado a control en tiempo real sobre el robot `so_follower` con cámaras OpenCV, no a servidores de inferencia de texto.
- Latencia y throughput: no disponible. El bucle de datos se graba a 30 FPS, pero no se publican tiempos de inferencia por paso ni tasa de éxito en ejecución.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados para esta política. Como alternativas de la misma categoría dentro del ecosistema LeRobot se pueden considerar otras políticas ACT o de difusión entrenadas con `lerobot`, pero no hay cifras de rendimiento ni especificaciones verificables en la información proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nimendra-ag/act_so101_pickplace | 51 668 614 | no aplica (política por fotograma) | no disponible | no disponible | Hub de Hugging Face, librería `lerobot` |
| Otras políticas ACT de LeRobot | no disponible | no aplica | no disponible | no disponible | no disponible en esta búsqueda |
| Políticas de difusión de LeRobot | no disponible | no aplica | no disponible | no disponible | no disponible en esta búsqueda |

## Limitaciones y advertencias

- La licencia no está declarada: la model card deja el campo como «More Information Needed», por lo que no se puede asumir uso comercial sin contactar con el autor.
- El modelo está entrenado para una única tarea y un único tipo de robot (`so_follower`) con una configuración concreta de cámaras (`wrist`, `top`); cambiar la disposición, la iluminación, los objetos o el robot invalida las garantías de comportamiento.
- No hay evaluación publicada: se desconoce la tasa de éxito real en la tarea, la robustez ante posiciones nuevas de los objetos o la tolerancia a distracciones.
- La política no tiene comprensión semántica del lenguaje: el argumento `--task` es una cadena descriptiva, no una instrucción que el modelo interprete libremente.
- La entrada depende de dos cámaras a 640x480 y 30 FPS cuyos nombres deben coincidir exactamente con las claves de observación del entrenamiento; un desajuste en la configuración provoca fallos de ejecución.
- Al ser un método de imitación, puede reproducir sesgos y comportamientos del operador humano que generó los 50 episodios de teleoperación, incluidos movimientos no deseados o estrategias frágiles.
- No hay información sobre el dataset de preentrenamiento del backbone visual ni sobre posibles datos de terceros incorporados.
- Riesgo de sobreajuste: 50 episodios y 29 142 fotogramas son un volumen reducido; el modelo puede degradarse fuera de la distribución de posiciones vista en entrenamiento.
- El repositorio no incluye demostraciones en vídeo ni resultados de evaluación, por lo que la reproducibilidad del rendimiento queda limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nimendra-ag/act_so101_pickplace
- Dataset de entrenamiento: https://huggingface.co/datasets/nimendra-ag/so101_stemlink_pickplace
- Artículo ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento de políticas: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visor del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=nimendra-ag/so101_stemlink_pickplace

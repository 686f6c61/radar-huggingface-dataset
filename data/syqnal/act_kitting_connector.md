# Syqnal/act_kitting_connector

## Resumen

`Syqnal/act_kitting_connector` es una politica de imitacion (policy) para robotica basada en el metodo Action Chunking with Transformers (ACT), publicada por el usuario Syqnal en Hugging Face Hub. No es un modelo de lenguaje: es un modelo visomotor que consume el estado articular del robot y dos flujos de imagen (camara frontal y de muneca) y produce comandos de accion de 6 dimensiones. Se ha entrenado con la libreria LeRobot de Hugging Face sobre un dataset propio de 175 episodios y 45.020 fotogramas grabados a 15 FPS.

La tarea concreta es la manipulacion de conectores de laton: recoger una pieza y depositarla en una bandeja naranja. El modelo tiene 51.668.614 parametros y se distribuye en formato safetensors dentro de un repositorio de 0,8 GB, bajo licencia Apache 2.0. Su relevancia es practica: sirve como ejemplo reproducible de un pipeline completo de imitation learning (grabacion con robot SO-100/SO-101, entrenamiento con `lerobot-train` y despliegue con `lerobot-rollout`) y como punto de partida para tareas de pick-and-place industrial ligero.

Conviene subrayar que no hay resultados de evaluacion publicados ni metricas de exito en robot real, y que el modelo esta especializado en un unico entorno fisico, tipo de robot (`so_follower`) y configuracion de camaras. No debe confundirse con un modelo generativo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decodificador de acciones con chunking |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; ventana de observacion definida por la configuracion ACT) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (no procesa lenguaje natural; la tarea se especifica como cadena de texto en la CLI, pero el modelo no es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio LeRobot, 0,8 GB) |
| Entradas | `observation.state` (6,), `observation.images.front` (3, 480, 640), `observation.images.wrist` (3, 480, 640) |
| Salidas | `action` (6,) |
| Tipo de robot | `so_follower` (familia SO-100/SO-101 de LeRobot) |
| Camaras | `front`, `wrist` |
| Dataset de entrenamiento | Syqnal/kitting_connector: 175 episodios, 45.020 fotogramas, 15 FPS |
| Pasos de entrenamiento | 70.000 |
| Batch size | 4 |
| Optimizador | AdamW |
| Learning rate | 1e-05 |
| Semilla | 1000 |
| Version de LeRobot | 0.6.2 |

## Arquitectura y entrenamiento

ACT es un metodo de imitation learning propuesto en el paper arXiv:2304.13705 (Zhao et al., 2023) que predice fragmentos de accion (action chunks) en lugar de pasos individuales, lo que reduce el error de compounding y suaviza la ejecucion. La arquitectura combina un backbone visual tipo ResNet con un transformer encoder-decoder: las imagenes de las camaras frontal y de muneca se codifican junto con el estado articular de 6 dimensiones, y el decodificador genera una secuencia de acciones de 6 dimensiones. El modelo incluye el mecanismo de CVAE (conditional VAE) del ACT original para modelar la variabilidad de las demostraciones humanas.

El entrenamiento se realizo con LeRobot 0.6.2 durante 70.000 pasos, con batch size 4, AdamW y learning rate 1e-05, sobre 175 episodios teleoperados (45.020 fotogramas a 15 FPS) del dataset `Syqnal/kitting_connector`. Las tareas anotadas son variantes de "Pick the brass connector and place it into the orange tray", "Pick the connector and place it into the orange tray" y "Sort brass connector to orange container". No se documenta composicion del dataset mas alla del numero de episodios, ni uso de RLHF/DPO (no aplica en este paradigma), ni tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Manipulacion visomotora de pick-and-place: recoger un conector de laton y colocarlo en una bandeja naranja.
- Fusion de dos vistas (frontal y de muneca) con el estado articular de 6 dimensiones para generar acciones de 6 dimensiones.
- Prediccion de chunks de accion, lo que permite ejecucion mas estable que politicas paso a paso.
- Ejecucion en tiempo real mediante `lerobot-rollout` sobre un robot `so_follower`.
- Aprendizaje por imitacion a partir de demostraciones teleoperadas (no requiere definicion manual de recompensas).
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbolico ni capacidades multilingues: es una politica robotica especializada.
- No dispone de modo thinking, vision generativa, audio ni otras capacidades de modelos fundacionales.

## Casos de uso

- Clasificacion de conectores en linea de montaje: el modelo recoge piezas de laton y las deposita en una bandeja, adecuado para tareas repetitivas de sorting en celdas robotizadas con robot SO-100/SO-101.
- Prototipado rapido de automatizacion: sirve como referencia para validar un pipeline completo LeRobot (grabacion, entrenamiento, despliegue) antes de invertir en una celda industrial.
- Base para fine-tuning en tareas de pick-and-place: al estar bajo Apache 2.0 y en formato LeRobot, se puede reentrenar con `lerobot-train` sobre un dataset propio con la misma configuracion de camaras y robot.
- Demostraciones educativas de imitation learning: util en cursos y talleres para mostrar el flujo ACT de principio a fin con hardware de bajo coste.
- Investigacion en generalizacion visomotora: permite estudiar como varian las tasas de exito ante cambios de iluminacion, posicion de objetos o distractores, aunque el autor no reporta esas evaluaciones.
- Benchmark interno de infraestructura de inferencia robotica: sirve para medir latencia de `lerobot-rollout` y throughput de inferencia en GPU consumer con un modelo de 51,7 M de parametros.
- Integracion en lineas de kitting de pequenas series: el modelo esta entrenado especificamente para conectores de laton y bandeja naranja, por lo que encaja en estaciones de ensamblaje de baja cadencia con ese utillaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una seccion de evaluacion vacia con la nota literal de que no se han proporcionado resultados de evaluacion para esta politica. No se dispone de tasas de exito en robot real, ni de comparaciones con otras politicas sobre el mismo dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parametros en safetensors, el peso de los pesos es del orden de 0,2 GB en FP32 y menos en FP16/BF16, por lo que la VRAM dominante la determinan los buffers de imagen (2 x 3 x 480 x 640) y el runtime de PyTorch, no el modelo.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA moderna es suficiente; una RTX 3060/4060 o superior cubre la inferencia con holgura. No se documentan requisitos minimos oficiales.
- Cabe en GPU consumer: si, previsiblemente en practicamente cualquier GPU consumer con CUDA; no se especifica en la model card.
- Opciones de despliegue: `lerobot-rollout` (CLI oficial de LeRobot) sobre el robot `so_follower`; el entrenamiento se realiza con `lerobot-train` y `--policy.device=cuda`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput: no disponibles. El dataset se grabo a 15 FPS, lo que sugiere que la politica debe ejecutarse al menos a esa frecuencia para un control fluido, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entradas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Syqnal/act_kitting_connector | 51,7 M | estado (6,) + 2 imagenes 480x640 | Pick-and-place de conectores | Apache 2.0 | Hugging Face Hub |
| ACT original (Zhao et al., 2023) | no disponible | estado + imagenes | Imitation learning general | codigo publico (ver paper) | Repositorio de investigacion |
| Otras politicas LeRobot (p. ej. Diffusion Policy, VQ-BeT) | no disponible | estado + imagenes | Imitation learning general | generalmente Apache 2.0 | Hugging Face Hub / LeRobot |
| Modelos fundacionales de robotica (p. ej. RT-2, OpenVLA) | orden de miles de millones | imagenes + instrucciones en lenguaje | Control generalista | variable | variable |

La comparacion cuantitativa con alternativas no esta disponible: no hay benchmarks publicados para esta politica ni resultados en el mismo dataset para las alternativas citadas. La diferencia principal frente a modelos fundacionales es el alcance: esta politica esta especializada en una tarea y un robot concretos, mientras que los modelos fundacionales buscan generalizacion a multiples tareas a costa de mucho mayor tamano.

## Limitaciones y advertencias

- Ausencia total de evaluacion publicada: no hay tasas de exito en robot real, por lo que el rendimiento en produccion es desconocido.
- Especializacion estrecha: entrenado para un robot `so_follower`, dos camaras concretas (`front`, `wrist`) y una tarea de conectores de laton en bandeja naranja; no generaliza a otros objetos, robots o configuraciones sin reentrenamiento.
- Sensibilidad al entorno: cambios de iluminacion, posicion de objetos, fondo o utillaje pueden degradar el comportamiento; el autor no documenta pruebas de robustez.
- Dependencia de la configuracion de camaras: los nombres e indices de camara deben coincidir con las claves de observacion del entrenamiento; un montaje distinto invalida la politica.
- Riesgo de alucinacion en sentido amplio: como politica de imitacion, puede ejecutar acciones incorrectas o inseguras ante estados fuera de distribucion, sin mecanismo de verificacion.
- Sesgos: el dataset refleja las trayectorias de un operador humano concreto; puede heredar sesgos de estilo, velocidad y posiciones preferidas.
- Idioma: no procesa lenguaje natural; la cadena de tarea en la CLI es solo una etiqueta de condicionamiento, no una capacidad multilingue.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion, pero no hay garantias del autor sobre seguridad fisica ni idoneidad industrial.
- Caveat de produccion: antes de desplegar en una celda real, es imprescindible validar con trials repetidos, limites de par y paradas de emergencia; el modelo no incorpora capas de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Syqnal/act_kitting_connector
- Dataset de entrenamiento: https://huggingface.co/datasets/Syqnal/kitting_connector
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Syqnal/kitting_connector

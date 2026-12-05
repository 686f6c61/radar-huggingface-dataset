# trigrip/final_learning_trigripteam_v3_act_learning

## Resumen

ACT (Action Chunking with Transformers) es un metodo de aprendizaje por imitacion que predice fragmentos cortos de acciones en lugar de pasos individuales. Este repositorio concreto, publicado por el usuario trigrip bajo el identificador `final_learning_trigripteam_v3_act_learning`, contiene una politica entrenada con LeRobot para el robot `so_follower` (SO101), orientada a tareas de manipulacion. No se trata de un modelo de lenguaje, sino de una politica visomotora que mapea observaciones (estado articular de 6 dimensiones y dos flujos de imagen) a comandos de accion de 6 dimensiones.

El modelo resuelve el problema del control roboticos por imitacion: aprende directamente de datos de teleoperacion y genera secuencias de acciones coherentes temporalmente, lo que reduce el error de acumulacion caracteristico de los enfoques paso a paso. Con 51.668.614 parametros y un repositorio de 0,2 GB, es un modelo compacto pensado para inferencia en tiempo real sobre hardware modesto.

Es relevante en el contexto del ecosistema LeRobot de Hugging Face, que estandariza el entrenamiento, publicacion y despliegue de politicas roboticas. La ficha esta dirigida a desarrolladores e investigadores que necesiten evaluar rapidamente si esta politica es adecuada para su configuracion de robot y camaras. La informacion disponible es limitada: no hay resultados de evaluacion publicados ni licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (politica de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje natural como entrada principal) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Tipo de robot | so_follower (SO101) |
| Camaras | overview, wrist |
| Entrada observation.state | STATE, shape (6,) |
| Entrada observation.images.overview | VISUAL, shape (3, 480, 640) |
| Entrada observation.images.wrist | VISUAL, shape (3, 240, 320) |
| Salida action | ACTION, shape (6,) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT es una arquitectura transformer disenada para aprendizaje por imitacion en robotica. En lugar de predecir una unica accion por paso, el modelo genera un chunk de acciones futuras, lo que mitiga el problema de la varianza en la prediccion paso a paso y mejora la consistencia temporal del movimiento. La politica combina un codificador visual (para los dos flujos de camara: `overview` a 480x640 y `wrist` a 240x320) con un transformer que fusiona las representaciones visuales y el estado articular de 6 dimensiones para producir comandos de accion de 6 dimensiones.

El entrenamiento se realizo con LeRobot 0.7.1 sobre el dataset `trigrip/final_learning_trigripteam_v3`, compuesto por 150 episodios, 780.304 frames a 30 FPS, con las tareas "SO101 manipulation" y "Test SO101 manipulation". La configuracion reportada incluye 100.000 pasos de entrenamiento, batch size de 8, optimizador AdamW, learning rate de 1e-05 y semilla 1000. No se especifica el numero total de tokens ni la composicion detallada del dataset, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en este paradigma de aprendizaje por imitacion). No se documentan innovaciones adicionales mas alla del propio mecanismo de action chunking descrito en el paper de referencia.

## Capacidades

- Control roboticos por imitacion: genera comandos de accion de 6 dimensiones para el robot SO101 a partir de observaciones visuales y de estado articular.
- Prediccion de chunks de acciones: produce secuencias cortas de acciones coherentes temporalmente, reduciendo la acumulacion de errores.
- Fusion multimodal: integra dos flujos de imagen (vista general y vista de muneca) con el estado de las articulaciones.
- Ejecucion en tiempo real: disenado para inferencia a la frecuencia de control del robot (30 FPS en los datos de entrenamiento).
- Manipulacion de objetos: orientado a tareas de manipulacion SO101 segun las tareas del dataset.
- No soporta tool calling ni function calling: es una politica de control, no un modelo de lenguaje.
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM.
- Capacidades multilingues: no aplica.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Manipulacion robotica en laboratorio: la politica puede ejecutar tareas de pick-and-place o manipulacion de objetos sobre el robot SO101, usando las dos camaras para percibir la escena y el estado articular para controlar el movimiento. Es adecuada porque fue entrenada especificamente sobre ese tipo de robot y tareas.

- Prototipado rapido de politicas de imitacion: un equipo que disponga de un SO101 puede desplegar esta politica con el comando `lerobot-rollout` para validar el flujo completo de teleoperacion, entrenamiento y ejecucion antes de invertir en datos propios.

- Base para fine-tuning con datos propios: al ser un checkpoint ACT estandar de LeRobot, puede servir como punto de partida para reentrenar con un dataset especifico del usuario mediante `lerobot-train`, aprovechando la configuracion documentada.

- Investigacion en aprendizaje por imitacion: util para reproducir experimentos con ACT y comparar el efecto del action chunking frente a politicas paso a paso en tareas de manipulacion.

- Docencia y formacion en robotica: el modelo y su dataset asociado permiten ilustrar el ciclo completo de un pipeline de imitation learning, desde la grabacion de episodios hasta el despliegue en hardware real.

- Evaluacion de infraestructura de inferencia: con 51,7 M de parametros y 0,2 GB de pesos, sirve para medir latencia y throughput de politicas roboticas en GPUs de consumo antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica y que la tabla de evaluacion en robot real esta vacia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parametros en precision completa (fp32) los pesos ocupan aproximadamente 0,2 GB, por lo que la VRAM necesaria es muy reducida (del orden de 1-2 GB incluyendo buffers de activacion y procesamiento de imagenes).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM deberia ser suficiente; se recomienda una GPU dedicada para garantizar los 30 FPS de control.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer moderna (por ejemplo, series RTX 30/40, GTX 16) deberia poder ejecutar la inferencia.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=trigrip/final_learning_trigripteam_v3_act_learning`), con soporte de dispositivo CUDA mediante `--policy.device=cuda`.
- Latencia y throughput estimados: no disponibles. La frecuencia de control de los datos de entrenamiento es de 30 FPS, lo que marca el objetivo temporal, pero no se documentan mediciones reales de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / entradas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trigrip/final_learning_trigripteam_v3_act_learning | 51,7 M | ACT (LeRobot) | Estado (6,) + 2 imagenes | no disponible | Hugging Face |
| Politicas ACT genericas de LeRobot | variable | ACT | Estado + imagenes | segun repositorio | Hugging Face / LeRobot |
| Diffusion Policy (referencia) | variable | Diffusion | Estado + imagenes | segun implementacion | Papers / repos |
| VLA genericos (p. ej. OpenVLA) | miles de millones | Vision-Language-Action | Lenguaje + vision | segun modelo | Hugging Face |

No se dispone de datos de rendimiento comparativo para esta politica concreta. La comparacion se limita a caracteristicas estructurales; no se deben inferir diferencias de exito sin evaluacion en robot real.

## Limitaciones y advertencias

- Ausencia de evaluacion: no hay resultados de exito publicados, por lo que se desconoce la fiabilidad real de la politica en tareas nuevas.
- Especificidad de hardware: entrenada para el robot `so_follower` (SO101) con dos camaras concretas (`overview` y `wrist`); no es portable directamente a otras configuraciones sin reentrenamiento.
- Dependencia de la configuracion de camaras: los nombres e indices de camara deben coincidir con las claves de observacion del entrenamiento (`observation.images.overview`, `observation.images.wrist`), y las resoluciones deben respetarse.
- Dataset limitado: 150 episodios y 780.304 frames; la generalizacion a posiciones de objetos, iluminacion o distractores distintos a los del dataset es incierta.
- Licencia no declarada: no se especifica licencia, lo que impide confirmar si el uso comercial esta permitido; debe consultarse con el autor antes de un despliegue productivo.
- Riesgo de sobreajuste al entorno de entrenamiento: al ser aprendizaje por imitacion, el rendimiento cae fuera de la distribucion de los datos de teleoperacion.
- Sin soporte de lenguaje natural como entrada: no es un modelo conversacional ni un VLA; no puede interpretar instrucciones en texto.
- Idiomas no aplicables: no procesa texto, por lo que no hay soporte multilingue que evaluar.
- Sin garantias de seguridad fisica: el despliegue en un robot real requiere supervision y limites de seguridad externos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trigrip/final_learning_trigripteam_v3_act_learning
- Dataset de entrenamiento: https://huggingface.co/datasets/trigrip/final_learning_trigripteam_v3
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de rollout e inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador de datasets de LeRobot: https://huggingface.co/spaces/lerobot/visualize_dataset?path=trigrip/final_learning_trigripteam_v3

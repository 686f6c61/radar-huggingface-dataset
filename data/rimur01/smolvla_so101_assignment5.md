# rimur01/smolvla_so101_assignment5

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-accion (VLA) disenado para control roboticos de bajo coste computacional, desarrollado por Hugging Face dentro del ecosistema LeRobot. Este repositorio concreto, `rimur01/smolvla_so101_assignment5`, es un ajuste fino del modelo base `lerobot/smolvla_base` sobre un dataset propio de 50 episodios de demostracion para la tarea de recoger un objeto y depositarlo en una zona objetivo, usando un robot de tipo `so_follower` (SO-101) con dos camaras.

El modelo resuelve el problema de la imitacion visual-motora en hardware de consumo: en lugar de depender de modelos VLA de gran escala, SmolVLA propone una arquitectura eficiente que procesa observaciones multimodales (estado de articulaciones e imagenes de camaras) y emite directamente acciones de control de 6 dimensiones. Con 450 millones de parametros, el modelo es lo suficientemente pequeno para ejecutarse en GPUs de gama consumer, lo que lo hace adecuado para laboratorios, prototipado rapido y educacion en robotica.

Este checkpoint concreto es un artefacto de un ejercicio practico (assignment 5): no incluye resultados de evaluacion publicados, y su utilidad practica esta acotada a la tarea exacta y al robot con el que fue entrenado. Es relevante como ejemplo reproducible de un pipeline de imitation learning completo con LeRobot, desde la grabacion del dataset hasta el despliegue en el robot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) compacta, derivada de SmolVLA |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de politica robotica, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de accion, no de lenguaje generativo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/smolvla_base |
| Libreria | lerobot |
| Tipo de robot | so_follower |
| Camaras | cam0, cam1 (segun model card); claves de observacion: camera1, camera2, camera3, empty_camera_0 |
| Entradas | observation.state (6,), imagenes (3, 256, 256) y (3, 480, 640) |
| Salidas | action (6,) |
| Tamano del repo | 0.9 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA descrita en el paper arXiv:2506.01844: un modelo VLA compacto que combina un codificador visual y de lenguaje con un decodificador de acciones para producir comandos motores de forma directa. La politica consume el estado de las articulaciones (vector de 6 dimensiones) y varias imagenes de camaras, y emite un vector de accion de 6 dimensiones que se aplica al robot `so_follower`. El numero exacto de capas, dimensiones ocultas y mecanismo de atencion no se detalla en la informacion proporcionada.

El ajuste fino se realizo sobre el dataset `rimur01/so101-assignment1-50-new`, compuesto por 50 episodios y 15.000 frames grabados a 15 FPS, con la tarea "Pick up an object and place it in a target area". La configuracion de entrenamiento fue de 2.000 pasos, batch size 1, optimizador AdamW con learning rate 0,0001 y semilla 1000, usando LeRobot 0.6.0. No se documenta el uso de RLHF, DPO ni tecnicas de refuerzo; se trata de imitation learning supervisado a partir de demostraciones. No se especifica el numero de tokens ni la composicion del dataset de preentrenamiento del modelo base.

## Capacidades

- Control robotico visomotor: genera acciones de 6 dimensiones a partir de imagenes y estado de articulaciones para tareas de manipulacion pick-and-place.
- Percepcion multimodal con multiples camaras: procesa hasta cuatro entradas visuales (tres a 256x256 y una a 480x640) junto con el estado del robot.
- Imitation learning: reproduce comportamientos aprendidos de demostraciones humanas sobre el robot SO-101.
- Despliegue en hardware de consumo: su tamano reducido permite ejecucion en GPUs no empresariales.
- Integracion con LeRobot: compatible con las herramientas `lerobot-rollout` y `lerobot-train`.
- No soporta tool calling, function calling, agentes multi-paso ni generacion de texto libre; es una politica de accion, no un modelo conversacional.
- Capacidades multilingues: no aplicables (no genera lenguaje).

## Casos de uso

- Manipulacion pick-and-place en laboratorio: el modelo ejecuta la tarea de recoger un objeto y colocarlo en una zona objetivo usando las camaras y el estado de las articulaciones, sirviendo como base para experimentos de imitation learning.
- Prototipado rapido de politicas roboticas: con 450M de parametros y entrenamiento en 2.000 pasos, permite iterar sobre datasets pequenos y validar pipelines de LeRobot en horas.
- Educacion en robotica: reproduce un flujo completo de grabacion de datos, entrenamiento y despliegue en un robot SO-101 de bajo coste, ideal para cursos y talleres.
- Investigacion en VLA compactos: sirve como punto de partida para estudiar el rendimiento de modelos VLA pequenos frente a alternativas de mayor escala en tareas acotadas.
- Benchmarking de infraestructura de inferencia robotica: al ser ligero, permite medir latencia y throughput de despliegue en GPUs consumer con `lerobot-rollout`.
- Automatizacion de tareas repetitivas en entornos controlados: una vez validada la politica, puede integrarse en celdas de trabajo con objetos y posiciones similares a los del dataset de entrenamiento.
- Base para ajuste fino en nuevas tareas: al derivar de `lerobot/smolvla_base`, puede reentrenarse con nuevos datasets para otras tareas de manipulacion con el mismo robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 450M de parametros en safetensors (repo de 0.9 GB), la inferencia en precision completa requiere del orden de 2-3 GB, aunque este dato no esta confirmado por el autor.
- GPU recomendadas: no especificadas por el autor; por tamano, cabria esperar GPUs consumer (RTX 3060, RTX 4090) y profesionales (A100, H100), pero no hay confirmacion oficial.
- Cabe en GPU consumer: probablemente si, dado el tamano del modelo, aunque no se documenta.
- Opciones de despliegue: `lerobot-rollout` con `--policy.path=rimur01/smolvla_so101_assignment5` y `--strategy.type=base`; tambien `lerobot-train` para reentrenamiento.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rimur01/smolvla_so101_assignment5 | 450M | no aplica | Pick-and-place SO-101 | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no aplica | VLA general base | apache-2.0 | Hugging Face |
| OpenVLA | no disponible en la informacion | no aplica | VLA general | no disponible | no disponible |
| pi0 (Physical Intelligence) | no disponible en la informacion | no aplica | VLA general | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a categoria y licencia.

## Limitaciones y advertencias

- Sin resultados de evaluacion: el autor no ha publicado tasas de exito ni trials, por lo que se desconoce su fiabilidad real en el robot.
- Especializacion extrema: entrenado exclusivamente para la tarea "Pick up an object and place it in a target area" con un dataset de 50 episodios; no generaliza a otras tareas ni objetos fuera de la distribucion de entrenamiento.
- Dependencia del hardware: las claves de observacion y el tipo de robot (`so_follower`) deben coincidir exactamente; un robot o configuracion de camaras distinta puede invalidar la politica.
- Dataset pequeno: 50 episodios y 2.000 pasos de entrenamiento son insuficientes para garantizar robustez ante cambios de iluminacion, posiciones nuevas o distractores.
- Riesgo de sobreajuste: con batch size 1 y un unico dataset, la politica puede memorizar trayectorias y fallar ante variaciones minimas.
- Sin capacidades de lenguaje ni tool calling: no es adecuado para tareas conversacionales o de razonamiento simbolico.
- Licencia apache-2.0: permite uso comercial, pero el usuario debe verificar el cumplimiento de las licencias del modelo base y del dataset.
- Sin datos de sesgos: no se documentan sesgos conocidos, aunque al ser un modelo de accion los riesgos se centran en fallos fisicos del robot mas que en sesgos sociales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rimur01/smolvla_so101_assignment5
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/rimur01/so101-assignment1-50-new
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de instalacion: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=rimur01/so101-assignment1-50-new

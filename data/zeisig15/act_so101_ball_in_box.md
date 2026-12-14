# Zeisig15/act_so101_ball_in_box

## Resumen

`Zeisig15/act_so101_ball_in_box` es una política de aprendizaje por imitación basada en ACT (Action Chunking with Transformers) entrenada con LeRobot para el robot `so_follower` (SO-101). Resuelve una tarea concreta de manipulación: "Pick up the ball and place it in the box" (coger una pelota y colocarla en una caja). No es un modelo de lenguaje, sino un controlador visomotor que consume el estado articular del robot (6 dimensiones) y una imagen de cámara frontal (3x480x640) para producir comandos de acción de 6 dimensiones.

El modelo tiene 51.668.614 parámetros y un tamaño de repositorio de 0,2 GB, con pesos en formato safetensors. Fue entrenado durante 25.000 pasos con batch size 8, optimizador AdamW y learning rate 1e-5, sobre un dataset propio de solo 10 episodios y 3.463 frames a 30 FPS. Es, por tanto, una política de nicho, de un único usuario y un único entorno, no un modelo generalista.

Su relevancia es práctica para quien trabaje con el ecosistema LeRobot y el robot SO-101: sirve como ejemplo reproducible de entrenamiento ACT de extremo a extremo y como punto de partida para tareas de pick-and-place. No hay resultados de evaluación publicados ni licencia declarada, lo que limita su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), aprendizaje por imitación |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje; la tarea se pasa como texto en la CLI) |
| Licencia | no disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors |
| Tipo de robot | `so_follower` (SO-101) |
| Camaras | `front` |
| Entrada de estado | `observation.state` (6,) |
| Entrada visual | `observation.images.front` (3, 480, 640) |
| Salida de accion | `action` (6,) |
| Libreria | lerobot (version 0.7.0) |
| Pipeline | robotics |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice fragmentos de acción (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y suele mejorar la tasa de éxito en manipulación. La política combina un codificador visual de la imagen frontal con el estado articular de 6 dimensiones y genera secuencias de acciones de 6 dimensiones. El repositorio no detalla la configuración interna de la red (número de capas, dimensión oculta, tamaño del chunk), por lo que esos datos no están disponibles.

El entrenamiento se realizó con LeRobot 0.7.0 durante 25.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. El dataset `Zeisig15/so101_ball_in_box` contiene 10 episodios y 3.463 frames a 30 FPS de teleoperación para la tarea "Pick up the ball and place it in the box". No se documenta composición adicional del dataset, aumento de datos, RLHF ni DPO (no aplican a este tipo de política). La innovación técnica es la propia formulación de action chunking del paper ACT (arXiv:2304.13705).

## Capacidades

- Control visomotor de pick-and-place: coger una pelota y depositarla en una caja con el robot SO-101.
- Predicción de fragmentos de acción de 6 dimensiones a partir de estado articular e imagen frontal.
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Ejecución en bucle mediante `lerobot-rollout` con estrategia base.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta razonamiento multi-paso ni agentes conversacionales.
- No tiene capacidades multilingües ni procesamiento de lenguaje natural.
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales.

## Casos de uso

- Demostración reproducible de ACT con LeRobot: sirve para validar una instalación completa de LeRobot 0.7.0 y el flujo `lerobot-rollout` sobre un SO-101 real.
- Punto de partida para fine-tuning: reutilizar la configuración (25.000 pasos, lr 1e-5, batch 8) como base para entrenar tareas similares de pick-and-place con datos propios.
- Benchmark interno de manipulación: comparar la tasa de éxito de esta política con variantes propias sobre la misma tarea y el mismo robot.
- Docencia y formación en robótica: ejemplo mínimo (10 episodios) de pipeline de imitación de extremo a extremo para cursos prácticos.
- Pruebas de integración hardware-software: verificar calibración de cámara frontal, puerto del robot y claves de observación antes de entrenar políticas mayores.
- Recolección de datos guiada: usar la política como referencia para identificar qué posiciones, iluminación y distractores conviene cubrir en un dataset ampliado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye la sección de evaluación vacía, con la nota explícita de que no se han proporcionado resultados para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 51,7 M de parámetros y pesos safetensors de 0,2 GB, la huella es muy reducida y cabe en GPU de consumo.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM es suficiente (RTX 3060, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, por el reducido número de parámetros.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=Zeisig15/act_so101_ball_in_box`); no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a una política robótica).
- Latencia y throughput: no disponibles; dependen del robot, la cámara y el host.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zeisig15/act_so101_ball_in_box | 51,7 M | no aplica | sin evaluacion publicada | no disponible | Hugging Face (0 descargas, 0 likes) |
| Otras politicas ACT en LeRobot Hub | variable | no aplica | variable, segun autor | variable | Hugging Face |
| Politicas Diffusion Policy en LeRobot | variable | no aplica | variable, segun autor | variable | Hugging Face |

No se dispone de datos de benchmarks ni de comparaciones cuantitativas con alternativas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenada con solo 10 episodios y 3.463 frames: alta probabilidad de sobreajuste al entorno, posiciones e iluminación concretos del autor.
- Sin resultados de evaluación: no hay evidencia publicada de tasa de éxito en el robot real.
- Sin licencia declarada: no se puede asumir uso comercial; hay que contactar con el autor antes de cualquier despliegue.
- Depende de una cámara frontal concreta y de claves de observación específicas (`observation.images.front`); cambiar la configuración rompe la inferencia.
- Específica del robot `so_follower` (SO-101); no es transferible a otros robots sin reentrenamiento.
- No procesa lenguaje natural ni admite instrucciones arbitrarias; la tarea está fijada en el entrenamiento.
- Riesgo de fallo ante objetos, colores, fondos o condiciones de luz distintos a los del dataset.
- Repositorio con 0 descargas y 0 likes: sin validación por parte de la comunidad.
- No hay información sobre sesgos ni sobre robustez fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zeisig15/act_so101_ball_in_box
- Dataset de entrenamiento: https://huggingface.co/datasets/Zeisig15/so101_ball_in_box
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Zeisig15/so101_ball_in_box
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference

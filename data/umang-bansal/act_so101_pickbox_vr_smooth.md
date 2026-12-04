# Umang-Bansal/act_so101_pickbox_vr_smooth

## Resumen

`act_so101_pickbox_vr_smooth` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), publicado en el artículo arXiv 2304.13705 (Zhao et al., 2023). La desarrolla el usuario Umang-Bansal y se distribuye a través del Hub de Hugging Face con la librería LeRobot de Hugging Face. No es un modelo de lenguaje: es un controlador visuomotor que mapea observaciones (estado articular de 6 dimensiones y dos cámaras RGB de 480x640) a acciones de 6 dimensiones para un brazo robótico de tipo `so_follower` (SO-101).

El modelo resuelve una tarea concreta de manipulación: "Pick up the block and place it in the box". Se entrenó con 60 episodios de teleoperación (17.182 fotogramas a 30 FPS) capturados con un dispositivo de realidad virtual, de ahí el sufijo `vr_smooth` del dataset. Con 51.668.614 parámetros y un repositorio de 3,1 GB, es un modelo compacto que puede ejecutarse en hardware de consumo.

Su relevancia es práctica: demuestra el flujo completo de LeRobot para clonación de comportamiento en robots de bajo coste, con licencia Apache 2.0 y comandos de despliegue listos para usar. No obstante, es una política de un solo task y un solo robot, sin evaluación publicada de tasa de éxito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): transformer condicionado por observaciones con cabeza de acciones en chunks |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; horizonte de chunk definido por la config de ACT, no disponible en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento; no se documentan variantes GGUF/cuanto) |
| Idiomas soportados | no aplica (modelo robótico; sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot 0.6.1 |
| Tipo de robot | `so_follower` (SO-101) |
| Entradas | `observation.state` (6,), `observation.images.front` (3, 480, 640), `observation.images.wrist` (3, 480, 640) |
| Salidas | `action` (6,) |
| Tarea | "Pick up the block and place it in the box" |
| Dataset de entrenamiento | Umang-Bansal/so101_pickbox_vr_smooth (60 episodios, 17.182 frames, 30 FPS) |
| Pasos de entrenamiento | 50.000 |
| Batch size | 8 |
| Optimizador | AdamW |
| Learning rate | 1e-05 |
| Semilla | 1000 |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice secuencias cortas de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad del control. La arquitectura es un transformer que recibe como entrada el estado propioceptivo del robot (6 dimensiones) junto con dos flujos visuales (cámara frontal y cámara de muñeca, 3x480x640 cada uno), y produce un chunk de acciones de 6 dimensiones. El artículo original introduce además una técnica de temporal ensembling para suavizar las predicciones entre chunks consecutivos.

El entrenamiento se realizó con 50.000 pasos, batch size 8, AdamW y learning rate 1e-05, semilla 1000, usando LeRobot 0.6.1. Los datos provienen de 60 episodios de teleoperación con realidad virtual (17.182 frames a 30 FPS) sobre la tarea de recoger un bloque y depositarlo en una caja. No se documenta en la model card el uso de RLHF, DPO ni aumentos de datos adicionales. La política se entrenó para un robot y una configuración de cámaras específicos.

## Capacidades

- Control visuomotor de un brazo robótico SO-101 (`so_follower`) a partir de dos cámaras RGB y el estado articular.
- Predicción de chunks de acciones de 6 dimensiones (posiciones/velocidades articulares según la convención de LeRobot).
- Ejecución autónoma de la tarea "Pick up the block and place it in the box" en el entorno de entrenamiento.
- Integración con el ecosistema LeRobot: `lerobot-rollout` para despliegue y `lerobot-train` para reentrenamiento.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbólico.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades fuera de las cámaras de entrada.

## Casos de uso

- Automatización de pick-and-place en laboratorio: usar la política con `lerobot-rollout` sobre un SO-101 calibrado para recoger bloques y colocarlos en una caja, como base para experimentos de manipulación.
- Docencia y formación en imitación robótica: servir de ejemplo reproducible del flujo completo de LeRobot (grabación, entrenamiento, despliegue) con un dataset pequeño de 60 episodios.
- Punto de partida para fine-tuning: reentrenar con `lerobot-train` sobre un dataset propio de otra tarea o con más episodios para adaptar la política a nuevas posiciones de objetos.
- Benchmark interno de hardware robótico de bajo coste: medir latencia y estabilidad del control en un SO-101 con cámaras USB estándar a 30 FPS.
- Investigación en clonación de comportamiento: comparar ACT con otros métodos de LeRobot (p. ej. Diffusion Policy) sobre la misma tarea y dataset.
- Prototipado de pipelines de teleoperación con VR: validar que los datos capturados con VR (`vr_smooth`) producen políticas ejecutables en el robot real.
- Demostración de integración Hub-LeRobot: clonar el repositorio y lanzar la inferencia con el comando documentado para verificar el entorno antes de escalar a tareas más complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito, número de ensayos ni condiciones de evaluación documentadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 51,7 M de parámetros y dos imágenes de 480x640, la huella es modesta y cabe holgadamente en GPUs de consumo (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; el comando de entrenamiento usa `--policy.device=cuda`. Para entrenamiento, una RTX 3060/4060 o superior es suficiente por el tamaño del modelo y el batch size 8.
- Cabe en GPU de consumo: sí, por el reducido número de parámetros y el tamaño del repositorio (3,1 GB).
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de PyTorch/CUDA; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a políticas robóticas).
- Latencia y throughput: no disponibles; el control opera a 30 FPS según el dataset, pero no se publica latencia medida en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Tarea | Licencia | Evaluacion publicada |
|---|---|---|---|---|---|
| `Umang-Bansal/act_so101_pickbox_vr_smooth` | 51,7 M | ACT (LeRobot) | Pick-and-place SO-101 | Apache 2.0 | No |
| Políticas ACT de LeRobot (referencia) | ~50 M (variable) | ACT | Manipulación genérica | Apache 2.0 | Variable según repo |
| Diffusion Policy (LeRobot) | no disponible | Política por difusión | Manipulación genérica | MIT/Apache según implementación | Variable |
| Otros checkpoints SO-101 en el Hub | no disponible | ACT / otros | Tareas específicas | Variable | Rara vez publicada |

La comparación cuantitativa no es posible: no hay benchmarks publicados para esta política ni datos homogéneos de las alternativas en la información disponible. La comparación relevante es metodológica: ACT frente a Diffusion Policy dentro del mismo ecosistema LeRobot, con ACT siendo más ligero y rápido de entrenar, y Diffusion Policy tendiendo a mayor robustez multimodal a costa de más cómputo.

## Limitaciones y advertencias

- Política de una sola tarea y un solo robot: solo se entrenó para "Pick up the block and place it in the box" en un `so_follower` con cámaras `front` y `wrist`; no generaliza a otras tareas sin reentrenamiento.
- Sin evaluación publicada: no hay tasa de éxito medida, por lo que el rendimiento real en producción es desconocido.
- Sensible a cambios de entorno: posiciones de objetos, iluminación, distractores o un robot distinto del mismo tipo pueden degradar el comportamiento; la model card advierte de ello en la sección de evaluación.
- Dataset pequeño: 60 episodios y 17.182 frames limitan la cobertura de condiciones; el sobreajuste al entorno de grabación es probable.
- Dependencia de calibración: requiere que el robot y las cámaras estén calibrados y que los nombres de cámara coincidan con las claves de observación (`observation.images.front`, `observation.images.wrist`).
- Sin capacidades lingüísticas ni de razonamiento: no apto para tareas de texto, código o agentes conversacionales.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; no hay restricciones adicionales documentadas, pero conviene revisar las licencias del método ACT y de LeRobot al redistribuir.
- Riesgo de fallo físico: al controlar un robot real, errores de la política pueden causar colisiones o daños; se recomienda supervisión y límites de seguridad en el controlador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Umang-Bansal/act_so101_pickbox_vr_smooth
- Dataset de entrenamiento: https://huggingface.co/datasets/Umang-Bansal/so101_pickbox_vr_smooth
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Umang-Bansal/so101_pickbox_vr_smooth
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference

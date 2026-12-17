# YKSCarson/act_so101_epe_2x2_v1

## Resumen

`YKSCarson/act_so101_epe_2x2_v1` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT) y publicada en el Hub mediante la librería LeRobot. El modelo no es un modelo de lenguaje: es un controlador visual-motor que, a partir de una imagen cenital (`overhead`, 3x480x640) y el estado articular del robot (vector de 6 dimensiones), predice un bloque de acciones de 6 dimensiones para el brazo `so_follower` de SO-101.

La tarea concreta para la que fue entrenada es "Pick up the four EPE foam blocks and place them into the 2x2 grid", con un dataset de 15 episodios y 20.171 fotogramas grabados a 30 FPS. El entrenamiento se realizó durante 100.000 pasos con batch size 8, optimizador AdamW y learning rate 1e-5 sobre LeRobot 0.7.2.

Su relevancia es acotada pero clara para quien trabaja en robótica de imitación de bajo coste: sirve como ejemplo reproducible de un pipeline completo de LeRobot (grabación con teleoperación, entrenamiento ACT y despliegue con `lerobot-rollout`) sobre hardware asequible, aunque no incluye evaluación en robot real ni licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; ventana de observación por fotograma) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | No aplica (política robótica) |
| Licencia | No disponible |
| Formato de pesos | safetensors (tamaño del repo: 0,2 GB) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice fragmentos cortos de acciones (action chunks) en lugar de un único paso, lo que reduce el error de acumulación típico de los controladores paso a paso. La política combina un backbone de visión (codificador de imagen sobre la cámara `overhead`) con un transformer que fusiona la observación visual y el estado articular `observation.state` (6 dimensiones) para emitir un chunk de acciones `action` (6 dimensiones). El método está descrito en el paper arXiv:2304.13705.

El entrenamiento se hizo con LeRobot 0.7.2 sobre el dataset `YKSCarson/so101_epe_2x2_v1`: 15 episodios, 20.171 fotogramas a 30 FPS, tarea de recoger cuatro bloques de espuma EPE y colocarlos en una cuadrícula 2x2. Configuración: 100.000 pasos, batch size 8, AdamW, learning rate 1e-5, semilla 1000. No se documenta aumento de datos, RLHF/DPO ni otras innovaciones adicionales más allá del propio action chunking.

## Capacidades

- Control visual-motor para el robot `so_follower` (SO-101) con una sola cámara cenital.
- Predicción de chunks de acción de 6 dimensiones a partir de estado articular de 6 dimensiones e imagen RGB 480x640.
- Ejecución autónoma de la tarea de pick-and-place de cuatro bloques EPE en una cuadrícula 2x2.
- Integración nativa con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, agentes, razonamiento multi-paso, visión general, audio ni capacidades multilingües: es una política específica de tarea.

## Casos de uso

- Automatización de pick-and-place en laboratorio: ejecutar la tarea de colocar cuatro bloques EPE en una cuadrícula 2x2 con `lerobot-rollout --strategy.type=base`, útil como banco de pruebas de manipulación con un solo brazo y una cámara.
- Base para fine-tuning en tareas similares: reentrenar con `lerobot-train --policy.type=act` sobre un dataset propio de SO-101 para adaptar la política a otras posiciones de objetos o variantes de la tarea.
- Validación de pipelines de imitación de bajo coste: sirve como referencia reproducible (dataset, configuración y comandos incluidos) para equipos que quieran montar su primer flujo ACT con LeRobot.
- Docencia y formación en robótica: ejemplo completo de teleoperación, grabación a 30 FPS y despliegue de una política ACT sobre hardware SO-101.
- Evaluación comparativa de métodos de imitación: punto de partida para comparar ACT frente a otros métodos de LeRobot en la misma tarea y robot.
- Prototipado de células de clasificación: la política puede integrarse en una celda donde un operario teleopera las primeras demostraciones y el modelo las reproduce después.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que aún no se han proporcionado resultados de evaluación en robot real (ni tasa de éxito ni número de ensayos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors (repo de 0,2 GB), la huella en memoria es del orden de cientos de MB, pero no se documenta una cifra oficial.
- GPU recomendadas: no disponible; el entrenamiento se realizó con `--policy.device=cuda`, sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: previsiblemente sí por el tamaño del modelo, pero no hay confirmación en la documentación.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia, `lerobot-train` para entrenamiento). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. La captura de datos es a 30 FPS, pero no se reporta latencia de inferencia.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros modelos ACT o políticas de imitación comparables en la información disponible.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Sin evaluación en robot real: no hay tasa de éxito publicada, por lo que el rendimiento en producción es desconocido.
- Dataset muy pequeño: 15 episodios y una única tarea; la política probablemente generaliza mal a nuevas posiciones de objetos, iluminación o distractores.
- Dependencia de la cámara `overhead`: los nombres de cámara deben coincidir con las claves de observación del entrenamiento (`observation.images.overhead`), y cualquier cambio de montaje o calibración puede degradar el comportamiento.
- Específica de robot: entrenada para `so_follower`; no es transferible sin reentrenamiento a otro robot o a otra configuración articular.
- Sin cuantizaciones publicadas ni variantes para despliegue en dispositivos de bajos recursos más allá del formato safetensors.
- Riesgo de sobreajuste a la tarea y al entorno de grabación; conviene validar con ensayos propios antes de cualquier uso real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YKSCarson/act_so101_epe_2x2_v1
- Dataset de entrenamiento: https://huggingface.co/datasets/YKSCarson/so101_epe_2x2_v1
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=YKSCarson/so101_epe_2x2_v1
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference

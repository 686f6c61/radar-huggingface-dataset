# ronanl0201/act_move_candy

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice secuencias cortas de acciones (chunks) en lugar de pasos individuales, lo que reduce el error de acumulación en tareas de manipulación robótica. Este repositorio concreto, `ronanl0201/act_move_candy`, es una política entrenada con LeRobot sobre un robot `so_follower` para la tarea "Press the enter key", con dos cámaras (muñeca y frontal) y un espacio de acciones de 6 dimensiones.

El modelo tiene 51.668.614 parámetros y se distribuye en formato safetensors con un tamaño de repositorio de 0,2 GB. Está pensado para ejecutarse en el robot mediante el comando `lerobot-rollout` y no como un modelo de lenguaje general: su entrada es una observación multimodal (estado articular de 6 valores más dos imágenes RGB de 480x640) y su salida es un vector de acción de 6 dimensiones.

Es relevante ahora porque ejemplifica el flujo completo de LeRobot para entrenar y desplegar políticas de imitación en hardware asequible (SO-100/SO-101), con una configuración de entrenamiento reproducible (30.000 pasos, batch 8, AdamW, lr 1e-5) sobre 50 episodios y 28.104 fotogramas a 30 FPS. No obstante, la model card no incluye resultados de evaluación en robot real ni licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de imitación por episodio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo robótico) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Entrada | `observation.state` (6,), `observation.images.wrist` (3, 480, 640), `observation.images.front` (3, 480, 640) |
| Salida | `action` (6,) |
| Tipo de robot | `so_follower` |
| Libreria | lerobot 0.6.2 |
| Dataset de entrenamiento | ronanl0201/move_candy_20261102 (50 episodios, 28.104 fotogramas, 30 FPS) |
| Tarea | "Press the enter key" |

## Arquitectura y entrenamiento

ACT se basa en un transformer que combina un codificador visual (procesa las dos cámaras de 480x640) con un codificador de estado y un decodificador que genera chunks de acciones. La innovación principal del método es predecir varios pasos de acción de forma conjunta, lo que mitiga el problema de acumulación de errores típico de las políticas que predicen un único paso. El paper de referencia es arXiv:2304.13705.

El entrenamiento se realizó con LeRobot 0.6.2 durante 30.000 pasos, con batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000, sobre el dataset `ronanl0201/move_candy_20261102` (50 episodios, 28.104 fotogramas a 30 FPS). La model card indica que el dataset asociado en la sección de entrenamiento es `ronanl0201/press_enter_20261102_050020`, mientras que los tags del repositorio apuntan a `ronanl0201/move_candy_20261102`; esta discrepancia conviene verificarla antes de reutilizar la política. No se documenta composición del dataset, aumentación de datos ni técnicas de regularización más allá de los hiperparámetros indicados.

## Capacidades

- Control robótico por imitación: genera acciones de 6 dimensiones para un robot `so_follower` a partir de estado articular y dos vistas de cámara.
- Predicción de chunks de acciones, lo que reduce la acumulación de error frente a políticas paso a paso.
- Fusión multimodal de dos cámaras (muñeca y frontal) con estado proprioceptivo.
- Ejecución en tiempo real mediante `lerobot-rollout` con `--strategy.type=base` (sin grabación de episodios).
- Entrenamiento reproducible con `lerobot-train` sobre datasets compatibles con LeRobot.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento textual ni capacidades multilingües: es una política de control, no un modelo de lenguaje.
- No se documentan capacidades de visión general, audio ni modo thinking.

## Casos de uso

- Automatización de pulsación de teclas en un banco de pruebas: la política está entrenada específicamente para "Press the enter key" sobre un `so_follower`, por lo que puede integrarse en una celda de test que pulse Enter de forma repetida sin intervención humana.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible de ACT con hiperparámetros y dataset públicos para comparar variantes (número de cámaras, chunk size, tasa de aprendizaje).
- Prototipado rápido en robótica de bajo coste: al ejecutarse con LeRobot sobre SO-100/SO-101, permite validar un pipeline completo de teleoperación, grabación y despliegue en pocas horas.
- Docencia y formación: ejemplo didáctico de política visuomotora con entradas y salidas bien definidas para explicar chunking de acciones y fusión multimodal.
- Benchmark interno de hardware: al tener una tarea acotada y un dataset pequeño (50 episodios), es útil para medir latencia y estabilidad de inferencia en distintas GPU o en CPU.
- Base para fine-tuning: puede reentrenarse con `lerobot-train` sobre un dataset propio de otra tarea de manipulación con el mismo tipo de robot y cámaras.
- Pruebas de regresión en CI de robótica: ejecuciones cortas con `--duration` acotado para verificar que el pipeline de inferencia sigue funcionando tras cambios de versión de LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito en robot real, ni comparaciones con otras políticas, ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 51,7 M de parámetros en safetensors (0,2 GB de repositorio), el modelo es muy pequeño y probablemente quepa en GPUs de gama baja, pero no se confirma.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) debería ser suficiente, aunque no hay datos oficiales.
- ¿Cabe en GPU consumer? Muy probablemente sí, dado el tamaño del checkpoint, pero no está verificado en la model card.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) sobre el robot `so_follower` con cámaras OpenCV a 640x480 y 30 FPS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. La model card no reporta FPS de inferencia ni tiempos por chunk.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ronanl0201/act_move_candy | 51,7 M | no aplica | Press the enter key (so_follower) | no disponible | Hugging Face, 40 descargas |
| ACT original (paper 2304.13705) | no disponible | no aplica | Manipulación genérica (ALOHA) | no disponible | Paper y código de referencia |
| Otras políticas LeRobot (p. ej. Diffusion Policy, SmolVLA) | no disponible | no aplica | Manipulación genérica | varía por repo | Hugging Face / LeRobot |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al entrenarse con 50 episodios de una única tarea, la política está fuertemente sesgada hacia esa distribución (posiciones, iluminación y objetos vistos en la grabación).
- Riesgo de alucinación: no aplica en el sentido de texto, pero sí existe riesgo de acciones incorrectas o inseguras fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica idioma; el alcance es una tarea concreta ("Press the enter key") y un robot concreto (`so_follower`).
- Restricciones de licencia para uso comercial: la licencia figura como "no disponible"; no debe asumirse uso comercial permitido sin contactar con el autor.
- Discrepancia de dataset: los tags apuntan a `ronanl0201/move_candy_20261102` y la sección de entrenamiento a `ronanl0201/press_enter_20261102_050020`; verificar cuál se usó realmente.
- Ausencia de evaluación: no hay tasas de éxito en robot real, por lo que no se puede garantizar fiabilidad en producción.
- Dependencia de hardware: requiere un `so_follower` calibrado y dos cámaras con nombres e índices que coincidan con las claves de observación (`wrist`, `front`).
- Fecha de creación futura (2026-11-02) en los metadatos: conviene comprobar la integridad y procedencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/ronanl0201/act_move_candy
- Paper ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Dataset (según model card): https://huggingface.co/datasets/ronanl0201/press_enter_20261102_050020
- Dataset (según tags): https://huggingface.co/datasets/ronanl0201/move_candy_20261102
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ronanl0201/press_enter_20261102_050020

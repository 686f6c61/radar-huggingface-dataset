# Sergio23g/act_fill_cups

## Resumen

`Sergio23g/act_fill_cups` es una política de robótica entrenada con el método Action Chunking with Transformers (ACT), un enfoque de aprendizaje por imitación que predice trozos cortos de acciones en lugar de pasos individuales. Lo publica el usuario Sergio23g en Hugging Face usando la librería LeRobot de Hugging Face, y está especializado en una única tarea de manipulación: colocar un cubo de una caja en cada vaso vacío.

El modelo no es un LLM ni un modelo de lenguaje: es una política visomotora que consume el estado del robot (6 dimensiones) y dos cámaras (muñeca y cenital, 480x640 RGB) para producir acciones de 6 dimensiones. Con 51.668.614 parámetros y un repositorio de 0,4 GB, está pensado para ejecutarse sobre un robot `so_follower` (SO-100/SO-101 de LeRobot).

Es relevante como ejemplo práctico de entrenamiento de políticas con LeRobot: la model card documenta la configuración exacta de entrenamiento (55.000 pasos, batch 8, AdamW, lr 1e-5) y el dataset utilizado (33 episodios, 54.830 frames a 30 FPS). No obstante, no incluye resultados de evaluación en robot real, lo que limita su uso directo en producción sin validación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política por imitación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para aprendizaje por imitación que, a partir de observaciones (imágenes y estado propioceptivo), predice un chunk de acciones futuras en lugar de una sola acción. Esto reduce el error de compounding y mejora la estabilidad en tareas de manipulación. La política consume `observation.state` (6,) y dos imágenes RGB de 480x640 (`wrist` y `top`), y emite un vector de acción de 6 dimensiones. El paper de referencia es arXiv:2304.13705.

El entrenamiento se realizó con LeRobot 0.7.1 sobre el dataset `Sergio23g/fill_cups_final`: 33 episodios, 54.830 frames a 30 FPS, tarea "Put one cube from the box into each empty cup". Configuración: 55.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5, semilla 1000. No se documenta composición del dataset más allá de los episodios, ni si hubo aumentos de datos o regularización adicional.

## Capacidades

- Control visomotor para manipulación robótica de una tarea concreta (colocar cubos en vasos).
- Predicción de chunks de acciones (6 dimensiones) a partir de estado y dos vistas RGB.
- Ejecución en robot real `so_follower` mediante `lerobot-rollout`.
- Entrenamiento y fine-tuning reproducible con `lerobot-train`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni otras capacidades de modelos fundacionales.

## Casos de uso

- Automatización de una celda de pick-and-place: ejecutar la política sobre un SO-100/SO-101 para trasladar cubos de una caja a vasos, usando las dos cámaras como entrada.
- Base para fine-tuning en tareas similares: reentrenar con `lerobot-train` sobre un dataset propio de manipulación con la misma morfología de robot y cámaras.
- Benchmark interno de pipelines de imitación: comparar la política ACT con otras (Diffusion Policy, VQ-BeT) sobre la misma tarea y hardware.
- Docencia y prototipado en robótica: ejemplo reproducible de extremo a extremo (grabación de datos, entrenamiento, despliegue) con LeRobot.
- Validación de infraestructura de inferencia robótica: probar latencia y estabilidad de `lerobot-rollout` con un checkpoint real de 51,7 M de parámetros.
- Investigación en aprendizaje por imitación: analizar el efecto del chunking de acciones y de la configuración de entrenamiento en tareas de manipulación simple.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real (ni tasa de éxito ni número de ensayos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros en fp32 el peso ronda los 0,2 GB, por lo que cabe holgadamente en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) junto con los buffers de las dos cámaras.
- GPU recomendadas: no disponible; para entrenamiento se usó `--policy.device=cuda`, sin especificar modelo de GPU.
- Cabe en GPU consumer: sí, por tamaño de parámetros; requiere además captura de dos cámaras a 30 FPS.
- Opciones de despliegue: `lerobot-rollout` (inferencia) y `lerobot-train` (entrenamiento); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sergio23g/act_fill_cups | 51,7 M | no aplica | sin evaluación publicada | no disponible | Hugging Face (lerobot) |
| Otras políticas ACT en LeRobot Hub | variable | no aplica | variable según model card | variable | Hugging Face |
| Diffusion Policy (implementación LeRobot) | variable | no aplica | no disponible en esta ficha | según implementación | Hugging Face / repos |
| VQ-BeT (implementación LeRobot) | variable | no aplica | no disponible en esta ficha | según implementación | Hugging Face / repos |

No se dispone de datos comparativos de rendimiento entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- No hay resultados de evaluación en robot real: la tasa de éxito es desconocida.
- Entrenada para una única tarea y un único tipo de robot (`so_follower`); no generaliza a otras tareas, objetos o morfologías sin reentrenamiento.
- Requiere exactamente las dos cámaras (`wrist`, `top`) a 480x640 y el estado de 6 dimensiones; cambios en la configuración de sensores invalidan la política.
- Dataset pequeño (33 episodios), lo que aumenta el riesgo de sobreajuste y de baja robustez ante cambios de iluminación, posiciones o distractores.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- No es un modelo de lenguaje: no admite prompts textuales, tool calling ni razonamiento; la única entrada textual es la etiqueta de tarea en el comando de rollout.
- Sesgos y alucinaciones en el sentido de LLM no aplican; el riesgo equivalente es la ejecución de acciones erróneas o inseguras en el robot, que debe mitigarse con paradas de emergencia y límites de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sergio23g/act_fill_cups
- Dataset de entrenamiento: https://huggingface.co/datasets/Sergio23g/fill_cups_final
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Sergio23g/fill_cups_final
- Paper ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference

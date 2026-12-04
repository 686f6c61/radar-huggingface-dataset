# Pinset/act_button_ext_all6_100k

## Resumen

`Pinset/act_button_ext_all6_100k` es una política de aprendizaje por imitación basada en Action Chunking with Transformers (ACT), entrenada con la librería LeRobot de Hugging Face y publicada por el usuario Pinset. No es un modelo de lenguaje: es un controlador visomotor que consume el estado articular de un robot SO-101 (6 dimensiones) y dos cámaras RGB de 480x640 y produce directamente una acción de 6 dimensiones. Su relevancia radica en que ejemplifica el flujo completo de LeRobot para robótica de bajo coste: grabación de teleoperación, entrenamiento de una política ACT y despliegue en hardware real mediante CLI.

El modelo tiene 51.668.614 parámetros (unos 51,7 M) y un repositorio de 0,2 GB en formato safetensors. Se entrenó durante 100.000 pasos con batch size 8, optimizador AdamW y learning rate 1e-5 sobre el dataset `Pinset/so101_button_ext_all6`, compuesto por 180 episodios y 65.885 fotogramas a 30 FPS. La tarea registrada en el dataset está vacía, lo que dificulta interpretar el objetivo concreto de la política (por el nombre, parece orientada a pulsar o extender un botón con el robot SO-101).

La licencia es Apache 2.0, lo que permite uso comercial y modificación. Al ser una política específica de robot y tarea, no debe evaluarse como un modelo generalista: su valor está en la reproducibilidad del pipeline LeRobot y en servir como punto de partida para entrenar políticas ACT similares en robots SO-101.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decoder de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación definida por la política, no documentada) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión original; LeRobot no documenta cuantizaciones para esta política) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio LeRobot, 0,2 GB) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de compounding y mejora la estabilidad en tareas de manipulación. La política combina un backbone visual (procesa las dos cámaras `hand` y `overhead` a 480x640) con un transformer que integra el estado articular de 6 dimensiones y genera una acción de 6 dimensiones. El paper de referencia es arXiv:2304.13705 (Zhao et al., 2023).

El entrenamiento se realizó con LeRobot 0.6.1 durante 100.000 pasos, batch size 8, AdamW con learning rate 1e-5 y semilla 1000, sobre 180 episodios y 65.885 fotogramas a 30 FPS del dataset `Pinset/so101_button_ext_all6`. No se documenta el número de tokens (no aplica), la composición del dataset más allá de los episodios, ni si hubo aumentos de datos, RLHF o DPO (no aplica en aprendizaje por imitación). Tampoco se especifica la configuración exacta del transformer (número de capas, dimensión de embedding, número de queries del decoder), por lo que esos detalles quedan como no disponibles.

## Capacidades

- Control visomotor de un robot SO-101 (`so_follower`) a partir de dos cámaras RGB y el estado articular.
- Generación de acciones de 6 dimensiones en bucle cerrado a 30 FPS.
- Aprendizaje por imitación a partir de teleoperación, sin necesidad de recompensas ni entorno simulado.
- Predicción de action chunks para suavizar el control y reducir el error acumulado.
- Ejecución mediante `lerobot-rollout` con `--strategy.type=base` (sin grabación de episodios).
- Reentrenamiento con `lerobot-train` sobre nuevos datasets del mismo formato.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico, matemáticas, código, visión general, audio ni capacidades multilingües: es una política robótica específica.

## Casos de uso

- Automatización de la pulsación de un botón con un SO-101: la política recibe las imágenes de las cámaras `hand` y `overhead` y emite las 6 articulaciones necesarias para aproximarse y accionar el botón; es adecuada porque se entrenó exactamente sobre esa tarea en el dataset `so101_button_ext_all6`.
- Reproducción de experimentos de aprendizaje por imitación: sirve como referencia para comparar hiperparámetros (100k pasos, lr 1e-5, batch 8) en nuevas políticas ACT sobre el mismo robot.
- Base para fine-tuning en tareas de extensión o manipulación de botones: al estar en formato LeRobot y con licencia Apache 2.0, se puede reentrenar con `lerobot-train` sobre datasets propios.
- Docencia y formación en robótica de bajo coste: el pipeline completo (grabación, entrenamiento, rollout) está documentado y el modelo cabe en un repositorio de 0,2 GB, lo que facilita su uso en aulas y talleres.
- Validación de hardware SO-101: permite comprobar la calibración de cámaras y articulaciones ejecutando la política durante 60 segundos con `--duration=60`.
- Prototipado de agentes robóticos en investigación: se puede integrar en un bucle de control externo que combine la política ACT con planificadores de alto nivel, ya que la salida es un vector de acción de 6 dimensiones fácil de consumir.
- Benchmark interno de políticas ACT: al tener un checkpoint concreto y reproducible (semilla 1000), sirve como línea base frente a nuevas políticas entrenadas con los mismos datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real ("No evaluation results have been provided for this policy yet"), por lo que no hay tasas de éxito, latencia ni throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros y dos cámaras a 480x640, el checkpoint en FP32 ocupa aproximadamente 0,2 GB, por lo que en la práctica cabe en cualquier GPU consumer con 4 GB o más, aunque la cifra exacta no está documentada.
- GPU recomendadas: no disponible; LeRobot permite `--policy.device=cuda`, por lo que se puede usar cualquier GPU NVIDIA compatible con PyTorch. Una RTX 3060 o superior es suficiente por tamaño, pero no hay validación oficial.
- Cabe en GPU consumer: sí, por tamaño de parámetros (51,7 M) y de repositorio (0,2 GB); no se especifica una GPU mínima validada.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia y `lerobot-train` para reentrenamiento). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles; la política está pensada para ejecutarse a 30 FPS (frecuencia del dataset), pero no se publican mediciones reales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / observacion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pinset/act_button_ext_all6_100k | 51,7 M | 2 camaras 480x640 + estado (6,) | Pulsar boton con SO-101 | Apache 2.0 | Hugging Face (18 descargas) |
| Políticas ACT genericas de LeRobot | no disponible | configurable | Multiples tareas de manipulacion | Apache 2.0 | Hugging Face / docs LeRobot |
| Diffusion Policy (referencia) | no disponible | configurable | Manipulacion visomotora | no disponible | Repositorios de investigacion |
| Otros checkpoints SO-101 en LeRobot Hub | variable | variable | Tareas especificas | variable | Hugging Face |

La comparación cuantitativa con alternativas no está disponible porque no se publican métricas de éxito ni de rendimiento para esta política. Las políticas ACT genéricas de LeRobot y Diffusion Policy son las alternativas metodológicas más cercanas, pero no hay datos comparables en la información proporcionada.

## Limitaciones y advertencias

- Política específica de robot y tarea: entrenada para `so_follower` con cámaras `hand` y `overhead`; no funcionará en otro robot, otra disposición de cámaras u otra tarea sin reentrenamiento.
- La tarea del dataset está vacía (`Task(s): ""`), lo que impide saber con certeza qué comportamiento aprendió la política; el nombre sugiere pulsar/extender un botón, pero no está confirmado.
- Sin resultados de evaluación: no hay tasas de éxito en robot real, por lo que no se puede garantizar su fiabilidad en producción.
- Riesgo de sobreajuste a las condiciones del dataset (iluminación, posiciones, fondo); no se documentan aumentos de datos ni variaciones.
- Sin información sobre sesgos: al no ser un modelo de lenguaje, no aplican sesgos lingüísticos, pero sí posibles sesgos de recogida de datos (posiciones, objetos, entorno).
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe cumplir las condiciones de la licencia y citar el paper de ACT y LeRobot según la model card.
- No apta para tareas generales de visión, lenguaje, código o razonamiento: cualquier uso fuera de control robótico es inadecuado.
- Solo 18 descargas y 0 likes en el momento de la consulta: poca validación comunitaria; conviene tratar el checkpoint como experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pinset/act_button_ext_all6_100k
- Dataset de entrenamiento: https://huggingface.co/datasets/Pinset/so101_button_ext_all6
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Pinset/so101_button_ext_all6
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference

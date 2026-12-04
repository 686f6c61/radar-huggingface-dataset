# Pinset/act_button_ext_btn1_100k

## Resumen

Pinset/act_button_ext_btn1_100k es una política de aprendizaje por imitación para robótica basada en el método Action Chunking with Transformers (ACT), publicado por primera vez en 2023 y entrenado con la librería LeRobot de Hugging Face. El modelo predice secuencias cortas de acciones (chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. Está entrenado específicamente para el robot `so_follower` (SO-101) con dos cámaras: una en la mano y otra cenital.

El modelo resuelve una tarea concreta de manipulación: pulsar un botón externo (según el identificador `button_ext_btn1`), a partir de 30 episodios de teleoperación que suman 12.945 fotogramas a 30 FPS. Con 51.668.614 parámetros (aproximadamente 51,7 millones), es un modelo compacto que cabe holgadamente en una GPU de consumo. Su relevancia radica en que ejemplifica el flujo completo de LeRobot: captura de datos, entrenamiento de una política ACT y despliegue en hardware real, con licencia Apache 2.0.

No es un modelo de lenguaje ni un modelo multimodal general: es una política visuomotora que consume estado articular (6 dimensiones) e imágenes RGB de 480x640 y produce acciones de 6 dimensiones. Por tanto, las secciones de capacidades lingüísticas, benchmarks de texto y comparativas con LLM no aplican y se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre observaciones por paso) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (modelo robótico, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 0,2 GB) |

Especificaciones adicionales de entrada y salida:

| Elemento | Tipo | Forma |
|---|---|---|
| observation.state | STATE | (6,) |
| observation.images.hand | VISUAL | (3, 480, 640) |
| observation.images.overhead | VISUAL | (3, 480, 640) |
| action | ACTION | (6,) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un backbone de visión (encoder de imágenes) con un transformer que genera chunks de acciones. La innovación principal del método es predecir varias acciones futuras de forma conjunta y usar un mecanismo de agregación temporal (temporal ensembling) para suavizar la ejecución, lo que reduce el error compuesto típico de las políticas que predicen un solo paso. El modelo está entrenado para el robot `so_follower` con dos cámaras (`hand` y `overhead`) y estado articular de 6 dimensiones.

Los datos de entrenamiento provienen del dataset Pinset/so101_button_ext_btn1_20261127_130934: 30 episodios, 12.945 fotogramas a 30 FPS, correspondientes a la tarea de pulsar un botón externo (el campo de tarea aparece vacío en la model card). La configuración de entrenamiento documentada es: 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05, semilla 1000 y LeRobot 0.6.1. No se documenta el número total de tokens ni composición del dataset más allá de los episodios indicados, ni si hubo etapas de RLHF o DPO (no aplica en aprendizaje por imitación supervisado).

## Capacidades

- Control visuomotor de un robot SO-101 (`so_follower`) para la tarea de pulsar un botón externo.
- Predicción de chunks de acciones de 6 dimensiones a partir de estado articular e imágenes de dos cámaras.
- Aprendizaje por imitación a partir de demostraciones teleoperadas (30 episodios, 12.945 fotogramas).
- Ejecución en bucle cerrado con realimentación visual a 30 FPS (frecuencia del dataset).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso en el sentido de agentes LLM; su "razonamiento" es la política visuomotora aprendida.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales fuera del par de cámaras entrenadas.

## Casos de uso

- Automatización de pulsación de botones en líneas de montaje: la política ejecuta la tarea `button_ext_btn1` sobre un SO-101 con las cámaras `hand` y `overhead`, adecuada para tareas repetitivas de accionamiento.
- Prueba de concepto de flujo LeRobot completo: sirve como referencia para validar la captura de datos, el entrenamiento ACT y el despliegue con `lerobot-rollout` antes de escalar a tareas más complejas.
- Base para fine-tuning en tareas similares: al ser un modelo compacto (51,7 M de parámetros) y con licencia Apache 2.0, se puede reentrenar con nuevos datasets de botones o pulsadores del mismo robot.
- Evaluación de hardware y calibración: útil para comprobar el cableado, la calibración y la disposición de cámaras de un SO-101 antes de invertir en datasets mayores.
- Docencia y demostraciones de aprendizaje por imitación: el tamaño reducido y el repo de 0,2 GB permiten ejecutarlo en entornos con recursos limitados.
- Investigación en agregación temporal de acciones: permite comparar el comportamiento de ACT con otras políticas (p. ej. Diffusion Policy) sobre la misma tarea y dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros en fp32 el peso ocupa aproximadamente 0,2 GB, por lo que la VRAM necesaria es muy baja (del orden de 1-2 GB incluyendo buffers de imagen).
- GPU recomendadas: cualquier GPU con CUDA compatible con PyTorch; no se documentan requisitos mínimos específicos.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (p. ej. RTX 3060 o superior); no se especifica modelo concreto.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=Pinset/act_button_ext_btn1_100k`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas robóticas).
- Latencia y throughput estimados: no disponibles; la ejecución se realiza a 30 FPS según la frecuencia del dataset, pero no se publican medidas de latencia.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de benchmarks ni de modelos comparables en la información disponible. Como referencia metodológica, la model card cita ACT (arXiv:2304.13705) como método base, pero no se ofrecen comparaciones cuantitativas con otras políticas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con 30 episodios de un único operador y entorno, la política puede sobreajustarse a esa configuración.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero sí existe riesgo de acciones erróneas fuera de distribución (posiciones, iluminación o distracciones no vistas en entrenamiento).
- Limitaciones de contexto o idioma: no aplica idioma; la política solo funciona con las cámaras `hand` y `overhead` y el robot `so_follower` para los que fue entrenada.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero se recomienda citar el método ACT y LeRobot según la model card.
- Caveats para producción: no hay resultados de evaluación en robot real; el campo de tarea está vacío; el dataset es pequeño (30 episodios); no se documentan variantes cuantizadas ni requisitos de hardware oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Pinset/act_button_ext_btn1_100k
- Dataset de entrenamiento: https://huggingface.co/datasets/Pinset/so101_button_ext_btn1_20261127_130934
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Pinset/so101_button_ext_btn1_20261127_130934
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference

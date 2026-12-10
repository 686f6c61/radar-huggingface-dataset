# sudori0127/policy-week3-act-old

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación para robótica que predice trozos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de composición y mejora la estabilidad en tareas de manipulación. Este repositorio concreto, `sudori0127/policy-week3-act-old`, es una policy entrenada con LeRobot sobre un robot de tipo `so_follower` (brazo SO-100/101) con dos cámaras (`overhead` y `wrist`), y constituye un artefacto de entrenamiento de un proyecto personal (semana 3) más que un modelo publicado con garantías.

El modelo cuenta con 51.668.614 parámetros en formato safetensors (aproximadamente 0,2 GB), consume un vector de estado de 6 dimensiones y dos imágenes RGB de 480x640, y produce un vector de acción de 6 dimensiones. Se entrenó durante 200.000 pasos con batch size 8, optimizador AdamW y learning rate 1e-5 sobre un dataset propio de 51 episodios y 86.387 frames a 30 FPS.

Su relevancia es acotada: sirve como referencia práctica de un pipeline completo de imitación con LeRobot y como ejemplo reproducible de entrenamiento ACT, pero carece de evaluación publicada y de resultados de éxito en robot real, por lo que no debe considerarse un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (policy de imitación; ventana de observación fija por diseño, no aplica contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (modelo de robótica; la tarea se especifica con la cadena "Do task") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para aprendizaje por imitación que, en cada paso de inferencia, predice un chunk de acciones futuras en lugar de una sola acción. La arquitectura combina un codificador de imágenes (procesa las dos cámaras, `overhead` y `wrist`, a 480x640) con un codificador del estado del robot (vector de 6 dimensiones) y un decodificador transformer que genera el chunk de acciones (6 dimensiones por paso). Esta formulación reduce el error de composición típico de las políticas que predicen acción a acción y suaviza la ejecución.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `sudori0127/week3-dataset` (51 episodios, 86.387 frames, 30 FPS, tarea única "Do task"), con 200.000 pasos, batch size 8, AdamW y learning rate 1e-5, semilla 1000. No se documenta composición del dataset más allá del número de episodios y frames, ni si hubo aumento de datos, RLHF/DPO (no aplica en imitación) o técnicas adicionales como temporal ensembling en inferencia. El repositorio se marca como "old", lo que sugiere que fue sustituido por una versión posterior.

## Capacidades

- Control robótico por imitación: genera comandos de acción de 6 grados de libertad a partir de estado y dos vistas de cámara.
- Predicción de chunks de acción: emite secuencias cortas de acciones, lo que mejora la estabilidad frente a políticas paso a paso.
- Percepción visual multi-cámara: integra una vista cenital (`overhead`) y una vista de muñeca (`wrist`) de 480x640.
- Ejecución de una tarea única: entrenado para la tarea "Do task" sobre el robot `so_follower`.
- Integración con LeRobot: compatible con `lerobot-rollout` para despliegue en robot real y con `lerobot-train` para reentrenamiento.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento textual: no es un modelo de lenguaje.
- Capacidades multilingües: no aplica; no procesa texto libre más allá de la etiqueta de tarea.

## Casos de uso

- Reproducción de un pipeline de imitación: sirve como ejemplo completo de entrenamiento ACT con LeRobot (dataset, configuración y pesos) para que un equipo replique el flujo en su propio brazo SO-100/101.
- Manipulación de objetos en laboratorio: el modelo ejecuta la tarea "Do task" sobre el robot `so_follower` con dos cámaras, adecuado para prototipos de pick-and-place en entornos controlados.
- Base para fine-tuning: al ser una policy ACT de 51,7 M de parámetros, puede reentrenarse con `lerobot-train` sobre un dataset propio para adaptar la tarea o el objeto.
- Docencia y formación: útil para explicar action chunking, configuración de cámaras y flujo de entrenamiento en cursos de robótica con aprendizaje por imitación.
- Pruebas de integración de hardware: permite validar la calibración de cámaras, el puerto del robot y el bucle de inferencia antes de invertir en un entrenamiento mayor.
- Referencia comparativa interna: sirve como línea base ("old") frente a versiones posteriores de la misma policy para medir mejoras de éxito o estabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet". No se dispone de tasas de éxito en robot real, ni de comparaciones con otras policies ACT.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,7 M de parámetros y pesos en FP32 el modelo ocupa aproximadamente 0,2 GB, por lo que cabe holgadamente en cualquier GPU consumer (4 GB o más).
- GPU recomendadas: cualquier GPU con CUDA, incluida una RTX 3060/4060; para entrenamiento se recomienda al menos 8-12 GB de VRAM por el batch de imágenes a 480x640.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU modernas con al menos 4 GB.
- Opciones de despliegue: `lerobot-rollout` (estrategia base) para ejecución en robot; `lerobot-train` para reentrenamiento; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de policy.
- Latencia y throughput: no disponibles; dependen del robot, las cámaras y la GPU. La inferencia ACT es ligera, pero la latencia real está dominada por la captura de imágenes y el control del brazo.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / entrada | Licencia | Evaluacion publicada |
|---|---|---|---|---|---|
| sudori0127/policy-week3-act-old | 51,7 M | ACT (LeRobot) | estado 6D + 2 imágenes 480x640 | apache-2.0 | no |
| Policy ACT estándar de LeRobot (referencia del método) | del orden de decenas de millones (varía) | ACT | estado + imágenes | apache-2.0 (LeRobot) | depende del usuario |
| Diffusion Policy (referencia alternativa de imitación) | variable | diffusion | estado + imágenes | varía | depende del usuario |

No se dispone de datos de rendimiento comparables para este repositorio concreto; la comparación se limita a arquitectura, tamaño y licencia.

## Limitaciones y advertencias

- Sin evaluación: no hay tasas de éxito ni pruebas en robot real, por lo que se desconoce su fiabilidad.
- Tarea única y dataset pequeño: entrenado sobre 51 episodios y una sola tarea ("Do task"), con riesgo alto de sobreajuste y baja generalización a nuevos objetos, posiciones o iluminación.
- Dependencia del hardware: las cámaras y el robot deben coincidir con los nombres y la configuración de observación (`overhead`, `wrist`, `so_follower`); un cambio de montaje o calibración degrada el comportamiento.
- Repositorio marcado como "old": probablemente sustituido por una versión posterior; conviene verificar si existe una policy más reciente del mismo autor.
- Sin soporte de lenguaje ni agentes: no debe usarse para tareas de texto, razonamiento o tool calling.
- Licencia apache-2.0: permite uso comercial y modificación, pero el autor no ofrece garantías; el despliegue en producción requiere validación propia.
- Riesgo de alucinación en el sentido de acciones incorrectas: al ser una policy de imitación, puede generar comandos plausibles pero erróneos fuera de la distribución de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sudori0127/policy-week3-act-old
- Dataset de entrenamiento: https://huggingface.co/datasets/sudori0127/week3-dataset
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference

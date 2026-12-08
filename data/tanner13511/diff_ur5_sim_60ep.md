# tanner13511/diff_ur5_sim_60ep

## Resumen

`diff_ur5_sim_60ep` es una política de control visuomotor entrenada con Diffusion Policy y publicada en Hugging Face mediante la librería LeRobot. La desarrolla el usuario `tanner13511` y está pensada para robótica de manipulación: en lugar de predecir una acción única, modela la generación de trayectorias de acción completas como un proceso de difusión, lo que produce movimientos suaves y coherentes en tareas con contacto físico rico.

El modelo se apoya en el paper Diffusion Policy (arXiv:2303.04137) y se ha entrenado sobre el dataset `tanner13511/ur5_sim_all_cups_60ep`, aparentemente una simulación con un brazo UR5 y tareas de manipulación de tazas a lo largo de 60 episodios. Con 266.684.191 parámetros (unos 267 millones) y un repositorio de 1,1 GB en safetensors, es un modelo de tamaño medio, orientado a inferencia en estaciones de trabajo con GPU y no a despliegue en el borde.

Su relevancia es acotada pero clara: sirve como referencia reproducible de un pipeline completo de imitation learning con LeRobot, desde el entrenamiento hasta la evaluación en un robot SO-100, y permite a investigadores probar políticas de difusión sobre un brazo UR5 simulado sin partir de cero. No es un modelo de lenguaje ni un modelo fundacional generalista: es una política robótica específica de tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política visuomotora generativa basada en difusión, implementada en LeRobot) |
| Parametros totales | 266.684.191 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; la política consume observaciones y un horizonte de acciones) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura sigue el planteamiento de Diffusion Policy: un proceso de difusión que genera secuencias de acciones condicionadas por observaciones visuales y propioceptivas del robot. En lugar de una regresión directa acción a acción, el modelo aprende a denoizar trayectorias de acción de varios pasos, lo que mejora la estabilidad en tareas de contacto y permite producir movimientos multimodales (varias trayectorias válidas para un mismo estado). LeRobot implementa esta política con una red de denoising condicionada por las observaciones, y el checkpoint publicado contiene los pesos entrenados listos para inferencia con `lerobot-record` o para reanudar entrenamiento.

El entrenamiento se realizó sobre el dataset `tanner13511/ur5_sim_all_cups_60ep`, que por el nombre corresponde a 60 episodios de simulación con un UR5 manipulando tazas. No se especifican en la model card el número total de tokens o frames, la composición exacta del dataset, ni si hubo etapas de RLHF o ajuste fino posterior; todo ello debe considerarse no disponible. La model card incluye un ejemplo de entrenamiento desde cero con `lerobot-train` que usa `--policy.type=act`, un detalle a tener en cuenta: el ejemplo genérico de la plantilla no coincide con el tipo de política `diffusion` de este checkpoint, por lo que conviene ajustar el tipo de política al reproducir el pipeline.

## Capacidades

- Generación de trayectorias de acción multimodales para control visuomotor, con énfasis en tareas de manipulación con contacto.
- Control robótico a partir de observaciones visuales y estado del robot, integrado en el ecosistema LeRobot.
- Inferencia y evaluación mediante `lerobot-record`, con grabación de episodios y comparación contra el dataset de entrenamiento.
- Entrenamiento reproducible desde cero o ajuste fino usando `lerobot-train` sobre datasets en formato LeRobot.
- Compatibilidad con el robot SO-100 follower en los ejemplos de la model card (aunque el entrenamiento se hizo sobre un UR5 simulado).
- No dispone de tool calling, function calling, razonamiento multi-paso simbólico ni capacidades multilingües: no es un modelo de lenguaje.
- No se documentan capacidades de visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación en imitation learning: usar el checkpoint como línea base de Diffusion Policy sobre un UR5 simulado para comparar con ACT u otras políticas de LeRobot en tareas de pick-and-place de tazas.
- Reproducción de experimentos: el par modelo + dataset `ur5_sim_all_cups_60ep` permite replicar el entrenamiento y validar la variabilidad entre ejecuciones con la misma configuración.
- Evaluación de políticas en simulación: ejecutar `lerobot-record` con `--policy.path` apuntando a este checkpoint para medir éxito y suavidad de trayectoria en episodios de evaluación.
- Prototipado de pipelines de robótica: sirve como ejemplo completo de extremo a extremo (dataset, entrenamiento, checkpoint, evaluación) para equipos que adoptan LeRobot por primera vez.
- Transferencia a hardware real: partiendo de los pesos entrenados en simulación, ajustar con un pequeño dataset real de un UR5 o de un SO-100 para estudiar la brecha sim-to-real en manipulación de objetos.
- Docencia y formación: material práctico para cursos de robótica de manipulación y aprendizaje por imitación, con licencia Apache 2.0 que facilita su uso en aula y en repositorios públicos.
- Benchmarking interno de infraestructura: al tener 267 millones de parámetros y 1,1 GB de pesos, es útil para medir latencia de inferencia y throughput en distintas GPU antes de escalar a políticas mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error de trayectoria ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,1 GB solo para pesos, más memoria para activaciones y buffers de difusión; en la práctica, entre 2 y 4 GB según el número de pasos de denoising y el tamaño del batch.
- En fp16/bf16 los pesos ocupan aproximadamente 0,55 GB, con requisitos totales estimados por debajo de 2-3 GB para inferencia en batch pequeño.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM es suficiente en la práctica; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema. Para entrenamiento conviene al menos 16-24 GB (RTX 4090, A5000, A100).
- Cabe en GPU de consumo: sí, en modelos como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090.
- Opciones de despliegue: LeRobot (`lerobot-record` para inferencia, `lerobot-train` para entrenamiento). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. Dependen del número de pasos de difusión, la resolución de las imágenes de entrada y la GPU utilizada; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Tipo de política | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tanner13511/diff_ur5_sim_60ep` | Diffusion Policy (LeRobot) | 266.684.191 | no disponible | apache-2.0 | Hugging Face, 0 descargas |
| ACT (Action Chunking Transformer, LeRobot) | Transformer de chunking de acciones | no disponible | no disponible | apache-2.0 (implementación LeRobot) | Hugging Face / GitHub |
| VQ-BeT (LeRobot) | Transformer con cuantización vectorial de comportamiento | no disponible | no disponible | apache-2.0 (implementación LeRobot) | Hugging Face / GitHub |
| TDMPC2 | Model-based RL | no disponible | no disponible | MIT (implementación de referencia) | GitHub |

La comparación cuantitativa con ACT o VQ-BeT no es posible con la información disponible: no hay métricas publicadas para este checkpoint. La diferencia principal frente a ACT es el paradigma generativo (difusión frente a regresión de chunks), que suele favorecer tareas con contacto y multimodalidad de acciones a costa de mayor coste de inferencia por los pasos de denoising.

## Limitaciones y advertencias

- Modelo específico de tarea: entrenado sobre 60 episodios de simulación con tazas y un UR5; no generaliza a otras tareas, objetos o morfologías sin reentrenamiento o ajuste fino.
- Entrenado en simulación: el rendimiento en un robot real puede degradarse por la brecha sim-to-real (iluminación, dinámica, calibración de cámaras).
- Dataset pequeño: 60 episodios es un volumen reducido; puede provocar sobreajuste y baja robustez ante variaciones de posición inicial o iluminación.
- Riesgo de alucinación en el sentido de trayectorias no válidas o inseguras: como toda política generativa, puede producir acciones plausibles pero incorrectas; requiere supervisión y límites de seguridad en hardware real.
- Sin datos de benchmarks ni métricas de éxito publicadas, por lo que no se puede avalar su rendimiento con evidencia.
- La model card contiene un ejemplo de entrenamiento con `--policy.type=act`, que no corresponde a la política de difusión de este checkpoint; hay que corregirlo al reproducir el pipeline.
- Idiomas no aplicables; no es un modelo lingüístico.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene revisar las licencias del dataset asociado y de las dependencias de LeRobot antes de desplegar en producción.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanner13511/diff_ur5_sim_60ep
- Dataset de entrenamiento: https://huggingface.co/datasets/tanner13511/ur5_sim_all_cups_60ep
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy

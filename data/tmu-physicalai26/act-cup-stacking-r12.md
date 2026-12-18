# tmu-physicalai26/act-cup-stacking-r12

## Resumen

`act-cup-stacking-r12` es una política de imitación para robótica entrenada con el método Action Chunking with Transformers (ACT), publicado en el artículo arXiv 2304.13705. El modelo lo ha subido el usuario `tmu-physicalai26` y está empaquetado con la librería LeRobot de Hugging Face, orientada a flujos de entrenamiento y evaluación de políticas robóticas. Su nombre indica que ha sido entrenado sobre el dataset `tmu-physicalai26/cup-stacking-r12`, una tarea de apilamiento de vasos.

ACT predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación en tareas de manipulación y suele mejorar las tasas de éxito respecto a políticas paso a paso. El modelo tiene 51.673.736 parámetros en sus pesos completos, un tamaño de repositorio de 0,2 GB y se distribuye en formato safetensors bajo licencia Apache 2.0.

Es relevante ahora porque LeRobot se ha consolidado como un marco estándar para entrenar y desplegar políticas de imitación en robots de bajo coste (como el SO-100/SO-101), y este checkpoint es un ejemplo reproducible de un pipeline completo: dataset, entrenamiento con `lerobot-train` y evaluación con `lerobot-record`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Action Chunking (ACT), política de imitación |
| Parametros totales | 51.673.736 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no aplica (modelo de robótica, sin salida de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es una política de aprendizaje por imitación basada en un transformer que, a partir de observaciones (típicamente imágenes de cámara y estado de las articulaciones), predice un chunk de acciones futuras de longitud fija en lugar de una única acción. El artículo original (arXiv 2304.13705) describe el entrenamiento sobre datos de teleoperación y reporta tasas de éxito altas en tareas de manipulación fina.

El checkpoint se ha entrenado con LeRobot sobre el dataset `tmu-physicalai26/cup-stacking-r12`, correspondiente a una tarea de apilamiento de vasos. No se dispone de información sobre el número de episodios, la composición del dataset, el número de épocas ni si se aplicaron técnicas de aumento de datos. Tampoco se documenta el robot objetivo en la model card, aunque los ejemplos de evaluación de LeRobot usan el brazo `so100_follower`.

## Capacidades

- Predicción de chunks de acción para control robótico de manipulación.
- Aprendizaje por imitación a partir de datos de teleoperación.
- Entrada multimodal habitual en ACT: imágenes de cámara y estado de articulaciones (la model card no detalla la configuración exacta de entradas).
- Integración nativa con LeRobot para entrenamiento (`lerobot-train`) y evaluación (`lerobot-record`).
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso simbólico.
- Capacidad multilingüe: no aplica.
- No se documentan modos especiales (thinking, visión general, audio) más allá de la percepción visual propia de la política.

## Casos de uso

- Apilamiento de vasos en entorno de laboratorio: el modelo ejecuta la tarea para la que fue entrenado sobre el dataset `cup-stacking-r12`, sirviendo como referencia reproducible de un pipeline LeRobot completo.
- Evaluación comparativa de políticas ACT: usar este checkpoint como línea base frente a otras políticas (Diffusion Policy, SmolVLA) en la misma tarea y robot.
- Reproducción de experimentos de imitación: el repositorio incluye comandos de entrenamiento y evaluación, lo que permite replicar el flujo con otros datasets.
- Prototipado en robótica de bajo coste: desplegable en brazos tipo SO-100/SO-101 con `lerobot-record` y `--policy.path` apuntando a este checkpoint.
- Docencia e investigación en aprendizaje por imitación: ejemplo práctico de action chunking con un modelo pequeño (51,7 M de parámetros) y licencia permisiva.
- Integración en pipelines de datos sintéticos o aumentados: servir de política inicial para fine-tuning sobre nuevas variantes de la tarea de apilamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de evaluación ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamaño de pesos (51,7 M de parámetros, repo de 0,2 GB), la inferencia en FP32 ocuparía del orden de 200-400 MB de pesos, más las activaciones de las cámaras de entrada.
- GPU recomendadas: no documentadas; LeRobot usa `--policy.device=cuda` en los ejemplos, lo que sugiere GPU NVIDIA, pero no se especifica modelo.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño reducido del modelo, aunque no hay confirmación oficial en la información disponible.
- Opciones de despliegue: LeRobot (`lerobot-record` para evaluación e inferencia); no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a una política robótica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia cualitativa, ACT se compara habitualmente en la literatura con Diffusion Policy y con políticas basadas en transformers como SmolVLA, pero no hay cifras en la model card para establecer una comparación numérica.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-cup-stacking-r12 | 51.673.736 | no disponible | no disponible | Apache 2.0 | Hugging Face (LeRobot) |
| Diffusion Policy | no disponible | no aplica | no disponible | no disponible | no disponible |
| SmolVLA | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está especializado en una única tarea (apilamiento de vasos) y un dataset concreto; no generaliza a otras tareas sin reentrenamiento o fine-tuning.
- No hay métricas publicadas de tasa de éxito ni de robustez, por lo que no se puede garantizar su comportamiento en producción.
- No se documenta el robot objetivo ni la configuración de sensores; es necesario verificar compatibilidad con el hardware antes de desplegar.
- Riesgo de sobreajuste al dataset de teleoperación: la variabilidad de condiciones (iluminación, posiciones iniciales) no está documentada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no incluye garantías ni soporte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un checkpoint recién subido y sin validación comunitaria.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni usarse para tareas de NLP.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tmu-physicalai26/act-cup-stacking-r12
- Artículo ACT (arXiv 2304.13705): https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas de imitación: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Dataset asociado: tmu-physicalai26/cup-stacking-r12 (referenciado en los tags del modelo)

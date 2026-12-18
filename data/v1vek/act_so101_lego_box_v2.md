# v1vek/act_so101_lego_box_v2

## Resumen

`v1vek/act_so101_lego_box_v2` es una política de imitación robótica basada en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación publicado en el paper arXiv:2304.13705 que predice bloques cortos de acciones en lugar de pasos individuales. El modelo ha sido entrenado y subido al Hub mediante LeRobot, la librería de robótica de Hugging Face, y está asociado al dataset `v1vek/so101_lego_box`, orientado a una tarea de manipulación de cajas de Lego con un brazo robótico SO-101.

Con 51.668.614 parámetros y un tamaño de repositorio de 0,2 GB, se trata de una política compacta de tipo transformer con cabezal de acción, pensada para ejecutarse en hardware de robótica de bajo coste (brazos SO-100/SO-101) y no para generación de texto. Su relevancia radica en que demuestra el flujo completo de entrenamiento y despliegue de políticas de imitación en código abierto con licencia Apache 2.0, reproducible con los comandos `lerobot-train` y `lerobot-record`.

No es un modelo de lenguaje: no procesa ni genera texto, no tiene ventana de contexto conversacional ni soporte multilingüe. Su entrada son observaciones (imágenes y estado del robot) y su salida son comandos de acción para el brazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación con encoder visual y transformer con cabezal de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Dataset de entrenamiento | v1vek/so101_lego_box |
| Tamano del repositorio | 0,2 GB |
| Region | us |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que, en lugar de predecir una única acción por paso de tiempo, predice un chunk de varias acciones futuras de forma conjunta. La arquitectura combina un encoder visual (procesa las observaciones de cámara) con un transformer que modela la secuencia de observaciones y acciones, y un cabezal que decodifica el chunk de acciones. Este enfoque reduce el error de acumulación típico de las políticas paso a paso y suele lograr tasas de éxito altas en tareas de manipulación con datos de teleoperación.

El entrenamiento se ha realizado con LeRobot sobre el dataset `v1vek/so101_lego_box`, que contiene episodios teleoperados de la tarea de manipulación de cajas de Lego con un brazo SO-101. No se dispone de información sobre el número de episodios, el número de tokens o pasos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de refinamiento posteriores. El modelo se distribuye como checkpoint de política listo para inferencia con `lerobot-record`.

## Capacidades

- Predicción de chunks de acciones para control de un brazo robótico SO-101 en la tarea de manipulación de cajas de Lego.
- Aprendizaje por imitación a partir de datos de teleoperación (no requiere recompensas ni entorno simulado).
- Entrada multimodal: observaciones visuales de cámara más estado del robot.
- Salida de comandos de acción de bajo nivel para el efector final y articulaciones del brazo.
- Integración nativa con el ecosistema LeRobot para entrenamiento, evaluación y despliegue.
- No soporta generación de texto, razonamiento lingüístico, tool calling, agentes conversacionales ni capacidades multilingües.

## Casos de uso

- Manipulación de objetos en laboratorio: el modelo ejecuta la política entrenada para recoger y colocar cajas de Lego con un brazo SO-101, siendo adecuado porque ha sido entrenado específicamente sobre episodios teleoperados de esa tarea.
- Reproducción de experimentos de imitación robótica: investigadores pueden evaluar la política con `lerobot-record` sobre el robot `so100_follower` y comparar tasas de éxito frente a otras políticas ACT.
- Base para fine-tuning en tareas similares: al ser un checkpoint ACT entrenado con LeRobot, puede servir como punto de partida para reentrenar sobre nuevos datasets de manipulación con el mismo brazo.
- Prototipado de pipelines de robótica de bajo coste: su tamaño reducido (0,2 GB, ~51,7 M de parámetros) permite ejecutar inferencia en GPUs de consumo o incluso en equipos cercanos al robot.
- Automatización de tareas de pick-and-place en entornos controlados: la predicción de chunks de acciones reduce la acumulación de errores en secuencias de manipulación repetitivas.
- Validación de flujos de datos teleoperados: el modelo permite cerrar el ciclo dataset-teleoperación-entrenamiento-evaluación dentro de LeRobot, útil para equipos que construyen sus propios datasets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors (0,2 GB de repositorio), la inferencia en precisión nativa requiere del orden de 1 GB o menos de VRAM, incluyendo buffers de imagen.
- GPU recomendadas: cualquier GPU con CUDA capaz de ejecutar PyTorch, incluidas RTX 3060, RTX 4090, A100 o H100; el modelo es lo suficientemente pequeño para GPUs de consumo.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de dispositivo CUDA o CPU mediante `--policy.device`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| v1vek/act_so101_lego_box_v2 | 51,7 M | no aplica | no disponible | apache-2.0 | Hugging Face Hub |
| Otras políticas ACT en LeRobot | no disponible | no aplica | no disponible | variable (según autor) | Hugging Face Hub |
| Políticas de imitación alternativas (p. ej. Diffusion Policy) | no disponible | no aplica | no disponible | variable | Hugging Face Hub / repositorios académicos |

No se dispone de datos comparativos de rendimiento entre este checkpoint y otras políticas de imitación en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en una única tarea (manipulación de cajas de Lego con SO-101) y no generaliza a otras tareas sin reentrenamiento.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, código ni multilingüismo.
- No se han publicado métricas de tasa de éxito, número de episodios de entrenamiento ni evaluación formal.
- Riesgo de sobreajuste al entorno y a las condiciones de iluminación, cámara y configuración del robot empleadas durante la teleoperación.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria del checkpoint.
- Requiere el ecosistema LeRobot y un robot SO-101/SO-100 compatible para su despliegue real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/v1vek/act_so101_lego_box_v2
- Dataset asociado: https://huggingface.co/datasets/v1vek/so101_lego_box
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy

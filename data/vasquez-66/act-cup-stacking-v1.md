# vasquez-66/act-cup-stacking-v1

## Resumen

`vasquez-66/act-cup-stacking-v1` es una política de robótica basada en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación que predice bloques cortos de acciones en lugar de pasos individuales. El modelo lo publica el usuario `vasquez-66` mediante la librería LeRobot de Hugging Face y está entrenado sobre el dataset `faikur/cup-stacking-v1`, orientado a la tarea de apilar vasos.

No es un modelo de lenguaje: es un checkpoint de robótica con 51.673.736 parámetros de pesos completos, empaquetado en safetensors, con un tamaño de repositorio de 0,2 GB. Su relevancia radica en que ejemplifica el flujo estándar de LeRobot para entrenar y desplegar políticas de imitación en robots de bajo coste (el ejemplo de la model card usa el brazo `so100_follower`), lo que permite reproducir experimentos de manipulación con hardware asequible.

La ficha se basa únicamente en los metadatos del Hub y en la model card proporcionada; no hay información publicada sobre benchmarks, composición del dataset ni detalles de entrenamiento más allá de lo indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de aprendizaje por imitación |
| Parametros totales | 51.673.736 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; la entrada son observaciones del robot) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705. En lugar de predecir una acción por paso, el modelo predice un chunk de acciones cortas, lo que reduce el error de acumulación y suele mejorar las tasas de éxito en tareas de manipulación. La política se entrena a partir de datos de teleoperación, tal como indica la model card.

El checkpoint se ha entrenado y subido al Hub con LeRobot, la librería de robótica de Hugging Face. El dataset asociado es `faikur/cup-stacking-v1`, pero no se dispone de información sobre el número de episodios, la composición de las observaciones, el tipo de robot usado durante la recogida de datos ni si hubo aumentos de datos o ajuste fino posterior. Tampoco se detallan hiperparámetros de entrenamiento ni innovaciones técnicas adicionales más allá del propio mecanismo de action chunking.

## Capacidades

- Control robótico por imitación para la tarea de apilar vasos (cup stacking).
- Predicción de chunks de acciones cortas en lugar de acciones individuales.
- Integración con el ecosistema LeRobot para entrenamiento (`lerobot-train`) e inferencia/evaluación (`lerobot-record`).
- Ejecución sobre robots compatibles con LeRobot, con el ejemplo de la model card usando `so100_follower`.
- No dispone de capacidades de generación de texto, razonamiento, código, visión general, tool calling ni agentes multi-paso.
- No hay soporte multilingüe ni modo de pensamiento (thinking mode).

## Casos de uso

- Apilado de vasos en laboratorio: el modelo ejecuta la política entrenada sobre el dataset `faikur/cup-stacking-v1` para reproducir la tarea de manipulación, siendo adecuado porque ACT está diseñado específicamente para tareas de imitación con chunks de acción.
- Evaluación de políticas de imitación: usar `lerobot-record` con `--policy.path` apuntando a este checkpoint para medir la tasa de éxito en 10 episodios, tal como sugiere la model card.
- Reproducción de experimentos de robótica de bajo coste: el ejemplo con `so100_follower` permite validar el pipeline completo en hardware asequible.
- Punto de partida para ajuste fino: reentrenar la política con `lerobot-train` sobre un dataset propio de apilado de vasos para adaptarla a otro robot o entorno.
- Docencia y formación en aprendizaje por imitación: sirve como ejemplo reproducible del flujo LeRobot (entrenamiento, checkpoints, evaluación) en cursos de robótica.
- Integración en pipelines de investigación: el checkpoint en safetensors y la licencia Apache 2.0 facilitan su uso como baseline en comparativas de métodos de imitación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 M de parámetros el checkpoint es pequeño (0,2 GB de repositorio), pero no se detalla el consumo real en inferencia.
- GPU recomendadas: no disponible; la model card usa `--policy.device=cuda` en el ejemplo de entrenamiento, sin especificar modelo de GPU.
- Cabe en GPU de consumo: previsiblemente sí por el tamaño del checkpoint, aunque no hay confirmación en la información disponible.
- Opciones de despliegue: LeRobot (`lerobot-train` para entrenamiento y `lerobot-record` para inferencia/evaluación sobre robots compatibles, como `so100_follower`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia de categoría, el propio método ACT (arXiv:2304.13705) es el marco del que deriva esta política, pero no se aportan datos de otros checkpoints de LeRobot para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El modelo está especializado únicamente en la tarea de apilar vasos del dataset `faikur/cup-stacking-v1`; no generaliza a otras tareas sin reentrenamiento.
- No hay información sobre sesgos, tasas de éxito ni condiciones de evaluación; el rendimiento real es desconocido.
- No es un modelo de lenguaje: no tiene contexto textual, capacidades multilingües ni generación de texto.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validación por parte de la comunidad.
- No se detallan los requisitos del robot ni del entorno físico necesarios para ejecutar la política, más allá del ejemplo con `so100_follower`.
- No se especifican limitaciones de cuantización ni formatos alternativos de pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vasquez-66/act-cup-stacking-v1
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Dataset: https://huggingface.co/datasets/faikur/cup-stacking-v1

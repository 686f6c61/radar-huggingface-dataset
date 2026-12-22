# physicalai26-123/act_cup_stacking_v1

## Resumen

`physicalai26-123/act_cup_stacking_v1` es una política de robótica basada en Action Chunking with Transformers (ACT), un método de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. El modelo ha sido entrenado y publicado en el Hub mediante LeRobot, la librería de robótica de Hugging Face, a partir del dataset `physicalai26-123/cup_stacking_v1`, orientado a la tarea de apilar vasos.

El repositorio contiene 51.673.736 parámetros en formato safetensors (0,2 GB) y se distribuye con licencia Apache 2.0. Su relevancia radica en que ejemplifica el flujo estándar de entrenamiento y despliegue de políticas de imitación en LeRobot, reproducible con los comandos `lerobot-train` y `lerobot-record` sobre un robot seguidor SO100.

No es un modelo de lenguaje: no procesa texto ni dispone de ventana de contexto, idiomas o capacidades generativas. Su entrada son observaciones del entorno robótico (imágenes y estado) y su salida son comandos de acción para el actuador.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parámetros totales | 51.673.736 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política robótica, no modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705. En lugar de predecir una acción por paso, el modelo predice un chunk de acciones futuras, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. La arquitectura combina un codificador visual y un transformer que modela la secuencia de observaciones y acciones.

El entrenamiento se realiza a partir de datos de teleoperación recogidos en el dataset `physicalai26-123/cup_stacking_v1`. La model card no detalla el número de episodios, la composición del dataset ni si se aplicaron técnicas de aumento de datos o regularización adicionales. El flujo de entrenamiento estándar se ejecuta con `lerobot-train` usando `--policy.type=act` y dispositivo CUDA.

## Capacidades

- Control robótico por imitación para la tarea de apilar vasos.
- Predicción de chunks de acción a partir de observaciones visuales y de estado.
- Ejecución de inferencia y evaluación mediante `lerobot-record` sobre un robot SO100 follower.
- Integración nativa con el ecosistema LeRobot y el Hub de Hugging Face.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Apilado de vasos en laboratorio: el modelo ejecuta la política entrenada sobre un robot SO100 para completar la tarea de apilar vasos a partir de observaciones visuales.
- Evaluación reproducible de políticas: permite comparar el rendimiento de ACT frente a otras políticas de LeRobot sobre el mismo dataset usando `lerobot-record` con `--episodes=10`.
- Punto de partida para fine-tuning: sirve como checkpoint inicial para reentrenar ACT sobre datasets propios de manipulación con `lerobot-train`.
- Docencia e investigación en aprendizaje por imitación: ejemplo funcional y ligero (0,2 GB) para estudiar action chunking y su efecto en la estabilidad del control.
- Integración en pipelines de robótica de bajo coste: el tamaño reducido permite desplegar la política en equipos con GPU de consumo.
- Validación de flujos de datos teleoperados: útil para verificar que un dataset nuevo es compatible con el formato de LeRobot antes de escalar el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamaño (51,7 M de parámetros, 0,2 GB en safetensors) es previsible que quepa en GPUs de consumo, aunque no se confirma.
- GPU recomendadas: no disponible. El flujo de entrenamiento documentado usa `--policy.device=cuda`.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el tamaño del checkpoint sugiere que sí, pero no hay dato oficial.
- Opciones de despliegue: LeRobot (`lerobot-record` para inferencia/evaluación, `lerobot-train` para entrenamiento).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este checkpoint ni de políticas comparables en la información proporcionada. Como referencia de categoría, ACT frente a otras políticas de LeRobot (por ejemplo, Diffusion Policy o TDMPC) se diferencia por predecir chunks de acción en lugar de pasos individuales, pero no hay cifras comparativas publicadas en esta ficha.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| act_cup_stacking_v1 | 51.673.736 | no aplica | Apache 2.0 | Hub de Hugging Face |
| Otras políticas LeRobot | no disponible | no aplica | no disponible | Hub de Hugging Face |

## Limitaciones y advertencias

- El modelo está especializado en la tarea de apilar vasos; no generaliza a otras tareas sin reentrenamiento.
- No es un modelo de lenguaje: no admite prompts textuales, tool calling ni razonamiento multi-paso.
- La model card no documenta sesgos, tasas de éxito, número de episodios de entrenamiento ni condiciones de evaluación.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de acciones erróneas fuera de la distribución de entrenamiento.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones del dataset asociado.
- Uso en producción requiere validación específica sobre el robot y el entorno reales; no hay métricas publicadas que respalden el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/physicalai26-123/act_cup_stacking_v1
- Dataset: https://huggingface.co/datasets/physicalai26-123/cup_stacking_v1
- Paper ACT: https://huggingface.co/papers/2304.13705
- LeRobot (repositorio): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy

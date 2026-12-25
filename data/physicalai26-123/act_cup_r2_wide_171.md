# physicalai26-123/act_cup_r2_wide_171

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación para robótica que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales. El modelo `physicalai26-123/act_cup_r2_wide_171` es una política ACT entrenada con LeRobot sobre el dataset `physicalai26-123/cup_r2_wide_171` y publicada en el Hub de Hugging Face el 25 de diciembre de 2026.

La política resuelve el problema del control robótico de precisión a partir de demostraciones teleoperadas, reduciendo el error de acumulación típico de los enfoques paso a paso mediante la predicción de secuencias de acciones. Es relevante porque permite reentrenar y desplegar políticas de manipulación en robots de bajo coste (como el SO-100) con herramientas estándar de LeRobot.

El modelo tiene 51.673.736 parámetros totales, se distribuye en formato safetensors (0,2 GB de repositorio) bajo licencia Apache 2.0 y se integra en el pipeline `robotics` de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ACT (Action Chunking with Transformers), aprendizaje por imitación |
| Parametros totales | 51.673.736 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (política de control robótico; no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robótica, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación basado en transformer que, en lugar de predecir una única acción por paso, predice un chunk de acciones futuras a partir de observaciones (habitualmente imágenes de cámara y estado de las articulaciones). Esta formulación reduce el problema de compounding error y mejora la estabilidad del control en tareas de manipulación.

El modelo se ha entrenado con LeRobot sobre el dataset `physicalai26-123/cup_r2_wide_171`. No se dispone de información sobre el número de episodios, la composición del dataset, el número de tokens de entrenamiento ni sobre el uso de RLHF o DPO (no aplicable en este dominio). Tampoco se detallan innovaciones adicionales más allá del propio mecanismo de action chunking descrito en el paper arXiv:2304.13705.

## Capacidades

- Predicción de chunks de acciones para control robótico de manipulación.
- Aprendizaje por imitación a partir de datos teleoperados.
- Ejecución de políticas entrenadas mediante `lerobot-record` sobre robots compatibles (por ejemplo, `so100_follower`).
- Integración con el ecosistema LeRobot para entrenamiento y evaluación.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni capacidades de visión generativa (las observaciones visuales se usan como entrada de la política, no como salida).

## Casos de uso

- Manipulación de objetos en laboratorio: ejecutar una política entrenada para recoger y colocar tazas u objetos similares en el entorno definido por el dataset `cup_r2_wide_171`, usando `lerobot-record` con un robot SO-100 seguidor.
- Reentrenamiento rápido de políticas para nuevas tareas: usar este modelo como referencia o punto de partida para entrenar políticas ACT sobre datasets propios con `lerobot-train --policy.type=act`.
- Evaluación reproducible en robótica: comparar el éxito de la política en episodios controlados (`--episodes=10`) frente a otras políticas ACT entrenadas con LeRobot.
- Prototipado en robótica de bajo coste: desplegar la política en brazos robóticos tipo SO-100 en entornos de investigación con presupuesto limitado.
- Automatización de tareas repetitivas de pick-and-place: emplear el modelo en celdas de trabajo donde la tarea está acotada y se dispone de demostraciones teleoperadas.
- Docencia y formación en aprendizaje por imitación: utilizar el repositorio como ejemplo completo del flujo de entrenamiento y evaluación de ACT en LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,6 M de parámetros en safetensors (0,2 GB de repo) es previsible que la inferencia quepa en GPUs de consumo, aunque el dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo?: previsiblemente sí por tamaño de pesos, pero no confirmado en la documentación.
- Opciones de despliegue: inferencia y evaluación mediante `lerobot-record` (LeRobot), con soporte de `--policy.device=cuda`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| physicalai26-123/act_cup_r2_wide_171 | 51.673.736 | No disponible | No disponible | Apache 2.0 | Hugging Face Hub |
| Otras políticas ACT en LeRobot | No disponible | No disponible | No disponible | Variable | Hugging Face Hub |
| Políticas de imitación alternativas (p. ej. Diffusion Policy) | No disponible | No disponible | No disponible | Variable | Hugging Face Hub |

No se dispone de datos comparativos de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica en el sentido de lenguaje; en robótica el riesgo equivalente es la generalización limitada a entornos distintos de los datos de entrenamiento.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no aplica.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft.
- Advertencias para producción: el modelo está entrenado específicamente sobre el dataset `cup_r2_wide_171`; su rendimiento fuera de ese dominio no está garantizado. No hay métricas publicadas de éxito, número de episodios de entrenamiento ni detalles del entorno. El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- [Hugging Face: physicalai26-123/act_cup_r2_wide_171](https://huggingface.co/physicalai26-123/act_cup_r2_wide_171)
- [Paper ACT (arXiv:2304.13705)](https://huggingface.co/papers/2304.13705)
- [LeRobot (GitHub)](https://github.com/huggingface/lerobot)
- [LeRobot Docs](https://huggingface.co/docs/lerobot/index)
- [Guía de entrenamiento de políticas](https://huggingface.co/docs/lerobot/il_robots#train-a-policy)

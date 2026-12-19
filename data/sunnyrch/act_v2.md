# sunnyrch/act_v2

## Resumen

`sunnyrch/act_v2` es un modelo de política robótica basado en Action Chunking with Transformers (ACT), una técnica de aprendizaje por imitación publicada en el artículo arXiv 2304.13705. Lo desarrolla el usuario sunnyrch y se ha entrenado y publicado con la librería LeRobot de Hugging Face, que estandariza el entrenamiento y la evaluación de políticas robóticas sobre el Hub.

A diferencia de un modelo de lenguaje, ACT no genera texto: predice secuencias cortas de acciones (chunks) a partir de observaciones del robot, en lugar de un único paso. Está entrenado con el dataset `meeggggggg/toyblocks_v2`, orientado a una tarea de manipulación de bloques.

Con 51.673.736 parámetros y un repositorio de 0,2 GB, es un modelo pequeño y ligero pensado para ejecutarse en tiempo real sobre hardware de robótica de bajo coste, como el brazo SO-100 que aparece en los comandos de evaluación de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer para políticas de imitación (ACT, Action Chunking with Transformers) |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que, en lugar de predecir una acción por paso, predice un chunk de acciones futuras. Esto reduce el problema de acumulación de errores y la varianza de las demostraciones humanas, y suele mejorar las tasas de éxito en tareas de manipulación. La arquitectura combina un encoder visual y un transformer que modela la secuencia de observaciones y acciones.

El modelo se ha entrenado con el dataset `meeggggggg/toyblocks_v2` mediante LeRobot, la librería de Hugging Face para políticas robóticas. No se dispone de información sobre el número de tokens, composición del dataset ni si se aplicaron técnicas de RLHF o DPO; en modelos de imitación robótica estos conceptos no aplican del mismo modo que en LLM.

## Capacidades

- Predicción de chunks de acciones para control robótico (manipulación).
- Aprendizaje por imitación a partir de datos de teleoperación.
- Integración con el ecosistema LeRobot para entrenamiento, registro y evaluación.
- Evaluación sobre robots tipo SO-100 follower mediante `lerobot-record`.
- No dispone de capacidades de generación de texto, visión general, código, matemáticas ni tool calling.
- No dispone de soporte multilingüe ni de modo de razonamiento.

## Casos de uso

- Manipulación de bloques en laboratorio: el modelo ejecuta una política entrenada sobre el dataset `toyblocks_v2` para apilar o mover bloques con un brazo SO-100, aprovechando la predicción por chunks para reducir el error acumulado.
- Investigación en aprendizaje por imitación: sirve como punto de partida reproducible para comparar variantes de ACT y ajustar hiperparámetros con LeRobot.
- Prototipado de políticas robóticas de bajo coste: con 51,7 M de parámetros y 0,2 GB de pesos, puede ejecutarse en hardware modesto junto a un brazo SO-100.
- Evaluación comparativa de datasets: permite medir el efecto del dataset `toyblocks_v2` frente a otros conjuntos de teleoperación usando el mismo pipeline de LeRobot.
- Reproducción de experimentos: los comandos de la model card permiten entrenar desde cero y evaluar la política con `lerobot-train` y `lerobot-record`.
- Educación y demostraciones: útil para mostrar el flujo completo de entrenamiento y despliegue de una política de imitación en robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 M de parámetros y pesos safetensors de 0,2 GB, la huella en memoria es reducida y cabe en GPUs consumer.
- GPU recomendadas: no se especifican; la model card usa `--policy.device=cuda` en el entrenamiento, por lo que se asume una GPU NVIDIA.
- Cabe en GPU consumer: sí, por tamaño de pesos (0,2 GB), aunque no se detallan modelos concretos.
- Opciones de despliegue: LeRobot (`lerobot-train`, `lerobot-record`), con soporte de checkpoints locales o del Hub.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, ACT es la arquitectura base de políticas de imitación en LeRobot, pero no se han aportado datos de otros modelos para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Modelo específico de robótica: no es un LLM y no debe evaluarse con benchmarks de lenguaje.
- Entrenado sobre un único dataset (`meeggggggg/toyblocks_v2`), por lo que su generalización a otras tareas o entornos no está garantizada.
- No se han publicado métricas de éxito ni benchmarks; el rendimiento real es desconocido.
- Depende del robot y del pipeline de LeRobot para su ejecución; no es un modelo de propósito general.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el autor no ofrece garantías sobre el comportamiento en producción.
- Riesgo de fallos por acumulación de error si la política se ejecuta fuera de la distribución de entrenamiento.
- No se dispone de información sobre sesgos, idiomas ni cuantizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/sunnyrch/act_v2
- Paper ACT: https://huggingface.co/papers/2304.13705
- LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Dataset: https://huggingface.co/datasets/meeggggggg/toyblocks_v2

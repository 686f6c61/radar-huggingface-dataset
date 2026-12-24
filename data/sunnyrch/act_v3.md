# sunnyrch/act_v3

## Resumen

`sunnyrch/act_v3` es una política de control robótico basada en Action Chunking with Transformers (ACT), un método de aprendizaje por imitación presentado en el paper arXiv 2304.13705. El modelo predice secuencias cortas de acciones (chunks) en lugar de pasos individuales, lo que reduce el error acumulado y mejora la estabilidad en tareas manipulativas aprendidas a partir de demostraciones teleoperadas.

Lo publica el usuario sunnyrch en el Hub de Hugging Face, empaquetado con la librería LeRobot de Hugging Face. Los pesos ocupan 0,2 GB con 51.673.736 parámetros y se distribuyen en formato safetensors bajo licencia Apache 2.0. Está entrenado con el dataset `meeggggggg/toyblocks_v3`, orientado a tareas de manipulación de bloques.

Su relevancia es limitada pero clara: sirve como ejemplo reproducible de un pipeline completo de LeRobot (entrenamiento con `lerobot-train` y evaluación con `lerobot-record` sobre un robot SO-100 follower), aunque sus métricas de éxito no están publicadas y el modelo tiene cero descargas y cero likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ACT (Action Chunking with Transformers) con codificador visual y decodificador de acciones |
| Parametros totales | 51.673.736 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (política de imitación por episodio, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robótica, sin salida textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | LeRobot |
| Pipeline | robotics |
| Dataset de entrenamiento | meeggggggg/toyblocks_v3 |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT es una política de aprendizaje por imitación que combina un backbone transformer con un mecanismo de chunking de acciones: en cada paso de inferencia emite un bloque de k acciones futuras en lugar de una sola, lo que mitiga el problema de compounding error típico de los métodos de imitación paso a paso. El modelo aprende exclusivamente de datos teleoperados, sin necesidad de refuerzo ni de un simulador.

Los detalles concretos de entrenamiento (número de tokens o episodios, composición del dataset, hiperparámetros, si hubo aumentación o regularización específica) no están disponibles en la información proporcionada. La model card únicamente enlaza al paper y a la guía de entrenamiento de LeRobot, e indica que el modelo se entrenó y subió al Hub mediante LeRobot.

## Capacidades

- Predicción de chunks de acciones para control robótico de manipulación.
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Evaluación sobre robots compatibles con LeRobot, como el SO-100 follower.
- Integración directa con las herramientas `lerobot-train` y `lerobot-record`.
- Entrada multimodal de observaciones (imágenes y estado del robot) según el diseño estándar de ACT.
- No dispone de generación de texto, razonamiento simbólico, tool calling, capacidades multilingües ni modo de razonamiento explícito.

## Casos de uso

- Manipulación de bloques en laboratorio: el modelo predice chunks de acciones a partir de la observación visual para apilar o mover bloques, replicando las trayectorias del dataset `toyblocks_v3`.
- Reproducción de una política de imitación en un SO-100: con `lerobot-record --robot.type=so100_follower --policy.path=sunnyrch/act_v3` se puede evaluar el modelo durante 10 episodios y medir la tasa de éxito real.
- Punto de partida para fine-tuning: sirve como checkpoint inicial para reentrenar con un dataset propio de demostraciones teleoperadas mediante `lerobot-train --policy.type=act`.
- Prototipado de pipelines de robótica en investigación: permite validar el flujo completo de datos, entrenamiento e inferencia de LeRobot sin partir de cero.
- Docencia y demostraciones de imitation learning: el modelo es pequeño (0,2 GB) y se puede desplegar en estaciones de trabajo con GPU de gama media para ilustrar el funcionamiento de ACT.
- Benchmark interno de técnicas de chunking: al ser una política ACT estándar, sirve como línea base para comparar variantes como difusión o flow matching dentro del mismo entorno y dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, curvas de entrenamiento ni comparativas numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 millones de parámetros y pesos de 0,2 GB, el modelo es muy ligero y previsiblemente cabe en GPUs de consumo, pero no hay cifras oficiales.
- GPU recomendadas: no disponibles. La guía de LeRobot sugiere `--policy.device=cuda` para entrenamiento, sin especificar modelo de GPU.
- Encaje en GPU de consumo: probable por tamaño, pero no confirmado en la documentación.
- Opciones de despliegue: LeRobot (`lerobot-train`, `lerobot-record`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sunnyrch/act_v3 | 51.673.736 | No disponible | Sin métricas publicadas | Apache 2.0 | Hugging Face Hub |
| Otras políticas ACT de LeRobot | No disponible | No disponible | No disponible | Apache 2.0 (según repositorio) | Hugging Face Hub |
| Políticas de difusión de LeRobot (diffusion policy) | No disponible | No disponible | No disponible | Apache 2.0 (según repositorio) | Hugging Face Hub |

La información proporcionada no incluye datos comparativos verificables con alternativas concretas; las filas de otros modelos reflejan únicamente la existencia de políticas equivalentes en el ecosistema LeRobot, sin cifras de rendimiento.

## Limitaciones y advertencias

- No hay métricas de éxito publicadas; no se puede afirmar que el modelo funcione bien en el robot destino sin evaluarlo.
- Está entrenado con un único dataset (`meeggggggg/toyblocks_v3`); generalizará mal fuera de las condiciones, objetos y cámara de ese dataset.
- El modelo tiene cero descargas y cero likes, y fue creado el 2026-12-23: es un artefacto reciente y sin validación por parte de la comunidad.
- Al ser una política de imitación, hereda los sesgos y errores de las demostraciones teleoperadas (por ejemplo, trayectorias sesgadas o cobertura limitada de estados).
- No dispone de capacidades de lenguaje, tool calling ni razonamiento; no debe usarse fuera del dominio robótico.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de documentación de entrenamiento hace recomendable una validación propia antes de llevarlo a producción.
- No se especifican requisitos de hardware ni compatibilidad con robots distintos del SO-100 follower mencionado en la guía.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sunnyrch/act_v3
- Paper ACT (arXiv 2304.13705): https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Dataset de entrenamiento: https://huggingface.co/datasets/meeggggggg/toyblocks_v3

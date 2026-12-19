# sunnyrch/act_v1

## Resumen

`sunnyrch/act_v1` es un checkpoint de política robótica basado en Action Chunking with Transformers (ACT), un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705 que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales. El modelo ha sido entrenado y publicado en el Hub mediante LeRobot, la librería de Hugging Face para robótica, a partir del dataset `meeggggggg/toyblocks_v1`.

Con 51.673.736 parámetros y un repositorio de 0,2 GB, se trata de una política compacta orientada a tareas de manipulación robótica aprendidas de datos de teleoperación. Su relevancia radica en que ejemplifica el flujo completo de entrenamiento y despliegue de políticas de imitación en LeRobot, con inferencia y evaluación reproducibles mediante `lerobot-record` sobre robots como el SO-100 follower.

No es un modelo de lenguaje ni un modelo multimodal de propósito general: es una política específica de robótica, con pipeline `robotics`, licencia Apache 2.0 y pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación definida por la configuración del entorno) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de robótica) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un backbone transformer con un mecanismo de predicción de chunks de acciones. En lugar de predecir una única acción por paso de control, el modelo genera una secuencia corta de acciones futuras, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. El paper original reporta altas tasas de éxito aprendiendo de datos de teleoperación.

El entrenamiento se ha realizado con LeRobot sobre el dataset `meeggggggg/toyblocks_v1`, mediante el comando `lerobot-train` con `--policy.type=act`. No se dispone de información sobre el número de tokens, la composición del dataset, el número de episodios ni si se aplicaron técnicas de RLHF o DPO; estos datos no están disponibles en la información proporcionada.

## Capacidades

- Predicción de chunks de acciones para control robótico de manipulación.
- Aprendizaje por imitación a partir de datos de teleoperación.
- Ejecución de políticas entrenadas mediante `lerobot-record` sobre robots compatibles (por ejemplo, `so100_follower`).
- Integración con el ecosistema LeRobot para entrenamiento, evaluación y registro de episodios.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling ni agentes multi-paso.
- No dispone de capacidades multilingües ni de modos especiales como thinking mode, audio o visión fuera del contexto robótico.

## Casos de uso

- Manipulación de bloques en laboratorio: el modelo predice chunks de acciones para tareas de apilado o colocación de bloques, aprovechando que ACT reduce el error acumulado frente a políticas paso a paso.
- Evaluación reproducible de políticas: mediante `lerobot-record` con `--policy.path` apuntando al checkpoint y `--episodes=10`, se pueden registrar episodios de evaluación sobre el robot SO-100 follower.
- Prototipado de flujos de imitación: sirve como referencia para validar el pipeline completo de LeRobot (entrenamiento, checkpoints, evaluación) antes de escalar a tareas más complejas.
- Investigación en aprendizaje por imitación: permite reproducir y comparar resultados de ACT sobre un dataset concreto (`toyblocks_v1`) con una política de 51,7 M de parámetros.
- Despliegue en robots de bajo coste: el tamaño compacto (0,2 GB en el repositorio) facilita la carga en equipos con recursos limitados junto al robot.
- Generación de datasets de evaluación: los episodios registrados con prefijo `eval_` permiten construir conjuntos de evaluación para comparar políticas alternativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 M de parámetros el modelo es compacto, pero no se especifican requisitos oficiales.
- GPU recomendadas: no disponible; el flujo de entrenamiento de LeRobot usa `--policy.device=cuda`, lo que implica soporte para GPU NVIDIA.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; por el tamaño del modelo (0,2 GB de repositorio) es plausible, pero no está confirmado en la información.
- Opciones de despliegue: LeRobot (`lerobot-train` para entrenamiento y `lerobot-record` para inferencia/evaluación).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia conceptual, el propio método ACT del paper arXiv:2304.13705 es la base de esta política, pero no se aportan datos de otros checkpoints para comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Modelo específico de robótica: no es un modelo de lenguaje ni multimodal general; no debe evaluarse con benchmarks de NLP.
- Entrenado sobre un dataset concreto (`toyblocks_v1`): el rendimiento fuera de esa distribución de tareas no está garantizado.
- No se dispone de información sobre sesgos, tasas de error o robustness fuera del entorno de entrenamiento.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de acciones incorrectas en entornos no vistos.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; revisar los términos completos de la licencia.
- No se especifican requisitos de hardware, cuantizaciones soportadas ni latencias, lo que dificulta planificar despliegues en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/sunnyrch/act_v1
- Paper ACT: https://huggingface.co/papers/2304.13705
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Dataset: https://huggingface.co/datasets/meeggggggg/toyblocks_v1

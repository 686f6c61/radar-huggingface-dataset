# sunnyrch/act_v2_200k

## Resumen

`sunnyrch/act_v2_200k` es una política de robótica basada en Action Chunking with Transformers (ACT), un método de aprendizaje por imitación presentado en el artículo arXiv 2304.13705. En lugar de predecir una acción aislada por paso, el modelo predice fragmentos (chunks) de acciones cortas, lo que reduce el error de acumulación y facilita el control de robots manipulados a partir de datos de teleoperación. El autor, `sunnyrch`, lo ha entrenado y publicado en el Hub mediante la librería LeRobot de Hugging Face.

El checkpoint tiene 51.673.736 parámetros (unos 51,7 millones) y ocupa 0,2 GB en el repositorio. Se distribuye en formato safetensors, con licencia Apache 2.0, y está asociado al dataset `meeggggggg/toyblocks_v2`. La etiqueta `act_v2_200k` sugiere un entrenamiento de 200.000 pasos sobre una versión 2 de la configuración, aunque este dato no se detalla en la model card. Es relevante para desarrolladores que quieran evaluar o reentrenar políticas de imitación ligeras para brazos robóticos de bajo coste, como el SO-100, sin partir de cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Action Chunking (ACT), política de imitación |
| Parametros totales | 51.673.736 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | LeRobot |
| Pipeline | robotics |
| Dataset de entrenamiento | meeggggggg/toyblocks_v2 |
| Tamano del repositorio | 0,2 GB |
| Descargas | 17 |
| Likes | 0 |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es una política de aprendizaje por imitación que combina un codificador de observaciones (típicamente una CNN o un backbone visual) con un transformer que genera un chunk de acciones futuras de forma autorregresiva. La idea central es predecir varios pasos de acción de una vez, lo que mitiga el problema de compounding error en políticas que actúan paso a paso y mejora la estabilidad en tareas de manipulación. El artículo original (arXiv 2304.13705) reporta altas tasas de éxito en tareas de inserción y manipulación con datos teleoperados.

El modelo se ha entrenado con LeRobot, el framework de Hugging Face para aprendizaje por imitación en robótica, sobre el dataset `meeggggggg/toyblocks_v2`. La model card no especifica el número de tokens, episodios, composición del dataset ni si hubo etapas de refinamiento adicionales. Tampoco se detalla la configuración exacta de la arquitectura (número de capas, dimensiones de atención, resolución de entrada) ni el número de pasos de entrenamiento, aunque el sufijo `200k` del nombre sugiere 200.000 pasos. No se mencionan innovaciones adicionales más allá del propio mecanismo de action chunking.

## Capacidades

- Control robótico por imitación: genera secuencias de acciones (chunks) a partir de observaciones, orientado a tareas de manipulación.
- Aprendizaje a partir de datos teleoperados: se entrena con demostraciones humanas registradas con LeRobot.
- Integración con LeRobot: entrenamiento con `lerobot-train` e inferencia/evaluación con `lerobot-record`.
- Compatible con robots tipo SO-100 follower, según el ejemplo de la model card.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, código, matemáticas, visión general ni tool calling.
- No se documentan capacidades multilingües ni modos especiales (thinking, audio, etc.).

## Casos de uso

- Manipulación de bloques de juguete: el modelo está entrenado sobre el dataset `toyblocks_v2`, por lo que su uso más directo es recoger, apilar o mover bloques con un brazo robótico de bajo coste en un entorno controlado.
- Evaluación de políticas de imitación en laboratorio: sirve como checkpoint de referencia para comparar configuraciones de ACT y datasets propios antes de entrenar desde cero.
- Reentrenamiento fino con datos propios: al estar en formato LeRobot y safetensors, se puede partir de este checkpoint y ajustarlo con nuevas demostraciones teleoperadas para tareas similares.
- Prototipado de robots educativos: su tamaño reducido (51,7 M de parámetros, 0,2 GB) permite desplegarlo en equipos modestos y usarlo en cursos o talleres de robótica.
- Integración en pipelines de LeRobot: se puede cargar con `--policy.path` en `lerobot-record` para registrar episodios de evaluación y medir tasas de éxito.
- Base para experimentos de action chunking: útil para investigar el efecto del tamaño del chunk, la frecuencia de control o la robustez frente a variaciones de iluminación y posición de los objetos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error de acción ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 51,7 M de parámetros en fp32, el peso ocupa aproximadamente 0,2 GB; en fp16 o bf16, alrededor de 0,1 GB, a lo que hay que sumar el coste de las observaciones visuales y del buffer de acciones.
- GPU recomendadas: no se especifican. Por tamaño, el modelo cabe en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, e incluso podría ejecutarse en CPU para inferencia de baja frecuencia.
- Cabe en GPU de consumo: sí, con margen amplio, siempre que el pipeline de visión y control no exija más memoria.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de dispositivo CUDA o CPU mediante `--policy.device`.
- Latencia y throughput estimados: no disponibles. Dependen del hardware, de la resolución de entrada y de la frecuencia de control del robot.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sunnyrch/act_v2_200k | 51,7 M | no disponible | no disponible | Apache 2.0 | Hugging Face Hub (LeRobot) |
| ACT original (arXiv 2304.13705) | no disponible | no disponible | tasas de éxito reportadas en el artículo | no disponible | código y pesos según el proyecto original |
| Diffusion Policy (referencia habitual en LeRobot) | no disponible | no disponible | no disponible | no disponible | disponible como política en LeRobot |
| Otras políticas LeRobot (p. ej. TDMPC, VQ-BeT) | no disponible | no disponible | no disponible | no disponible | disponibles en LeRobot |

La comparación cuantitativa no está disponible en la información proporcionada. La diferencia principal frente a alternativas es el uso de action chunking con transformer y su integración nativa en LeRobot.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al entrenarse sobre un dataset concreto (`toyblocks_v2`), es probable que el rendimiento se degrade fuera de esa distribución de objetos, iluminación y posiciones.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de generalización pobre y de acciones incorrectas ante observaciones no vistas.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, con atribución y conservación del aviso de licencia.
- Caveats para producción: el modelo tiene solo 17 descargas y 0 likes, sin benchmarks publicados; conviene validarlo en el entorno real antes de usarlo en aplicaciones críticas. La model card no detalla la configuración de la arquitectura, el número de episodios de entrenamiento ni las condiciones de evaluación, lo que dificulta reproducir los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sunnyrch/act_v2_200k
- Artículo ACT (arXiv 2304.13705): https://huggingface.co/papers/2304.13705
- LeRobot (repositorio): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Dataset asociado: meeggggggg/toyblocks_v2 (referenciado en la model card)

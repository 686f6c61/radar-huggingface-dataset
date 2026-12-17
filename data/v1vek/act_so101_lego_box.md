# v1vek/act_so101_lego_box

## Resumen

`v1vek/act_so101_lego_box` es una política de robótica basada en Action Chunking with Transformers (ACT), un método de aprendizaje por imitación publicado en arXiv:2304.13705 que predice bloques cortos de acciones en lugar de pasos individuales. El modelo ha sido entrenado y subido al Hub mediante LeRobot, la librería de Hugging Face para robótica, y está asociado al dataset `v1vek/so101_lego_box`, lo que sugiere una tarea de manipulación de bloques LEGO con un brazo SO-101.

Con 51.668.614 parámetros y un tamaño de repositorio de 0,2 GB en formato safetensors, se trata de un modelo compacto orientado a control robótico en tiempo real, no a generación de lenguaje. Su relevancia radica en que ejemplifica el flujo actual de entrenamiento y despliegue de políticas de imitación con LeRobot, que permite reproducir el entrenamiento desde cero y evaluar la política directamente sobre un robot físico SO-100/SO-101.

La ficha se basa únicamente en los metadatos del Hub y la model card; no hay información disponible sobre benchmarks, datos de entrenamiento detallados ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (ACT, Action Chunking with Transformers) |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que, a partir de datos de teleoperación, predice secuencias cortas de acciones (action chunks) en lugar de una única acción por paso. Esto reduce el error de acumulación y el horizonte efectivo de planificación, y según el paper original suele alcanzar tasas de éxito altas en tareas de manipulación. La arquitectura es un transformer con codificador de observaciones (imágenes y estado del robot) y decodificador de acciones, con mecanismos de agregación temporal propios del método.

El modelo se ha entrenado con LeRobot a partir del dataset `v1vek/so101_lego_box`, que no está descrito en detalle en la información disponible (número de episodios, composición de observaciones, frecuencia de control). No se indica si hubo aumento de datos, regularización o ajuste fino posterior. La model card no aporta detalles sobre hiperparámetros, número de tokens de entrenamiento (concepto no aplicable a políticas de imitación) ni innovaciones adicionales más allá del propio método ACT.

## Capacidades

- Control robótico por imitación: genera comandos de acción para un brazo SO-101 a partir de observaciones visuales y de estado.
- Predicción de action chunks: emite bloques de acciones de varios pasos, lo que mejora la estabilidad frente a políticas paso a paso.
- Aprendizaje a partir de datos de teleoperación: entrenable desde cero con `lerobot-train` sobre un dataset propio.
- Evaluación sobre robot físico: integrable con `lerobot-record` para ejecutar la política en episodios reales.
- No dispone de generación de texto, razonamiento lingüístico, tool calling, agentes ni capacidades multilingües; es un modelo específico de robótica.
- No se documentan capacidades de visión más allá del uso de observaciones visuales como entrada de la política.

## Casos de uso

- Manipulación de bloques LEGO con un brazo SO-101: la política está entrenada específicamente para la tarea del dataset `so101_lego_box`, por lo que su uso directo es recoger y colocar piezas en un entorno controlado.
- Reproducción de experimentos de imitación: sirve como referencia para validar el pipeline de LeRobot (entrenamiento, checkpoints, evaluación) antes de escalar a tareas propias.
- Investigación en aprendizaje por imitación: permite comparar ACT con otras políticas (diffusion policy, VLA) sobre el mismo robot y dataset.
- Automatización de tareas de pick-and-place en laboratorio: adecuado para entornos de investigación donde se requiere un control preciso y repetible con hardware de bajo coste.
- Generación de datos de evaluación: al ejecutar la política con `lerobot-record` se pueden grabar episodios etiquetados como `eval_` para analizar tasas de éxito.
- Prototipado de pipelines de robótica: integrable en flujos de CI o scripts de evaluación automática para comprobar que el checkpoint carga y produce acciones coherentes.
- Docencia y formación: ejemplo compacto (51,7 M de parámetros, 0,2 GB) para enseñar el ciclo completo de entrenamiento y despliegue de una política de imitación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño (51,7 M de parámetros, 0,2 GB en safetensors) es previsible que quepa en GPUs de consumo, pero no hay cifras confirmadas.
- GPU recomendadas: no disponible; la model card solo indica `--policy.device=cuda` como opción de entrenamiento.
- Cabe en consumer GPU: no confirmado explícitamente, aunque el tamaño del checkpoint (0,2 GB) sugiere que sí en tarjetas con al menos unos pocos GB de VRAM.
- Opciones de despliegue: LeRobot (`lerobot-train` para entrenamiento y `lerobot-record` para inferencia/evaluación sobre robot SO-100/SO-101). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| v1vek/act_so101_lego_box | 51,7 M | no disponible | no disponible | apache-2.0 | Hugging Face Hub (LeRobot) |
| ACT (implementación de referencia LeRobot) | no disponible | no disponible | no disponible | apache-2.0 (según LeRobot) | GitHub / Hugging Face |
| Políticas de diffusion para robótica (p. ej. Diffusion Policy) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento ni de parámetros de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al entrenarse con un dataset concreto (`so101_lego_box`), la política está sesgada hacia esa tarea, robot y condiciones de iluminación/posición.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de generalización pobre fuera de la distribución de entrenamiento (posiciones, objetos o fondos no vistos).
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje. La longitud de contexto no está documentada.
- Restricciones de licencia: apache-2.0 permite uso comercial y modificación, pero el dataset asociado puede tener condiciones propias no detalladas.
- Caveats para producción: no hay métricas de tasa de éxito publicadas, ni información sobre robustez, frecuencia de control o seguridad del robot; no se recomienda su uso en entornos no controlados sin evaluación previa.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/v1vek/act_so101_lego_box
- Dataset asociado: https://huggingface.co/datasets/v1vek/so101_lego_box
- Paper ACT: https://huggingface.co/papers/2304.13705
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy

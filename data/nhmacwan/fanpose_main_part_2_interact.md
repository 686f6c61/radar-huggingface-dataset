# nhmacwan/fanpose_main_part_2_interact

## Resumen

`nhmacwan/fanpose_main_part_2_interact` es una política de control robótico entrenada con LeRobot y publicada por el usuario nhmacwan en Hugging Face. No se trata de un modelo de lenguaje: es un modelo de imitación (imitation learning) orientado a robótica, concretamente a la tarea denominada `interact`, entrenado sobre el dataset `nhmacwan/lerobot_fanpose_main_part_2`. Su pipeline declarado es `robotics` y su formato de pesos es safetensors.

El modelo contiene 90.285.516 parámetros (aproximadamente 90,3 millones) y ocupa 0,4 GB en el repositorio. La model card indica que fue entrenado y subido mediante LeRobot, la librería de Hugging Face para aprendizaje por imitación en robots, y las instrucciones de uso se basan en los comandos `lerobot-train` y `lerobot-record` con una política de tipo `act` (Action Chunking Transformer).

Su relevancia es acotada: se trata de un checkpoint de política robótica de nicho, con 24 descargas y sin likes en el momento de la consulta, publicado bajo licencia Apache 2.0. Es útil para quien quiera reproducir o evaluar la tarea `interact` sobre un robot SO-100 u otro hardware compatible con LeRobot, pero no es un modelo de propósito general ni un LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de imitación robótica (LeRobot); la model card sugiere tipo `act` (Action Chunking Transformer) en los comandos de entrenamiento |
| Parametros totales | 90.285.516 (aprox. 90,3 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de lo que se deduce de la model card: se entrenó con LeRobot y los comandos de ejemplo usan `--policy.type=act`, lo que apunta a una política Action Chunking Transformer (ACT), habitual en tareas de manipulación robótica con aprendizaje por imitación. No se especifican el número de capas, dimensiones ocultas, mecanismo de atención ni configuración del decodificador de acciones.

Respecto al entrenamiento, solo se conoce el dataset de origen (`nhmacwan/lerobot_fanpose_main_part_2`) y que el flujo es el estándar de LeRobot: entrenamiento supervisado sobre demostraciones teleoperadas, con evaluación mediante `lerobot-record`. No hay información sobre número de episodios, composición del dataset, aumentos de datos, ni sobre si se aplicó RLHF, DPO u otras técnicas de refinamiento. Tampoco se documentan innovaciones técnicas específicas.

## Capacidades

- Control robótico por imitación: genera acciones motoras a partir de observaciones, orientado a la tarea `interact`.
- Integración con el ecosistema LeRobot: entrenamiento con `lerobot-train` e inferencia/evaluación con `lerobot-record`.
- Compatibilidad con robots tipo `so100_follower` según el ejemplo de la model card.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general ni audio.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- Capacidades multilingües: no aplica.

## Casos de uso

- Evaluación de políticas de imitación: cargar el checkpoint con `--policy.path` en `lerobot-record` para medir el éxito de la tarea `interact` sobre un robot SO-100 durante 10 episodios, tal como propone la model card.
- Reproducción de experimentos: servir como referencia para comparar variantes de entrenamiento sobre el mismo dataset `lerobot_fanpose_main_part_2`.
- Base para fine-tuning: partir de estos pesos y reentrenar con `lerobot-train` sobre un dataset propio de la misma tarea para adaptar la política a un entorno distinto.
- Prototipado de pipelines de robot learning: integrar el checkpoint en un flujo LeRobot para validar la cadena de datos, entrenamiento y despliegue antes de escalar a datasets mayores.
- Docencia y demostraciones: ilustrar el ciclo completo de aprendizaje por imitación con un modelo pequeño (90 M de parámetros, 0,4 GB) que cabe en hardware modesto.
- Investigación en manipulación: analizar el comportamiento de una política ACT entrenada sobre demostraciones concretas para estudiar generalización y fallos en la tarea `interact`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 90,3 M de parámetros en safetensors y un repo de 0,4 GB, la inferencia en precisión nativa requiere del orden de 1 GB o menos de memoria, aunque no se confirma en la documentación.
- GPU recomendadas: no disponibles; la model card solo menciona `--policy.device=cuda` como opción de entrenamiento.
- GPU de consumo: por tamaño, es plausible que quepa en GPUs de consumo, pero no hay confirmación oficial.
- Opciones de despliegue: LeRobot (`lerobot-record`, `lerobot-train`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints de LeRobot comparables ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La model card contiene la advertencia "_Model type not recognized — please update this template._", lo que indica documentación incompleta y posible falta de validación del autor.
- No se especifican la tarea exacta, el robot objetivo ni las condiciones de entrenamiento, lo que dificulta evaluar su generalización.
- Es un modelo de robótica de nicho con 24 descargas y 0 likes: no hay evidencia de uso en producción ni validación por terceros.
- No hay información sobre sesgos, alucinación (concepto no aplicable a políticas motoras) ni limitaciones idiomáticas.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene revisar las dependencias de LeRobot y del dataset de origen.
- Al ser una política de imitación, su comportamiento fuera de la distribución de demostraciones puede degradarse de forma impredecible; requiere supervisión en entornos reales.

## Enlaces

- Hugging Face: https://huggingface.co/nhmacwan/fanpose_main_part_2_interact
- Dataset de entrenamiento: https://huggingface.co/datasets/nhmacwan/lerobot_fanpose_main_part_2
- LeRobot (repositorio): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy

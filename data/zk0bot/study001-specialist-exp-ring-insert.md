# zk0bot/study001-specialist-exp-ring-insert

## Resumen

El modelo `zk0bot/study001-specialist-exp-ring-insert` es un artefacto de investigación (study artifact) del proyecto Study 001, desarrollado por el usuario zk0bot. Se trata de un ajuste fino especializado en la tarea de inserción de anillo (ring_insert), construido a partir del modelo base `lerobot/smolvla_base`. No es un modelo de lenguaje generativo al uso, sino una política de control robótico (vision-language-action, VLA) empaquetada según el formato de LeRobot, orientada a la ejecución de una tarea de manipulación concreta.

La variante "expert-only" entrena únicamente las capas de experto en acción del modelo (un ámbito de 155 tensores), dejando el resto de los pesos congelados. El entrenamiento se realizó durante 3.000 pasos sobre las 50 demostraciones de la tarea en ArmnetBench, alcanzando una pérdida final de entrenamiento de 0,077. Según la model card, esta configuración se adoptó el 22 de noviembre de 2026 como línea base "justa" para comparar bajo el mismo ámbito de entrenamiento que las variantes centralizada y federada del estudio.

El modelo cuenta con aproximadamente 450 millones de parámetros y se distribuye en formato safetensors bajo licencia Apache 2.0. Es relevante en el contexto de la investigación en aprendizaje federado y ajuste eficiente de políticas robóticas, ya que sirve como referencia de techo (ceiling reference) para evaluar el impacto de restringir el entrenamiento a un subconjunto de capas. No obstante, debe subrayarse que no es el modelo final publicado del proyecto zk0 (ese es `ivelin/zk0-smolvla-fl`), sino una copia de checkpoint para el estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política vision-language-action (VLA) SmolVLA, empaquetada con LeRobot; variante expert-only |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/smolvla_base`, una política VLA de la familia SmolVLA integrada en el ecosistema LeRobot. La variante aquí publicada aplica un ajuste fino restringido al ámbito de experto en acción, compuesto por 155 tensores, mientras que el resto de los pesos permanece congelado. El entrenamiento se ejecutó durante 3.000 pasos sobre las 50 demostraciones de la tarea ring_insert del conjunto ArmnetBench, con una pérdida final de entrenamiento de 0,077.

La innovación metodológica no reside en la arquitectura en sí, sino en el protocolo de entrenamiento: al limitar el ajuste a las capas de experto se establece una línea base comparable directamente con las variantes centralizada y federada del Study 001, que operan bajo el mismo ámbito. No se dispone de información sobre la composición exacta del dataset más allá de las 50 demostraciones citadas, ni sobre el uso de RLHF, DPO u otras técnicas de alineación, que en el contexto de políticas robóticas resultan poco habituales.

## Capacidades

- Ejecución de la tarea de manipulación robótica ring_insert (inserción de anillo) a partir de observaciones visuales y del estado del robot.
- Control de política VLA condicionada por instrucción y percepción visual, según el empaquetado de LeRobot.
- Ajuste especializado de bajo ámbito (expert-only) sobre un modelo base preentrenado.
- Integración con el pipeline de LeRobot para carga de tokenizer, processor y pesos.
- No se documentan capacidades de generación de texto, razonamiento general, código, matemáticas, tool calling, agentes multi-paso ni multilingüismo, al tratarse de una política de control y no de un modelo de lenguaje conversacional.

## Casos de uso

- Investigación en aprendizaje federado: sirve como referencia de techo bajo el mismo ámbito de entrenamiento que las variantes federadas, permitiendo cuantificar la brecha de rendimiento atribuible a la federación.
- Estudios de ajuste eficiente de políticas: al entrenar solo 155 tensores, permite analizar el compromiso entre coste de entrenamiento y rendimiento en tareas de manipulación.
- Reproducción de experimentos del Study 001: el repositorio incluye `train_config.json` y `config.json`, lo que facilita replicar el protocolo de 3.000 pasos sobre las 50 demostraciones.
- Evaluación comparativa de políticas VLA: útil como baseline especializado frente al ajuste fino completo (`zk0bot/study001-specialist-ring-insert`) en la misma tarea.
- Desarrollo de pipelines de robótica con LeRobot: el empaquetado con tokenizer y processor permite cargar el modelo en flujos de inferencia robótica estándar.
- Docencia y divulgación sobre VLA: como artefacto acotado y de tamaño moderado (0,9 GB), resulta adecuado para ilustrar el ciclo completo de entrenamiento y evaluación de una política especializada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta una pérdida final de entrenamiento de 0,077 tras 3.000 pasos; no se ofrecen métricas de éxito en la tarea, comparaciones numéricas con otras variantes ni evaluaciones en conjuntos de validación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 millones de parámetros, una estimación orientativa en fp32 rondaría 1,8 GB de pesos, y en fp16/bf16 en torno a 0,9 GB, a lo que habría que sumar el coste del codificador visual y del procesador de LeRobot.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con al menos 4-8 GB de VRAM podría alojar el modelo, aunque el rendimiento real depende del pipeline de inferencia robótica.
- Compatibilidad con GPU de consumo: probable por el reducido número de parámetros, si bien no hay confirmación oficial.
- Opciones de despliegue: el empaquetado LeRobot sugiere su uso con las herramientas de LeRobot; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no son adecuados para políticas VLA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| study001-specialist-exp-ring-insert | 450 M | no disponible | ring_insert (VLA) | Apache 2.0 | Hugging Face |
| study001-specialist-ring-insert | no disponible | no disponible | ring_insert (VLA, ajuste completo) | no disponible | Hugging Face |
| ivelin/zk0-smolvla-fl | no disponible | no disponible | política zk0 publicada | no disponible | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | base VLA | no disponible | Hugging Face |

La comparación se limita a las variantes del propio estudio, ya que no se dispone de datos de rendimiento ni de especificaciones completas de alternativas externas. El modelo se distingue por su ámbito de entrenamiento restringido (155 tensores) frente al ajuste fino completo de `study001-specialist-ring-insert`.

## Limitaciones y advertencias

- No es el modelo publicado del proyecto zk0; es una copia de checkpoint de un estudio y no debe usarse como modelo de producción.
- Especializado exclusivamente en la tarea ring_insert; no generaliza a otras tareas sin reentrenamiento.
- Solo se entrenaron las capas de experto en acción (155 tensores), por lo que su comportamiento fuera de ese ámbito depende íntegramente del modelo base.
- No se documentan sesgos, riesgos de alucinación ni evaluaciones de robustez; en políticas robóticas el riesgo se traslada a fallos físicos en la manipulación.
- No hay información sobre idiomas, cuantizaciones ni contexto, lo que limita su evaluación fuera del pipeline previsto.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y de métricas de éxito desaconseja su despliegue sin validación propia.
- El repositorio tiene un tamaño de 0,9 GB y 53 descargas, con nulo respaldo de la comunidad (0 likes), lo que reduce la fiabilidad de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zk0bot/study001-specialist-exp-ring-insert
- Variante de ajuste completo: https://huggingface.co/zk0bot/study001-specialist-ring-insert
- Modelo publicado del proyecto zk0: https://huggingface.co/ivelin/zk0-smolvla-fl
- Modelo base: https://huggingface.co/lerobot/smolvla_base

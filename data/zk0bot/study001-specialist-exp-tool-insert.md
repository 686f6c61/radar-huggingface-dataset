# zk0bot/study001-specialist-exp-tool-insert

## Resumen

`zk0bot/study001-specialist-exp-tool-insert` es un artefacto de investigación del proyecto Study 001 del ecosistema zk0, no un modelo publicado para uso general. Se trata de la variante "expert-only" de un especialista entrenado para una única tarea robótica: la inserción de una herramienta (tool_insert). Parte de la base `lerobot/smolvla_base` y se entrena durante 3.000 pasos sobre las 50 demostraciones de esa tarea en ArmnetBench, pero limitando el ajuste a las capas de acción del modelo (un ámbito de 155 tensores), lo que lo convierte en una referencia de techo "justa" comparable con las variantes centralizadas y federadas del estudio.

El modelo tiene 450.046.176 parámetros (aproximadamente 450 millones) y se distribuye en formato safetensors con licencia Apache 2.0. Su función es servir como línea base de especialista para medir el rendimiento de políticas robóticas bajo un mismo régimen de entrenamiento; el modelo realmente desplegado en producción es otro (`ivelin/zk0-smolvla-fl`), por lo que este checkpoint debe interpretarse como respaldo y material de estudio, no como un modelo listo para producción.

La relevancia actual es metodológica: permite aislar el efecto del ámbito de entrenamiento (solo capas de experto frente a ajuste completo) en tareas de manipulación robótica, dentro de un marco comparativo más amplio que incluye variantes federadas. No dispone de model card con especificaciones de contexto, idiomas ni benchmarks de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política robótica basada en `lerobot/smolvla_base`; familia SmolVLA) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`), con `config.json`, `train_config.json`, `tokenizer/` y ficheros de procesador |

## Arquitectura y entrenamiento

El modelo es una política de manipulación robótica derivada de `lerobot/smolvla_base`, la base de la familia SmolVLA empaquetada como política LeRobot. El repositorio incluye tokenizer y ficheros de procesador propios del formato LeRobot, junto con las configuraciones de modelo y de entrenamiento. La model card no detalla la arquitectura interna más allá de su origen, por lo que no se puede confirmar la composición exacta de capas, el mecanismo de atención ni el espacio de acciones.

El entrenamiento se realizó durante 3.000 pasos sobre las 50 demostraciones de la tarea `tool_insert` en ArmnetBench, partiendo de `lerobot/smolvla_base`. La innovación metodológica es el ámbito de entrenamiento restringido: solo se ajustan las capas de acción del modelo, un conjunto de 155 tensores ("expert scope"), dejando el resto de pesos congelados. La pérdida final de entrenamiento reportada es 0,118. Este régimen se adoptó el 22 de noviembre de 2026 como referencia "fair" del estudio, comparable con las variantes centralizada y federada que se miden bajo el mismo ámbito. No se mencionan RLHF, DPO ni etapas de alineación.

## Capacidades

- Ejecución de una única tarea robótica: inserción de herramientas (`tool_insert`) a partir de observaciones del entorno, según el formato de política LeRobot.
- Aprendizaje por imitación a partir de demostraciones: entrenado con 50 demostraciones de ArmnetBench.
- Empaquetado LeRobot: incluye tokenizer y procesador compatibles con el pipeline de LeRobot.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes, multilingüismo ni modos de pensamiento.
- No se documenta soporte de function calling ni razonamiento multi-paso.

## Casos de uso

- Línea base de investigación en manipulación robótica: sirve como referencia de techo para comparar el efecto de distintos regímenes de entrenamiento (solo expertos frente a ajuste completo) en la tarea `tool_insert`, usando la misma base y el mismo conjunto de demostraciones.
- Estudio de ajuste selectivo de capas: permite medir cuánto rendimiento de la tarea se conserva al entrenar únicamente 155 tensores de las capas de acción, útil para decidir estrategias de bajo coste computacional en robótica.
- Comparación federada frente a centralizada: al ser la referencia "fair" adoptada el 22-11-2026, se emplea para evaluar si las variantes federadas del estudio alcanzan el techo del especialista entrenado de forma centralizada.
- Reproducción de experimentos: con `train_config.json` y las 50 demostraciones de ArmnetBench, un investigador puede replicar el entrenamiento de 3.000 pasos y verificar la pérdida final de 0,118.
- Punto de partida para especialistas derivados: al compartir base con `lerobot/smolvla_base`, puede servir como inicialización para nuevas tareas dentro del mismo banco de pruebas.
- Auditoría de artefactos de estudio: útil para verificar la trazabilidad de checkpoints y la coherencia entre el especialista de ajuste completo (`zk0bot/study001-specialist-tool-insert`) y esta variante expert-only.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la pérdida final de entrenamiento (0,118) y no incluye métricas de éxito en la tarea, comparaciones numéricas con otras variantes ni evaluaciones estandarizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 450 millones de parámetros, en fp32 los pesos ocuparían aproximadamente 1,8 GB y en fp16 unos 0,9 GB, cifras coherentes con el tamaño del repositorio (0,9 GB), pero el autor no publica requisitos oficiales.
- GPU recomendadas: no disponible. No se especifican modelos de GPU ni requisitos mínimos.
- Cabe en GPU de consumo: no confirmado por el autor; por tamaño de pesos sería viable en GPUs de consumo con suficiente memoria, pero no hay validación publicada.
- Opciones de despliegue: el repositorio está empaquetado como política LeRobot (tokenizer y procesador incluidos); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no son el entorno natural para una política robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Estado |
|---|---|---|---|---|---|
| `zk0bot/study001-specialist-exp-tool-insert` | 450.046.176 | no disponible | `tool_insert` (expert-only) | Apache 2.0 | Artefacto de estudio |
| `zk0bot/study001-specialist-tool-insert` | no disponible | no disponible | `tool_insert` (ajuste completo) | no disponible | Referencia de techo del estudio |
| `ivelin/zk0-smolvla-fl` | no disponible | no disponible | Política zk0 desplegada (federada) | no disponible | Modelo publicado |
| `lerobot/smolvla_base` | no disponible | no disponible | Política base SmolVLA | no disponible | Base de partida |

La comparación se limita a los artefactos citados en la model card; no se dispone de datos de rendimiento para establecer diferencias cuantitativas entre ellos.

## Limitaciones y advertencias

- No es el modelo desplegado: la propia model card indica que el modelo publicado es `ivelin/zk0-smolvla-fl`; este repositorio es un respaldo de checkpoint de estudio.
- Especialista de una sola tarea: entrenado exclusivamente para `tool_insert`; no generaliza a otras tareas sin reentrenamiento.
- Ámbito de entrenamiento restringido: solo se ajustaron 155 tensores de capas de acción, lo que puede limitar la adaptación frente a un ajuste completo.
- Sin benchmarks de éxito: no hay métricas de rendimiento en la tarea que permitan evaluar su calidad real más allá de la pérdida de entrenamiento.
- Información incompleta: no se documentan idiomas, contexto, cuantizaciones, sesgos ni riesgos de alucinación; al ser una política robótica, los riesgos relevantes son de seguridad física en la manipulación, no de generación de texto.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero al ser un artefacto de investigación conviene verificar la licencia de la base `lerobot/smolvla_base` antes de un despliegue.
- Fecha de creación futura respecto a la información habitual (2026-11-23): conviene confirmar la vigencia y el contexto del estudio antes de reutilizarlo.

## Enlaces

- Hugging Face: https://huggingface.co/zk0bot/study001-specialist-exp-tool-insert
- Especialista de ajuste completo: `zk0bot/study001-specialist-tool-insert` (referenciado en la model card)
- Modelo desplegado: `ivelin/zk0-smolvla-fl` (referenciado en la model card)
- Base de partida: `lerobot/smolvla_base` (referenciado en la model card)

# Tera-Chiang/act-cupstack-baseline

## Resumen

`Tera-Chiang/act-cupstack-baseline` es una política de robótica basada en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación publicado en el artículo arXiv:2304.13705 que predice fragmentos cortos de acciones en lugar de pasos individuales. El modelo ha sido entrenado y publicado en el Hub mediante LeRobot, la librería de Hugging Face para aprendizaje por imitación en robótica, y se distribuye como un checkpoint de 51.673.736 parámetros en formato safetensors con un tamaño de repositorio de 0,2 GB.

La política está asociada al dataset `Tera-Chiang/cupstack-baseline`, lo que sugiere que se trata de un baseline entrenado sobre una tarea de apilamiento de vasos (cup stacking) con datos de teleoperación. Su relevancia radica en que sirve como referencia reproducible para comparar políticas entrenadas con LeRobot sobre la misma tarea y el mismo dataset, y en que el pipeline de entrenamiento e inferencia está completamente documentado mediante los comandos `lerobot-train` y `lerobot-record`.

No es un modelo de lenguaje: no genera texto ni procesa instrucciones en lenguaje natural, sino que mapea observaciones del robot (imágenes y estado de las articulaciones) a secuencias de acciones motoras. Cualquier evaluación debe hacerse en el contexto de la tarea robótica concreta para la que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de fragmentos de acción |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un codificador de visión con un transformer que predice un fragmento (chunk) de acciones futuras en cada paso de inferencia, en lugar de una única acción. Esta predicción por fragmentos reduce el error de acumulación típico de las políticas paso a paso y mejora la estabilidad en tareas de manipulación. El artículo original (arXiv:2304.13705) describe el entrenamiento a partir de datos de teleoperación y reporta tasas de éxito elevadas en tareas de manipulación con robots de bajo coste.

El checkpoint tiene 51.673.736 parámetros y fue entrenado con la herramienta LeRobot sobre el dataset `Tera-Chiang/cupstack-baseline`. No se dispone en la información proporcionada de detalles sobre el número de episodios, la composición del dataset, el número de tokens o pasos de entrenamiento, ni sobre si se aplicó algún ajuste posterior. La model card únicamente documenta el flujo de entrenamiento desde cero y de evaluación mediante los comandos de LeRobot.

## Capacidades

- Predicción de fragmentos de acción (action chunking) para control robótico de manipulación.
- Aprendizaje por imitación a partir de datos de teleoperación.
- Procesamiento de observaciones visuales mediante codificador de visión integrado en la arquitectura ACT.
- Integración con el ecosistema LeRobot para entrenamiento (`lerobot-train`) y evaluación (`lerobot-record`).
- Compatible con robots del ecosistema LeRobot, incluido el robot `so100_follower` que aparece en el ejemplo de evaluación de la model card.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni generación de texto.

## Casos de uso

- Baseline reproducible para apilamiento de vasos: el modelo sirve como referencia de rendimiento sobre el dataset `cupstack-baseline`, permitiendo comparar nuevas políticas entrenadas con LeRobot sobre la misma tarea y medir mejoras de forma objetiva.
- Evaluación de políticas en robot real: mediante `lerobot-record` con `--robot.type=so100_follower` y `--policy.path` apuntando al checkpoint, se pueden ejecutar 10 episodios de evaluación y registrar las trayectorias resultantes en un dataset con prefijo `eval_`.
- Punto de partida para fine-tuning: al estar entrenado sobre una tarea de manipulación concreta, puede servir como inicialización para ajustar la política a variantes de la tarea (distintos objetos, posiciones o configuraciones de cámara) con menos datos.
- Validación de pipelines de entrenamiento: los comandos documentados permiten reproducir el entrenamiento desde cero y verificar que la infraestructura de LeRobot (CUDA, registro en W&B, escritura de checkpoints) funciona correctamente antes de lanzar experimentos más costosos.
- Docencia y prototipado en robótica: al ser un checkpoint pequeño (0,2 GB) con licencia Apache 2.0 y flujo de uso documentado, es adecuado para demostraciones de aprendizaje por imitación en entornos académicos.
- Integración en cadenas de evaluación automatizada: el checkpoint puede cargarse desde el Hub en scripts de evaluación por lotes para medir tasas de éxito de forma repetible en distintas condiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error de trayectoria ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 millones de parámetros el checkpoint en safetensors ocupa aproximadamente 0,2 GB, por lo que la huella de pesos es reducida, pero el consumo real depende del tamaño de las observaciones visuales y del lote.
- GPU recomendadas: no disponible. El ejemplo de entrenamiento de la model card utiliza `--policy.device=cuda`, sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; por el tamaño del checkpoint es plausible que quepa en GPU de consumo, pero no hay datos que lo verifiquen.
- Opciones de despliegue: LeRobot (`lerobot-train` para entrenamiento y `lerobot-record` para inferencia/evaluación) es la única vía documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han encontrado en la información proporcionada modelos comparables con datos verificables. La model card no cita alternativas ni resultados de otras políticas sobre el mismo dataset. Como referencia metodológica, el artículo arXiv:2304.13705 describe ACT frente a otros enfoques de imitación, pero no se dispone aquí de cifras para construir una tabla comparativa fiable.

## Limitaciones y advertencias

- El modelo está entrenado para una tarea concreta (apilamiento de vasos según el nombre del dataset) y no se espera que generalice a otras tareas sin reentrenamiento o fine-tuning.
- No es un modelo de lenguaje: no procesa instrucciones textuales ni mantiene conversaciones.
- No se dispone de información sobre el número de episodios de entrenamiento, la diversidad de condiciones (iluminación, posiciones, objetos) ni la tasa de éxito alcanzada, por lo que no se puede estimar su robustez.
- Riesgo de sobreajuste al entorno de teleoperación del dataset; el rendimiento fuera de esas condiciones es desconocido.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantías sobre el comportamiento del modelo en producción.
- No hay datos sobre sesgos, limitaciones de contexto o idioma, ya que estas categorías no aplican a una política robótica.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tera-Chiang/act-cupstack-baseline
- Dataset asociado: https://huggingface.co/datasets/Tera-Chiang/cupstack-baseline
- Artículo ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy

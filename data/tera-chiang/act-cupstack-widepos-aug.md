# Tera-Chiang/act-cupstack-widepos-aug

## Resumen

ACT (Action Chunking with Transformers) es una política de aprendizaje por imitación para robótica que predice secuencias cortas de acciones (chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y facilita tareas de manipulación de precisión. Esta ficha concreta, `Tera-Chiang/act-cupstack-widepos-aug`, es un checkpoint entrenado con LeRobot sobre el dataset `Tera-Chiang/cupstack-widepos` para la tarea de apilar vasos.

El modelo se publica en formato safetensors dentro de la librería LeRobot, con 51.673.736 parámetros y un tamaño de repositorio de 0,2 GB. Su relevancia radica en que ejemplifica el flujo estándar de políticas robóticas open source: entrenamiento con `lerobot-train`, evaluación con `lerobot-record` y despliegue sobre brazos como el SO-100 follower.

No es un modelo de lenguaje: no genera texto ni procesa lenguaje natural. Es un modelo de control motor que mapea observaciones visuales y de estado del robot a comandos de articulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación con codificador visual y transformer |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación de imágenes y estado del robot) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT combina un backbone visual (codificador de imágenes) con un transformer que procesa las observaciones y genera un chunk de acciones futuras. La idea central del método es predecir k acciones de una vez para amortiguar el ruido de las demostraciones teleoperadas y evitar el drift típico de las políticas paso a paso. El checkpoint está entrenado mediante aprendizaje por imitación supervisada sobre el dataset `Tera-Chiang/cupstack-widepos`, que contiene episodios teleoperados de la tarea de apilado de vasos.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de aumento adicionales más allá de lo que sugiere el sufijo `aug` del nombre del repositorio. Tampoco se documentan innovaciones específicas sobre la arquitectura ACT original del paper arXiv:2304.13705. El entrenamiento se realizó con el framework LeRobot, que gestiona la normalización de observaciones, el muestreo de chunks y el guardado de checkpoints.

## Capacidades

- Control robótico por imitación: genera comandos de articulación a partir de observaciones visuales y de estado del robot.
- Predicción de chunks de acciones: emite secuencias cortas de acciones en cada paso de inferencia.
- Ejecución sobre hardware LeRobot: compatible con robots como el SO-100 follower mediante `lerobot-record`.
- Evaluación reproducible: el flujo de LeRobot permite grabar episodios de evaluación con prefijo `eval_` y medir tasas de éxito.
- Entrenamiento desde cero: el checkpoint puede regenerarse con `lerobot-train` usando el dataset asociado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de política motora, no un LLM.

## Casos de uso

- Apilado de vasos en laboratorio: el modelo ejecuta la tarea para la que fue entrenado sobre el brazo SO-100, sirviendo como referencia reproducible de un pipeline de imitación completo.
- Evaluación de pipelines de imitación: usar el checkpoint como baseline para comparar tasas de éxito frente a políticas entrenadas con otros hiperparámetros o datasets.
- Prototipado de manipulación con LeRobot: integrar el modelo en un banco de pruebas con `lerobot-record` para validar la cadena observación-acción antes de escalar a tareas más complejas.
- Generación de datos de evaluación: grabar episodios con el prefijo `eval_` para construir datasets de validación de políticas robóticas.
- Investigación en action chunking: analizar el efecto del tamaño de chunk y del aumento de datos (sufijo `aug`) sobre la robustez de la política.
- Formación y docencia en robótica open source: ejemplo mínimo y funcional de entrenamiento y despliegue de una política ACT con licencia Apache 2.0.
- Reentrenamiento con datos propios: partir de la receta de entrenamiento documentada para adaptar la política a nuevas configuraciones de la tarea de apilado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de evaluación ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 millones de parámetros el modelo es pequeño y cabe holgadamente en GPUs de consumo, pero no se documenta una cifra oficial.
- GPU recomendadas: no disponible; el flujo de LeRobot usa `--policy.device=cuda`, por lo que se espera una GPU NVIDIA con CUDA.
- Cabe en GPU de consumo: sí, por tamaño de parámetros (51,7 M) y repositorio de 0,2 GB, aunque no se especifica el modelo mínimo verificado.
- Opciones de despliegue: LeRobot (`lerobot-train` para entrenamiento y `lerobot-record` para inferencia/evaluación); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tera-Chiang/act-cupstack-widepos-aug | 51.673.736 | no aplica | no disponible | apache-2.0 | Hugging Face (LeRobot) |
| ACT original (paper arXiv:2304.13705) | no disponible | no aplica | tasas de éxito publicadas en el paper | no disponible | paper y código de referencia |
| Otras políticas LeRobot (p. ej. Diffusion Policy) | no disponible | no aplica | no disponible | no disponible | Hugging Face (LeRobot) |

No se dispone de datos numéricos comparativos en la información proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Modelo específico de tarea: entrenado para apilar vasos en la configuración del dataset `cupstack-widepos`; no generaliza a otras tareas sin reentrenamiento.
- Sin benchmarks publicados: no hay evidencia numérica de tasa de éxito en la model card.
- Dependencia del hardware y de la calibración: el rendimiento depende del robot SO-100 follower y de la correspondencia entre observaciones de entrenamiento y despliegue.
- Sin capacidades lingüísticas ni de razonamiento: no debe usarse como modelo de texto ni en pipelines que esperen salidas en lenguaje natural.
- Riesgo de sobreajuste al dataset: el sufijo `aug` sugiere aumento de datos, pero no se documenta su alcance ni su efecto.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; revisar obligaciones de redistribución si se modifica el modelo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Tera-Chiang/act-cupstack-widepos-aug
- Dataset: https://huggingface.co/datasets/Tera-Chiang/cupstack-widepos
- Paper ACT: https://huggingface.co/papers/2304.13705
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy

# vincenttseng26/act_it4_s1002

## Resumen

act_it4_s1002 es una política robótica basada en ACT (Action Chunking with Transformers) entrenada con la librería LeRobot de Hugging Face para la tarea de apilar vasos (cup stacking). El modelo lo publica el usuario vincenttseng26 como parte de un proyecto de curso de IA física, y se distribuye en formato safetensors con licencia MIT. Cuenta con aproximadamente 51,7 millones de parámetros y un tamaño de repositorio de 0,2 GB.

El modelo resuelve una tarea concreta de manipulación robótica: ejecutar trayectorias de apilamiento de vasos a partir de observaciones visuales y del estado del robot. Su relevancia radica en que demuestra un flujo completo de entrenamiento de políticas de imitación con LeRobot, con resultados de evaluación pública muy altos (99 de 100 episodios exitosos con semilla 42), lo que lo convierte en una referencia útil para quienes trabajan en robótica con aprendizaje por imitación.

No es un modelo de lenguaje ni un modelo multimodal de propósito general: es un checkpoint de política de acción, por lo que sus capacidades se limitan al control robótico dentro del dominio de la tarea entrenada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parámetros totales | 51.673.736 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ACT (Action Chunking with Transformers), un enfoque de aprendizaje por imitación que predice bloques de acciones (chunks) en lugar de acciones individuales, lo que reduce el error de acumulación en tareas de manipulación. La política se entrena con la librería LeRobot, que integra el pipeline de datos, entrenamiento y evaluación para robótica.

El entrenamiento se realizó durante 100.000 pasos con un tamaño de batch de 8 y semilla 1002, sobre el dataset vincenttseng26/cupstack_it4, específico de la tarea de apilar vasos. El checkpoint publicado corresponde al último paso de entrenamiento. No se dispone de información sobre el número total de tokens, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO, que en cualquier caso no son habituales en este tipo de políticas de imitación.

## Capacidades

- Control robótico para la tarea de apilamiento de vasos (cup stacking) a partir de observaciones visuales y del estado del robot.
- Predicción de secuencias de acciones (action chunking) para manipulación de precisión.
- Ejecución de políticas de imitación entrenadas con LeRobot.
- Evaluación reproducible mediante semillas públicas (semilla 42 en la evaluación reportada).
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, visión general, tool calling ni capacidades multilingües.

## Casos de uso

- Automatización de tareas de pick-and-place en entornos de laboratorio: el modelo puede ejecutar la secuencia completa de apilamiento de vasos a partir de la observación de la escena, adecuado por su entrenamiento específico en esa tarea con 99/100 episodios exitosos.
- Prototipado de pipelines de aprendizaje por imitación con LeRobot: sirve como checkpoint de referencia para validar la integración de datos, entrenamiento y evaluación en un flujo reproducible.
- Benchmarking de políticas robóticas: al reportar resultados con semilla pública (42) y compararse con otros dos entrenamientos (95 y 93 episodios exitosos), permite contrastar configuraciones de entrenamiento sobre el mismo dataset.
- Investigación en action chunking: útil para estudiar el efecto del tamaño de chunk y del número de pasos en el rendimiento de políticas ACT.
- Educación y formación en IA física: el repositorio del curso asociado facilita reproducir el entrenamiento y la evaluación del modelo.
- Evaluación de robustez en manipulación: los episodios fallidos (1 de 100) permiten analizar modos de fallo en tareas de precisión.

## Benchmarks y rendimiento

| Evaluación | Resultado |
|---|---|
| Cup Stacking, evaluación pública (semilla 42) | 99 de 100 episodios exitosos |
| Entrenamiento comparativo 1 (mismos datos) | 95 de 100 episodios exitosos |
| Entrenamiento comparativo 2 (mismos datos) | 93 de 100 episodios exitosos |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 millones de parámetros en safetensors, el peso en precisión completa ronda los 0,2 GB, por lo que la inferencia es viable en GPUs de consumo.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM debería ser suficiente, incluidas RTX 3060, RTX 4090 o superiores.
- Cabe en GPU de consumo: sí, por el tamaño reducido del checkpoint (0,2 GB de repositorio).
- Opciones de despliegue: LeRobot (librería nativa del modelo); no se especifican otras opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_it4_s1002 | 51,7 M | no disponible | 99/100 episodios (semilla 42) | MIT | Hugging Face |
| Entrenamiento comparativo 1 (mismos datos) | no disponible | no disponible | 95/100 episodios | no disponible | Referenciado en el repositorio del curso |
| Entrenamiento comparativo 2 (mismos datos) | no disponible | no disponible | 93/100 episodios | no disponible | Referenciado en el repositorio del curso |

No se dispone de información sobre otros modelos ACT públicos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para la tarea de apilamiento de vasos; no generaliza a otras tareas de manipulación sin reentrenamiento.
- No es un modelo de lenguaje: no procesa ni genera texto, y no tiene capacidades multilingües.
- Riesgo de fallo en episodios fuera de la distribución del dataset de entrenamiento (1 de 100 episodios fallidos en la evaluación pública).
- No se dispone de información sobre sesgos, composición del dataset ni condiciones de captura, lo que limita el análisis de robustez.
- La licencia MIT permite uso comercial, pero el modelo depende de la librería LeRobot y de la configuración del entorno robótico para su despliegue.
- No se han publicado detalles sobre cuantización, latencia ni requisitos de hardware específicos, por lo que el despliegue en producción requiere validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vincenttseng26/act_it4_s1002
- Dataset de entrenamiento: https://huggingface.co/datasets/vincenttseng26/cupstack_it4
- Repositorio del proyecto: https://github.com/vincenttseng26/physical-ai26-course-project

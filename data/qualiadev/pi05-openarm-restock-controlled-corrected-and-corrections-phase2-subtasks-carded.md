# qualiadev/pi05-openarm-restock-controlled-corrected-and-corrections-phase2-subtasks-carded

## Resumen

El modelo `qualiadev/pi05-openarm-restock-controlled-corrected-and-corrections-phase2-subtasks-carded` es un fine-tune de pi0.5 (Pi0.5) orientado a robótica, concretamente una política de tipo vision-language-action (VLA) para el robot bimanual OpenArm. Lo desarrolla el usuario qualiadev y su tarea es el reabastecimiento de cajas en una estantería (restock) dentro de una estación de trabajo concreta equipada con una cámara de contexto ZED y dos cámaras de muñeca. El modelo recibe observaciones visuales y una instrucción textual de subtarea, y emite acciones en espacio articular (joint space) como deltas respecto al estado actual.

El checkpoint es el resultado de un fine-tune sobre `qualiadev/pi05-openarm-restock-controlled-corrected-and-corrections-phase2-subtasks`, entrenado con el dataset `qualiadev/openarm-restock-controlled-30fps-corrected-and-corrections-phase2-subtasks`, que incorpora colocaciones controladas y correcciones de fase 2. La particularidad principal es que está condicionado a un conjunto cerrado de 28 prompts de subtarea (una por cada combinación de caja y ranura, más posiciones de home y neutral y una corrección genérica), y el servidor de inferencia rechaza cualquier prompt fuera de esa lista. El repositorio ocupa 18,8 GB y se distribuye con la librería openpi.

Se trata de un modelo muy especializado: no es un modelo de lenguaje general, sino una política de control entrenada para un entorno físico concreto, con una única estación, unos objetos determinados y una disposición de cámaras fija. Su relevancia es la de un artefacto reproducible de investigación en manipulación bimanual con VLA, no la de un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en pi0.5 (Pi0.5); no se detalla la arquitectura interna en la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (condicionado por prompt de subtarea y observaciones de cámara) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts en inglés, conjunto cerrado de 28 instrucciones) |
| Licencia | other (licencia no estándar, ver limitaciones) |
| Formato de pesos | no disponible explícitamente; repositorio de 18,8 GB con librería openpi |
| Acciones | chunk de 52 pasos, 14 dimensiones como deltas respecto al estado actual (espacio articular) |
| Robot | openarm_bimanual |
| Cámaras | base_0_rgb (ZED de contexto), left_wrist_0_rgb, right_wrist_0_rgb |
| Dataset de entrenamiento | qualiadev/openarm-restock-controlled-30fps-corrected-and-corrections-phase2-subtasks |

## Arquitectura y entrenamiento

El modelo es un fine-tune de pi0.5, una familia de políticas vision-language-action que combinan un backbone de visión-lenguaje con un cabezal de acciones. La model card no detalla el número de parámetros, la composición exacta del backbone ni los detalles de entrenamiento (tokens, RLHF/DPO), por lo que esos datos deben considerarse no disponibles. Lo que sí se especifica es la representación de datos: el dataset almacena posiciones articulares absolutas y valores de pinza como estado, y objetivos absolutos como acción; el modelo consume el estado articular absoluto actual y emite un chunk de 52 pasos en el que 14 dimensiones son deltas respecto al estado en el frame consultado.

El entrenamiento se realizó sobre el dataset de reabastecimiento con colocaciones controladas, correcciones y correcciones de fase 2, con anotaciones de subtarea por caja. La model card indica que los pesos se copiaron sin cambios desde el checkpoint padre (`model.base`) y que la revisión de código registrada es la que hizo la copia, no la que entrenó el modelo. El condicionamiento es por prompt de subtarea: cada frame del dataset está asociado a una de las 28 instrucciones, y el servidor solo acepta esas instrucciones exactas.

## Capacidades

- Control robótico bimanual en espacio articular para el robot OpenArm, emitiendo chunks de 52 pasos con 14 dimensiones de delta.
- Condicionamiento por instrucción textual de subtarea: 28 prompts cerrados que cubren posiciones de home y neutral, reabastecimiento de cajas x1 a x4 en ranuras superiores e inferiores, y una corrección genérica de colocación.
- Percepción multimodal con tres cámaras: una ZED de contexto y dos cámaras de muñeca.
- Ejecución de tareas de pick-and-place de cajas sobre estantería con colocación controlada.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, generación de texto general, código, matemáticas, visión general, audio ni modo thinking.
- Capacidades multilingües: no disponibles; los prompts están en inglés y el conjunto es cerrado.

## Casos de uso

- Reabastecimiento automatizado de estantería en la estación OpenArm: el modelo ejecuta la secuencia de recogida y colocación de una caja en una ranura concreta cuando se le pasa el prompt correspondiente, aprovechando el chunk de 52 pasos para un control suave.
- Investigación en manipulación bimanual con VLA: sirve como política de referencia reproducible para comparar variantes de pi0.5 sobre el mismo dataset y estación.
- Evaluación de representaciones de acción en espacio articular: al emitir deltas de 14 dimensiones respecto al estado, es útil para estudiar estabilidad y precisión de políticas que predicen deltas frente a objetivos absolutos.
- Reproducción de experimentos de corrección de fase 2: el checkpoint permite replicar los resultados del entrenamiento con correcciones y analizar su efecto en la colocación controlada.
- Docencia y demostraciones de robótica: al estar condicionado a un conjunto cerrado de prompts, se puede montar una demo acotada de reabastecimiento sin riesgo de comandos fuera de distribución.
- Desarrollo de pipelines de inferencia con openpi: el modelo sirve para probar integraciones cliente-servidor con validación estricta de prompts y observaciones de cámara en orden fijo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa 18,8 GB, lo que da una cota inferior orientativa del espacio en disco y de la memoria necesaria para cargar los pesos sin cuantizar.
- GPU recomendadas: no disponible en la model card; por el tamaño del repositorio, se requiere una GPU con suficiente memoria para cargar el checkpoint completo, sin que el autor especifique modelos concretos.
- ¿Cabe en GPU de consumo? No disponible; no se documenta cuantización ni requisitos mínimos.
- Opciones de despliegue: librería openpi con servidor de inferencia que valida el prompt contra el conjunto cerrado de 28 instrucciones; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-openarm-restock-controlled-corrected-and-corrections-phase2-subtasks-carded (este) | VLA fine-tune para OpenArm bimanual | no disponible | no disponible | other | Hugging Face, 0 descargas |
| pi05-openarm-restock-controlled-corrected-and-corrections-phase2-subtasks (padre) | VLA fine-tune para OpenArm bimanual | no disponible | no disponible | no disponible | Hugging Face |
| pi0.5 base (familia Pi0.5) | VLA generalista | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Entrenado exclusivamente para una estación, una estantería, unos objetos y una disposición de cámaras concretos; no generaliza a otras estanterías, objetos ni colocaciones de cámara.
- El servidor de inferencia rechaza cualquier prompt que no sea una de las 28 instrucciones exactas del conjunto cerrado; no admite lenguaje natural libre.
- Los pesos se copiaron sin cambios desde el checkpoint padre y la revisión de código registrada no es la que entrenó el modelo, lo que complica la trazabilidad exacta del entrenamiento.
- Licencia "other": no se especifican los términos de uso comercial; es necesario consultar la licencia del modelo base y del repositorio antes de cualquier despliegue en producción.
- No se documentan sesgos, tasas de alucinación ni métricas de robustez; al ser una política de control, los fallos se manifiestan como acciones incorrectas o colocaciones fallidas, con riesgo físico asociado.
- No hay datos de benchmarks, latencia, throughput ni requisitos de hardware, lo que impide una evaluación de rendimiento previa.
- El modelo no ofrece capacidades de texto general, código, matemáticas ni agentes; su uso fuera del dominio robótico no está soportado.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualiadev/pi05-openarm-restock-controlled-corrected-and-corrections-phase2-subtasks-carded
- Modelo base (checkpoint padre): https://huggingface.co/qualiadev/pi05-openarm-restock-controlled-corrected-and-corrections-phase2-subtasks
- Dataset de entrenamiento: https://huggingface.co/datasets/qualiadev/openarm-restock-controlled-30fps-corrected-and-corrections-phase2-subtasks
- No se han encontrado en la información proporcionada papers, blogs, repositorios de código ni demos adicionales.

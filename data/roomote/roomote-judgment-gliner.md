# roomote/roomote-judgment-gliner

## Resumen

Roomote judgment GLiNER es un modelo de clasificación de texto en inglés, especializado en responder preguntas de decisión tipadas (sí/no, elección entre opciones, puntuación graduada) sobre el estado de una conversación o de una tarea dentro de la plataforma de agentes Roomote. Lo desarrolla el equipo de Roomote y se publica como adaptación de GLiNER 2.5 base, un clasificador de esquemas basado en DeBERTa-v3 con unos 194 millones de parámetros.

El problema que resuelve es concreto: permitir que un despliegue autoalojado de Roomote funcione sin depender de un modelo de juicio alojado en la nube ni de una GPU. El checkpoint está entrenado para ejecutarse en cuatro núcleos de CPU, de modo que decisiones como si una respuesta de un hilo va dirigida al agente, si un turno contiene algo que merece guardarse en memoria o qué modelo debe ejecutar una tarea delegada se resuelven en local.

Es relevante porque ejemplifica un patrón creciente: modelos pequeños y muy especializados que actúan como "sidecar" de decisión para sistemas de agentes, con licencia Apache 2.0, pesos safetensors y un coste de inferencia mínimo. No es un modelo generativo generalista, sino un componente de enrutamiento y control con umbrales de confianza calibrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER 2.5 base: clasificador de esquemas sobre DeBERTa-v3 (encoder transformer) |
| Parametros totales | 193.581.591 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | estados truncados a 8.000 caracteres |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Librería de inferencia | gliner2 |
| Pipeline | text-classification |
| Modelo base | fastino/gliner2.5-base-v1 |
| Tamaño del repositorio | 3,1 GB |
| Descargas / likes | 44 / 0 |

## Arquitectura y entrenamiento

El modelo parte de GLiNER 2.5 base, un encoder DeBERTa-v3 configurado como clasificador de esquemas: en lugar de una cabeza de clasificación fija, recibe la pregunta y sus etiquetas de opción como parte de la entrada, lo que permite formular decisiones tipadas distintas con el mismo checkpoint. Sobre esa base se aplica un ajuste fino supervisado con 6.963 decisiones, en tres épocas y con tasa de aprendizaje 4e-5.

La composición del dataset es destacable por su diseño de etiquetado: 6.459 decisiones sintéticas generadas por un modelo abierto (DeepSeek V4 Pro) para ajustarse a respuestas objetivo muestreadas y etiquetadas a ciegas por un segundo modelo de otra familia (GLM-5.2), más 504 reescrituras anonimizadas de decisiones reales del despliegue interno de Roomote. Cada reescritura sustituye nombres, identificadores, rutas, URLs y fragmentos de código por equivalentes ficticios, y se descarta si conserva cualquier identificador o texto copiado del original. No se usan datos de clientes.

Una innovación técnica relevante es el entrenamiento hacia probabilidades en lugar de etiquetas duras: ningún objetivo queda por debajo del 5% ni por encima del 95%, de modo que la salida es una confianza graduada y un umbral sobre ella tiene significado operativo. Roomote solo actúa cuando el modelo se muestra seguro y, en caso contrario, mantiene su comportamiento sin juicio.

## Capacidades

- Clasificación de decisiones tipadas: preguntas de sí/no, elección entre varias opciones y puntuaciones graduadas sobre un estado textual.
- Comprobación de memoria: determinar si un turno cerrado contiene algo que merece guardarse y qué debe destilarse de una ejecución de tarea finalizada.
- Resolución de destinatario: decidir si una respuesta de hilo no mencionada va dirigida a Roomote.
- Comunicación de tareas: detectar cuándo una tarea en curso tiene algo que el usuario debe saber.
- Enrutamiento de modelos: elegir qué modelo debe ejecutar una tarea delegada a partir de la petición y de las reglas de routing del despliegue.
- Criterios de lanzamiento: evaluar si un mensaje de canal cumple el criterio de auto-respuesta y si una automatización personalizada debe ejecutarse.
- Clasificación del tipo de trabajo: distinguir si una petición es una pregunta, una petición de plan o una petición de implementación.
- Detección de respuestas automáticas en correo entrante.
- Evaluación de riesgo de llamadas a herramientas pausadas: nivel de riesgo, coincidencia con la petición, contenido no confiable y salida de datos del espacio de trabajo.
- Determinación del resultado de una sesión: abierta, completada, bloqueada o necesita entrada.
- Salida con confianza graduada apta para umbrales; no dispone de tool calling, generación de texto libre, visión ni audio.

## Casos de uso

- Despliegue autoalojado de Roomote sin GPU: el modelo actúa como sidecar de juicio en el perfil `judgment` del compose de autoalojamiento, respondiendo la API de decisiones en cuatro núcleos de CPU con latencias de 1 a 2,5 s por decisión.
- Filtrado de mensajes en canales de chat: decidir si un mensaje cumple el criterio de lanzamiento de una respuesta automática, evitando que el agente intervenga en conversaciones que no le conciernen (precisión de 0,977 en el conjunto de evaluación).
- Gestión de memoria de agentes: decidir qué guardar en memoria tras cerrar un turno o una tarea, con una precisión de 0,947 en la comprobación y 0,938 en la destilación, reduciendo el ruido en el almacén de memoria.
- Enrutamiento de costes: seleccionar el modelo que ejecutará una tarea delegada según la petición y las reglas del despliegue (0,974 de precisión), lo que permite reservar modelos grandes para tareas que realmente los requieren.
- Aprobación de herramientas en agentes: clasificar llamadas a herramientas pausadas por riesgo, coincidencia con la petición y salida de datos, para decidir si se pide confirmación al usuario o se continúa (0,970 de precisión).
- Triaje de correo entrante: descartar respuestas automáticas y fuera de oficina antes de que lleguen al agente (0,967 de precisión), reduciendo turnos innecesarios.
- Clasificación de intención en pipelines de desarrollo: distinguir pregunta, plan e implementación para derivar la petición al flujo adecuado (0,952 de precisión).
- Detección de menciones implícitas: identificar respuestas de hilo dirigidas al agente aunque no lo mencionen explícitamente (0,982 de precisión), útil en soporte técnico multi-turno.

## Benchmarks y rendimiento

Evaluación realizada a través de la ruta de servicio, en un contenedor de CPU de 4 núcleos con 12 GB de memoria. Los conjuntos de retención nunca se usan en entrenamiento.

| Decisión | Precisión |
|---|---|
| Memory check | 0,947 |
| Memory distillation | 0,938 |
| Reply addressee | 0,982 |
| Task communication | 0,947 |
| Delegated task model | 0,974 |
| Channel launch criteria | 0,977 |
| Work kind | 0,952 |
| Automatic email replies | 0,967 |
| Tool-call approval | 0,970 |
| Session outcome | 0,893 |
| Custom automation launch | 0,807 |
| Todas las sintéticas (1.828 preguntas) | 0,941 |
| Decisiones reales (191 preguntas) | 0,948 |

En 223 comprobaciones de memoria reales adicionales del mismo despliegue interno (1.338 preguntas), coincide con la opción de juicio alojada de Roomote el 92,3% de las veces (la versión anterior, el 91,9%).

Latencia: aproximadamente 1 a 2,5 s por decisión en cuatro núcleos de CPU; unos 0,5 s en una GPU T4.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 193,6 millones de parámetros, en fp32 ocupa unos 0,8 GB de pesos, por lo que en fp16 cabría en aproximadamente 0,4 GB más overhead de activaciones.
- El modelo está diseñado y evaluado para CPU: funciona en un contenedor de 4 núcleos con 12 GB de memoria.
- GPU recomendadas: T4 es la referencia medida (unos 0,5 s por decisión); cualquier GPU consumer moderna es sobradamente suficiente.
- Cabe en cualquier GPU consumer; también funciona sin GPU.
- Opciones de despliegue: sidecar de juicio incluido en el compose de autoalojamiento de Roomote (perfil `judgment`), que expone la API de decisiones de Roomote. La librería de inferencia es gliner2; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Throughput: no disponible; solo se publica latencia por decisión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| roomote/roomote-judgment-gliner | 193,6 M | 8.000 caracteres | Clasificación de decisiones para agentes | Apache 2.0 | Hugging Face |
| fastino/gliner2.5-base-v1 | no disponible | no disponible | Clasificación de esquemas / extracción | Apache 2.0 | Hugging Face |
| Modelo de juicio alojado de Roomote | no disponible | no disponible | Mismas decisiones | no disponible | Solo servicio alojado |

La comparación directa con el modelo de juicio alojado de Roomote solo está documentada como tasa de coincidencia (92,3% en comprobaciones de memoria reales), no como tabla de rendimiento por decisión. No se dispone de datos de otros modelos especializados en juicio de agentes que permitan una comparativa cuantitativa adicional.

## Limitaciones y advertencias

- Solo inglés; los estados se truncan a 8.000 caracteres, por lo que información más allá de ese límite se pierde.
- Las etiquetas de opción forman parte de la pregunta: decisiones cuya redacción difiera de la de Roomote pueden no transferirse correctamente.
- Las condiciones de ejecución de automatizaciones personalizadas las escriben los usuarios; condiciones distintas de las vistas en entrenamiento se responden con menos fiabilidad (0,807 de precisión en esa decisión, la más baja de la tabla).
- El modelo está acoplado a la API de decisiones de Roomote y a su vocabulario de preguntas; no es un clasificador de propósito general.
- Riesgo de alucinación en el sentido de clasificaciones erróneas con confianza alta: el sistema mitiga actuando solo cuando la confianza supera un umbral, pero el umbral debe calibrarse por despliegue.
- Parte del entrenamiento usa datos sintéticos generados y etiquetados por modelos abiertos, lo que puede introducir sesgos de esos modelos en las fronteras de decisión.
- La decisión `Session outcome` muestra una precisión notablemente inferior (0,893) al resto, y `Custom automation launch` cae a 0,807; conviene tratarlas con cautela en producción.
- Licencia Apache 2.0, igual que el modelo base, sin restricciones conocidas para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roomote/roomote-judgment-gliner
- Modelo base GLiNER 2.5: https://huggingface.co/fastino/gliner2.5-base-v1
- Sitio de Roomote: https://roomote.dev

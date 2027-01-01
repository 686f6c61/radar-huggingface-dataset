# tbluhm/Tatubola-1

## Resumen

Tatubola-1 es un adaptador LoRA publicado por el usuario tbluhm sobre el modelo base maritaca-ai/S5-nano (4.000 millones de parámetros), orientado a la toma de decisiones de intención en portugués de Brasil. No genera texto: clasifica cada consulta del usuario en una de cuatro acciones cerradas (responder, solicitar aclaración, indicar que no existe el dato o rechazar) y devuelve la probabilidad de cada opción, además de elegir la base de datos sobre la que consultar y determinar si una pregunta de seguimiento mantiene la misma entidad.

El modelo está pensado como pieza intermedia en arquitecturas de "triangulación": varios decisores pequeños especializados emiten opiniones probabilísticas y un LLM de mayor tamaño actúa como juez antes de redactar la respuesta. Según la model card, el ajuste ocupa 39 MB y se entrenó en menos de 50 minutos en una GPU convencional, lo que permite reentrenarlo cuando cambian las reglas de negocio.

Su relevancia actual radica en que propone sustituir parte de las reglas heurísticas escritas a mano en sistemas RAG y de atención al cliente por decisiones deterministas y cuantificadas, manteniendo las barreras de permisos y seguridad en código. La model card reconoce que la detección de ambigüedad (pedir aclaración) es su punto débil en esta primera versión pública.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre el transformer maritaca-ai/S5-nano; tarea de clasificación de texto |
| Parametros totales | No disponible (el adaptador LoRA ocupa 39 MB; el modelo base S5-nano tiene 4.000 millones de parámetros) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Portugués (pt) y portugués de Brasil (pt-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT / safetensors (librería `peft`, tamaño del repositorio 0,1 GB) |

## Arquitectura y entrenamiento

Tatubola-1 es un adaptador LoRA (Low-Rank Adaptation) montado sobre el modelo base maritaca-ai/S5-nano, de 4.000 millones de parámetros. El adaptador se distribuye mediante la librería `peft` en formato safetensors con un tamaño de 39 MB y se usa para clasificación de texto con `pipeline_tag: text-classification`. La model card no detalla la arquitectura interna del modelo base ni la configuración concreta del adaptador (rango, módulos objetivo, hiperparámetros).

En cuanto al entrenamiento, la información disponible indica que el ajuste se completó en menos de 50 minutos en una GPU de consumo, y que el modelo opera como un clasificador de opciones cerradas con salida probabilística (por ejemplo, `responder`, `esclarecimento`, `sem_dado`, `nao_responde`). No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La model card sí menciona que el ajuste cambió el comportamiento respecto al modelo base: el F1 macro en la tarea "qué hacer con la pregunta" pasó de 41,1 en S5-nano puro a 66,0 en Tatubola-1, y en el dominio de Ventas el acierto pasó de 75,6% a 97,4% sobre 78 preguntas.

## Capacidades

- Clasificación de intención en portugués de Brasil con salida probabilística sobre cuatro acciones cerradas: responder, solicitar aclaración, indicar ausencia de dato y rechazar.
- Selección de la base de datos o fuente sobre la que debe consultarse una pregunta, entre un conjunto de fuentes proporcionado por el sistema.
- Seguimiento de entidad en conversaciones multiturno: determina si una pregunta de seguimiento se refiere a la misma entidad que el turno anterior.
- Detección de consultas fuera de alcance (*out-of-scope detection*).
- Salida determinista y repetible para la misma entrada en el mismo entorno, al no generar texto libre.
- Integración como opinión de un LLM juez en esquemas de triangulación (decisores pequeños más LLM).
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales, según la información disponible.

## Casos de uso

- Enrutamiento de consultas en asistentes RAG: antes de lanzar la recuperación, el modelo indica qué base de datos consultar y con qué probabilidad, lo que permite descartar fuentes o pedir confirmación cuando las probabilidades están repartidas.
- Atención al cliente multi-turno: el modelo decide si un seguimiento conversacional mantiene la misma entidad (por ejemplo, un proveedor o un cliente citado antes) y evita consultas a la fuente equivocada.
- Detección de consultas ambiguas para escalado: cuando la probabilidad de `esclarecimento` es alta, el sistema puede pedir una aclaración antes de invocar al LLM, reduciendo respuestas inventadas. La model card advierte de que esta capacidad es el punto débil actual.
- Segunda opinión para un LLM: se integra como decisor adicional cuyas probabilidades recibe un LLM juez, que acepta o rechaza la clasificación antes de redactar la respuesta. Según la model card, las opiniones del modelo ayudaron a dos de los tres LLM pequeños probados como juez.
- Filtrado de peticiones fuera de alcance: el modelo devuelve alta probabilidad en `nao_responde` para consultas fuera del dominio de negocio, lo que permite rechazarlas de forma temprana en pipelines de bajo coste.
- Clasificación de tickets o correos en portugués: se aplica a la entrada de un sistema de gestión para etiquetar intención antes de asignar a un flujo de trabajo.
- Punto de partida para entrenamiento empresarial: al ser un adaptador pequeño de 39 MB reentrenable en menos de 50 minutos, sirve como base para adaptar las reglas de negocio a un dominio propio.

## Benchmarks y rendimiento

La model card ofrece únicamente métricas internas, no benchmarks estandarizados como MMLU, HumanEval o GSM8K:

| Prueba | Tatubola-1 | S5-nano puro | mmBERT |
|---|---:|---:|---:|
| F1 macro "qué hacer con la pregunta" | 66,0 | 41,1 | no disponible |
| Acierto en dominio Ventas (78 preguntas) | 97,4% | 75,6% | no disponible |
| Acierto en 120 preguntas claras de temas generales | 86,7% | 65,8% | 76,3% |
| Petición de aclaración en 33 preguntas ambiguas (conjunto de 49) | 10 de 33 | no disponible | no disponible |

No se han publicado resultados de benchmarks estandarizados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al montar el modelo base S5-nano de 4.000 millones de parámetros, se requiere una cantidad de VRAM proporcional al tamaño del base (la model card no indica cuantizaciones ni requisitos concretos).
- GPU recomendadas: la model card cita una RTX 4070 Ti como entorno de prueba, con latencias de 0,4 a 0,9 segundos por decisión. No se mencionan A100, H100 ni otras GPUs de centro de datos.
- Cabe en GPU de consumo: sí, según la prueba en RTX 4070 Ti. No se detallan otras GPUs.
- Opciones de despliegue: no se listan en la información disponible. Al ser un adaptador PEFT sobre S5-nano, el despliegue exige cargar el modelo base y el adaptador; la model card no indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 0,4 a 0,9 s por decisión en RTX 4070 Ti. No se publica throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (preguntas claras, 120) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tatubola-1 | Adaptador LoRA (39 MB) sobre S5-nano de 4.000 M | No disponible | 86,7% | Apache 2.0 | Hugging Face |
| S5-nano (base) | 4.000 M | No disponible | 65,8% | No disponible | Hugging Face |
| mmBERT | No disponible | No disponible | 76,3% | No disponible | No disponible |

No se dispone de más modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La detección de intención ambigua es su punto débil: en 33 preguntas que requerían aclaración, solo pidió aclaración en 10.
- La model card recomienda no usarlo como barrera de seguridad ni de permisos: esas comprobaciones deben permanecer en código.
- No debe decidir de forma autónoma cuándo preguntar; el uso recomendado es como opinión para otro sistema o LLM juez.
- El conjunto de evaluación del dominio Ventas cuenta con solo 78 preguntas, por lo que el resultado debe tratarse como indicio.
- El modelo no genera texto y no cubre tareas generativas, de razonamiento ni multimodales.
- Solo está entrenado y validado para portugués de Brasil; no hay datos sobre otros idiomas.
- No se detallan sesgos conocidos en la información disponible.
- No se especifican restricciones adicionales de licencia comercial más allá de Apache 2.0.
- La economía en producción y la reducción de reglas en código con este esquema son hipótesis no medidas según el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tbluhm/Tatubola-1
- Modelo base S5-nano: https://huggingface.co/maritaca-ai/S5-nano

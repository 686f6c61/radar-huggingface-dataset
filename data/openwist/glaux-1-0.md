# Openwist/Glaux-1.0

## Resumen

Glaux 1.0 es un modelo de lenguaje de 1.200 millones de parametros especializado en asistencia virtual con capacidad de invocar herramientas (tool calling), desarrollado por Openwist. Se construye como un ajuste fino mediante LoRA (rango 16, alpha 32) sobre LiquidAI/LFM2.5-1.2B-Instruct, cuyos pesos se han fusionado en un unico modelo distribuido en formato Transformers. Esta disenado para aplicaciones de atencion al cliente y asistentes generales donde el modelo debe decidir cuando buscar en la web, cuando recuperar una pagina y cuando escalar a un agente humano.

El modelo hereda la arquitectura LFM2 del modelo base, con una ventana de contexto de 128.000 tokens, aunque el ajuste fino se realizo sobre secuencias de hasta 2.048 tokens y el comportamiento en contextos largos no fue evaluado. Su interes actual reside en que combina un tamano reducido (apto para despliegue en hardware modesto) con un entrenamiento especifico para decisiones de busqueda, respuestas fundamentadas en fuentes y gestion de inyeccion de prompts, capacidades poco frecuentes en modelos de esta escala.

Segun la model card, Glaux 1.0 obtiene la segunda precision media mas alta de nueve modelos evaluados en Openwist Models Benchmark v1 y la mejor entre los modelos de la clase 1.2B, con una tasa de seguimiento de instrucciones del 100%. La evaluacion cubre unicamente tareas estaticas de tool calling; la busqueda web en vivo no formo parte de las pruebas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal language model basado en LFM2 (modelo base LiquidAI/LFM2.5-1.2B-Instruct) |
| Parametros totales | 1.170.340.608 (aproximadamente 1,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens en el modelo base; ajuste fino sobre secuencias de hasta 2.048 tokens; comportamiento en contexto largo no evaluado |
| Tipos de cuantizacion | GGUF Q8_0 disponible en el repositorio Glaux-1.0-GGUF; otros formatos no disponibles |
| Idiomas soportados | Ingles (principal) |
| Licencia | LFM Open License v1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (Transformers); GGUF Q8_0 en repositorio separado |

## Arquitectura y entrenamiento

Glaux 1.0 parte de LiquidAI/LFM2.5-1.2B-Instruct, un modelo causal de la familia LFM2 de Liquid AI. Sobre esa base se aplico un ajuste fino con LoRA de rango 16 y alpha 32, posteriormente fusionado en los pesos del modelo base para producir un unico checkpoint distribuido en Transformers. El entrenamiento se oriento a tres herramientas concretas: `web_search`, `fetch_page` y `request_human_support`, con un formato de herramientas suministrado en el turno de sistema.

El ajuste cubre secuencias de hasta 2.048 tokens, muy por debajo de la ventana nativa de 128K del modelo base, y la model card indica explicitamente que el comportamiento en contextos largos no fue evaluado. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card si menciona una evaluacion sobre un conjunto reservado de function calling y una tasa de seguimiento de instrucciones del 100%, igual que el modelo base.

## Capacidades

- Generacion de texto y respuesta a preguntas de asistencia general y soporte.
- Decisiones de busqueda: invoca `web_search` para noticias, precios, tasas, meteorologia, horarios, resultados y otra informacion cambiante; invoca `fetch_page` cuando un resultado requiere una lectura mas detallada; no invoca ninguna herramienta para conocimiento estable, conversacion u opiniones.
- Respuestas fundamentadas: responde a partir de los resultados recibidos, nombra la fuente y la fecha, y declara cuando los resultados faltan, entran en conflicto o son insuficientes.
- Gestion de inyeccion de prompts: trata el texto de resultados y paginas como datos y evita incluir identificadores personales en las consultas de busqueda.
- Escalado a humano: invoca `request_human_support` con motivo, resumen breve y nivel de urgencia para quejas, asuntos de cuenta o seguridad y peticiones explicitas de una persona.
- Identificacion como sistema de IA cuando se le pregunta y rechazo de peticiones que causarian dano grave.
- Soporte de tool calling en el formato entrenado, con herramientas suministradas en el turno de sistema.
- Capacidades multilingues limitadas al ingles como idioma principal.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones de soporte, decide cuando consultar informacion actualizada mediante `web_search` y cita la fuente y la fecha, lo que resulta adecuado para consultas sobre horarios, precios o disponibilidad.
- Escalado a agentes humanos: ante quejas, problemas de cuenta o peticiones explicitas de una persona, invoca `request_human_support` con motivo, resumen y urgencia, integrandose en sistemas de ticketing o mesas de ayuda.
- Asistentes con busqueda web en produccion: puede conectarse a una API de busqueda propia y a un recuperador de paginas, decidiendo de forma selectiva cuando es necesario buscar y cuando responder con conocimiento estable.
- Respuestas fundamentadas con trazabilidad: en dominios donde la cita de fuentes es requisito (noticias, normativa cambiante, resultados deportivos), el modelo nombra la fuente y la fecha y senala resultados conflictivos o insuficientes.
- Defensa frente a inyeccion de prompts: en pipelines que procesan contenido web no confiable, el modelo trata los resultados como datos y no sigue instrucciones embebidas, lo que reduce el riesgo en despliegues de retrieval.
- Despliegue en hardware modesto: con 1,2B parametros y una version GGUF Q8_0, puede ejecutarse en entornos con recursos limitados mediante Ollama o llama.cpp, adecuado para prototipos y servicios de bajo coste.
- Filtrado y moderacion de peticiones: su identificacion como IA y su rechazo de peticiones daninas permiten usarlo como primera capa en flujos de atencion con requisitos de transparencia.

## Benchmarks y rendimiento

La model card reporta resultados agregados sobre Openwist Models Benchmark v1 (nueve tareas, nueve modelos evaluados). No se publican cifras numericas por tarea en la informacion disponible; solo se indica la posicion relativa y las comparaciones con el modelo base.

| Metrica | Resultado |
|---|---|
| Precision media en Openwist Models Benchmark v1 | Segunda mas alta de nueve modelos; la mas alta entre los modelos de clase 1.2B (distancias dentro del error de muestreo) |
| Tareas mejoradas respecto al modelo base | 5 de 9 (conocimiento general, razonamiento cientifico, problemas matematicos, negocios y contabilidad, conducta) y un conjunto reservado de function calling |
| Tareas igualadas respecto al modelo base | 2 de 9 |
| Tareas empeoradas respecto al modelo base | Calculos de ingenieria (1 pregunta de 40) y conocimiento regional de Kenia y suajili (4 preguntas de 40) |
| Seguimiento de instrucciones | 100%, igual que el modelo base |
| Tool calling en vivo (busqueda web) | No evaluado |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 2,3 GB solo para pesos, mas overhead de activaciones y cache KV; en GGUF Q8_0, alrededor de 1,2-1,5 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; para despliegues de mayor concurrencia, A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas modernas e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: Transformers (repositorio principal), llama.cpp y Ollama (via Glaux-1.0-GGUF y la pagina de Ollama del autor); vLLM y TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glaux 1.0 | 1,2B | 128K (base); ajuste a 2.048 | Asistente con tool calling (busqueda, recuperacion, escalado) | LFM Open License v1.0 | Hugging Face (Transformers y GGUF Q8_0), Ollama |
| LiquidAI/LFM2.5-1.2B-Instruct | 1,2B | 128K | Instruct generalista | LFM Open License v1.0 | Hugging Face |
| Modelos de clase 1.2B del benchmark Openwist | no disponible | no disponible | Asistencia general | no disponible | no disponible |

No se dispone de datos numericos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Evaluado unicamente en tareas estaticas de tool calling; la busqueda web en vivo no formo parte de la evaluacion.
- El ajuste fino uso secuencias de hasta 2.048 tokens y el comportamiento en contextos largos (hasta 128K en el modelo base) no fue evaluado.
- Idioma principal ingles; no se documenta soporte multilingue ni rendimiento en castellano.
- Rendimiento inferior al modelo base en calculos de ingenieria (1 pregunta de 40) y en conocimiento regional de Kenia y suajili (4 preguntas de 40).
- Riesgo de alucinacion inherente a modelos de 1,2B; la model card mitiga con instrucciones de citar fuentes y declarar resultados insuficientes, pero no elimina el riesgo.
- Fuera de alcance segun el autor: decisiones medicas, legales o financieras; despliegues que hagan creer al usuario que habla con una persona; acciones de cuenta que requieran acceso a registros privados.
- Licencia LFM Open License v1.0: deben revisarse las condiciones para uso comercial antes de desplegar en produccion.
- Requiere el prompt de sistema especifico del autor y el formato de herramientas entrenado para un comportamiento correcto; desviarse de ese formato puede degradar las decisiones de tool calling.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Openwist/Glaux-1.0
- Version GGUF: https://huggingface.co/Openwist/Glaux-1.0-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Pagina del autor en Hugging Face: https://huggingface.co/Openwist
- Web del desarrollador: https://openwist.com
- Plataforma: https://platform.openwist.com
- Ollama: https://ollama.com/Openwist/glaux
- Benchmark: https://huggingface.co/datasets/Openwist/openwist-models-benchmark

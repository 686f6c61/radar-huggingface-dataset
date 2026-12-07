# Openwist/Glaux-1.0

## Resumen

Glaux 1.0 es un modelo de lenguaje de 1.170 millones de parametros (1,2B) especializado en funciones de asistente virtual con capacidad de invocar herramientas (tool calling). Lo desarrolla Openwist y se ha obtenido mediante un ajuste fino con LoRA (rango 16, alpha 32) sobre LiquidAI/LFM2.5-1.2B-Instruct, fusionando despues los adaptadores en los pesos base para publicar un unico modelo consolidado. Esta disenado para aplicaciones de atencion al cliente y asistencia general en las que el sistema aporta sus propias herramientas de busqueda web y escalado a un agente humano.

El modelo hereda la arquitectura LFM2 del modelo base de LiquidAI, con una ventana de contexto de 128K tokens, aunque el ajuste fino se ha realizado sobre secuencias de hasta 2.048 tokens. Su interes radica en que integra de forma nativa tres herramientas concretas (`web_search`, `fetch_page` y `request_human_support`) y un comportamiento orientado a respuestas fundamentadas en fuentes, manejo de inyeccion de prompt y derivacion a personas cuando la situacion lo requiere.

Segun la model card, Glaux 1.0 obtiene la segunda mejor precision media de los nueve modelos evaluados en Openwist Models Benchmark v1 y la mejor de la clase 1.2B, con mejoras sobre su modelo base en cinco de las nueve tareas evaluadas. Su licencia es la LFM Open License v1.0, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal language model basado en LFM2 (modelo base LiquidAI/LFM2.5-1.2B-Instruct) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128K tokens en el modelo base; ajuste fino sobre secuencias de hasta 2.048 tokens |
| Tipos de cuantizacion | GGUF Q8_0 disponible en el repositorio Glaux-1.0-GGUF; otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (principal) |
| Licencia | LFM Open License v1.0 (license_name: lfm1.0) |
| Formato de pesos | safetensors (Transformers); GGUF Q8_0 en repositorio aparte |

## Arquitectura y entrenamiento

Glaux 1.0 parte de LiquidAI/LFM2.5-1.2B-Instruct, un modelo de lenguaje causal de la familia LFM2 de LiquidAI. Sobre esa base se aplico un ajuste fino supervisado con LoRA de rango 16 y alpha 32, cuyos adaptadores se fusionaron posteriormente en los pesos del modelo base para dar lugar a un unico checkpoint. El entrenamiento se realizo sobre secuencias de hasta 2.048 tokens, muy por debajo de la ventana de 128K del modelo base, y la model card indica explicitamente que el comportamiento en contexto largo no fue evaluado.

El ajuste esta orientado a tres tareas: decidir cuando invocar herramientas (busqueda web, recuperacion de paginas y escalado a soporte humano), generar respuestas fundamentadas en los resultados recibidos citando fuente y fecha, y mantener un comportamiento seguro frente a inyeccion de prompt y solicitudes daninas. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones de decodificacion especulativa ni mecanismos de atencion alternativos mas alla de los propios de LFM2.

## Capacidades

- Generacion de texto conversacional orientada a asistencia general y soporte al cliente.
- Decision de busqueda: invoca `web_search` para informacion cambiante (noticias, precios, tasas, meteorologia, horarios, resultados) y `fetch_page` cuando un resultado requiere lectura detallada.
- Respuestas fundamentadas: responde a partir de los resultados recibidos, cita la fuente y su fecha e indica cuando los resultados faltan, son contradictorios o insuficientes.
- Manejo de inyeccion de prompt: trata el texto de resultados y paginas como datos y evita incluir identificadores personales en las consultas de busqueda.
- Escalado a persona: invoca `request_human_support` con motivo, resumen y nivel de urgencia para quejas, asuntos de cuenta o seguridad y peticiones explicitas de atencion humana.
- Autoidentificacion como sistema de IA cuando se le pregunta y rechazo de solicitudes que causarian dano grave.
- Seguimiento de instrucciones: 100% segun la model card, igualando a su modelo base.
- Soporte de tool calling segun el formato entrenado, con herramientas suministradas en el turno de sistema.
- Capacidades multilingues limitadas al ingles como idioma principal.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones de soporte y decide cuando consultar informacion actualizada mediante `web_search`, citando fuente y fecha en la respuesta.
- Asistente con derivacion a personas: ante quejas, incidencias de cuenta o peticiones explicitas de un humano, invoca `request_human_support` con un resumen y un nivel de urgencia, lo que facilita el traspaso ordenado a un agente.
- Respuestas sobre informacion cambiante: precios, tasas de cambio, meteorologia u horarios, donde el modelo busca en lugar de responder de memoria y declara la fuente consultada.
- Recuperacion y lectura de paginas: cuando un resultado de busqueda requiere detalle, invoca `fetch_page` y sintetiza el contenido con la fecha correspondiente.
- Despliegue en entornos con recursos limitados: con 1,2B de parametros y una version GGUF Q8_0, puede ejecutarse en infraestructura modesta o en local mediante Ollama.
- Filtrado de seguridad en front-end conversacional: el modelo identifica cuando se le pregunta si es una IA y rechaza solicitudes que causarian dano grave, lo que ayuda a cumplir requisitos de transparencia.
- Prototipado de agentes con tool calling: sirve como base para pipelines que necesiten decidir entre busqueda, lectura de pagina y escalado humano sin depender de modelos de mayor tamano.

## Benchmarks y rendimiento

La model card reporta resultados agregados sobre Openwist Models Benchmark v1, pero no publica la tabla numerica completa de puntuaciones por tarea en la informacion disponible. Los datos cualitativos indicados son:

| Metrica | Resultado |
|---|---|
| Precision media en Openwist Models Benchmark v1 | Segunda mejor de nueve modelos evaluados; mejor de la clase 1.2B |
| Tareas con mejora sobre el modelo base | 5 de 9 (conocimiento general, razonamiento cientifico, problemas matematicos, negocios y contabilidad, conducta) |
| Tareas igualadas respecto al modelo base | 2 de 9 |
| Tareas con rendimiento inferior | Calculo de ingenieria (1 pregunta de 40) y conocimiento regional de Kenia y suajili (4 preguntas de 40) |
| Seguimiento de instrucciones | 100%, igual que el modelo base |
| Conjunto reservado de function calling | Mejora respecto al modelo base |

No se han publicado en la informacion disponible puntuaciones numericas por benchmark estandar (MMLU, HumanEval, GSM8K) ni comparaciones directas cifradas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): en torno a 2,3-2,5 GB solo para pesos, mas memoria para el contexto y el runtime.
- VRAM estimada con cuantizacion GGUF Q8_0: aproximadamente 1,2-1,5 GB para los pesos, con margen adicional para contexto.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM puede alojar el modelo en Q8_0; para fp16 se recomienda 6-8 GB. En servidor, A100, H100 o L4 son sobredimensionadas para este tamano.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: Transformers (repositorio principal), llama.cpp y Ollama (via el repositorio GGUF), y servidores compatibles con la API de Hugging Face (`endpoints_compatible`). vLLM y TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Glaux 1.0 | 1,17B | 128K en base; ajuste fino a 2.048 tokens | LFM Open License v1.0 | Especializado en asistente con tool calling; mejor de la clase 1.2B en el benchmark de Openwist |
| LiquidAI/LFM2.5-1.2B-Instruct | ~1,2B | 128K | LFM Open License v1.0 | Modelo base; Glaux mejora en 5 de 9 tareas y en function calling, e iguala en seguimiento de instrucciones |
| Otros modelos de la clase 1.2B evaluados en Openwist Models Benchmark v1 | no disponible | no disponible | no disponible | La model card menciona nueve modelos evaluados pero no detalla sus nombres ni especificaciones |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas de otros fabricantes en la misma categoria.

## Limitaciones y advertencias

- El modelo solo se ha evaluado en tareas estaticas de tool calling; la busqueda web en vivo no formo parte de la evaluacion.
- Aunque el modelo base soporta 128K tokens de contexto, el ajuste fino se hizo con secuencias de hasta 2.048 tokens y el comportamiento en contexto largo no fue evaluado, por lo que no se debe asumir un rendimiento fiable mas alla de esa longitud.
- Idioma principal ingles; no se documenta soporte de castellano ni de otros idiomas.
- Rendimiento inferior al modelo base en calculo de ingenieria y en conocimiento regional de Kenia y suajili.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el diseno mitiga parte del riesgo mediante respuestas fundamentadas en fuentes, pero no lo elimina.
- Uso fuera de alcance segun el autor: decisiones medicas, legales o financieras, despliegues que hagan creer al usuario que habla con una persona y acciones sobre cuentas que requieran acceso a registros privados.
- La licencia LFM Open License v1.0 impone condiciones al uso comercial; es necesario revisar el texto de la licencia antes de desplegar en produccion.
- El modelo depende de que el sistema anfitrion proporcione las herramientas de busqueda y escalado; sin ellas, sus capacidades de asistencia se reducen.
- No se documentan sesgos conocidos especificos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Openwist/Glaux-1.0
- Version GGUF: https://huggingface.co/Openwist/Glaux-1.0-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Benchmark: https://huggingface.co/datasets/Openwist/openwist-models-benchmark
- Web del autor: https://openwist.com
- Plataforma: https://platform.openwist.com
- Ollama: https://ollama.com/Openwist/glaux

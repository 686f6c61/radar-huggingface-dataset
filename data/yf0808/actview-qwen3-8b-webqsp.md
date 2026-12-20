# YF0808/ActView-Qwen3-8B-WebQSP

## Resumen

ActView-Qwen3-8B-WebQSP es un adaptador LoRA de rango 96 entrenado sobre el modelo base Qwen/Qwen3-8B para la tarea de question answering sobre grafos de conocimiento, concretamente el benchmark WebQuestionsSP. Lo publica Yifeng Chen (usuario YF0808) como checkpoint de investigacion asociado al articulo "ActView: Policy-Controlled Evidence Exposure for Knowledge Graph Agents" (AAAI 2027). El adaptador ensena al agente a decidir que evidencia solicitar y, a continuacion, a utilizar esa evidencia para consultar un grafo de conocimiento externo (Freebase sobre Virtuoso).

El modelo no es un LLM autonomo: es un delta de parametros de aproximadamente 1,0 GB que requiere el tokenizer de Qwen3-8B y el runtime ActView para ejecutar las acciones sobre el grafo. Su relevancia radica en que ejemplifica un patron de agentes de grafos con exposicion de evidencia controlada por politica, orientado a reducir la seleccion erronea de relaciones en consultas multi-salto. La licencia declarada es Apache 2.0 y el unico idioma soportado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3-8B; rango 96, alpha 384 |
| Parametros totales | No disponible (adaptador de ~1,0 GB; el modelo base Qwen3-8B tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3-8B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen/Qwen3-8B mediante LoRA con rango 96 y alpha 384. El entrenamiento se realizo directamente sobre WebQuestionsSP con 2.986 preguntas aceptadas y 41.545 etiquetas de siguiente accion, usando un historial detallado de dos acciones. El agente aprende una politica que decide que evidencia pedir antes de emitir la consulta al grafo de conocimiento, lo que constituye la innovacion central del trabajo (exposicion de evidencia controlada por politica).

El checkpoint es una actualizacion de investigacion respecto a los experimentos originales del articulo. La model card advierte explicitamente de que las instrucciones de inferencia del runtime publico difieren de los prompts usados en entrenamiento, por lo que recomienda evaluar el adaptador en un split reservado antes de comparar con los resultados del paper. No se documentan datos de RLHF, DPO ni composicion del dataset de entrenamiento mas alla de las cifras citadas.

## Capacidades

- Question answering sobre grafos de conocimiento (Freebase/WebQSP) mediante acciones de consulta.
- Seleccion de evidencia: el agente decide que informacion solicitar antes de consultar el grafo.
- Razonamiento multi-paso con historial de dos acciones.
- Generacion de acciones de consulta (no es un modelo de chat generico; requiere el runtime ActView).
- Soporte de tool calling implicito a traves de las acciones del runtime sobre Virtuoso.
- Capacidad multilingue limitada al ingles.
- No dispone de vision, audio ni modo de razonamiento extendido documentado en esta ficha.

## Casos de uso

- Evaluacion academica de agentes de grafos: reproducir el benchmark WebQSP con el runtime ActView y un Freebase en Virtuoso para medir la precision de seleccion de relaciones y respuestas.
- Investigacion en exposicion de evidencia: comparar politicas que solicitan evidencia frente a baselines que consultan directamente, usando el adaptador como referencia de rango 96.
- Prototipado de asistentes sobre grafos empresariales: adaptar el patron de acciones (pedir evidencia, luego consultar) a grafos propios con un esquema equivalente al de Freebase.
- Sistemas de QA estructurado en dominios cerrados: preguntas factuales multi-salto sobre entidades y relaciones cuando se dispone de un grafo de conocimiento interno.
- Generacion de consultas verificables: el agente emite acciones trazables que pueden auditarse frente a la respuesta final, util en entornos con requisitos de explicabilidad.
- Base para fine-tuning posterior: partir de este adaptador como inicializacion para tareas de KGQA en otros benchmarks (por ejemplo, ComplexWebQuestions) ajustando el runtime y los prompts.
- Docencia y formacion: ejemplo practico de LoRA de rango alto sobre un modelo de 8B aplicado a agentes con herramientas externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las puntuaciones del articulo corresponden a los experimentos originales y que este checkpoint debe evaluarse en un split reservado antes de establecer comparaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa ~1,0 GB; el modelo base Qwen3-8B en bf16 requiere aproximadamente 16 GB de VRAM, en cuantizacion 8 bits ~9-10 GB y en 4 bits ~5-6 GB (estimaciones estandar para un modelo de 8B; no publicadas por el autor).
- GPU recomendadas: A100 40GB, H100 80GB o L40S para despliegue en servidor; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para bf16.
- Cabe en GPU de consumo: si, en RTX 4090/3090 en bf16 o en GPUs de 8-12 GB con cuantizacion 4/8 bits del modelo base.
- Opciones de despliegue: el adaptador se carga con PEFT sobre Qwen3-8B; el runtime ActView es obligatorio para ejecutar las acciones sobre el grafo. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Dependencias adicionales: instancia de Freebase en Virtuoso y los ficheros del benchmark WebQuestionsSP.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ActView-Qwen3-8B-WebQSP | LoRA r96 sobre 8B | No disponible | KGQA (WebQSP) | Apache 2.0 | Hugging Face + runtime ActView |
| Qwen/Qwen3-8B (base) | 8B | No disponible | LLM generalista | Apache 2.0 | Hugging Face |
| Otros adaptadores KGQA sobre LLM | No disponible | No disponible | KGQA | Variable | No disponible |

La comparativa con alternativas especificas de KGQA no esta disponible en la informacion proporcionada; el unico punto de referencia directo es el modelo base Qwen3-8B, del que este adaptador hereda arquitectura, contexto y licencia.

## Limitaciones y advertencias

- El adaptador no funciona como chat generico: requiere el runtime ActView y un grafo Freebase en Virtuoso para ejecutar las acciones.
- Depende de la informacion inicial del benchmark; no es un sistema autonomo de QA abierto.
- Riesgo de seleccion erronea de relaciones y de respuestas incompletas, segun advierte el propio autor.
- Discrepancia entre los prompts de entrenamiento y las instrucciones de inferencia del runtime publico; es obligatorio evaluar en un split reservado antes de comparar con el paper.
- Entrenado directamente sobre WebQSP, por lo que puede sobreajustar al benchmark y generalizar mal a otros grafos o dominios.
- Solo ingles.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alulcinacion: no documentado explicitamente, pero el agente puede emitir relaciones o respuestas incorrectas al consultar el grafo.
- Restricciones de licencia: el adaptador es Apache 2.0, pero el grafo, el benchmark y el modelo base tienen terminos propios que deben respetarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es un checkpoint de investigacion sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/YF0808/ActView-Qwen3-8B-WebQSP
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Runtime ActView (GitHub): https://github.com/esen113/ActView
- Guia de instalacion: https://github.com/esen113/ActView/blob/main/docs/installation.md
- Preparacion del benchmark: https://github.com/esen113/ActView/blob/main/docs/synthesis.md#benchmark-inputs
- WebQuestionsSP (Microsoft): https://www.microsoft.com/en-us/download/details.aspx?id=52763

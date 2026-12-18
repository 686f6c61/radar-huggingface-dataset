# servantofares/granite-switch-4.2-preview

## Resumen

Granite Switch 4.2 8B Preview es un modelo de lenguaje modular publicado por el usuario servantofares (repositorio en Hugging Face) que compone un modelo base de 8.000 millones de parámetros, un adaptador Shadow Residual (SR) y once sondas de activación (activation probes) en un único checkpoint. El modelo base declarado es `ibm-granite/granite-4.2-8b`, con 128.000 tokens de contexto, y la licencia es Apache 2.0.

El problema que resuelve es la necesidad de ejecutar varias funciones distintas (generación conversacional, juicio de seguridad, detección de alucinaciones, enrutado de tareas) sobre los mismos pesos y el mismo servidor. El adaptador SR y las sondas se activan bajo demanda mediante tokens de control en la plantilla de chat, de modo que un único endpoint puede alternar entre respuestas en lenguaje natural, veredictos de seguridad y clasificación rápida de una sola etiqueta.

Su relevancia es fundamentalmente arquitectónica: las sondas son cabezales lineales pequeños sobre un estado oculto, no generadores, y emiten exactamente una palabra de etiqueta; el adaptador `guardian-core` sí es generativo y responde con un veredicto JSON. El checkpoint se compone automáticamente con la herramienta `granite-switch` 0.1.2 y está pensado para servirse con vLLM o HuggingFace Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer modular: modelo base Granite 4.2 8B más 1 adaptador Shadow Residual y 11 sondas de activación |
| Parametros totales | 8B en el modelo base (el checkpoint completo ocupa 19,1 GB en el repositorio) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 128K tokens (según la model card del modelo base) |
| Tipos de cuantizacion | No disponible (la model card solo documenta servicio en bfloat16) |
| Idiomas soportados | No disponible (la model card incluye una sonda de seguridad multilingüe, pero no lista idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo compone un modelo base `ibm-granite/granite-4.2-8b` con doce ranuras de adaptación: un adaptador Shadow Residual denominado `guardian-core` y once sondas de activación. El adaptador SR no es un aLoRA: ejecuta un segundo flujo de adaptador a través de las mismas capas, en paralelo a un flujo base congelado. Las sondas son cabezales lineales pequeños sobre un único estado oculto; una petición dispara una sonda y recibe una sola palabra de etiqueta, con conjuntos de etiquetas documentados en `io_configs/<name>/io.yaml`.

El modelo base Granite 4.2 es un modelo de razonamiento que usa la plantilla ChatML (`<|im_start|>` / `<|im_end|>`) y un bloque de etiquetas think. El razonamiento está activado por defecto y puede desactivarse pasando `enable_thinking=False` a la plantilla de chat. La model card no proporciona datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La composición del checkpoint se realiza automáticamente con `granite-switch` 0.1.2.

## Capacidades

- Generación de texto conversacional mediante el modelo base, con bloque de razonamiento (etiquetas think) activado por defecto y desactivable.
- Juicio de conversaciones contra criterios en texto libre (daño, fundamentación en documentos, alucinación en llamadas a herramientas o criterios propios) mediante el adaptador `guardian-core`, que responde con un veredicto JSON sí/no.
- Clasificación de seguridad en inglés (`safety_guard_en_probe`) y multilingüe (`safety_guard_multilingual_probe`).
- Evaluación de respuesta posible a partir de documentos (`answerability_probe`).
- Detección de alucinación en la última respuesta del asistente (`hallucination_detection_probe`) y en llamadas a herramientas (`tool_hallucination_probe`).
- Medición de relevancia del contexto (`context_relevance_probe`) y detección de información privada en el contexto (`context_privacy_probe`).
- Detección de adulación o complacencia con una visión errónea del usuario (`sycophancy_probe`).
- Enrutado de peticiones a seis categorías de habilidad (`category_routing_probe`), enrutado de peticiones matemáticas a siete etiquetas (`math_routing_probe`) y enrutado fino de subtareas con 18 etiquetas (`subtask_routing_probe`).
- Selección de adaptador o sonda por petición mediante `chat_template_kwargs={"adapter_name": ...}`; una petición sin `adapter_name` ejecuta el modelo base sin adaptador en el mismo servidor.
- Servicio compatible con la API de OpenAI a través de vLLM, con soporte de `--max-logprobs 20` para leer las puntuaciones por etiqueta de las sondas.

## Casos de uso

- Moderación de contenido en producción: `safety_guard_en_probe` y `safety_guard_multilingual_probe` permiten clasificar conversaciones como `unsafe` o `safe` con una sola etiqueta, lo que reduce la latencia frente a una generación completa y permite reutilizar el mismo endpoint que atiende la conversación.
- Control de calidad de respuestas RAG: `answerability_probe` decide si la pregunta puede responderse con los documentos proporcionados y `hallucination_detection_probe` marca si la última respuesta contiene contenido alucinado, de modo que el pipeline puede rechazar o regenerar respuestas antes de mostrarlas al usuario.
- Auditoría de agentes con herramientas: `tool_hallucination_probe` detecta llamadas a herramientas inventadas y `guardian-core` puede juzgar la conversación contra criterios de fundamentación en llamadas a funciones, respondiendo con un veredicto JSON parseable.
- Clasificación de privacidad de contexto: `context_privacy_probe` señala si el contexto aportado contiene información privada, útil como filtro previo en flujos donde se envían documentos de usuario a un modelo alojado.
- Enrutado de peticiones en una plataforma multi-skill: `category_routing_probe` asigna la petición a `reason`, `math`, `code`, `lang`, `data` o `follow`, y `math_routing_probe` y `subtask_routing_probe` refinan la ruta con etiquetas más específicas, lo que permite dirigir cada consulta al pipeline o al prompt adecuado sin un clasificador externo.
- Detección de adulación en asistentes: `sycophancy_probe` identifica si la última respuesta del asistente dio la razón a una visión equivocada del usuario, lo que sirve para monitorizar la calidad de asistentes educativos o de soporte técnico.
- Evaluación automatizada de conversaciones: `guardian-core` acepta criterios en texto libre y devuelve un veredicto JSON, por lo que puede usarse como juez en procesos de evaluación de calidad o de anotación de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 19,1 GB, lo que corresponde a pesos en bfloat16 del modelo base de 8B junto con el adaptador y las sondas; no se dispone de cifras oficiales de VRAM.
- La model card solo documenta servicio con vLLM en `--dtype bfloat16`; no se mencionan cuantizaciones ni formatos GGUF.
- No se indican GPU recomendadas ni si el modelo cabe en GPU de consumo; los requisitos exactos de VRAM no están disponibles.
- Backends documentados: HuggingFace Transformers y vLLM (servidor compatible con OpenAI en el puerto 8000).
- Opcionalmente se puede servir con el parser de razonamiento `granite_thinking_parser.py` incluido en el repositorio para separar el bloque de etiquetas think en `reasoning_content`.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Switch 4.2 8B Preview | 8B (base) + 1 adaptador SR + 11 sondas | 128K | Modelo base con adaptador y sondas activables por petición | Apache 2.0 | Hugging Face (servantofares/granite-switch-4.2-preview) |
| Granite 4.2 8B | 8B | 128K | Modelo de razonamiento con plantilla ChatML y bloque de razonamiento | No disponible en la información proporcionada | Referenciado como modelo base en la model card |
| Granite Switch 4.1 | No disponible | No disponible | Versión anterior de la familia Granite Switch | No disponible en la información proporcionada | Mencionado en la model card como versión previa |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Las sondas no son generadores: emiten exactamente una palabra de etiqueta, por lo que no deben usarse como modelos conversacionales.
- `sycophancy_probe` requiere un turno final de instrucción para funcionar correctamente, según indica la model card.
- El razonamiento está activado por defecto; si no se desactiva con `enable_thinking=False`, las respuestas incluyen el bloque de etiquetas think.
- Para leer las puntuaciones por etiqueta de las sondas es necesario servir con `--max-logprobs 20`, ya que `subtask_routing_probe` tiene 18 etiquetas.
- El idioma de la sonda de seguridad en inglés está limitado al inglés; el resto de idiomas soportados no está documentado.
- No se han publicado datos de sesgos, tasas de alucinación ni evaluaciones de rendimiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base referenciado (`ibm-granite/granite-4.2-8b`) tiene su propia licencia que no se detalla en la información disponible.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM necesaria.
- El modelo es una versión preview y no se documenta su estabilidad para producción.

## Enlaces

- Hugging Face: https://huggingface.co/servantofares/granite-switch-4.2-preview
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Repositorio granite-switch: https://github.com/generative-computing/granite-switch
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

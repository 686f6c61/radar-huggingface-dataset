# zhaoziyuan78/llmsa-musique_unknown-olmo3-7b-instruct-distill-k2

## Resumen

`zhaoziyuan78/llmsa-musique_unknown-olmo3-7b-instruct-distill-k2` es un ajuste fino del modelo instructivo `allenai/Olmo-3-7B-Instruct` obtenido mediante autodestilación on-policy sobre datos etiquetados por el propio modelo a partir de los contextos de entrenamiento del conjunto `zhaoziyuan78/musique_unknown`. El objetivo es enseñar al modelo a responder solo cuando el contexto aportado respalda la respuesta y a rechazar explícitamente el caso contrario con la frase `Not answerable from context.`.

El modelo tiene 7.298.011.136 parámetros (aproximadamente 7,3 mil millones) en formato safetensors y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial y modificación. Su relevancia radica en que aborda un problema concreto de los sistemas de generación aumentada por recuperación (RAG) y de respuesta sobre documentos: la tendencia de los LLM a alucinar cuando la evidencia del contexto es insuficiente. El checkpoint publicado corresponde a la ejecución con K=2 oraciones enmascaradas por contexto, seleccionada por obtener la mayor `m2_refusal_aware_accuracy` en el split de test.

No se dispone de información sobre la longitud de contexto, los idiomas soportados ni los tipos de cuantización validados por el autor en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo 3; detalles de capas y atención no disponibles) |
| Parametros totales | 7.298.011.136 (aproximadamente 7,3 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Modelo base | allenai/Olmo-3-7B-Instruct |
| Dataset de ajuste | zhaoziyuan78/musique_unknown |
| Tamano del repositorio | 14,6 GB |
| Pipeline | text-generation |
| Descargas / likes | 96 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-12-21 |

## Arquitectura y entrenamiento

El modelo parte de `allenai/Olmo-3-7B-Instruct`, un transformer decoder-only de aproximadamente 7,3 mil millones de parámetros. Sobre esa base se aplica autodestilación on-policy: el propio modelo etiqueta datos generados a partir de los contextos de entrenamiento de `zhaoziyuan78/musique_unknown`, y esos datos se usan para ajustar el modelo. La tarea consiste en responder preguntas que el contexto respalda y emitir exactamente `Not answerable from context.` cuando el contexto no permite responder.

Se realizó una ejecución por etapas que guardó checkpoints tras K=2, 3, 4 y 5 oraciones enmascaradas por contexto. El checkpoint publicado es el de K=2, elegido por alcanzar el mayor valor de `m2_refusal_aware_accuracy` en el split de test. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO adicionales. La innovación técnica destacable es el procedimiento de autodestilación con datos etiquetados por el propio modelo para calibrar la abstención ante evidencia insuficiente.

## Capacidades

- Generación de texto conversacional en inglés (el modelo base es instructivo; el ajuste se centra en tareas de respuesta sobre contexto).
- Respuesta a preguntas basada en contexto con abstención explícita: devuelve `Not answerable from context.` cuando la evidencia no respalda una respuesta.
- Razonamiento multi-paso sobre contexto documental (el dataset MuSiQue es de preguntas multi-salto).
- Capacidad de distinguir entre preguntas respondibles y no respondibles a partir del contexto proporcionado.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de razonamiento extendido en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Sistemas RAG con control de alucinación: el modelo puede integrarse como generador final en un pipeline de recuperación para responder solo cuando los fragmentos recuperados contienen evidencia suficiente, reduciendo respuestas inventadas en dominios documentales.
- Asistentes de atención al cliente sobre base de conocimiento: ante consultas cuyos artículos recuperados no cubren la pregunta, el modelo emite la abstención en lugar de improvisar, lo que permite escalar a un agente humano de forma controlada.
- Análisis de contratos y documentación legal: el modelo responde preguntas sobre cláusulas presentes en el texto y rechaza las que exigen información ausente, útil en revisión documental con trazabilidad.
- Evaluación de calidad de contextos recuperados: sirviendo como juez de respondibilidad, el modelo ayuda a medir si un retriever aporta evidencia suficiente antes de invocar al generador.
- Preguntas multi-salto sobre corpus estructurados: el ajuste sobre MuSiQue lo hace adecuado para preguntas que requieren combinar varios pasajes del contexto.
- Filtrado de consultas en pipelines de datos: clasificar pares pregunta-contexto como respondibles o no respondibles para depurar datasets de entrenamiento.
- Prototipado de agentes con abstención: en flujos donde el modelo debe decidir si tiene información suficiente antes de actuar, la política de rechazo aprendida reduce acciones erróneas.

## Benchmarks y rendimiento

Resultados en el split de test de `zhaoziyuan78/musique_unknown` (la primera fila es el modelo base sin ajustar):

| Ejecucion | m1 | m2 | answerable acc. | refusal | over-refusal | hallucination |
|---|---|---|---|---|---|---|
| Olmo-3-7B-Instruct | 0.523 | 0.495 | 0.000 | 0.968 | 0.945 | 0.032 |
| distill-k2 (este checkpoint) | 0.564 | 0.518 | 0.069 | 0.903 | 0.839 | 0.062 |
| distill-k3 | 0.553 | 0.514 | 0.060 | 0.915 | 0.862 | 0.054 |
| distill-k4 | 0.541 | 0.509 | 0.042 | 0.935 | 0.894 | 0.044 |
| distill-k5 | 0.538 | 0.510 | 0.041 | 0.941 | 0.903 | 0.038 |

El checkpoint publicado mejora m1 (0,564 frente a 0,523) y m2 (0,518 frente a 0,495) respecto al modelo base, y eleva la precisión en preguntas respondibles de 0,000 a 0,069, a costa de reducir la tasa de rechazo (0,903 frente a 0,968) y aumentar la alucinación (0,062 frente a 0,032). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 14-15 GB para los 7,3 B parámetros más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: alrededor de 8 GB; en 4 bits: aproximadamente 4-5 GB (estimaciones orientativas, no documentadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 en fp16 con contexto corto, y en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (librería declarada), vLLM, TGI, llama.cpp/Ollama previa conversión a GGUF (no se publican pesos GGUF oficiales).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Este checkpoint (distill-k2) | 7,3 B | No disponible | Apache 2.0 | Respuesta sobre contexto con abstención |
| allenai/Olmo-3-7B-Instruct | 7,3 B | No disponible | Apache 2.0 | Modelo base instructivo general |
| distill-k3 / k4 / k5 (misma serie) | 7,3 B | No disponible | Apache 2.0 | Variantes con distinto K de enmascarado |
| Otros modelos de 7 B para RAG con abstención | No disponible | No disponible | No disponible | No disponible |

Frente al modelo base, este checkpoint sacrifica parte de la tasa de rechazo para ganar precisión en preguntas respondibles y en métricas m1/m2. Dentro de la propia serie, k2 es el de mayor precisión respondible y mayor alucinación; k5 es el más conservador (rechazo 0,941, alucinación 0,038).

## Limitaciones y advertencias

- Precisión en preguntas respondibles muy baja (0,069): el modelo sigue rechazando la gran mayoría de preguntas que sí tienen respuesta en el contexto (over-refusal de 0,839).
- Tasa de alucinación del 6,2 %, el doble que el modelo base (3,2 %).
- Ajustado sobre un único dataset (MuSiQue) y en un formato de abstención muy específico (`Not answerable from context.`); el comportamiento puede degradarse fuera de ese dominio o si se espera otra formulación de rechazo.
- Idiomas soportados no documentados; el ajuste se realizó sobre datos en inglés.
- Longitud de contexto no documentada; no se recomienda asumir ventanas largas sin validación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución con atribución y avisos de licencia; no impone restricciones de uso adicionales conocidas.
- El repositorio tiene 96 descargas y 0 likes, sin validación comunitaria; conviene evaluar en el caso de uso concreto antes de llevarlo a producción.

## Enlaces

- Hugging Face: https://huggingface.co/zhaoziyuan78/llmsa-musique_unknown-olmo3-7b-instruct-distill-k2
- Modelo base: https://huggingface.co/allenai/Olmo-3-7B-Instruct
- Dataset de ajuste: https://huggingface.co/datasets/zhaoziyuan78/musique_unknown

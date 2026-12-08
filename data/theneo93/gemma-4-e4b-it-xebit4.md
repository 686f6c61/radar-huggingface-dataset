# TheNeo93/gemma-4-E4B-it-XeBit4

## Resumen

Gemma 4 E4B-it XeBit4 es una cuantización comunitaria del modelo Gemma 4 E4B-it de Google DeepMind, publicada por el usuario TheNeo93. El modelo base es un transformer de 4.298.161.450 parámetros (aproximadamente 4,3 mil millones) orientado a generación de texto y conversación, e incluye torres de visión y audio en su arquitectura original. Esta versión concreta redistribuye los pesos en un formato propietario denominado XeBit4, diseñado específicamente para el motor de inferencia xe-serve sobre GPUs Intel Arc.

La relevancia de esta ficha es limitada pero específica: se trata de una cuantización de 4 bits con transformada de Hadamard de tamaño 128 y cuantización por grupos de 16 (Group-16 RTN), aplicada a las proyecciones de atención y MLP, mientras que embeddings, otras tensores del decodificador y la torre de visión permanecen en BF16. El resultado es un repositorio de 9,6 GB que solo puede ejecutarse con una compilación de xe-serve que incluya el soporte para E4B del PR #64, no presente en la versión publicada v0.10.0.

El modelo no ha sido afinado: es una conversión directa desde la revisión BF16 oficial `4ecc2ba` del modelo de Google. La licencia declarada es Apache 2.0. Esta ficha documenta únicamente lo que la model card y los metadatos de Hugging Face permiten verificar; cualquier dato ausente se marca explícitamente como no disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E4B-it), con torre de visión y torre de audio en el modelo original; esta conversión omite la torre de audio |
| Parámetros totales | 4.298.161.450 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecución usa `--max-seq 1024` |
| Tipos de cuantización | XeBit4 (4 bits) en proyecciones de atención y MLP: Hadamard-128, Group-16 RTN; BF16 en embeddings, otros tensores del decodificador, torre de visión y proyector |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (nueve shards `model-*.safetensors` más índice), layout específico de xe-serve |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 E4B-it, un transformer de Google DeepMind con aproximadamente 4,3 mil millones de parámetros que en su versión original incorpora torres de visión y audio además del decodificador de texto. Esta conversión no modifica la arquitectura: mantiene la estructura del modelo base y solo altera la representación numérica de un subconjunto de tensores.

La cuantización se generó con Rust/OpenCL sobre Intel Arc a partir de la revisión BF16 oficial `4ecc2ba`. Las proyecciones de atención y MLP se cuantizaron a XeBit4 mediante transformada de Hadamard de 128 y cuantización por grupos de 16 con redondeo al más cercano (RTN). Los embeddings, el resto de tensores del decodificador y la torre de visión con su proyector se conservan en BF16. La torre de audio y el proyector de audio se omitieron por completo. No hubo fine-tuning ni RLHF/DPO en esta conversión; el entrenamiento es el del modelo original de Google. El manifiesto `conversion.json` registra la revisión de origen y los checksums SHA-256 de cada shard de salida.

## Capacidades

- Generación de texto y conversación multi-turno, validada en chat de texto según la model card.
- Modo de razonamiento (thinking) activable mediante `chat_template_kwargs.enable_thinking`; validado con thinking activado y desactivado.
- Pesos de visión incluidos, pero sin soporte funcional en esta compilación: la model card indica que visión, audio, vídeo y MTP no están soportados por este build.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de código y matemáticas: no disponible en la información proporcionada.

## Casos de uso

- Chat de texto en local sobre Intel Arc: el modelo puede servir conversaciones multi-turno a través del endpoint `/v1/chat/completions` de xe-serve, con un contexto de secuencia configurable (el ejemplo usa 1024 tokens), en equipos con GPU Intel Arc Pro B65 u otras Arc compatibles.
- Razonamiento con thinking en entornos con recursos limitados: al activar `enable_thinking` se obtiene el modo de razonamiento del modelo base con un peso en disco de 9,6 GB, adecuado para prototipos de razonamiento en hardware de consumo profesional.
- Evaluación de cuantizaciones de 4 bits: sirve como referencia para comparar la calidad de XeBit4 (Hadamard-128, Group-16 RTN) frente a BF16 en tareas de chat, útil para investigadores que estudien el impacto de la cuantización en modelos de ~4B.
- Despliegue en infraestructura Intel Arc existente: organizaciones con GPUs Arc Pro que quieran ejecutar un modelo Gemma 4 sin depender de CUDA pueden usar este layout con la compilación adecuada de xe-serve.
- Integración en pipelines de chat internos: al exponer una API compatible con `/v1/chat/completions`, puede conectarse a clientes que hablen el protocolo de OpenAI, siempre que el backend sea xe-serve.
- Base para futuras extensiones multimodales: los pesos de visión están incluidos en BF16, por lo que el repositorio puede servir como punto de partida cuando el backend añada soporte de visión, aunque hoy no es funcional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 9,6 GB en disco, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: Intel Arc. La model card menciona validación en una Intel Arc Pro B65.
- ¿Cabe en GPU de consumo? No confirmado. El tamaño de 9,6 GB sugiere que podría caber en GPUs Intel Arc de consumo con 12 GB o más de VRAM, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: exclusivamente xe-serve, con una compilación que incluya el soporte E4B del PR #64 y el kernel pack correspondiente. La versión publicada v0.10.0 no incluye ese soporte. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que el layout de pesos es específico de xe-serve.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B-it XeBit4 (este) | 4,3B | no disponible | XeBit4 + BF16 | Apache 2.0 | Solo xe-serve con build PR #64 |
| google/gemma-4-E4B-it (base) | 4,3B | no disponible | BF16 | Apache 2.0 | Hugging Face, múltiples backends |
| Otras cuantizaciones comunitarias de Gemma 4 E4B-it | 4,3B | no disponible | GGUF, AWQ, etc. | Apache 2.0 | Según el autor; no verificadas en esta ficha |

La comparativa se limita al modelo base y a cuantizaciones genéricas, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: el layout de pesos es específico de xe-serve y requiere una compilación no publicada (PR #64). La versión estable v0.10.0 no funciona con estos pesos.
- Sin soporte multimodal funcional: visión, audio, vídeo y MTP no están soportados por este build, aunque la torre de visión esté incluida en BF16.
- Torre de audio omitida: los pesos de audio no están presentes, por lo que cualquier uso de audio es imposible con este repositorio.
- Sin fine-tuning: es una conversión directa del modelo base, por lo que hereda sus sesgos y limitaciones originales, que no se detallan en la información disponible.
- Riesgo de alucinación: no cuantificado en la model card; aplicable el riesgo habitual de los modelos de lenguaje de ~4B.
- Idiomas soportados: no disponible; no se puede confirmar el rendimiento multilingüe.
- Contexto: la model card no especifica la longitud máxima de contexto del modelo base; el ejemplo de ejecución limita `--max-seq` a 1024, lo que sugiere que valores superiores no están validados en este build.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la dependencia de un backend con soporte no publicado puede condicionar el soporte en producción.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (2026-12-08), lo que indica ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheNeo93/gemma-4-E4B-it-XeBit4
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Revisión BF16 de origen: https://huggingface.co/google/gemma-4-E4B-it/tree/4ecc2ba63bcac23ba4a767fc87025b1450f84c9c
- Repositorio xe-serve: https://github.com/SergiioB/xe-serve
- PR #64 de xe-serve (soporte E4B): https://github.com/SergiioB/xe-serve/pull/64
- Manifiesto de conversión: https://huggingface.co/TheNeo93/gemma-4-E4B-it-XeBit4/blob/main/conversion.json
- Model card original preservada: https://huggingface.co/TheNeo93/gemma-4-E4B-it-XeBit4/blob/main/UPSTREAM.md

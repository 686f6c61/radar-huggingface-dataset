# sheldonrobinson/tinyteapot-ct2-bfloat16

## Resumen

TinyTeapot CT2 bfloat16 es una exportación a CTranslate2 del modelo `teapotai/tinyteapot`, un modelo encoder-decoder de aproximadamente 77 millones de parámetros especializado en question answering con contexto (grounded QA) y recuperación aumentada (RAG). Lo publica el usuario sheldonrobinson en Hugging Face y deriva de un ajuste fino de `google/flan-t5-small` (arquitectura Seq2Seq/T5) destilado desde TeapotLLM.

La relevancia de esta versión radica en su formato de despliegue: los pesos se han convertido con `ct2-transformers-converter` (CTranslate2 4.9.5) a cuantización bfloat16, lo que reduce el repositorio a unos 147 MB y permite inferencia en CPU o GPU de gama baja con la librería CTranslate2. El autor ha fijado `add_source_eos: true` en `config.json` para que CTranslate2 añada automáticamente el token `</s>` al final de la secuencia del encoder, evitando el fallo habitual de las exportaciones T5 en las que el modelo rechaza preguntas con contexto.

Está orientado a dispositivos con recursos limitados y a tareas de extracción de información y resumen anclados a un contexto, no a conversación abierta ni generación creativa. Solo soporta inglés y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Seq2Seq transformer encoder-decoder (T5 / flan-t5-small fine-tune) |
| Parametros totales | ~77 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita (limitada por el original `google/flan-t5-small`); `max_decoding_length` de ejemplo: 48 tokens |
| Tipos de cuantizacion | bfloat16 (esta variante); también disponibles int8, int8_float16, int8_bfloat16, float32 y sin cuantizar |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (`ctranslate2`), ~147 MB en bfloat16; tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

TinyTeapot es un ajuste fino de `google/flan-t5-small`, un transformer encoder-decoder de arquitectura T5 con ~77 millones de parámetros. El modelo fue destilado desde TeapotLLM y está optimizado para responder preguntas a partir de un contexto explícito, devolviendo respuestas cortas y ancladas al texto. Los datos de entrenamiento provienen de los datasets `teapotai/synthqa` y `teapotai/teapot-chat`, según indica la model card; no se detallan el número exacto de tokens ni la composición completa del corpus.

La innovación de esta exportación concreta no reside en el entrenamiento sino en la conversión: se ha empleado CTranslate2 4.9.5 y se ha activado `add_source_eos: true` en `config.json`. Dado que los modelos T5 se entrenan con secuencias del encoder terminadas en `</s>` y el tokenizer de Transformers añade ese token por defecto, el valor por defecto del conversor (`false`) provoca que el modelo exportado rechace preguntas con contexto; esta exportación corrige ese comportamiento. Además, la decodificación greedy (`beam_size=1`) reproduce el `do_sample=False` del modelo original.

## Capacidades

- Generación de texto condicionada a contexto (grounded question answering).
- Extracción de información y resumen de pasajes cortos.
- Respuestas cortas y concisas sin divagación, con una cadena de rechazo predefinida cuando el contexto no contiene la respuesta ("I am sorry but I don't have any information on that").
- Integración en pipelines RAG: el prompt esperado combina contexto, system prompt y pregunta.
- Inferencia eficiente en CPU y GPU de gama baja gracias al formato CTranslate2 y la cuantización bfloat16.
- Decodificación greedy reproducible (`beam_size=1`) equivalente a `do_sample=False` en Transformers.
- Sin soporte de tool calling, agentes, visión, audio ni modo de razonamiento explícito (no disponible en la documentación).

## Casos de uso

- **Question answering sobre documentación interna**: el modelo recibe un fragmento de contexto (por ejemplo, un artículo de la base de conocimiento) y una pregunta, y devuelve una respuesta corta anclada al texto. Su tamaño de ~77 M permite desplegarlo en el mismo servidor que sirve la aplicación sin GPU dedicada.
- **Pipelines RAG ligeros**: al estar exportado a CTranslate2 con `add_source_eos` corregido, puede integrarse como paso de generación tras la recuperación de pasajes en un sistema RAG que corra en CPU, reduciendo costes frente a modelos generativos de mayor tamaño.
- **Extracción de campos de contratos o facturas**: con prompts del tipo "contexto + system prompt + pregunta", el modelo responde a preguntas concretas sobre campos específicos (fechas, importes, partes) con respuestas breves, adecuado para tareas de extracción estructurada.
- **Resumen de pasajes cortos**: la model card destaca su rendimiento en extracción de información y resumen; puede usarse para condensar fragmentos de texto en una o dos frases antes de almacenarlos en un índice.
- **Asistentes embebidos en dispositivos de gama baja**: con ~147 MB en bfloat16 y CTranslate2, es viable ejecutarlo en portátiles sin GPU o en dispositivos edge, sirviendo respuestas sobre un manual o guía local.
- **Filtrado de preguntas no respondibles**: aunque no es perfecto, el modelo incluye una cadena de rechazo explícita, útil como primera capa para descartar consultas fuera del dominio antes de enviarlas a un modelo mayor.
- **Evaluación comparativa de cuantizaciones**: el autor publica variantes int8, int8_float16, int8_bfloat16, bfloat16 y float32, lo que permite medir el compromiso entre tamaño (74 MB a 294 MB) y calidad en un mismo pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM/RAM para inferencia**: ~147 MB de pesos en bfloat16; en CPU con cuantización int8 baja a ~74 MB. La memoria total de trabajo depende del tamaño de contexto de entrada, no cuantificado en la model card.
- **GPU recomendadas**: no se especifican; por tamaño, cualquier GPU consumer (GTX 16xx, RTX 20xx/30xx/40xx) e incluso CPU moderna son suficientes.
- **Cabe en consumer GPU**: sí, con amplio margen; también en CPU sin GPU dedicada.
- **Opciones de despliegue**: CTranslate2 (`ctranslate2.Translator`, no `Generator`, por ser encoder-decoder). La model card no menciona soporte directo de vLLM, llama.cpp, Ollama ni TGI para esta exportación.
- **Latencia y throughput**: no disponibles. El ejemplo de la model card usa `beam_size=1` y `max_decoding_length=48`, lo que sugiere decodificación greedy y respuestas cortas, pero no se publican métricas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyTeapot CT2 bfloat16 (este) | ~77 M | No disponible | No disponible (sin benchmarks) | MIT | Hugging Face, formato CTranslate2 |
| `teapotai/tinyteapot` (original) | ~77 M | No disponible | No disponible | MIT | Hugging Face, Transformers |
| `google/flan-t5-small` (base) | ~77 M | ~512 tokens (configuración estándar del base) | No disponible en esta ficha | Apache 2.0 | Hugging Face, Transformers |
| TeapotLLM (`teapotai/teapotllm`) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se han encontrado en la información disponible resultados numéricos de benchmarks que permitan comparar el rendimiento frente a alternativas.

## Limitaciones y advertencias

- Optimizado para QA con contexto, RAG y extracción de información; no está pensado para chat abierto ni escritura creativa.
- En preguntas ambiguas o no respondibles puede devolver una respuesta anclada al contexto en lugar de la cadena de rechazo exacta. El autor indica que este comportamiento es inherente al modelo destilado y no se corrige cambiando la decodificación.
- Solo inglés: no soporta castellano ni otros idiomas.
- La resistencia a alucinaciones es empírica y depende de los datos de entrenamiento (`teapotai/synthqa`, `teapotai/teapot-chat`); no hay evaluación publicada de tasas de alucinación.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia del modelo base (`google/flan-t5-small`, Apache 2.0) y de los datasets de entrenamiento antes de desplegar en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una exportación reciente y comunitaria sin validación externa documentada.
- No hay benchmarks ni mediciones de latencia publicadas, por lo que la calidad y el rendimiento deben evaluarse internamente antes de adoptarlo.
- Es necesario usar `ctranslate2.Translator` (encoder-decoder) y no `Generator`; con `Generator` la exportación no funcionará correctamente.
- El tokenizer debe cargarse desde `tokenizer.json` con la librería `tokenizers` y pasarse como piezas de texto, no como identificadores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sheldonrobinson/tinyteapot-ct2-bfloat16
- Modelo base original: https://huggingface.co/teapotai/tinyteapot
- TeapotLLM: https://huggingface.co/teapotai/teapotllm
- Variante int8: https://huggingface.co/sheldonrobinson/tinyteapot-ct2-int8
- Variante int8_float16: https://huggingface.co/sheldonrobinson/tinyteapot-ct2-int8-float16
- Variante int8_bfloat16: https://huggingface.co/sheldonrobinson/tinyteapot-ct2-int8-bfloat16
- Variante float32: https://huggingface.co/sheldonrobinson/tinyteapot-ct2
- Modelo base de la arquitectura: https://huggingface.co/google/flan-t5-small
- Dataset de entrenamiento: https://huggingface.co/datasets/teapotai/synthqa
- Dataset de entrenamiento: https://huggingface.co/datasets/teapotai/teapot-chat

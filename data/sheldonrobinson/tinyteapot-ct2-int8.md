# sheldonrobinson/tinyteapot-ct2-int8

## Resumen

TinyTeapot CT2 int8 es una exportación cuantizada del modelo `teapotai/tinyteapot`, un modelo de question answering con anclaje en contexto (grounded QA) y RAG destilado de TeapotLLM. Lo distribuye el usuario `sheldonrobinson` en Hugging Face, con licencia MIT, y está pensado para extracción de información y respuesta a preguntas breves sobre un contexto proporcionado.

Arquitectura encoder-decoder T5 (fine-tuning de `google/flan-t5-small`), con aproximadamente 77 millones de parámetros. La conversión se ha realizado con `ct2-transformers-converter` (CTranslate2 4.9.5) en cuantización int8, lo que reduce el tamaño de los pesos a aproximadamente 74 MB. Está orientado a dispositivos de pocos recursos (CPU, GPUs pequeño/medianas) y su ventana de contexto práctica está limitada por el diseño base de flan-t5-small.

Su relevancia actual está en ofrecer un componente de QA/RAG extremadamente ligero, desplegable en local, sin GPU necesaria y con bajo coste de inferencia, con una convención de prompt concreta que incluye una cadena de rechazo explícita cuando el contexto no contiene la respuesta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder T5 (base flan-t5-small, Seq2Seq) |
| Parámetros totales | ~77 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (derivada de flan-t5-small; no se especifica el valor en la model card) |
| Tipos de cuantización | int8 (esta variante); la familia incluye int8_float16, int8_bfloat16, bfloat16 y float32 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (`ctranslate2.Translator`), con `tokenizer.json` copiado del modelo upstream |

## Arquitectura y entrenamiento

El modelo base es `teapotai/tinyteapot`, un fine-tuning de `google/flan-t5-small` (arquitectura Seq2Seq T5) destilado de TeapotLLM y orientado a grounded QA, RAG y extracción de información. La model card indica que el entrenamiento upstream se apoyó en los conjuntos `teapotai/synthqa` y `teapotai/teapot-chat`; no se detallan el número de tokens de entrenamiento ni la composición exacta del dataset en la información disponible, ni si hubo fases de RLHF o DPO.

Esta variante concreta es una conversión exclusivamente de pesos y cuantización: `ct2-transformers-converter --model teapotai/tinyteapot --quantization int8`. Un detalle técnico relevante es que el `config.json` fija `add_source_eos: true`, de modo que CTranslate2 añade automáticamente el `</s>` final a la entrada del encoder, tal como espera la familia T5; el valor por defecto del convertidor (`false`) provoca fallos en preguntas ancladas en contexto. No hay, por tanto, innovaciones de decodificación especulativa ni atención lineal; la conversión es funcional.

## Capacidades

- Generación de texto orientada a question answering sobre un contexto dado (grounded QA).
- Recuperación y extracción de información a partir de un contexto proporcionado en el prompt.
- Resumen de texto breve (text summarization) según la descripción del system prompt del modelo.
- RAG: el modelo está entrenado para consumir el contexto directamente en la entrada.
- Modo de rechazo: ante preguntas no respondibles por el contexto, el modelo está entrenado para devolver exactamente la cadena `"I am sorry but I don't have any information on that"` (aunque, según la model card, en casos límite puede responder con una conjetura anclada en el contexto).
- Decodificación greedy (`beam_size=1`) reproduce el comportamiento `do_sample=False` del modelo upstream.
- Solo inglés.
- No soporta tool calling, function calling ni agentes multi-paso según la documentación disponible.
- No incluye visión, audio ni modo "thinking".

## Casos de uso

- **QA sobre documentación interna**: se construye un prompt con el fragmento recuperado, la pregunta y el system prompt fijo; el modelo devuelve una respuesta corta o la cadena de rechazo. Apropiado por su tamaño (~74 MB) y por su entrenamiento específico en grounded QA.
- **RAG ligero en local sobre CPU**: como componente generador de un pipeline de búsqueda-obtención-generación en dispositivos sin GPU, con latencia baja gracias a int8 y 77 M de parámetros.
- **Extracción de campos en formularios y correos**: pasar el texto y una pregunta del tipo "¿cuál es la fecha de vencimiento?" para obtener el valor concreto; el modelo está optimizado para este patrón de extracción.
- **Resúmenes breves de documentos**: usar la misma convención de prompt para producir resúmenes cortos de fragmentos cortos, sin generación creativa.
- **Respuestas de soporte técnico con base de conocimiento**: alimentar la pregunta del usuario y los artículos relevantes; el modo de rechazo permite degradar de forma controlada cuando el contexto no cubre la consulta.
- **Evaluación de pipelines RAG**: por su bajo coste, es útil como baseline rápido para comparar estrategias de recuperación o de formateo de prompts con CTranslate2 en producción.
- **Filtrado de preguntas no respondibles**: aprovechar la cadena de rechazo como señal de que el contexto recuperado no es suficiente y relanzar una búsqueda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM/RAM estimada**: ~74 MB de pesos en int8 para esta variante; aproximadamente 147 MB para bfloat16 y ~294 MB para float32 (según la tabla de variantes de la model card).
- **GPU**: no requiere GPU; funciona en CPU con `ctranslate2.Translator(..., device="cpu", compute_type="int8")`. Puede ejecutarse también en GPU (CUDA) con CTranslate2, pero no se aportan datos específicos de modelos recomendados.
- **Consumer GPU**: cabe holgadamente en cualquier GPU consumer y también en CPU doméstica, servidores pequeños y dispositivos embebidos.
- **Despliegue**: CTranslate2 (`ctranslate2.Translator`, no `Generator`, al ser encoder-decoder). La equivalencia con llama.cpp/Ollama/TGI no se documenta en la información disponible; el formato de pesos es CTranslate2 con `tokenizer.json`.
- **Latencia y throughput**: no se publican cifras; por el tamaño reducido se espera muy baja latencia en CPU, pero no se aportan valores concretos en la model card.
- **Memoria del tokenizer**: usar `tokenizers` 1.x con `Tokenizer.from_file("tokenizer.json").compile()`. CTranslate2 espera piezas (strings) en lugar de ids.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| `sheldonrobinson/tinyteapot-ct2-int8` | ~77 M | No disponible | MIT | CTranslate2 int8 |
| `teapotai/tinyteapot` (upstream) | ~77 M | No disponible | MIT | Transformers (T5) |
| `google/flan-t5-small` (arquitectura base) | ~77 M | No disponible | Apache-2.0 | Transformers, GGUF y otros |
| `teapotai/teapotllm` (modelo de Teacher) | No disponible en la información | No disponible | No disponible | No disponible |

No se dispone de más comparativas documentadas en la información proporcionada.

## Limitaciones y advertencias

- Optimizado para grounded QA, RAG y extracción de información; no está pensado para chat abierto ni escritura creativa.
- En preguntas límite no respondibles, el modelo puede devolver una conjetura anclada en el contexto en lugar de la cadena exacta de rechazo; la model card indica que esto es inherente a la destilación y no se corrige con decodificación.
- Solo inglés.
- La resistencia a alucinaciones es empírica y depende del dataset upstream (`teapotai/synthqa`, `teapotai/teapot-chat`).
- Es imprescindible usar `add_source_eos: true` en CTranslate2; de lo contrario, el modelo rechaza sistemáticamente preguntas grounded.
- No hay datos publicados sobre sesgos, benchmarks ni latencias.
- Licencia MIT, sin restricciones de uso comercial conocidas; se mantiene la licencia del modelo upstream.
- El número de descargas y likes registrados en el repositorio es 0; el proyecto no cuenta con validación ni comunidad visible.
- Pendiente de confirmar el tamaño de contexto efectivo: no se especifica en la información disponible y debe heredarse de `flan-t5-small`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sheldonrobinson/tinyteapot-ct2-int8
- Modelo base: https://huggingface.co/teapotai/tinyteapot
- Modelo del que se destila: https://huggingface.co/teapotai/teapotllm
- Variantes de cuantización:
  - https://huggingface.co/sheldonrobinson/tinyteapot-ct2-int8
  - https://huggingface.co/sheldonrobinson/tinyteapot-ct2-int8-float16
  - https://huggingface.co/sheldonrobinson/tinyteapot-ct2-int8-bfloat16
  - https://huggingface.co/sheldonrobinson/tinyteapot-ct2-bfloat16
  - https://huggingface.co/sheldonrobinson/tinyteapot-ct2

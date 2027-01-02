# sheldonrobinson/tinyteapot-ct2

## Resumen

TinyTeapot CT2 es la exportación a CTranslate2 del modelo `teapotai/tinyteapot`, un modelo encoder-decoder de tipo T5 (familia Flan-T5) de aproximadamente 77 millones de parámetros, destilado de TeapotLLM y especializado en question answering con contexto (*grounded QA*) y RAG. Lo publica el usuario `sheldonrobinson` como conversión directa del checkpoint original, sin reentrenamiento, y mantiene la licencia MIT del upstream.

Esta variante en concreto se ha convertido con `ct2-transformers-converter` (CTranslate2 4.9.5) en cuantización **none (float32)**, con un tamaño de repositorio de unos 0,3 GB. El autor proporciona además variantes int8, int8_float16, int8_bfloat16 y bfloat16, que reducen el peso hasta ~74 MB. El detalle técnico diferencial es que la conversión activa `add_source_eos: true`, evitando el pitfall por defecto de CTranslate2 en modelos T5 que hacía que el modelo rechazase preguntas ancladas en contexto.

Su relevancia ahora mismo es práctica: ofrece un modelo de QA anclado extremadamente pequeño y desplegable en CPU con latencia baja, útil para pipelines de extracción de información y RAG en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Seq2Seq encoder-decoder tipo T5 (fine-tune de `google/flan-t5-small`) |
| Parametros totales | ~77M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | none (float32) en este repo; variantes separadas int8, int8_float16, int8_bfloat16 y bfloat16 |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (repo de ~294 MB en float32; ~74 MB en int8; ~147 MB en bfloat16) |

## Arquitectura y entrenamiento

El modelo es un encoder-decoder Transformer de la familia T5, obtenido mediante fine-tuning de `google/flan-t5-small` y destilado a partir de TeapotLLM. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, aunque sí menciona los conjuntos `teapotai/synthqa` y `teapotai/teapot-chat` como origen de la resistencia a alucinaciones.

La exportación a CTranslate2 se hizo con `ct2-transformers-converter --model teapotai/tinyteapot --quantization (none)` y con `add_source_eos: true` en `config.json`, de modo que CTranslate2 añade automáticamente el `</s>` final a la entrada del encoder (comportamiento coherente con T5, ya que el tokenizador de Transformers lo añade por defecto y el valor por defecto del conversor, `false`, hace que el modelo rechace preguntas grounded). El tokenizador se copia sin cambios desde el repositorio upstream.

## Capacidades

- Generación de texto condicionada a contexto (encoder-decoder, tarea text2text).
- Question answering anclado (*grounded QA*) con el system prompt "You are Teapot..." que induce respuesta concisa y refugio ante preguntas sin respaldo en el contexto.
- Extracción de información y resumen de texto corto.
- Integración en pipelines RAG: recibe contexto + sistema + pregunta y devuelve una respuesta corta.
- Decodificación greedy (`beam_size=1`) reproduce el comportamiento `do_sample=False` del modelo original.
- Soporte solo en inglés; no hay evidencia de tool calling, modo thinking, visión ni audio en la documentación disponible.

## Casos de uso

- RAG ligero en CPU: el modelo recibe un contexto breve y una pregunta y devuelve una respuesta anclada; su tamaño (~74 MB en int8) permite desplegarlo en un contenedor sin GPU con `ctranslate2.Translator` y latencia baja, ideal para servicios internos de búsqueda con respuesta.
- Extracción de datos estructurados desde documentos: al estar entrenado para QA anclado, se puede formular la petición como "¿cuál es el valor de X?" con el fragmento como contexto y encadenar respuestas por campo.
- Resumen de tickets o correos cortos: la combinación de contexto + system prompt del modelo produce respuestas breves y fieles al texto introducido.
- Verificación factual en pipelines de moderación o compliance: sirve para comprobar si un texto responde a una pregunta determinada, con la cadena de rechazo exacta ("I am sorry but I don't have any information on that") para casos fuera de contexto.
- Asistente de soporte sobre base documental: se puede desplegar como microservicio que consume un índice de documentación y genera respuestas brevísimas a partir de los fragmentos top-k.
- Automatización de FAQ sobre catálogo: consultas sobre productos, precios o especificaciones con contexto recuperado de una base de datos como contexto, sin necesidad de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: en float32 ~294 MB de pesos; en int8 ~74 MB; en bfloat16 ~147 MB. La memoria real en inferencia incluye buffers del encoder-decoder, pero se mantiene en el orden de cientos de MB.
- Recomendación de GPU: no es necesaria; CPU es la opción natural (la model card ejemplifica con `device="cpu", compute_type="int8"`). Cualquier GPU consumer (RTX 3060 o superior) puede alojarlo holgadamente.
- Cabe en GPU consumer sobradamente y en dispositivos de bajo consumo; incluso se ejecuta sin GPU dedicada.
- Opciones de despliegue: CTranslate2 nativo (paquete `ctranslate2`) con `Translator` (encoder-decoder), no `Generator`. No hay evidencia de compatibilidad directa con vLLM o TGI; llama.cpp y Ollama no están documentados en la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sheldonrobinson/tinyteapot-ct2 (este) | ~77M | no disponible | MIT | Hugging Face, formato CTranslate2 |
| teapotai/tinyteapot (original) | ~77M | no disponible | MIT | Hugging Face, safetensors/Transformers |
| Variantes CT2 del mismo modelo (int8, bfloat16, etc.) | ~77M | no disponible | MIT | Hugging Face, formatos reducidos |
| google/flan-t5-small (base) | ~77M | no disponible | Apache 2.0 | Hugging Face |

Comparativa de rendimiento entre estos modelos: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Optimizado para QA anclado, RAG y extracción de información; no es adecuado para chat abierto ni escritura creativa.
- En preguntas límite sin respuesta clara puede devolver una conjetura anclada al contexto en lugar de la cadena de rechazo exacta; este comportamiento es inherente al export destilado y no se corrige cambiando la decodificación.
- Solo inglés; no se documenta soporte multilingüe.
- La resistencia a alucinaciones es empírica y depende de los datos de entrenamiento (`teapotai/synthqa`, `teapotai/teapot-chat`); no hay garantías formales.
- Licencia MIT del upstream: compatible con uso comercial, pero conviene conservar el aviso de copyright original.
- Al cargarse con CTranslate2 hay que usar `ctranslate2.Translator` (no `Generator`) y pasar al tokenizador piezas de texto, no IDs.
- El repo de este export tiene 0 descargas y 0 likes en la información proporcionada, por lo que su adopción y validación comunitaria son muy limitadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sheldonrobinson/tinyteapot-ct2
- Variante int8: https://huggingface.co/sheldonrobinson/tinyteapot-ct2-int8
- Variante int8_float16: https://huggingface.co/sheldonrobinson/tinyteapot-ct2-int8-float16
- Variante int8_bfloat16: https://huggingface.co/sheldonrobinson/tinyteapot-ct2-int8-bfloat16
- Variante bfloat16: https://huggingface.co/sheldonrobinson/tinyteapot-ct2-bfloat16
- Modelo original: https://huggingface.co/teapotai/tinyteapot
- TeapotLLM: https://huggingface.co/teapotai/teapotllm

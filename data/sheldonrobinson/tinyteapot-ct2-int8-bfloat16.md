# sheldonrobinson/tinyteapot-ct2-int8-bfloat16

## Resumen

TinyTeapot es un modelo encoder-decoder de tipo T5, derivado de `google/flan-t5-small` y destilado del proyecto TeapotLLM, con aproximadamente 77 millones de parametros. Esta orientado especificamente a respuesta a preguntas con contexto (grounded QA), generacion aumentada por recuperacion (RAG) y extraccion de informacion, con un enfoque explicito en respuestas breves y en evitar alucinaciones. Lo desarrolla el usuario `sheldonrobinson` a partir del modelo base `teapotai/tinyteapot` (MIT), y esta ficha cubre la variante exportada a CTranslate2 con cuantizacion `int8_bfloat16`.

La relevancia de esta variante concreta es practica: se trata de un export a CTranslate2 4.9.5 de unos 74 MB sobre disco (0,1 GB de repositorio), pensado para inferencia en CPU o en dispositivos de baja capacidad. Incluye un ajuste no trivial en `config.json` (`add_source_eos: true`) que corrige un problema conocido de las conversiones a CTranslate2 de modelos T5: sin el token `</s>` al final de la secuencia de entrada del encoder, el modelo tiende a rechazar preguntas que si estan respondidas en el contexto.

Al ser un modelo de 77M de parametros y solo ingles, no compite en capacidad general con LLM modernos, sino que cubre un nicho muy acotado: responder preguntas cortas ancladas a un fragmento de contexto, con consumo de memoria minimo y baja latencia en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5 / flan-t5-small) |
| Parametros totales | ~77 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (base flan-t5-small; la model card no explicita la ventana) |
| Tipos de cuantizacion | int8_bfloat16 (esta variante); tambien int8, int8_float16, bfloat16 y float32 en el resto de la coleccion |
| Idiomas soportados | en (solo ingles) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (carpeta de modelo binaria; ~74 MB en int8_bfloat16) |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder-decoder T5, base `google/flan-t5-small`, afinado por `teapotai` para tareas de QA con contexto (grounded QA) y destilado desde TeapotLLM. El modelo original `teapotai/tinyteapot` se entreno sobre datos sinteticos de QA procedentes de `teapotai/synthqa` y `teapotai/teapot-chat`, segun la propia model card. No se detalla un numero de tokens de entrenamiento, composicion exacta del dataset ni si se aplico RLHF o DPO; la ficha tecnica solo confirma el origen de los datos y el enfoque de destilacion.

La innovacion practica de esta exportacion es el pipeline de conversion a CTranslate2 con cuantizacion `int8_bfloat16`: pesos en `int8` y activaciones en `bfloat16`. La model card senala que `config.json` fija `add_source_eos: true` para que CTranslate2 anada el `</s>` final a la entrada del encoder, comportamiento con el que fue entrenado el T5 y que el tokenizer de Transformers aplica por defecto. Sin esta correccion, la conversion por defecto (`false`) produce un modelo que rechaza preguntas que si estan respondidas en el contexto.

## Capacidades

- Generacion de texto breve anclada al contexto (grounded QA).
- Extraccion de informacion y resumen de texto a partir de un fragmento proporcionado.
- RAG: integracion en pipelines donde el contexto se inyecta en el prompt antes de la pregunta.
- Decodificacion greedy (`beam_size=1`) para reproducir el comportamiento original `do_sample=False`.
- Instrucciones sencillas en ingles (system prompt propio de Teapot con respuesta de rechazo canonica cuando falta informacion).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso segun la informacion disponible.
- No tiene modo thinking ni capacidades de vision o audio.
- Multilingue: no; unicamente ingles.

## Casos de uso

- QA sobre documentos para aplicaciones internas: el modelo recibe un fragmento (contexto) y una pregunta, y devuelve una respuesta corta o una frase de rechazo canonica; su tamano permite ejecutarlo en CPU y desplegarlo junto al indice de recuperacion sin GPU.
- RAG en dispositivos de borde o entornos con memoria limitada: al ocupar ~74 MB en `int8_bfloat16`, cabe en Raspberry Pi, mini-PC o contenedores ligeros donde no es viable un LLM grande.
- Extraccion de informacion estructurada simple: dado un texto y una pregunta del tipo "que valor tiene X", extrae el dato del contexto, lo que resulta util en pipelines de normalizacion de fichas o registros.
- Resumen de parrafos concretos dentro de un flujo documental: la model card indica que el modelo "excela en extraccion de informacion y resumen de texto", por lo que puede usarse como paso de reduccion de contenido antes de un modelo mayor.
- Filtrado de consultas en sistemas de busqueda: comprobar si un fragmento recuperado responde a la pregunta del usuario antes de invocar un modelo mayor; por su coste bajo, se puede ejecutar como primera capa.
- Clasificacion y triaje de soporte basado en documentacion: responder preguntas frecuentes con la respuesta anclada a la base de conocimiento, y derivar a un humano cuando el modelo devuelve la frase de rechazo ("I am sorry but I don't have any information on that").
- Prototipado rapido de pipelines de QA en local: al cargarse con `ctranslate2.Translator` y un `tokenizer.json`, permite validar un flujo RAG completo en un portatil sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (int8_bfloat16): del orden de cientos de MB; el repositorio ocupa 0,1 GB y la variante pesa ~74 MB, por lo que la huella de memoria es muy reducida. No se dan cifras exactas de memoria en la model card.
- GPU recomendadas: no se especifican; el export esta orientado a CPU (`device="cpu"` en el ejemplo de la model card con `compute_type="int8"`).
- Cabe en cualquier GPU consumer (por ejemplo, RTX 3060/4090) y en hardware sin GPU; con estas dimensiones el cuello de botella no es la VRAM.
- Opciones de despliegue: CTranslate2 (`ctranslate2.Translator`, obligatorio para T5 porque es encoder-decoder y no `Generator`); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el ejemplo usa `beam_size=1` y `max_decoding_length=48`, lo que sugiere respuestas cortas con decodificacion greedy.

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparativos en la informacion proporcionada. La unica comparativa disponible es entre las variantes de cuantizacion de la misma coleccion:

| Repositorio | Cuantizacion | Tamano aproximado |
|---|---|---|
| `sheldonrobinson/tinyteapot-ct2-int8` | int8 | ~74 MB |
| `sheldonrobinson/tinyteapot-ct2-int8-float16` | int8_float16 | ~74 MB |
| `sheldonrobinson/tinyteapot-ct2-int8-bfloat16` | int8_bfloat16 | ~74 MB |
| `sheldonrobinson/tinyteapot-ct2-bfloat16` | bfloat16 | ~147 MB |
| `sheldonrobinson/tinyteapot-ct2` | float32 | ~294 MB |

Frente a otros modelos comparables (otros destilados de flan-t5-small para grounded QA, u otros exports de CTranslate2 en la misma categoria), no se han publicado datos de benchmarks ni de calidad en la informacion disponible.

## Limitaciones y advertencias

- Optimizado exclusivamente para grounded QA, RAG y extraccion de informacion; no esta pensado para chat abierto ni escritura creativa.
- En preguntas limite que son tecnicamente irrespondibles, el export puede devolver una conjetura anclada al contexto en lugar de la frase de rechazo exacta; la model card indica que este comportamiento es identico en todos los niveles de cuantizacion y que es inherente al destilado, no corregible por decodificacion.
- Solo ingles; no hay soporte multilengue.
- La resistencia a alucinaciones es empirica y esta ligada a los datos de entrenamiento upstream (`teapotai/synthqa`, `teapotai/teapot-chat`), no garantizada de forma formal.
- Licencia MIT, igual que el modelo base, por lo que permite uso comercial con las condiciones MIT (atribucion y aviso de licencia).
- Requiere usar `ctranslate2.Translator` (no `Generator`) y conservar el ajuste `add_source_eos: true`; una conversion a CTranslate2 con el valor por defecto (`false`) hace que el modelo rechace preguntas que si estan respondidas en el contexto.
- No se documentan sesgos especificos del modelo en la informacion disponible; con un entrenamiento limitado a datos sinteticos en ingles, es esperable una cobertura sesgada del dominio.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; se trata de una publicacion muy reciente (mas tarde del mismo dia de su creacion), sin validacion comunitaria.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/sheldonrobinson/tinyteapot-ct2-int8-bfloat16
- Modelo base: https://huggingface.co/teapotai/tinyteapot
- TeapotLLM: https://huggingface.co/teapotai/teapotllm
- Variante int8: https://huggingface.co/sheldonrobinson/tinyteapot-ct2-int8
- Variante int8_float16: https://huggingface.co/sheldonrobinson/tinyteapot-ct2-int8-float16
- Variante bfloat16: https://huggingface.co/sheldonrobinson/tinyteapot-ct2-bfloat16
- Variante float32: https://huggingface.co/sheldonrobinson/tinyteapot-ct2

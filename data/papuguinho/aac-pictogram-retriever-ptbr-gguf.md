# Papuguinho/aac-pictogram-retriever-ptbr-GGUF

## Resumen

`Papuguinho/aac-pictogram-retriever-ptbr-GGUF` es la version cuantizada en formato GGUF del modelo de embeddings `tardellirs/aac-pictogram-retriever-ptbr`, un encoder de aproximadamente 157 millones de parametros especializado en recuperacion semantica de pictogramas ARASAAC a partir de consultas cortas en portugues de Brasil. Lo publica el usuario Papuguinho para su uso con `llama.cpp`, y esta pensado para la aplicacion Papuguinho, una herramienta de construccion de tableros de comunicacion aumentativa y alternativa (AAC).

El problema que resuelve es acotado pero critico: en AAC, un nino o terapeuta escribe una palabra o frase breve ("escovar os dentes", "quero agua") y la aplicacion debe devolver el pictograma que mejor la representa entre un catalogo de unos 14.000 pictogramas. Es un escenario de consulta corta, dominio cerrado y portugues brasileno donde los embedders genericos rinden mal, como muestra la evaluacion incluida en la model card.

La relevancia practica del GGUF es que permite ejecutar el pipeline completo (pooling y proyecciones densas) en CPU con unos 190 MB de RAM en Q8_0, sin GPU ni API en la nube, lo que facilita el despliegue en entornos educativos o sanitarios con hardware modesto. Un mismo modelo sirve para dos tareas: recuperacion sobre el catalogo completo y reranking de una lista corta de candidatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer para embeddings (base: `tardellirs/aac-pictogram-retriever-ptbr`, familia `colibri-embed-ptbr`); arquitectura interna detallada no disponible |
| Parametros totales | 155.407.104 (~157M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Portugues de Brasil (pt-BR) |
| Licencia | Gemma (terminos de Google) |
| Formato de pesos | GGUF (repo de 0,7 GB en total) |

## Arquitectura y entrenamiento

El modelo es un encoder de frases de ~157M de parametros derivado de `tardellirs/colibri-embed-ptbr`, un modelo base de embeddings en portugues de Brasil. La model card no detalla el numero de capas, dimensiones ocultas ni la longitud maxima de secuencia, por lo que esos datos figuran como no disponibles. El GGUF incluye el pipeline completo de inferencia para `llama.cpp`: pooling (configurado como `--pooling mean`) y proyecciones densas, de modo que el servidor expone directamente `/v1/embeddings`.

El entrenamiento se realizo sobre un dataset especifico de pares de recuperacion y reranking con grados de relevancia, publicado como `tardellirs/aac-pictogram-retrieval-ptbr-training`. No se indica en la informacion disponible el numero de tokens, la composicion exacta del dataset ni si se emplearon tecnicas como RLHF o DPO. La innovacion principal no es arquitectonica sino de dominio: el modelo usa prompts asimetricos obligatorios (`task: search result | query: <texto>` para consultas y `title: none | text: <texto del pictograma>` para documentos), lo que alinea la representacion de consultas cortas con la de las etiquetas del catalogo. Tras generar los embeddings hay que normalizarlos y calcular similitud coseno.

## Capacidades

- Generacion de embeddings de frases y consultas cortas en portugues de Brasil.
- Recuperacion semantica (retrieval) sobre un catalogo cerrado de unos 14.000 pictogramas ARASAAC.
- Reranking de listas cortas de candidatos con un solo modelo.
- Busqueda semantica con prompts asimetricos de consulta y documento.
- Ejecucion en CPU mediante `llama.cpp`, con servidor compatible con el endpoint `/v1/embeddings` de la API de OpenAI.
- No es un modelo generativo: no produce texto, no hace tool calling ni razonamiento multi-paso, y no soporta vision, audio ni modo de pensamiento.

## Casos de uso

- Busqueda de pictogramas en aplicaciones AAC: el usuario escribe una palabra o frase breve y el modelo devuelve los pictogramas mas similares del catalogo de ~14.000, gracias a su ajuste especifico al dominio y a los prompts asimetricos.
- Construccion de tableros de comunicacion: la aplicacion Papuguinho usa el retriever para sugerir pictogramas al crear tableros, con el modelo ejecutandose en CPU en el propio dispositivo del terapeuta o del centro educativo.
- Reranking de resultados: tras una primera recuperacion aproximada, el modelo reordena la lista corta de candidatos, aprovechando que esta entrenado tanto para retrieval como para reranking.
- Despliegue autoalojado en entornos con hardware limitado: con Q8_0 ocupa unos 190 MB de RAM y funciona sin GPU, lo que permite instalarlo en portatiles antiguos, raspberry o servidores modestos de colegios y clinicas.
- Servicio de embeddings local compatible con API: `llama-server --embedding --pooling mean` expone `/v1/embeddings`, de modo que una aplicacion existente que use la API de OpenAI puede apuntar a este servidor sin cambiar el codigo cliente.
- Prototipado e investigacion en AAC: el benchmark publico `aac-pictogram-retrieval-ptbr` y los datasets de entrenamiento permiten reproducir la evaluacion y comparar variantes de cuantizacion (Q4_K_M, Q6_K, Q8_0) con la referencia fp16.
- Filtrado de vocabulario en herramientas de comunicacion: el modelo puede puntuar la relevancia de etiquetas candidatas para un contexto dado y descartar las que no encajan con la consulta del usuario.

## Benchmarks y rendimiento

Evaluacion en el benchmark `tardellirs/aac-pictogram-retrieval-ptbr` (consultas pt-BR no vistas y no canonicas contra el catalogo completo de ~14.000 pictogramas). Los resultados corresponden al modelo base en fp16; la model card no publica resultados separados para cada cuantizacion GGUF, aunque si la fidelidad coseno frente a fp16.

| # | Sistema | R@1 | R@5 | R@10 | Tamano / tipo |
|---|---|---|---|---|---|
| 1 | tardellirs/aac-pictogram-retriever-ptbr | 0,546 | 0,786 | 0,827 | 157M, CPU |
| 2 | google/gemini-embedding-001 | 0,542 | 0,797 | 0,864 | API en la nube |
| 3 | Qwen/qwen3-embedding-4b | 0,480 | 0,745 | 0,812 | 4B |
| 4 | openai/text-embedding-3-large | 0,472 | 0,756 | 0,845 | API en la nube |
| 5 | voyageai/voyage-4 | 0,447 | 0,716 | 0,823 | API en la nube |
| 6 | voyageai/voyage-4-lite | 0,354 | 0,583 | 0,712 | API en la nube |
| 7 | openai/text-embedding-3-small | 0,347 | 0,594 | 0,675 | API en la nube |
| 8 | intfloat/e5-base-v2 | 0,236 | 0,406 | 0,528 | 110M |
| 9 | thenlper/gte-large | 0,229 | 0,424 | 0,505 | 335M |
| 10 | thenlper/gte-base | 0,207 | 0,391 | 0,502 | 110M |
| 11 | sentence-transformers/all-MiniLM-L12-v2 | 0,126 | 0,336 | 0,406 | 33M |
| 12 | sentence-transformers/paraphrase-MiniLM-L6-v2 | 0,096 | 0,258 | 0,354 | 22M |

Fidelidad de las cuantizaciones GGUF frente a fp16 (similitud coseno):

| Cuantizacion | Coseno vs. fp16 | RAM aproximada |
|---|---|---|
| Q8_0 | 0,9998 | ~190 MB |
| Q6_K | 0,9991 | ~145 MB |
| Q4_K_M | 0,9926 | ~105 MB |
| f16 | 1,0000 | ~320 MB |

## Requisitos de hardware

- RAM para inferencia: ~105 MB en Q4_K_M, ~145 MB en Q6_K, ~190 MB en Q8_0 y ~320 MB en f16. No requiere VRAM.
- GPU: no es necesaria; el modelo esta disenado para ejecutarse en CPU. Puede acelerarse con `llama.cpp` en GPU, pero no se publican datos de rendimiento en GPU.
- Cabe en practicamente cualquier equipo moderno, incluidos portatiles basicos y dispositivos de placa unica.
- Despliegue: `llama.cpp` mediante `llama-server -m aac-Q8_0.gguf --embedding --pooling mean`. La model card indica que hay que mantener `tokenizer.model` junto al fichero `.gguf`. No se mencionan otras opciones de despliegue (vLLM, TGI, Ollama).
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card solo indica que "runs comfortably on CPU".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | R@1 en benchmark AAC pt-BR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tardellirs/aac-pictogram-retriever-ptbr (este modelo, GGUF) | 157M | No disponible | 0,546 | Gemma | Abierto, self-hosted en CPU |
| google/gemini-embedding-001 | No disponible | No disponible | 0,542 | Propietaria | API en la nube |
| Qwen/qwen3-embedding-4b | 4B | No disponible | 0,480 | No disponible en la informacion | Abierto |
| openai/text-embedding-3-large | No disponible | No disponible | 0,472 | Propietaria | API en la nube |
| intfloat/e5-base-v2 | 110M | No disponible | 0,236 | MIT (no confirmado en la informacion) | Abierto |

La comparativa se limita al benchmark de dominio publicado en la model card; no hay datos de benchmarks generales (MTEB u otros) para este modelo.

## Limitaciones y advertencias

- Dominio muy restringido: la model card indica explicitamente que no esta pensado para embeddings de frases de proposito general ni para dominios fuera de la busqueda de pictogramas AAC.
- Solo portugues de Brasil: no se garantiza el rendimiento en portugues europeo ni en otros idiomas.
- Uso obligatorio de prompts asimetricos (`task: search result | query: ...` y `title: none | text: ...`); omitirlos degrada los resultados.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de Google (https://ai.google.dev/gemma/terms), que incluyen condiciones y restricciones de uso aceptable que deben revisarse antes de integrarlo en produccion.
- Riesgo de recuperacion incorrecta de pictogramas: con un R@1 de 0,546, casi la mitad de las consultas no colocan el pictograma correcto en primera posicion; en AAC conviene mostrar varios candidatos (R@5 = 0,786) o aplicar reranking.
- No se han publicado datos sobre sesgos, longitud de contexto maxima ni comportamiento con consultas largas o fuera de distribucion.
- Los resultados de benchmarks corresponden al modelo base en fp16; las cuantizaciones Q4_K_M y Q6_K introducen pequenas perdidas de fidelidad (coseno 0,9926 y 0,9991 frente a fp16).

## Enlaces

- Repositorio GGUF: https://huggingface.co/Papuguinho/aac-pictogram-retriever-ptbr-GGUF
- Modelo base (sentence-transformers): https://huggingface.co/tardellirs/aac-pictogram-retriever-ptbr
- Modelo base de embeddings pt-BR: https://huggingface.co/tardellirs/colibri-embed-ptbr
- Modelo MoE para etiquetas de tableros: https://huggingface.co/Papuguinho/aac-board-generator-moe-636m-ptbr
- Benchmark de evaluacion: https://huggingface.co/datasets/tardellirs/aac-pictogram-retrieval-ptbr
- Datos de entrenamiento: https://huggingface.co/datasets/tardellirs/aac-pictogram-retrieval-ptbr-training
- Aplicacion Papuguinho: https://www.papuguinho.com
- Terminos de licencia Gemma: https://ai.google.dev/gemma/terms

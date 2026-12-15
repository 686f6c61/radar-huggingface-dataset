# quarkloop/embeddinggemma-2-text

## Resumen

EmbeddingGemma 2 es un modelo de embeddings multimodal de codigo abierto desarrollado por Google DeepMind que proyecta texto (incluido codigo), imagenes, video y audio en un unico espacio vectorial compartido de 768 dimensiones. Con 740M de parametros totales, combina un backbone de texto de 270M con encoders modulares de vision (170M) y audio (300M) que pueden cargarse de forma selectiva segun la modalidad necesaria.

El modelo esta disenado para ejecutarse en hardware de consumo como moviles y portatiles, ofreciendo representaciones semanticas de baja latencia para aplicaciones on-device como busqueda, RAG, clasificacion y clustering. Soporta mas de 100 idiomas, una ventana de contexto de 8.192 tokens y Matryoshka Representation Learning (MRL) con truncamiento nativo a 128d, 256d y 512d.

La ficha corresponde a la variante `quarkloop/embeddinggemma-2-text`, un repositorio derivado de 0,6 GB alojado en Hugging Face bajo licencia Apache 2.0, con pipeline de `feature-extraction` y libreria `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion GQA/MQA, ventana deslizante y FFN con GELU; backbone de texto + encoders multimodales |
| Parametros totales | 740M (backbone 130M + embedder 140M + vision 170M + audio 300M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (ventana deslizante de 1.024 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Multilingue (100+ idiomas segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio de 0,6 GB en Hugging Face, libreria `transformers`) |

## Arquitectura y entrenamiento

EmbeddingGemma 2 emplea una arquitectura transformer con 24 capas, dimension de modelo de 512, dimension oculta de 2.048, 4 cabezas de atencion y 2/1 cabezas KV (local/global) con proporcion local:global de 5:1, atencion GQA/MQA, activacion GELU en FFN con compuertas, pooling por media y una capa de proyeccion de 512 a 768 dimensiones. El vocabulario es de 262.144 tokens. La ventana deslizante es de 1.024 tokens sobre un contexto total de 8.192.

La innovacion principal es la multimodalidad nativa: un unico espacio de embedding de 768 dimensiones para texto, imagen, video y audio, con encoders de modalidad cargables de forma selectiva. Incorpora Matryoshka Representation Learning (MRL) para truncar embeddings a 128d, 256d, 512d y 768d con re-normalizacion, y representaciones guiadas por tarea mediante prefijos de instruccion en texto. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de embeddings de texto, codigo, imagenes, video y audio en un espacio vectorial unificado de 768 dimensiones.
- Similitud semantica y recuperacion de informacion multilingue (100+ idiomas).
- Representaciones guiadas por tarea mediante prefijos de instruccion (busqueda, clasificacion, clustering, similitud semantica).
- Truncamiento MRL nativo a 128d, 256d y 512d con re-normalizacion.
- Procesamiento de minutos de audio o video dentro de la ventana de 8.192 tokens.
- Carga selectiva de encoders de vision y audio para ajustar el consumo de recursos.
- No se menciona soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Busqueda semantica on-device: el modelo cabe en moviles y portatiles y genera embeddings de 768d (o truncados a 256d) para indexar y recuperar documentos localmente sin enviar datos a la nube.
- RAG multimodal: permite recuperar fragmentos de texto, imagenes, video y audio en un mismo espacio vectorial, simplificando pipelines de generacion aumentada con multiples fuentes.
- Clasificacion de contenido: usa prefijos de instruccion para optimizar embeddings de clasificacion y agrupar documentos, correos o tickets por categoria con baja latencia.
- Busqueda de codigo: el modelo mejora un ~14% en tareas de codigo frente a su predecesor (MTEB code v1: 78,68 frente a 68,76), lo que lo hace adecuado para indexar repositorios y recuperar fragmentos relevantes.
- Deduplicacion y clustering de datos: el truncamiento MRL a 256d reduce el coste de almacenamiento hasta 3x con impacto minimo en calidad (MTEB multilingue v2: 60,41 frente a 61,36 en 768d), util para agrupar grandes volumenes de documentos.
- Recuperacion de audio y video: con 8.192 tokens de contexto puede procesar minutos de audio o video para tareas de busqueda y recuperacion (MSEB Retrieval: 69,54 MRR@10; MMEB v2 Video: 50,67 Hit@1).
- Sistemas de recomendacion por similitud: embeddings normalizados de 256d o 512d permiten calcular similitudes coseno eficientes sobre catalogos grandes.
- Moderacion y analisis de contenido multimodal: clasificacion de imagenes, audio y texto en un unico pipeline con un solo modelo.

## Benchmarks y rendimiento

Resultados publicados en la model card con checkpoint de precision completa (768d):

| Modalidad | Benchmark | Metrica | EmbeddingGemma 2 | EmbeddingGemma 1 |
|---|---|---|---|---|
| Texto | MTEB (multilingue, v2) | Mean(Task) | 61,36 | 61,15 |
| Texto | MTEB (code, v1) | Mean(Task), NDCG@10 | 78,68 | 68,76 |
| Imagen | MIEB (lite) | Mean(TaskType) | 64,64 | - |
| Imagen | MMEB v2 - Image | Mean(Task), Hit@1 | 57,28 | - |
| Imagen | MMEB v2 - VisDoc | Mean(Task), NDCG@5 | 67,84 | - |
| Video | MMEB v2 - Video | Mean(Task), Hit@1 | 50,67 | - |
| Audio | MSEB (Retrieval) | Mean(Task), MRR@10 | 69,54 | - |
| Audio | MAEB | Mean(Task) | 49,39 | - |

Resultados con truncamiento vectorial (MRL):

| Dimension | Ratio compresion | MTEB multilingue v2 | MTEB eng v2 | MTEB code v1 | MIEB lite | MMEB v2 Overall | MSEB Retrieval | MAEB |
|---|---|---|---|---|---|---|---|---|
| 768d | 1:1 | 61,36 | 68,46 | 78,68 | 64,64 | 59,01 | 69,54 | 49,39 |
| 512d | 1:1,5 | 61,17 | 68,41 | 77,24 | 64,32 | 58,38 | 69,18 | 49,21 |
| 256d | 1:3 | 60,41 | 67,78 | 76,18 | 63,13 | 56,24 | 66,76 | 48,91 |
| 128d | 1:6 | 57,89 | 65,68 | 71,41 | 59,06 | 45,65 | 56,71 | 46,92 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,6 GB, por lo que el checkpoint completo en fp16/bf16 requiere aproximadamente 1,5 GB de VRAM. Con cuantizacion a 8 bits o 4 bits (no documentada en la ficha) seria inferior.
- GPU recomendadas: el modelo esta disenado para hardware de consumo (moviles y portatiles). Cualquier GPU con al menos 2 GB de VRAM puede cargar el checkpoint completo; no requiere A100 ni H100.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: `transformers` y `sentence-transformers` (segun la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo indica "baja latencia" para aplicaciones on-device.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Multimodal | Licencia | MTEB multilingue v2 |
|---|---|---|---|---|---|---|
| EmbeddingGemma 2 | 740M | 8.192 | 768 (MRL 128-768) | Si (texto, imagen, video, audio) | Apache 2.0 | 61,36 |
| EmbeddingGemma 1 | No disponible | No disponible | No disponible | No (solo texto) | Apache 2.0 | 61,15 |
| Alternativas texto de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa disponible en la informacion proporcionada es frente a EmbeddingGemma 1: mejora de 0,21 puntos en MTEB multilingue v2 y de 9,92 puntos en MTEB code v1 (78,68 frente a 68,76). No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al entrenarse con datos multilingues de 100+ idiomas, es esperable un rendimiento desigual entre idiomas.
- Riesgo de alucinacion: al ser un modelo de embeddings y no generativo, no alucina texto; sin embargo, la calidad de la recuperacion depende de la representacion y puede degradarse en dominios muy especializados.
- Limitaciones de contexto: ventana de 8.192 tokens con ventana deslizante de 1.024; entradas mas largas deben fragmentarse.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones adicionales conocidas.
- Caveats para produccion: el truncamiento a 128d degrada notablemente el rendimiento multimodal (MMEB v2 Overall cae de 59,01 a 45,65) y solo se recomienda para cargas de texto; el truncamiento a 256d mantiene calidad con impacto minimo. La model card indica que la evaluacion se realizo con checkpoint de precision completa, por lo que el rendimiento con cuantizacion no esta verificado.
- El repositorio `quarkloop/embeddinggemma-2-text` tiene 0 descargas y 0 likes, y fue creado el 14 de diciembre de 2026; es un derivado de terceros y no el repositorio oficial de Google DeepMind, por lo que conviene verificar la integridad de los pesos antes de usarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/quarkloop/embeddinggemma-2-text
- Repositorio oficial en Hugging Face: https://huggingface.co/google/embeddinggemma-2
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/embeddinggemma-2
- Documentacion: https://ai.google.dev/gemma/docs/embeddinggemma
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de modelos Gemma: https://deepmind.google/models/gemma/
- Banner del modelo: https://ai.google.dev/gemma/images/embeddinggemma2_banner.png

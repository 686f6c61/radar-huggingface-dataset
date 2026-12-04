# reapersmiles/embeddinggemma-2

## Resumen

EmbeddingGemma 2 es un modelo de embeddings multimodal desarrollado por Google DeepMind que proyecta texto (incluido codigo), imagenes, video y audio —y combinaciones de estas modalidades— en un unico espacio vectorial compartido de 768 dimensiones. Con 740 millones de parametros totales, combina un backbone de texto de 270 millones (130M de transformer mas 140M de embedder) con encoders modulares de vision (170M) y audio (300M) que pueden cargarse de forma selectiva segun la necesidad.

El modelo esta disenado para ejecutarse en hardware de consumo, como moviles y portatiles, ofreciendo representaciones semanticas de baja latencia para busqueda, generacion aumentada por recuperacion (RAG), clasificacion y agrupamiento. Soporta mas de 100 idiomas y presenta una mejora de aproximadamente el 14% en tareas de codigo respecto a su predecesor, EmbeddingGemma 1.

Esta republicacion en el repositorio `reapersmiles/embeddinggemma-2` bajo licencia Apache 2.0 facilita su integracion en pipelines de `transformers` y `sentence-transformers`. Incorpora Matryoshka Representation Learning (MRL), que permite truncar los embeddings a 128, 256 o 512 dimensiones con una perdida de calidad minima, reduciendo hasta 6 veces el coste de almacenamiento vectorial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion GQA/MQA, ventana deslizante y encoders multimodales |
| Parametros totales | 740M (744.371.512 segun safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Multilingue (100+ idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo emplea un backbone transformer de 24 capas con dimension de modelo 512, dimension oculta 2048 y un vocabulario de 262.144 tokens. La atencion combina GQA y MQA con 4 cabezas y 2/1 cabezas KV (local/global), una ventana deslizante de 1024 tokens y una proporcion local:global de 5:1. La activacion es una FFN con compuerta y GELU, el pooling es de media y existe una capa de proyeccion de 512 a 768 dimensiones. Los encoders de vision (170M) y audio (300M) son modulares y opcionales.

El modelo se construye sobre los avances arquitectonicos de Gemma 4. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. Destaca el uso de representaciones guiadas por tarea mediante prefijos de instruccion de texto ligeros, que optimizan los embeddings para busqueda, clasificacion, agrupamiento o similitud semantica, y el soporte nativo de MRL para truncamiento dimensional.

## Capacidades

- Generacion de embeddings multimodales nativos para texto, imagenes, video y audio en un unico espacio de 768 dimensiones.
- Procesamiento de texto y codigo con soporte para mas de 100 idiomas.
- Extraccion de caracteristicas de imagen, audio y video mediante encoders dedicados.
- Representaciones guiadas por tarea mediante prefijos de instruccion.
- Truncamiento MRL a 128, 256 y 512 dimensiones con re-normalizacion.
- Similitud semantica y busqueda por similitud entre modalidades.
- Procesamiento de minutos de audio o video gracias a la ventana de contexto de 8K tokens.
- Compatibilidad con `sentence-transformers` y `transformers`.

## Casos de uso

- Busqueda semantica multilingue: el modelo genera embeddings de consultas y documentos en mas de 100 idiomas, permitiendo recuperacion cross-lingue en un unico espacio vectorial de 768 dimensiones.
- RAG en dispositivos: con 740M de parametros y encoders cargables selectivamente, puede ejecutarse en portatiles y moviles para recuperar contexto relevante en asistentes locales con baja latencia.
- Busqueda multimodal de productos: indexar imagenes de catalogo y descripciones textuales en el mismo espacio permite consultas por imagen o por texto indistintamente.
- Recuperacion de video y audio: la ventana de 8K tokens permite procesar minutos de contenido audiovisual para tareas de recuperacion y clasificacion, util en archivado de medios.
- Clasificacion y agrupamiento de documentos: los prefijos de instruccion permiten adaptar los embeddings a tareas de clustering o clasificacion sin reentrenamiento.
- Indexacion de codigo: con una mejora del 14% en tareas de codigo respecto a su predecesor, es adecuado para busqueda semantica en repositorios y asistentes de desarrollo.
- Deduplicacion y similitud a escala: el truncamiento MRL a 256d reduce el almacenamiento 3 veces con impacto minimo, adecuado para grandes corpus.

## Benchmarks y rendimiento

Resultados a 768 dimensiones con checkpoint de precision completa:

| Modalidad | Benchmark | Metrica | EmbeddingGemma 2 | EmbeddingGemma 1 |
|---|---|---|---|---|
| Texto | MTEB (multilingual, v2) | Mean(Task) | 61,36 | 61,15 |
| Texto | MTEB (code, v1) | NDCG@10 | 78,68 | 68,76 |
| Imagen | MIEB (lite) | Mean(TaskType) | 65,67 | No disponible |
| Imagen | MMEB v2 (Image) | Hit@1 | 57,28 | No disponible |
| Imagen | MMEB v2 (VisDoc) | NDCG@5 | 67,84 | No disponible |
| Video | MMEB v2 (Video) | Hit@1 | 50,67 | No disponible |
| Audio | MSEB (Retrieval) | MRR@10 | 69,54 | No disponible |
| Audio | MAEB | Mean(Task) | 49,87 | No disponible |

Resultados con truncamiento vectorial (MRL):

| Dimension | Compresion | MTEB multi v2 | MTEB eng v2 | MTEB code v1 | MIEB lite | MMEB v2 | MSEB | MAEB |
|---|---|---|---|---|---|---|---|---|
| 768d | 1:1 | 61,36 | 68,46 | 78,68 | 65,67 | 59,01 | 69,54 | 49,87 |
| 512d | 1:1,5 | 61,17 | 68,41 | 77,24 | 65,34 | 58,38 | 69,18 | 49,76 |
| 256d | 1:3 | 60,41 | 67,78 | 76,18 | 64,16 | 56,24 | 66,76 | 49,13 |
| 128d | 1:6 | 57,89 | 65,68 | 71,41 | 59,97 | 45,65 | 56,71 | 47,28 |

## Requisitos de hardware

- VRAM estimada: el repo ocupa 1,5 GB en safetensors; en FP16 requiere aproximadamente 1,5 GB, y en cuantizacion de 8 bits alrededor de 0,8 GB, aunque los tipos de cuantizacion no se detallan en la informacion disponible.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) puede ejecutar el modelo; para cargas de alto throughput se recomiendan A100 o H100.
- Cabe en GPU consumer: si, incluidas GPU de gama media con 8 GB de VRAM o menos; el diseno esta orientado a moviles y portatiles.
- Opciones de despliegue: `transformers`, `sentence-transformers`, y potencialmente `llama.cpp` u `Ollama` si se generan pesos GGUF (no confirmado en la informacion disponible).
- Latencia y throughput: no se han publicado cifras concretas de latencia o throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | MTEB multi v2 |
|---|---|---|---|---|---|
| EmbeddingGemma 2 | 740M | 8.192 | Texto, imagen, video, audio | Apache 2.0 | 61,36 |
| EmbeddingGemma 1 | No disponible | No disponible | Texto | Apache 2.0 | 61,15 |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada solo permite comparar con EmbeddingGemma 1, su predecesor directo, sobre el que mejora en tareas de codigo (78,68 frente a 68,76 en NDCG@10) y mantiene resultados similares en MTEB multilingue.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; como modelo multilingue, puede heredar sesgos de los datos de entrenamiento, no detallados.
- Riesgo de alucinacion: al ser un modelo de embeddings y no generativo, el riesgo se limita a representaciones erroneas o recuperaciones irrelevantes, no a texto inventado.
- El truncamiento a 128 dimensiones degrada notablemente el rendimiento multimodal (MMEB v2 cae a 45,65); se recomienda 128d solo para cargas de texto.
- El contexto esta limitado a 8.192 tokens y la ventana deslizante a 1024 tokens, lo que puede afectar a documentos muy largos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos de la licencia Gemma 4 enlazada en la model card original.
- Los encoders de vision y audio son opcionales y deben cargarse explicitamente; su omision limita las capacidades multimodales.
- No se dispone de informacion sobre cuantizaciones oficiales ni sobre latencia en produccion.

## Enlaces

- Hugging Face (republicacion): https://huggingface.co/reapersmiles/embeddinggemma-2
- Hugging Face (original): https://huggingface.co/google/embeddinggemma-2
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/embeddinggemma-2
- Documentacion: https://ai.google.dev/gemma/docs/embeddinggemma
- Informe tecnico (arXiv): https://arxiv.org/abs/2610.37364
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license

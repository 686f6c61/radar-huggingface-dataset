# quarkloophq/embeddinggemma-2-text

## Resumen

EmbeddingGemma 2 es un modelo de embeddings multimodal de código abierto desarrollado por Google DeepMind. Su función principal es proyectar entradas de texto (incluido código), imágenes, vídeo y audio, así como combinaciones de estas modalidades, en un único espacio vectorial unificado de 768 dimensiones. Con 740 millones de parámetros totales, combina un backbone de texto de 270 millones con codificadores modulares de visión (170 M) y audio (300 M) que pueden cargarse de forma selectiva según la necesidad.

El modelo está diseñado para ejecutarse en hardware de consumo, como portátiles y dispositivos móviles, ofreciendo representaciones semánticas de baja latencia para aplicaciones en el dispositivo: búsqueda, generación aumentada por recuperación (RAG), clasificación y clustering. Hereda las mejoras arquitectónicas de Gemma 4 e incorpora Matryoshka Representation Learning (MRL), que permite truncar los embeddings a 128, 256 o 512 dimensiones con una reducción de hasta 6 veces en el coste de almacenamiento vectorial.

Su relevancia actual radica en que unifica cuatro modalidades en un solo espacio de embeddings con una ventana de contexto de 8.192 tokens, soporta más de 100 idiomas y mejora un 14 % las tareas de código respecto a su predecesor, todo bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención GQA/MQA, ventana deslizante local de 1024 tokens y proporción local:global 5:1; backbone de texto + embedder + codificadores multimodales |
| Parámetros totales | 740 M (backbone de texto 130 M, embedder 140 M, codificador de visión 170 M, codificador de audio 300 M) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Multilingüe (más de 100 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (tamaño del repositorio: 0,6 GB) |

## Arquitectura y entrenamiento

EmbeddingGemma 2 es un transformer de 24 capas con dimensión de modelo de 512, dimensión oculta de 2048, 4 cabezas de atención y 2/1 cabezas KV (local/global), vocabulario de 262.144 tokens y activación Gated FFN con GELU. La atención usa GQA/MQA con una ventana deslizante local de 1024 tokens y una proporción local:global de 5:1. El pooling es de tipo mean pooling y la capa de proyección transforma de 512 a 768 dimensiones. La salida nativa es de 768 dimensiones, con truncamiento MRL soportado a 128, 256 y 512 dimensiones.

El modelo se compone de un backbone de texto de 130 M de parámetros más un embedder de 140 M, a los que se añaden codificadores modulares de visión (170 M) y audio (300 M) que el desarrollador puede cargar selectivamente. Incorpora representaciones guiadas por tarea mediante prefijos de instrucción de texto ligeros, que optimizan los embeddings para búsqueda, clasificación, clustering o similitud semántica. Los detalles sobre el número de tokens de entrenamiento, la composición del dataset y el uso de RLHF o DPO no están disponibles en la información proporcionada.

## Capacidades

- Generación de embeddings multimodales: texto (incluido código), imágenes, vídeo y audio, y combinaciones de estas modalidades en un espacio vectorial compartido de 768 dimensiones.
- Búsqueda semántica y similitud de frases (pipeline `feature-extraction` y `sentence-similarity`).
- Recuperación aumentada por generación (RAG) y clasificación.
- Clustering de documentos y entradas multimodales.
- Soporte multilingüe en más de 100 idiomas.
- Representaciones guiadas por tarea mediante prefijos de instrucción de texto.
- Truncamiento de embeddings con MRL a 128, 256 y 512 dimensiones.
- Procesamiento de minutos de audio o vídeo gracias a la ventana de contexto de 8.192 tokens.
- Extracción de características de imagen, audio y vídeo (tags `image-feature-extraction`, `audio-feature-extraction`, `video-feature-extraction`).
- Compatibilidad con endpoints y con la librería `sentence-transformers` y `transformers`.
- No se menciona soporte de tool calling, function calling ni agentes multi-paso; el modelo es de extracción de características, no de generación de texto.

## Casos de uso

- Búsqueda semántica en el dispositivo: el modelo genera embeddings de consultas y documentos en un espacio de 768 dimensiones con ventana de 8.192 tokens, lo que permite indexar y recuperar pasajes largos en portátiles o móviles sin depender de la nube.
- RAG multimodal: al unificar texto, imagen, vídeo y audio en un mismo espacio vectorial, se pueden recuperar fragmentos relevantes de cualquier modalidad para alimentar a un modelo generador, reduciendo la necesidad de pipelines separados por modalidad.
- Clasificación y clustering de documentos multilingües: los prefijos de instrucción permiten adaptar los embeddings a tareas de clasificación o agrupación en más de 100 idiomas sin reentrenar el modelo.
- Búsqueda de código: con una mejora del 14 % en tareas de código respecto a EmbeddingGemma 1 (MTEB code v1: 78,68 frente a 68,76), es adecuado para indexar repositorios y recuperar fragmentos de código por similitud semántica.
- Recuperación de documentos visuales: con MMEB v2 VisDoc (NDCG@5 de 67,84) y MIEB lite (64,64), el modelo sirve para buscar dentro de capturas de pantalla, PDF escaneados o diapositivas.
- Búsqueda en archivos de audio y vídeo: con MSEB Retrieval (MRR@10 de 69,54) y MMEB v2 Video (Hit@1 de 50,67), permite indexar grabaciones y localizar segmentos por contenido semántico.
- Reducción de costes de almacenamiento vectorial: gracias a MRL, se pueden truncar los embeddings a 256 dimensiones (ratio de compresión 1:3) con una caída mínima de calidad (MTEB multilingüe v2: 60,41 frente a 61,36), lo que abarata bases de datos vectoriales a gran escala.

## Benchmarks y rendimiento

Resultados del checkpoint a precisión completa (768 dimensiones):

| Modalidad | Benchmark | Métrica | EmbeddingGemma 2 | EmbeddingGemma 1 |
|---|---|---|---|---|
| Texto | MTEB (multilingüe, v2) | Mean(Task), Multiple | 61,36 | 61,15 |
| Texto | MTEB (code, v1) | Mean(Task), NDCG@10 | 78,68 | 68,76 |
| Imagen | MIEB (lite) | Mean(TaskType), Multiple | 64,64 | No disponible |
| Imagen | MMEB v2 (Image) | Mean(Task), Hit@1 | 57,28 | No disponible |
| Imagen | MMEB v2 (VisDoc) | Mean(Task), NDCG@5 | 67,84 | No disponible |
| Vídeo | MMEB v2 (Video) | Mean(Task), Hit@1 | 50,67 | No disponible |
| Audio | MSEB (Retrieval) | Mean(Task), MRR@10 | 69,54 | No disponible |
| Audio | MAEB (Hugging Face) | Mean(Task), Multiple | 49,39 | No disponible |

Resultados con truncamiento de vectores (MRL):

| Dimensión | Ratio de compresión | MTEB multilingüe v2 | MTEB eng v2 | MTEB code v1 | MIEB lite | MMEB v2 Overall | MSEB Retrieval | MAEB |
|---|---|---|---|---|---|---|---|---|
| 768d (completo) | 1:1 | 61,36 | 68,46 | 78,68 | 64,64 | 59,01 | 69,54 | 49,39 |
| 512d | 1:1,5 | 61,17 | 68,41 | 77,24 | 64,32 | 58,38 | 69,18 | 49,21 |
| 256d | 1:3 | 60,41 | 67,78 | 76,18 | 63,13 | 56,24 | 66,76 | 48,91 |
| 128d | 1:6 | 57,89 | 65,68 | 71,41 | 59,06 | 45,65 | 56,71 | 46,92 |

## Requisitos de hardware

- Tamaño del repositorio: 0,6 GB, lo que sugiere que el modelo completo en precisión nativa ocupa aproximadamente esa cifra; la VRAM estimada para inferencia estaría en torno a 1-2 GB según cuantización, aunque no se han publicado cifras oficiales de VRAM.
- Diseñado explícitamente para hardware de consumo: dispositivos móviles y portátiles, con representaciones de baja latencia para aplicaciones en el dispositivo.
- El backbone de texto (270 M) puede cargarse sin los codificadores de visión y audio, reduciendo el consumo de memoria cuando solo se necesita texto.
- GPU recomendadas: no disponible. Por tamaño, cabe en GPUs de consumo como RTX 4090, así como en Apple Silicon y otros aceleradores de portátil.
- Opciones de despliegue: `sentence-transformers`, `transformers` y endpoints compatibles. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmbeddingGemma 2 | 740 M (270 M texto + 170 M visión + 300 M audio) | 8.192 tokens | Texto, imagen, vídeo, audio | Apache 2.0 | Hugging Face (`google/embeddinggemma-2`) |
| EmbeddingGemma 1 | No disponible | No disponible | Texto | No disponible | Hugging Face (`google/embeddinggemma-2` como referencia) |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación con datos en la información proporcionada es frente a EmbeddingGemma 1: EmbeddingGemma 2 mejora MTEB multilingüe v2 de 61,15 a 61,36 y MTEB code v1 de 68,76 a 78,68, además de añadir visión, vídeo y audio, que el predecesor no cubría. No se han proporcionado datos de otros modelos comparables.

## Limitaciones y advertencias

- Es un modelo de extracción de características (embeddings), no de generación de texto; no debe usarse para tareas generativas.
- El truncamiento a 128 dimensiones degrada notablemente el rendimiento multimodal (MMEB v2 Overall cae de 59,01 a 45,65); según la model card, 128d está pensado solo para cargas de trabajo de texto.
- Los benchmarks de visión, vídeo y audio son inferiores a los de texto (por ejemplo, MMEB v2 Video Hit@1 de 50,67 frente a MTEB multilingüe de 61,36), por lo que la calidad en modalidades no textuales es más limitada.
- No se dispone de información sobre sesgos conocidos ni sobre riesgos específicos de alucinación en la documentación proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos de la licencia de Gemma 4 enlazada en la model card, ya que el modelo se construye sobre esa arquitectura.
- El repositorio analizado es `quarkloophq/embeddinggemma-2-text` (42 descargas, 0 likes), una réplica de terceros del modelo original de Google DeepMind; para producción se recomienda usar el repositorio oficial `google/embeddinggemma-2`.
- Los datos de cuantización, formato de pesos y requisitos exactos de VRAM no están disponibles, lo que dificulta planificar el despliegue sin pruebas adicionales.

## Enlaces

- Hugging Face (repositorio analizado): https://huggingface.co/quarkloophq/embeddinggemma-2-text
- Hugging Face (repositorio oficial): https://huggingface.co/google/embeddinggemma-2
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/embeddinggemma-2
- Documentación: https://ai.google.dev/gemma/docs/embeddinggemma
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Google DeepMind Gemma: https://deepmind.google/models/gemma/

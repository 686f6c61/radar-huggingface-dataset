# Sherlock-Comms/embeddinggemma-2

## Resumen

EmbeddingGemma 2 es un modelo de embeddings multimodal desarrollado por Google DeepMind que proyecta texto (incluido codigo), imagenes, video y audio en un unico espacio vectorial compartido de 768 dimensiones. Con 740 millones de parametros totales, combina un backbone de texto de 270M (130M de transformer mas 140M de embedder) con encoders modulares y cargables de forma selectiva: vision (170M) y audio (300M). Esta disenado para ejecutarse en hardware de consumo como moviles y portatiles, ofreciendo representaciones semanticas de baja latencia para busqueda, RAG, clasificacion y clustering en dispositivo.

El modelo se presenta como una copia sin modificar de `google/embeddinggemma-2` (Apache 2.0), publicada por el usuario Sherlock-Comms para preservar la reproducibilidad de unos indices de Wikipedia de noviembre de 2026 generados con exactamente este embedder. Es relevante ahora porque unifica cuatro modalidades en un mismo espacio de 768 dimensiones con una ventana de contexto de 8.192 tokens y soporte nativo de Matryoshka Representation Learning (MRL) en dimensiones de 128, 256, 512 y 768, lo que permite reducir hasta 6 veces el coste de almacenamiento vectorial.

La arquitectura se apoya en las mejoras de Gemma 4, con 24 capas, atencion GQA/MQA, ventana deslizante de 1.024 tokens y un ratio local:global de 5:1. Su licencia Apache 2.0 y su tamano contenido lo posicionan como una alternativa ligera frente a embedders de mayor tamano para pipelines de recuperacion multilingue y multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), 24 capas, atencion GQA/MQA, ventana deslizante 1.024 tokens, ratio local:global 5:1 |
| Parametros totales | 740M (744.371.512 segun safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | 8-bit (referenciada en los indices), float16 (desaconsejada para texto), bfloat16 recomendada; MRL a 128d, 256d, 512d y 768d |
| Idiomas soportados | Multilingue, mas de 100 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Desglose de parametros: backbone 130M, embedder 140M, encoder de vision 170M, encoder de audio 300M. Dimension del modelo 512, dimension oculta 2.048, vocabulario de 262.144 tokens, 4 cabezas, 2/1 KV-heads (local/global), activacion Gated FFN con GELU, pooling por media y capa de proyeccion 512 a 768. Dimension de salida nativa 768.

## Arquitectura y entrenamiento

EmbeddingGemma 2 es un transformer de 24 capas con atencion de grupo de consultas (GQA) y atencion multi-consulta (MQA), combinando atencion local con ventana deslizante de 1.024 tokens y atencion global en proporcion 5:1. El backbone de texto de 130M se acompana de un embedder de 140M y de encoders multimodales cargables de forma independiente: 170M para vision y 300M para audio. La salida se obtiene mediante mean pooling seguido de una proyeccion lineal de 512 a 768 dimensiones, lo que produce un unico espacio vectorial compartido para las cuatro modalidades.

El modelo incorpora Matryoshka Representation Learning (MRL), que permite truncar los embeddings a 128, 256, 512 o 768 dimensiones con impacto minimo en la calidad, y representaciones dirigidas por tarea mediante prefijos de instruccion ligeros (busqueda, clasificacion, clustering, similitud semantica). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada. La model card remite al informe tecnico en arXiv (2610.37364) para los detalles de entrenamiento.

## Capacidades

- Generacion de embeddings de texto, incluido codigo, con una mejora de aproximadamente el 14% en tareas de codigo respecto a su predecesor.
- Embeddings de imagenes y extraccion de caracteristicas visuales.
- Embeddings de video, con capacidad de procesar minutos de video dentro de la ventana de contexto.
- Embeddings de audio y extraccion de caracteristicas de audio.
- Combinacion de modalidades en un mismo espacio vectorial de 768 dimensiones.
- Soporte multilingue de mas de 100 idiomas.
- Representaciones dirigidas por tarea mediante prefijos de instruccion (por ejemplo, `prompt_name="SearchQuery"` para consultas de busqueda).
- Truncamiento MRL nativo a 128d, 256d, 512d y 768d.
- Carga selectiva de modalidades: es posible cargar solo texto, solo texto mas vision, etc.
- No se menciona soporte de tool calling, function calling ni razonamiento agente multi-paso; es un modelo de embeddings, no generativo.

## Casos de uso

- Busqueda semantica multilingue: el modelo genera embeddings de consultas y documentos en mas de 100 idiomas dentro de un mismo espacio, lo que permite recuperar documentos relevantes independientemente del idioma de la consulta. Los indices de Wikipedia referenciados alcanzan un 83,2% de acierto en top-10 sobre NQ.
- RAG en dispositivo: con 270M parametros para texto y cuantizacion de 8 bits, puede ejecutarse en moviles y portatiles para indexar y recuperar fragmentos de conocimiento local sin conexion.
- Clasificacion y clustering de documentos: los prefijos de instruccion permiten optimizar los embeddings para tareas de clasificacion y agrupamiento, reduciendo la necesidad de fine-tuning.
- Busqueda visual y de documentos escaneados: el encoder de vision de 170M permite indexar imagenes y documentos visuales (MMEB v2 VisDoc con NDCG@5 de 67,84).
- Recuperacion sobre video: con contexto de 8.192 tokens puede procesar minutos de video y generar embeddings para busqueda dentro de archivos audiovisuales (MMEB v2 Video con Hit@1 de 50,67).
- Busqueda en archivos de audio: el encoder de audio de 300M permite indexar y recuperar contenido hablado o sonoro.
- Deduplicacion y similitud semantica a gran escala: el truncamiento MRL a 128d reduce hasta 6 veces el almacenamiento vectorial manteniendo calidad, adecuado para corpus masivos.
- Reproducibilidad de indices: esta copia concreta permite reutilizar los indices de Wikipedia de 2026-11-01 con el embedder exacto que los genero.

## Benchmarks y rendimiento

Resultados de la model card (checkpoint de precision completa, 768d):

| Modalidad | Benchmark | Metrica | EmbeddingGemma 2 | EmbeddingGemma 1 |
|---|---|---|---|---|
| Texto | MTEB multilingual v2 | Mean(Task) | 61,36 | 61,15 |
| Texto | MTEB code v1 | Mean(Task), NDCG@10 | 78,68 | 68,76 |
| Imagen | MIEB lite | Mean(TaskType) | 65,67 | no disponible |
| Imagen | MMEB v2 - Image | Mean(Task), Hit@1 | 57,28 | no disponible |
| Imagen | MMEB v2 - VisDoc | Mean(Task), NDCG@5 | 67,84 | no disponible |
| Video | MMEB v2 - Video | Mean(Task), Hit@1 | 50,67 | no disponible |
| Audio | MMEB v2 - Audio | Mean(Task) | no disponible (dato truncado en la model card) | no disponible |

Verificacion de recuperacion sobre indices de Wikipedia (1.000 preguntas, proporcion con la respuesta en los primeros resultados):

| Indice | NQ top-10 | NQ top-50 | SimpleQA top-10 | SimpleQA top-50 |
|---|---|---|---|---|
| EmbeddingGemma 2, float16 768d | 83,2% | 89,4% | 64,4% | 71,4% |
| EmbeddingGemma 2, 8-bit 768d | 83,0% | 88,8% | 64,4% | 71,4% |
| EmbeddingGemma 2, 8-bit 512d | 83,2% | 89,0% | 65,2% | 71,2% |
| EmbeddingGemma 2, 8-bit 256d | 83,0% | 88,2% | 65,6% | 71,4% |
| Metodo anterior (Qwen3-Embedding-4B, julio 2026) | 78,2% | 85,6% | 51,6% | 61,8% |

## Requisitos de hardware

- VRAM estimada: el modelo completo en bfloat16 ocupa aproximadamente 1,5 GB (tamano del repo); la carga solo de texto (271M) reduce el requisito a unos 0,5 GB en bfloat16.
- GPU recomendadas: cualquier GPU de consumo moderna es suficiente; una RTX 4090, RTX 3090 o incluso una GPU integrada de portatil pueden ejecutar la variante de texto. Para las cuatro modalidades simultaneas se recomienda al menos 4 GB de VRAM.
- Cabe en GPU de consumo: si, en todas las GPU de consumo actuales, y esta disenado para ejecutarse en moviles y portatiles.
- Opciones de despliegue: transformers, sentence-transformers, vLLM, llama.cpp y Ollama (segun los tags de la model card y el ecosistema habitual de embeddings; la model card solo documenta explicitamente sentence-transformers y transformers).
- Latencia y throughput: no se publican cifras concretas de latencia o throughput en la informacion disponible; la model card solo indica que ofrece representaciones de baja latencia para aplicaciones en dispositivo.
- Nota de carga: para uso solo de texto se recomienda `torch_dtype=torch.bfloat16` y desactivar los configs de vision y audio; no usar float16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmbeddingGemma 2 | 740M (270M texto) | 8.192 tokens | Texto, imagen, video, audio | Apache 2.0 | Hugging Face |
| EmbeddingGemma 1 | no disponible | no disponible | Texto | Apache 2.0 | Hugging Face |
| Qwen3-Embedding-4B | 4B | no disponible | Texto | no disponible en la informacion | Hugging Face |

Frente a EmbeddingGemma 1, la version 2 mejora MTEB multilingual v2 de 61,15 a 61,36 y MTEB code v1 de 68,76 a 78,68, ademas de anadir multimodalidad. Frente a Qwen3-Embedding-4B, en la verificacion de recuperacion sobre Wikipedia, EmbeddingGemma 2 supera al metodo anterior en NQ top-10 (83,2% frente a 78,2%) y en SimpleQA top-10 (64,4% frente a 51,6%), con un tamano mucho menor.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no produce texto, no soporta tool calling ni razonamiento agente.
- La model card no documenta sesgos conocidos ni evaluaciones de sesgo; se desconoce su comportamiento en dominios sensibles.
- Riesgo de alucinacion no aplica directamente al no generar texto, pero la calidad de recuperacion puede degradarse en dominios fuera de distribucion.
- No usar float16 para la carga de texto; la model card lo desaconseja explicitamente.
- El dato de benchmark de audio (MMEB v2 - Audio) aparece truncado en la model card; no esta disponible.
- El repositorio es una copia no oficial mantenida por un tercero (Sherlock-Comms), aunque el contenido es identico al original de Google; para produccion conviene usar el repositorio oficial `google/embeddinggemma-2`.
- La ventana de contexto de 8.192 tokens limita el tamano de los documentos o la duracion de audio/video procesables por embedding.
- No se detallan en la informacion disponible los datos de entrenamiento, la composicion del dataset ni el proceso de alineacion, lo que dificulta evaluar riesgos de sesgo.

## Enlaces

- Hugging Face (copia): https://huggingface.co/Sherlock-Comms/embeddinggemma-2
- Hugging Face (original): https://huggingface.co/google/embeddinggemma-2
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/embeddinggemma-2
- Documentacion: https://ai.google.dev/gemma/docs/embeddinggemma
- Informe tecnico (arXiv): https://arxiv.org/abs/2610.37364
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license
- Dataset de indices de Wikipedia: https://huggingface.co/datasets/Sherlock-Comms/wikipedia-en-2026-11-01-embeddinggemma-2-8bit

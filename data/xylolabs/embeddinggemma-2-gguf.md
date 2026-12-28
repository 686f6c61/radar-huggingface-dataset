# Xylolabs/embeddinggemma-2-GGUF

## Resumen

EmbeddingGemma 2 GGUF es la versión cuantizada en formato GGUF de EmbeddingGemma 2, un modelo de embeddings multimodal desarrollado por Google DeepMind. Xylolabs, el autor de esta conversión, publica los pesos ya cuantizados con imatrix, listos para ejecutarse en llama.cpp, junto con un proyector multimodal también cuantizado. El modelo mapea texto (incluido código), imágenes, vídeo y audio, o combinaciones de ellos, a un único espacio vectorial compartido de 768 dimensiones.

El modelo base tiene 740M de parámetros totales: un backbone de texto de 270M (130M de transformer más 140M de embedder) y encoders opcionales de visión (170M) y audio (300M). Está diseñado para ejecutarse en hardware de consumo, como móviles y portátiles, con una ventana de contexto de 8K tokens.

Esta versión es relevante porque ofrece pesos extremadamente ligeros (desde 152,9 MB en Q3_K_M hasta 309,9 MB en Q8_0) con una fidelidad coseno muy alta respecto al modelo en BF16, lo que permite desplegar búsqueda semántica, RAG, clasificación y clustering en dispositivos con recursos limitados sin sacrificar calidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con encoders multimodales (backbone de texto de 130M + embedder de 140M, encoder de visión de 170M y encoder de audio de 300M) |
| Parámetros totales | 740M en el modelo base; 271.002.648 parámetros en los metadatos del Hub para esta versión GGUF |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 8K tokens (ventana deslizante de 1024 tokens) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, Q3_K_M, más el proyector multimodal mmproj en Q8_0 (551,8 MB) |
| Idiomas soportados | 100+ idiomas (según la model card del modelo base); no disponibles en los metadatos del repo |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base combina un backbone de texto de 270M de parámetros (130M de transformer con 24 capas, dimensión de modelo 512 y dimensión oculta 2048, y 140M de embedder) con dos encoders opcionales que pueden cargarse de forma selectiva: uno de visión de 170M y otro de audio de 300M. La ventana deslizante del transformer es de 1024 tokens por capa, sobre una ventana de contexto efectiva de 8K tokens. El vocabulario es de 262.144 entradas.

Entre las innovaciones técnicas destacables se incluyen la multimodalidad nativa con un único espacio de 768 dimensiones compartido para texto, imagen, vídeo y audio; Matryoshka Representation Learning (MRL) con soporte nativo para embeddings truncados a 128d, 256d, 512d y 768d, lo que reduce hasta 6x el almacenamiento de vectores; y representaciones dirigidas por tarea mediante prefijos de instrucción en texto para optimizar los embeddings según la tarea (búsqueda, clasificación, clustering, similitud semántica).

Esta versión GGUF ha sido convertida y cuantizada con imatrix desde `google/embeddinggemma-2` (revisión `f9972ac22e`). El autor no detalla en la información disponible los datos de entrenamiento, el presupuesto de tokens ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de embeddings de texto, incluido código, en un espacio vectorial de 768 dimensiones.
- Codificación multimodal: texto, imágenes, vídeo y audio, y combinaciones de ellos, en el mismo espacio compartido.
- Soporte de Matryoshka Representation Learning con embeddings truncados a 128d, 256d, 512d y 768d.
- Multilingüismo: comprende 100+ idiomas según la model card del modelo base.
- Mejora de aproximadamente el 14% en tareas de código respecto a su predecesor.
- Representaciones dirigidas por tarea mediante prefijos de instrucción en texto.
- Procesamiento de varios minutos de audio o vídeo gracias a la ventana de 8K tokens.
- Compatible con endpoints (etiqueta `endpoints_compatible`) y con llama.cpp.

## Casos de uso

- Búsqueda semántica en dispositivo: integrar los embeddings truncados a 128d o 256d en un índice vectorial local para buscar en una biblioteca personal de documentos, con un tamaño en disco mínimo y sin conectividad.

- RAG en local para asistentes privados: usar la versión Q8_0 (309,9 MB) o Q4_K_M (194,8 MB) como encoder de recuperación junto con un LLM en llama.cpp, manteniendo toda la pipeline en el dispositivo.

- Clasificación y clustering de documentos: emplear prefijos de instrucción para tareas de clasificación o clustering y agrupar grandes colecciones sin GPU dedicada.

- Búsqueda multimodal: indexar imágenes y vídeo con el encoder de visión y consultar en lenguaje natural dentro del mismo espacio de 768d, habilitando búsqueda visual por texto en aplicaciones de galería o archivo.

- Recuperación en código: indexar repositorios y usar la mejora del 14% en tareas de código para búsqueda semántica de fragmentos de código en herramientas de desarrollo.

- Transcripción y recuperación sobre audio: procesar varios minutos de audio con el encoder de audio y recuperar segmentos por similitud semántica.

- Detección y agrupación en entornos con recursos limitados: en móviles o dispositivos embebidos, usar Q3_K_M (152,9 MB) o Q4_K_S (187,8 MB) para tareas de clustering y deduplicación con un impacto de calidad acotado.

## Benchmarks y rendimiento

Se midió en CPU con llama.cpp (`b13270`, `--embedding --pooling mean`) frente a BF16 sobre 230 pasajes de WikiText-2 y de un conjunto reservado.

| Cuantización | Archivo | Tamaño | Cosine media | Distancia coseno | NN Top-1 | Self-retrieval |
|---|---|---:|---:|---:|---:|---:|
| Q8_0 | `embeddinggemma-2-Q8_0.gguf` | 309,9 MB | 0,999814 | 0,000186 | 96,96% | 100,00% |
| Q6_K | `embeddinggemma-2-Q6_K.gguf` | 247,3 MB | 0,999426 | 0,000574 | 95,22% | 100,00% |
| Q5_K_M | `embeddinggemma-2-Q5_K_M.gguf` | 232,1 MB | 0,998504 | 0,001496 | 96,52% | 100,00% |
| Q4_K_M | `embeddinggemma-2-Q4_K_M.gguf` | 194,8 MB | 0,995452 | 0,004548 | 90,43% | 100,00% |
| Q4_K_S | `embeddinggemma-2-Q4_K_S.gguf` | 187,8 MB | 0,994493 | 0,005507 | 88,26% | 100,00% |
| Q3_K_M | `embeddinggemma-2-Q3_K_M.gguf` | 152,9 MB | 0,978704 | 0,021296 | 76,09% | 100,00% |

No se han publicado en la información disponible resultados de benchmarks estándar del modelo base (por ejemplo, MMLU, HumanEval o GSM8K); el autor enlaza a `BENCHMARKS.md` y `accuracy-by-size.csv` para la comparación completa.

## Requisitos de hardware

- La versión Q8_0 cabe en una GPU de 8 GB con un contexto de 32K tokens según la model card.
- Tamaños de archivo: entre 152,9 MB (Q3_K_M) y 309,9 MB (Q8_0) para el modelo de texto; el proyector multimodal Q8_0 suma 551,8 MB.
- Al ser un modelo de 740M de parámetros y menos de 1 GB en GGUF, cabe en cualquier GPU de consumo contemporánea (RTX 4090, RTX 3060, portátiles con GPU integrada e incluso CPU).
- Despliegue: llama.cpp (`llama-server -hf Xylolabs/embeddinggemma-2-GGUF:Q8_0 --embedding --pooling mean`), con compatibilidad de endpoints.
- Rendimiento medido en CPU con llama.cpp `b13270`; no se publican cifras de latencia o throughput en GPU en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| EmbeddingGemma 2 GGUF (Xylolabs) | 740M totales (270M texto, 170M visión, 300M audio) | 8K tokens | Sí (texto, imagen, vídeo, audio) | Apache-2.0 | GGUF |
| EmbeddingGemma 2 (Google DeepMind) | 740M totales | 8K tokens | Sí | Apache-2.0 | Pesos originales (no especificado en la información) |
| Predecesor de EmbeddingGemma | No disponible en la información | No disponible | No disponible | No disponible | No disponible |

No hay datos suficientes en la información proporcionada para comparar el rendimiento con modelos de terceros.

## Limitaciones y advertencias

- Los sesgos del modelo base no se detallan en la información disponible.
- Riesgo de alucinación no aplica en sentido estricto al ser un modelo de embeddings, pero la calidad de la recuperación puede degradarse en Q3_K_M (NN Top-1 del 76,09% frente al 96,96% de Q8_0).
- La ventana de 8K tokens y la ventana deslizante de 1024 tokens limitan la longitud de las entradas procesadas de una sola vez.
- En los metadatos del repo los idiomas figuran como no disponibles; los 100+ idiomas provienen de la model card del modelo base y no han sido verificados en esta cuantización.
- La licencia es Apache-2.0, según el repo y la model card; conviene revisar el archivo `NOTICE` por si hay avisos adicionales.
- Esta es una conversión de terceros: la calidad depende de la cuantización con imatrix de Xylolabs y del soporte de llama.cpp.
- Para producción conviene validar el impacto de la cuantización sobre el dataset propio, ya que las métricas publicadas se calcularon sobre 230 pasajes de WikiText-2 y reserva.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/embeddinggemma-2-GGUF
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Guía del model zoo: https://modelzoo.xylolabs.com/m/embeddinggemma-2-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Informe técnico: https://arxiv.org/abs/2610.37364
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/embeddinggemma-2
- Documentación: https://ai.google.dev/gemma/docs/embeddinggemma
- GitHub de Google Gemma: https://github.com/google-gemma
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license

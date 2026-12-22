# RobotoDS/embeddinggemma-2-book-retrieval

## Resumen

`RobotoDS/embeddinggemma-2-book-retrieval` es un ajuste fino (fine-tuning) del modelo de embeddings `google/embeddinggemma-2`, orientado a recuperacion de informacion (retrieval) sobre libros y articulos tecnicos, busqueda cross-lingual espanol-ingles y recuperacion de evidencia multi-salto. Lo publica el usuario RobotoDS en Hugging Face y esta empaquetado en formato MLX para ejecutarse en Apple Silicon, dentro del proyecto PDFAssistan / Eureka Buddy.

El modelo conserva integramente la arquitectura del modelo base (438,76 millones de parametros, 624 tensores, incluidas las torres de vision y audio) y solo actualiza las 4 capas superiores del encoder bidireccional (`layers[20..23]`), la normalizacion y la proyeccion de embedding, lo que supone 22,43 millones de parametros entrenables. El entrenamiento emplea un objetivo Matryoshka InfoNCE con negativos duros minados del mismo libro y de documentos cruzados, y evalua con truncamiento Matryoshka a 512 dimensiones (`truncate_dim=512`).

Su relevancia es practica: es un reemplazo directo (drop-in) del modelo base para pipelines RAG en local, con mejoras medidas sobre documentos no vistos, especialmente en recuperacion multi-salto (+11,3 pp en Any@5) y recall de hechos (+7,5 pp en FactRecall@5). No es un modelo generativo, sino un encoder de embeddings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer bidireccional (familia EmbeddingGemma 2, con torres de vision y audio conservadas) |
| Parametros totales | 438.760.472 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; empaquetado MLX) |
| Idiomas soportados | Bilingue espanol-ingles (vocabulario multilingue de 262k tokens heredado del base); lista completa de idiomas no disponible |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (formato MLX, libreria `mlx`) |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-2` y mantiene el 100 % de su arquitectura: un encoder bidireccional con 624 tensores, incluidas las torres de vision y audio del modelo original. El ajuste fino actualiza unicamente las 4 capas superiores del encoder (`layers[20..23]`), la capa `norm` y `embedding_projection`, sumando 22,43 millones de parametros entrenables. Los embeddings de entrada permanecen congelados para preservar el vocabulario multilingue de 262k tokens.

El objetivo de entrenamiento es Matryoshka InfoNCE con negativos duros minados tanto del mismo libro como de documentos cruzados, combinando perdidas a 512 y 768 dimensiones con pesos `0.7 * L_512 + 0.3 * L_768`. Se entreno durante 2 epocas con tasa de aprendizaje `1.5e-5`, usando los prompts de tarea de produccion: `task: search result | query: ...`, `task: question answering | query: ...` para consultas y `title: ... | text: ...` para documentos. La salida son los primeros 512 dimensiones normalizadas L2 (`truncate_dim=512`).

## Capacidades

- Generacion de embeddings de texto para recuperacion (retrieval) y RAG, con salida L2-normalizada truncable a 512 dimensiones via Matryoshka.
- Recuperacion dentro de libros tecnicos (in-book retrieval) y sobre articulos o documentos multi-salto.
- Busqueda cross-lingual espanol-ingles: consultas en un idioma recuperan pasajes en el otro.
- Recuperacion de evidencia multi-salto (multi-hop evidence recall) con metricas Any@5, FactRecall@5, MRR@10 y AllFacts@5.
- Soporte de prompts de tarea especificos (`task: search result`, `task: question answering`) y formato documento `title: ... | text: ...`.
- Conserva las torres de vision y audio del modelo base, aunque la model card no documenta capacidades multimodales especificas tras el ajuste.
- No es un modelo generativo: no produce texto, solo representaciones vectoriales.

## Casos de uso

- RAG sobre biblioteca tecnica local: indexar capitulos y fragmentos de libros tecnicos con el formato `title: ... | text: ...` y recuperar los pasajes mas relevantes para una consulta usando `task: search result | query: ...`. La mejora de +2,2 pp en R@5 sobre libros no vistos lo hace adecuado para este escenario.
- Busqueda cross-lingual espanol-ingles: un usuario formula la consulta en espanol y recupera contenido en ingles (o viceversa) gracias a la mejora de +3,2 pp en MRR@10 cross-lingual sobre textos no vistos.
- Preguntas y respuestas sobre documentacion con evidencia multi-salto: recuperar varios fragmentos que, combinados, responden a una pregunta compleja; el modelo mejora +11,3 pp en Any@5 y +7,5 pp en FactRecall@5 en articulos multi-salto no vistos.
- Asistente de estudio en Apple Silicon (PDFAssistan / Eureka Buddy): sustitucion directa de `google/embeddinggemma-2` en `EmbeddingGemma2Provider.swift` con salida de 512 dimensiones, reduciendo el coste de almacenamiento e indexacion en dispositivos con memoria unificada.
- Indexacion de articulos y notas personales: construir un indice vectorial de 512 dimensiones para busqueda semantica en local, con inferencia MLX sin GPU dedicada.
- Deduplicacion y agrupacion de fragmentos de un mismo libro: usar similitud coseno sobre los embeddings para detectar pasajes redundantes o solapados en pipelines de extraccion de PDF.
- Evaluacion de sistemas de recuperacion: usar el modelo como retriever base en experimentos de ablation comparando con el modelo original sobre conjuntos no vistos.

## Benchmarks y rendimiento

Resultados publicados en la model card, todos con documentos 100 % no vistos y truncamiento a 512 dimensiones (MRL):

| Benchmark (512d MRL) | Base `google/embeddinggemma-2` | Este modelo | Delta |
|---|---:|---:|---:|
| 3 libros tecnicos y espanoles no vistos (90 consultas EN+ES, 832 chunks) — In-Book R@5 | 85,6 % | 87,8 % | +2,2 pp |
| 3 libros no vistos — Spanish Cross-Lingual MRR@10 | 74,9 % | 78,1 % | +3,2 pp |
| 3 libros no vistos — Overall In-Book MRR@10 | 76,6 % | 76,7 % | +0,1 pp |
| 153 articulos multi-salto no vistos (71 consultas, 5.494 chunks) — Any@5 | 69,0 % | 80,3 % | +11,3 pp |
| 153 articulos multi-salto — FactRecall@5 | 40,1 % | 47,7 % | +7,5 pp |
| 153 articulos multi-salto — MRR@10 | 47,7 % | 54,5 % | +6,9 pp |
| 153 articulos multi-salto — AllFacts@5 | 8,5 % | 14,1 % | +5,6 pp (1,7x) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo es un encoder de embeddings, no un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 0,9 GB; con 438,76M de parametros, la inferencia en fp16 ronda 0,9-1,0 GB de memoria, y en cuantizacion de 8 bits aproximadamente 0,45 GB (estimacion, no confirmada en la model card).
- GPU recomendadas: disenado para Apple Silicon (MLX); en GPUs NVIDIA puede ejecutarse via conversion a otros formatos, no documentado.
- Cabe en GPU de consumo: si, en cualquier GPU con 2 GB o mas de VRAM, y en Apple Silicon con memoria unificada.
- Opciones de despliegue: libreria `mlx` (nativa del repo); despliegue con vLLM, llama.cpp, Ollama o TGI no esta documentado y requeriria conversion del formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (512d, docs no vistos) | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| `RobotoDS/embeddinggemma-2-book-retrieval` | 438,76M | No disponible | R@5 87,8 %; Any@5 80,3 %; FactRecall@5 47,7 % | Gemma Terms of Use | Hugging Face, formato MLX |
| `google/embeddinggemma-2` (base) | 438,76M | No disponible | R@5 85,6 %; Any@5 69,0 %; FactRecall@5 40,1 % | Gemma Terms of Use | Hugging Face |
| Otros modelos de embeddings de 400-500M | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa solo esta disponible frente al modelo base, que es el unico con el que se publican resultados en la model card.

## Limitaciones y advertencias

- Es un modelo de embeddings: no genera texto ni responde preguntas directamente; su uso requiere un pipeline RAG con un modelo generativo aparte.
- El ajuste se realizo sobre un conjunto especifico de libros tecnicos y articulos; el rendimiento fuera de ese dominio (por ejemplo, codigo, conversacion o documentos legales) no esta evaluado.
- La mejora en Overall In-Book MRR@10 es marginal (+0,1 pp), por lo que el beneficio principal se concentra en cross-lingual y multi-salto.
- La model card no documenta la longitud de contexto ni la lista completa de idiomas soportados; el soporte bilingue espanol-ingles se menciona, pero no se garantiza para otros idiomas.
- Licencia Gemma Terms of Use: existen restricciones de uso comercial y obligaciones de atribucion que deben revisarse antes de desplegar en produccion.
- El formato nativo es MLX, orientado a Apple Silicon; usarlo en otros entornos requiere conversion y no hay validacion publicada de esa conversion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- No se documentan sesgos conocidos ni tasas de alucinacion (no aplica directamente al ser un encoder, pero los errores de recuperacion pueden propagarse al modelo generativo).

## Enlaces

- Hugging Face: https://huggingface.co/RobotoDS/embeddinggemma-2-book-retrieval
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Gemma Terms of Use: https://ai.google.dev/gemma/terms

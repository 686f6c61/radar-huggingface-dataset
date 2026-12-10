# ridloabelian/turath-fiqh-embed-onnx

## Resumen

Turath Fiqh Embed v1 es un modelo de embeddings densos (feature-extraction) afinado a partir de `intfloat/multilingual-e5-small` por el autor ridloabelian para recuperación de información (retrieval) sobre textos islámicos en tres idiomas: árabe, indonesio e inglés. Resuelve el problema de la búsqueda semántica cross-lingual en un dominio especializado (Corán, hadiz, fiqh contemporáneo y estándares ZISWAF indonesios), donde los modelos multilingües genéricos rinden muy por debajo.

El modelo mantiene el backbone XLM-R de 12 capas con dimensión de 384 y longitud máxima de 256 tokens, pero incorpora representaciones Matryoshka que permiten truncar el vector a 256 o 128 dimensiones con pérdida acotada de rendimiento. Se distribuye en formato ONNX cuantizado a INT8 (112,81 MB) y en safetensors fp16 (224,43 MB), lo que lo hace desplegable en CPU y en entornos con recursos limitados.

Su relevancia actual radica en que ofrece mejoras muy sustanciales frente al modelo base en recuperación de hadiz y Corán (por ejemplo, +0,54 de MRR@10 en recuperación EN→AR de Sahih Bukhari/Muslim), con licencia MIT y evaluación declarada libre de fuga de datos mediante particiones disjuntas por sura y por libro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-R, backbone de multilingual-e5-small), 12 capas, d=384, pooling mean enmascarado + normalización L2 |
| Parametros totales | 117.653.760 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (max_length) |
| Tipos de cuantizacion | INT8 (qint8 per-channel, gather) en ONNX; fp16 en safetensors; Matryoshka truncable a 256d y 128d |
| Idiomas soportados | Árabe (ar), indonesio (id), inglés (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (int8), safetensors (fp16), tokenizer SentencePiece XLM-R completo |

## Arquitectura y entrenamiento

El modelo parte del encoder XLM-R de `intfloat/multilingual-e5-small` (12 capas, dimensión oculta 384, máximo 256 tokens) y conserva su esquema de prefijos: `"query: "` para consultas y `"passage: "` para documentos. La representación se obtiene mediante mean pooling enmascarado seguido de normalización L2. La innovación principal es el uso de dimensiones Matryoshka (384/256/128), de modo que un mismo vector puede truncarse (`emb[:, :d]`) y renormalizarse para reducir el tamaño del índice a costa de una pérdida controlada de recall.

El ajuste fino se realizó sobre datasets propios del autor (`fiqh-muashir`, `indonesian-ziswaf-standards`, `dalil-citation-bench`) con particiones estrictas sin fuga: para el Corán, splits disjuntos por sura (4915 ayahs de entrenamiento en 91 suras, 714 de validación, 607 de test, 0 solapamiento de suras); para Sahih Bukhari y Muslim, splits disjuntos por libro y por matn árabe (10763 de entrenamiento, 1478 de validación, 1163 de test, 0 solapamiento). Los conjuntos de evaluación zero-shot (`fiqh-muashir` con 59 fatwas, `turath-graph` con 18 masalah y 75 dictámenes de 4 madhabs, y `indonesian-ziswaf-standards` con 153 registros PSAK/BWI) quedaron excluidos al 100 % del entrenamiento y la validación. No se detalla en la información disponible el uso de RLHF, DPO ni el volumen total de tokens de entrenamiento.

## Capacidades

- Generación de embeddings densos para recuperación semántica (feature-extraction), no es un modelo generativo.
- Recuperación cross-lingual trilingüe: consultas en indonesio o inglés contra corpus en árabe y viceversa.
- Búsqueda sobre texto coránico con particiones por sura y evaluación de tafsir.
- Recuperación de hadiz (Sahih Bukhari y Muslim) por libro y por matn.
- Recuperación de fiqh contemporáneo (DSN-MUI, AAOIFI, IIFA) y dictámenes de las cuatro madhabs (turath-graph).
- Recuperación sobre estándares indonesios PSAK 412 / 109 y normativa ZISWAF.
- Vectores Matryoshka truncables a 256d y 128d para índices de menor tamaño.
- Exportación ONNX INT8 para inferencia en CPU y despliegue ligero.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es exclusivamente un encoder de recuperación.

## Casos de uso

- Motor de búsqueda semántica de hadiz: indexar Sahih Bukhari y Muslim con embeddings de pasaje y permitir consultas en inglés o indonesio que recuperan el matn árabe relevante, aprovechando el MRR@10 de 0,9158 (EN→AR) y 0,8444 (ID→AR) declarado.
- Recuperación cross-lingual del Corán para aplicaciones de estudio: consultas en indonesio o inglés que devuelven ayahs en árabe, con MRR@10 de 0,9109 y 0,8856 respectivamente en particiones disjuntas por sura.
- Asistente de fatwas y fiqh contemporáneo: recuperar dictámenes de DSN-MUI, AAOIFI o IIFA a partir de preguntas en árabe o inglés, con Recall@5 de 0,9322 y 0,9492 en el benchmark zero-shot de fiqh-muashir.
- Sistema de citación de dalil: dado un texto de fatwa en indonesio, recuperar la fuente primaria árabe correspondiente; el modelo declara MRR@10 de 0,2501 en esta tarea, útil como primera etapa de un pipeline de reranking.
- Búsqueda en normativa ZISWAF y PSAK indonesios: indexar 153 registros PSAK/BWI y permitir consultas semánticas en indonesio e inglés, con MRR@10 de 0,2852 en zero-shot.
- Comparación de dictámenes entre madhabs: usar turath-graph para recuperar el dictamen de una madhab concreta ante un masalah, con MRR@10 de 0,9306 (ID→EN) y 0,9028 (AR→ID).
- Despliegue en entornos con recursos limitados: servir el ONNX INT8 de 112,81 MB en CPU para búsqueda en producción sin GPU, o usar la variante de 128d para reducir el índice a un tercio.
- Filtrado previo en pipelines RAG: usar el modelo como primera etapa de recuperación antes de un reranker o de un LLM generativo en aplicaciones de contenido islámico.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, no verificados de forma independiente), comparando el modelo base `intfloat/multilingual-e5-small` con el afinado y el exportado INT8, a 384d y MRR@10:

| Benchmark | Base E5-Small | Afinado FP32 | INT8 ONNX | Ganancia |
|---|---:|---:|---:|---:|
| Corán, sura reservada (ID→AR) | 0,5977 | 0,9113 | 0,9109 | +0,3132 |
| Corán, sura reservada (EN→AR) | 0,6131 | 0,8848 | 0,8856 | +0,2725 |
| Corán, tafsir reservado (ID→AR) | 0,1005 | 0,2186 | 0,2172 | +0,1167 |
| Sahih Bukhari/Muslim, libro reservado (EN→AR) | 0,3755 | 0,9161 | 0,9158 | +0,5403 |
| Sahih Bukhari/Muslim, libro reservado (ID→AR) | 0,3354 | 0,8505 | 0,8444 | +0,5090 |
| Zero-shot fiqh-muashir (AR→ID) | 0,8071 | 0,8033 | 0,8054 | -0,0017 |
| Zero-shot fiqh-muashir (EN→ID) | 0,7841 | 0,7954 | 0,7963 | +0,0122 |
| Zero-shot fiqh-muashir cross-authority | 0,7968 | 0,8340 | 0,8442 | +0,0474 |
| Zero-shot fiqh-muashir (fatwa ID→dalil árabe) | 0,1625 | 0,2545 | 0,2501 | +0,0876 |
| Zero-shot turath-graph (masalah ID→dictamen EN) | 0,9444 | 0,9583 | 0,9306 | -0,0138 |
| Zero-shot turath-graph (masalah AR→dictamen ID) | 0,9153 | 0,9306 | 0,9028 | -0,0125 |
| Zero-shot indonesian-ziswaf-standards | 0,2135 | 0,2890 | 0,2852 | +0,0717 |

Resultados a 128d y 256d (MRR@10):

| Benchmark | Base 128d | FP32 128d | INT8 128d | INT8 256d |
|---|---:|---:|---:|---:|
| Corán, sura reservada (ID→AR) | 0,4649 | 0,8832 | 0,8819 | 0,9119 |
| Corán, sura reservada (EN→AR) | 0,4677 | 0,8524 | 0,8493 | 0,8768 |
| Corán, tafsir reservado (ID→AR) | 0,0535 | 0,1667 | 0,1680 | 0,2068 |
| Sahih Bukhari/Muslim, libro reservado (EN→AR) | 0,1893 | 0,8774 | 0,8748 | 0,9165 |
| Sahih Bukhari/Muslim, libro reservado (ID→AR) | 0,1838 | 0,7926 | 0,7896 | 0,8317 |
| Zero-shot fiqh-muashir (AR→ID) | 0,5848 | 0,6792 | 0,6745 | 0,7346 |
| Zero-shot fiqh-muashir (EN→ID) | 0,5895 | 0,6849 | 0,6757 | 0,7599 |
| Zero-shot fiqh-muashir cross-authority | 0,6950 | 0,7767 | 0,7706 | 0,8163 |
| Zero-shot fiqh-muashir (fatwa ID→dalil árabe) | 0,0623 | 0,1366 | 0,1352 | 0,1737 |

## Requisitos de hardware

- VRAM estimada: el modelo tiene 117,65 M de parámetros; en fp16 ocupa unos 224 MB de pesos y en INT8 unos 113 MB. La inferencia requiere muy poca memoria adicional (activaciones mínimas con contexto de 256 tokens).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre, incluidas GTX 1650, RTX 3060, RTX 4090, A100 o H100. No necesita GPU de gama alta.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna e incluso en iGPU.
- Despliegue: ONNX Runtime (variante INT8, ideal para CPU), Transformers con safetensors fp16, y frameworks de embeddings como sentence-transformers o Text Embeddings Inference (TEI). Compatible con índices vectoriales (FAISS, Qdrant, pgvector) usando las dimensiones 384/256/128.
- Latencia y throughput: no se han publicado medidas de latencia ni throughput en la información disponible; por tamaño (encoder de 12 capas y 256 tokens) se espera un throughput alto en CPU y muy alto en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---:|---:|---|---|---|
| turath-fiqh-embed-v1 | 117,65 M | 256 | ar, id, en | MIT | Afinado para textos islámicos; Matryoshka 384/256/128; ONNX INT8 |
| intfloat/multilingual-e5-small (base) | 117,65 M | 512 | multilingüe | MIT | Modelo generalista; sirve como referencia de partida |
| intfloat/multilingual-e5-base | ~278 M | 512 | multilingüe | MIT | Mayor tamaño y contexto; no especializado en dominio islámico |
| BAAI/bge-m3 | ~568 M | 8192 | multilingüe | MIT | Retrieval multilingüe de propósito general, contexto mucho mayor |

No se dispone en la información proporcionada de comparativas directas de rendimiento con estos modelos alternativos en los benchmarks del dominio; las cifras de la tabla de benchmarks solo comparan contra el modelo base.

## Limitaciones y advertencias

- Es un encoder de recuperación, no un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- Longitud de contexto limitada a 256 tokens: los documentos o consultas más largos deben trocearse, lo que puede perder contexto en pasajes extensos.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente; además, los conjuntos de evaluación son pequeños (59 fatwas, 18 masalah, 153 registros), lo que reduce la significación estadística.
- El rendimiento en tareas de citación de dalil primario es bajo (MRR@10 de 0,2501), por lo que no es fiable como recuperador único de fuentes primarias sin reranking.
- En algunos benchmarks zero-shot el afinado no mejora al modelo base o incluso empeora ligeramente (fiqh-muashir AR→ID con -0,0017; turath-graph con -0,0138 y -0,0125), lo que sugiere sobreajuste al dominio de entrenamiento.
- Cobertura idiomática limitada a árabe, indonesio e inglés; otros idiomas no están soportados de forma declarada.
- El dominio es religioso y jurídico sensible: existe riesgo de que recuperaciones erróneas se interpreten como dictámenes; debe acompañarse de revisión humana y citación explícita de fuentes.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre la exactitud del contenido religioso recuperado.
- La cuantización INT8 introduce pérdidas pequeñas pero medibles frente a FP32 (por ejemplo, 0,9161→0,9158 en hadiz EN→AR).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/turath-fiqh-embed-onnx
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset fiqh-muashir: https://huggingface.co/datasets/ridloabelian/fiqh-muashir
- Dataset indonesian-ziswaf-standards: https://huggingface.co/datasets/ridloabelian/indonesian-ziswaf-standards
- Dataset dalil-citation-bench: https://huggingface.co/datasets/ridloabelian/dalil-citation-bench

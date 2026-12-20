# vitalyff/Nemotron-3.5-Rerank-1B-GGUF

## Resumen

`vitalyff/Nemotron-3.5-Rerank-1B-GGUF` es una conversión a formato GGUF del modelo de reordenación (reranker) `nvidia/Nemotron-3.5-Rerank-1B-BF16`, publicado por el usuario `vitalyff`. Se trata de un modelo de 1.140.918.272 parámetros (aproximadamente 1,14 mil millones) orientado a la tarea de *text-ranking*: dada una consulta y un conjunto de pasajes candidatos, puntúa la relevancia de cada pasaje para ordenarlos de mayor a menor pertinencia. Su propósito práctico es actuar como segunda etapa de un pipeline de recuperación (RAG, búsqueda documental), refinando el orden de los resultados devueltos por un retriever de primera etapa.

La conversión se ha realizado con `convert_hf_to_gguf.py` de llama.cpp (build b12359), tratando el modelo como arquitectura `mistral3` con *mean pooling* y atención no causal. Dado que llama.cpp no dispone de *rank pooling* para esta arquitectura, la cabeza clasificadora (`2_Dense`, de 2048 a 1, equivalente a `score.weight`) no se almacena como tensor del archivo GGUF, sino en claves de metadatos (`lscout.rerank.*`) que consume la herramienta `lustre-scout` (`lscout`). El modelo base del que deriva es `mistralai/Ministral-3-3B-Instruct-2512`, según indica la model card, y la licencia es OpenMDW-1.1.

La relevancia de esta ficha radica en que permite ejecutar un reranker de calidad en entornos con llama.cpp y `llama-server`, sin necesidad de infraestructura de transformers, a cambio de requerir un cliente específico (`lscout`) que interprete los metadatos de la cabeza de clasificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo `mistral3` (conversión GGUF), *mean pooling*, atención no causal |
| Parametros totales | 1.140.918.272 (aproximadamente 1,14 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16 (según la model card; el repo ocupa 2,3 GB) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | GGUF (F16) |
| Pipeline | `text-ranking` |
| Modelo base | `nvidia/Nemotron-3.5-Rerank-1B-BF16` (derivado de `mistralai/Ministral-3-3B-Instruct-2512`) |
| Cabeza clasificadora | `2_Dense` (2048 → 1), almacenada en metadatos `lscout.rerank.head` y `lscout.rerank.bias` |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo `mistral3` convertido a GGUF con llama.cpp (build b12359). La conversión emplea *mean pooling* sobre las representaciones del texto y atención no causal, de modo que la puntuación se obtiene a partir del vector medio de la secuencia, no de un token especial de clasificación. La cabeza de clasificación original (`2_Dense`, proyección de 2048 dimensiones a 1, equivalente a `score.weight`) se ha extraído del grafo y se guarda en los metadatos `lscout.rerank.head` (float32 × 2048) y `lscout.rerank.bias`.

La puntuación se calcula como `score = sigmoid(head · v + bias)`, donde `v` es el vector medio sin normalizar obtenido mediante `llama-server --embedding` con `/v1/embeddings` y `"embd_normalize": -1`. El *bias* almacenado es `−K·m` con `K = 20` y `m = −3,67`; el logit original equivale a `(head · v + bias) / K + m`. La plantilla de entrada es `query: {query}\n\npassage: {document}`, con escape de las secuencias `[<` mediante U+200C en consulta y documento, y el procesamiento se realiza en 4 fragmentos (`lscout.rerank.chunks`). El autor indica que los logits verificados frente al modelo original en transformers difieren en menos de 0,0002. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Reordenación de pasajes (*reranking*) para una consulta dada, devolviendo una puntuación de relevancia por pasaje.
- Extracción de representaciones vectoriales (embeddings) mediante `llama-server --embedding` y el endpoint `/v1/embeddings`.
- Integración en pipelines de recuperación en dos etapas (retriever + reranker).
- Procesamiento por fragmentos (4 chunks) para documentos de mayor longitud.
- Compatibilidad con `endpoints_compatible` según los metadatos del Hub.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento; el pipeline declarado es exclusivamente `text-ranking`.

## Casos de uso

- RAG de precisión en documentación técnica: tras recuperar los 50–100 candidatos con un retriever vectorial, el modelo puntúa cada pasaje frente a la consulta y se seleccionan los 5–10 mejores para el prompt del LLM generador, reduciendo el ruido en el contexto.
- Búsqueda empresarial sobre base documental: ordenar resultados de búsqueda léxica o semántica en un buscador interno, mejorando la posición de los documentos realmente relevantes.
- Filtrado de contexto en asistentes de código: dado un fragmento de código y una pregunta, priorizar los archivos o funciones más relevantes antes de inyectarlos en el prompt.
- Evaluación de calidad de recuperación: usar las puntuaciones del modelo como métrica para comparar configuraciones de chunking, embeddings o índices en un pipeline de evaluación offline.
- Atención al cliente con base de conocimiento: seleccionar los artículos de la base de conocimiento más pertinentes a la consulta del usuario antes de generar la respuesta.
- Deduplicación y priorización de noticias o informes: ordenar por relevancia temática un conjunto de documentos candidatos para un resumen posterior.
- Despliegue en entornos con recursos limitados: al ser un modelo de ~1,14 B en GGUF F16, puede ejecutarse con llama.cpp en servidores sin GPU de gran memoria, siempre que se use `lscout` para interpretar la cabeza de clasificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 2,3 GB; el archivo GGUF en F16 ocupa aproximadamente 2,3 GB, por lo que la inferencia requiere alrededor de 2,5–3 GB de memoria (VRAM o RAM) para el modelo cargado más el overhead de llama.cpp.
- Cabe en GPU de consumo: cualquier GPU con 4 GB o más de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 4090) puede cargar el modelo en F16; también es viable en CPU con suficiente RAM.
- GPU de centro de datos: A100, H100 y similares son sobredimensionadas para este tamaño; el modelo no las aprovecha por su reducido número de parámetros.
- Despliegue: `llama-server` con `--embedding` para exponer `/v1/embeddings` con `"embd_normalize": -1`; el cliente `lustre-scout` (`lscout`) es necesario para leer los metadatos `lscout.rerank.*` y aplicar la cabeza de clasificación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vitalyff/Nemotron-3.5-Rerank-1B-GGUF` | ~1,14 B | No disponible | Reranking | OpenMDW-1.1 | GGUF, requiere `lscout` |
| `nvidia/Nemotron-3.5-Rerank-1B-BF16` | ~1,14 B | No disponible | Reranking | OpenMDW-1.1 | Pesos originales en transformers |
| `mistralai/Ministral-3-3B-Instruct-2512` | ~3 B | No disponible | Generación de texto | No disponible | Modelo base declarado en la model card |

No se dispone de datos de rendimiento comparativo ni de otros rerankers de referencia en la información proporcionada.

## Limitaciones y advertencias

- La cabeza de clasificación no está en el archivo GGUF como tensor: sin un cliente que lea los metadatos `lscout.rerank.*` (como `lscout`), el modelo no produce puntuaciones de reordenación correctas.
- La conversión se ha validado con una diferencia de logits inferior a 0,0002 frente al original en transformers, pero no se han publicado evaluaciones de calidad de recuperación (nDCG, MRR) sobre conjuntos de datos públicos.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto; estos datos son necesarios para evaluar su idoneidad en producción multilingüe o con documentos largos.
- La licencia OpenMDW-1.1 (`license: other`) debe revisarse antes de uso comercial; no se detallan aquí sus términos.
- El modelo está orientado exclusivamente a `text-ranking`: no genera texto ni soporta tool calling, por lo que debe combinarse con un LLM generador en un pipeline RAG.
- El número de descargas (136) y de likes (0) indica un uso muy limitado y poca validación comunitaria.
- El pipeline procesa la entrada en 4 fragmentos (`lscout.rerank.chunks`), lo que puede afectar a la puntuación de documentos muy largos.

## Enlaces

- Hugging Face: https://huggingface.co/vitalyff/Nemotron-3.5-Rerank-1B-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-1B-BF16
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Herramienta cliente `lustre-scout` (`lscout`): no disponible (no se incluye enlace en la información proporcionada)

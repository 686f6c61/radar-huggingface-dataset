# turkishai/modernbert-tr-reranker

## Resumen

ModernBERT-TR Reranker es un cross-encoder de 149 millones de parámetros especializado en reranking de pasajes en turco. Lo publica el usuario turkishai como réplica de pesos del modelo original de ytu-ce-cosmos, y puntúa pares `(consulta, documento)` para reordenar los resultados de un recuperador de primera fase. Su base es `ytu-ce-cosmos/modernbert-tr-base` y fue destilado a partir de las puntuaciones de relevancia de `Qwen/Qwen3-Reranker-8B`.

El modelo resuelve el problema clásico de la segunda fase de un pipeline RAG: tras recuperar un top-100 aproximado, reordena los pasajes con una puntuación conjunta consulta-documento. Su relevancia actual radica en que ofrece un reranker ligero y de licencia Apache 2.0 para turco, un idioma con menos recursos que el inglés, y en que sobre una recuperación de primera fase con `ytu-ce-cosmos/modernbert-tr-embed` reporta una mejora media de +9,20 puntos de NDCG@10 en seis tareas de MTEB en turco.

La longitud máxima de secuencia empleada en la evaluación es de 512 tokens. El repositorio ocupa 1,3 GB e incluye pesos en safetensors y una exportación ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder de tipo transformer (ModernBERT), salida de clasificación de texto |
| Parametros totales | 149.365.249 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | max_seq de 512 tokens en la evaluacion publicada; limite maximo de ModernBERT no disponible |
| Tipos de cuantizacion | No disponible (el repositorio incluye exportacion ONNX y el tag de cuantizacion del modelo base) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en ModernBERT que procesa conjuntamente consulta y documento y emite una puntuación de relevancia por par. Se obtiene por destilación de las puntuaciones de relevancia de `Qwen/Qwen3-Reranker-8B` sobre datos turcos de pregunta-respuesta y recuperación de información, mediante una pérdida de divergencia KL listwise (Reddi et al., 2021). Es decir, el modelo de 8B actúa como profesor y las distribuciones de ordenación se transfieren al cross-encoder de 149 millones.

La model card no detalla el volumen de datos de entrenamiento, la composición exacta del dataset ni si hubo etapas adicionales de ajuste con feedback humano. El modelo base empleado es `ytu-ce-cosmos/modernbert-tr-base`, y el reranker se evaluó reordenando el top-100 de un recuperador de primera fase con `max_seq=512`.

## Capacidades

- Reranking de pasajes: puntúa pares `(consulta, documento)` y devuelve una puntuación de relevancia apta para reordenar listas.
- Integración como cross-encoder en pipelines de búsqueda y RAG en turco.
- Compatible con text-embeddings-inference, transformers.js, sentence-transformers y ONNX.
- Pipeline declarado: `text-ranking`.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso; su función es exclusivamente puntuar relevancia.

## Casos de uso

- Segunda fase de un pipeline RAG en turco: recuperar un top-100 con un embedder y reordenar con este modelo para aumentar la precisión de los pasajes entregados al LLM generador. Es el uso principal para el que fue entrenado y evaluado.
- Búsqueda documental interna: reordenar los resultados de un buscador léxico o vectorial en una intranet turca, priorizando los fragmentos que responden realmente a la consulta frente a los que solo comparten términos.
- Atención al cliente con base de conocimiento: ante una consulta de usuario en turco, seleccionar las entradas de FAQ o artículos más relevantes de entre los candidatos recuperados antes de componer la respuesta.
- Filtrado de citas en sistemas de soporte a abogados o investigadores: reordenar pasajes de una colección jurídica o académica turca para que el profesional vea primero los fragmentos pertinentes.
- Evaluación comparativa de recuperadores: usar el modelo como juez de relevancia para medir la calidad de un retriever antes y después del reranking, como propone la propia model card con el dataset `mteb/turkish-rag-eval`.
- Despliegue en el navegador o en el borde mediante ONNX y transformers.js: reordenar resultados locales sin salida de datos a un servidor externo, dado que el modelo pesa 149 millones de parámetros.

## Benchmarks y rendimiento

Resultados declarados por el autor (NDCG@10) reordenando el top-100 de `ytu-ce-cosmos/modernbert-tr-embed` con `max_seq=512`:

| Tarea | Primera fase NDCG@10 | Con reranker | Delta |
|---|---|---|---|
| ArguAnaTR | 37,01 | 54,75 | +17,74 |
| SquadTRRetrieval | 75,94 | 90,11 | +14,17 |
| SciFactTR | 77,07 | 86,34 | +9,27 |
| TQuadRetrieval | 87,48 | 94,00 | +6,52 |
| CQADupstackGamingRetrievalTR | 56,44 | 61,10 | +4,66 |
| XQuADRetrieval | 95,03 | 97,86 | +2,83 |
| Media | - | - | +9,20 |

Estos valores proceden del `model-index` y de la model card y no están verificados externamente (`verified: false`). No se han publicado comparativas frente a otros rerankers en turco en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 600 MB en fp16 para los 149 millones de parámetros, más el coste de activaciones con longitud de secuencia de hasta 512; con cuantización int8 se reduciría a unos 150-300 MB, aunque el autor no publica pesos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia por lotes pequeños; A100, H100 y similares son adecuadas para alto throughput.
- Cabe holgadamente en GPU de consumo, incluidas RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: text-embeddings-inference, transformers, sentence-transformers, ONNX Runtime y transformers.js en el navegador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| turkishai/modernbert-tr-reranker | 149 M | 512 en evaluacion | Cross-encoder reranker en turco | Apache 2.0 |
| ytu-ce-cosmos/modernbert-tr-reranker | 149 M | No disponible | Cross-encoder reranker en turco | No disponible en la informacion | 
| ytu-ce-cosmos/modernbert-tr-embed | No disponible | No disponible | Recuperador denso en turco (primera fase) | No disponible en la informacion |
| Qwen/Qwen3-Reranker-8B | 8 B | No disponible | Reranker multilingue | No disponible en la informacion |

No se dispone de datos de rendimiento de las alternativas en las mismas tareas, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Solo soporta turco; no se ha documentado rendimiento en otros idiomas.
- La evaluación se limita a 512 tokens de secuencia; pares más largos pueden requerir truncado y degradar la puntuación.
- La model card documenta un caso de error: ante preguntas sobre horarios de salida frente a horarios de llegada, el modelo priorizó el pasaje con mayor solapamiento léxico aunque respondiera a otra pregunta. Es un riesgo conocido de los cross-encoders con componentes léxicos.
- Los resultados de benchmark son declarados por el autor y no están verificados externamente.
- No se documentan sesgos conocidos, riesgo de alucinación (el modelo no genera texto) ni requisitos adicionales de licencia más allá de Apache 2.0.
- Esta réplica conserva los pesos del modelo original de ytu-ce-cosmos; para citas y atribución debe remitirse al trabajo original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turkishai/modernbert-tr-reranker
- Modelo original: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-reranker
- Modelo base: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-base
- Embedder de primera fase: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-embed
- Dataset de evaluación: https://huggingface.co/datasets/mteb/turkish-rag-eval
- Tarjeta interactiva: https://turkishai-blog.static.hf.space/kartlar/modernbert-tr-reranker.html
- Artículo relacionado: https://turkishai-blog.static.hf.space/posts/turkce-arama-deneyi.html
- Índice de modelos: https://turkishai-blog.static.hf.space/modeller.html
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

# turkishai/modernbert-tr-reranker

## Resumen

ModernBERT-TR Reranker es un cross-encoder de 149,4 millones de parametros disenado para puntuar la relevancia de pares `(consulta, documento)` en turco. Lo desarrolla el grupo YTU CE Cosmos y se distribuye a traves del espejo comunitario `turkishai/modernbert-tr-reranker`, que mantiene la licencia Apache 2.0 original. Su funcion es actuar como segunda etapa de un pipeline de recuperacion de informacion: recibe los candidatos devueltos por un retriever inicial (por ejemplo, `ytu-ce-cosmos/modernbert-tr-embed`) y los reordena con una puntuacion de relevancia mas precisa.

El modelo parte de la arquitectura ModernBERT en su variante turca (`ytu-ce-cosmos/modernbert-tr-base`) y se ha destilado a partir de las puntuaciones de relevancia de `Qwen/Qwen3-Reranker-8B`. Con solo 150 millones de parametros ofrece mejoras medias de +9,20 puntos de NDCG@10 sobre la primera etapa en seis tareas de MTEB en turco, lo que lo convierte en una pieza atractiva para desplegar reranking de calidad en entornos con recursos limitados y en aplicaciones RAG en turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) como cross-encoder de clasificacion de secuencias |
| Parametros totales | 149.365.249 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 8192 tokens (segun el ejemplo de uso de la model card; los resultados se reportan con `max_seq=512`) |
| Tipos de cuantizacion | ONNX int8 (la model card advierte que es lossy para ranking); fp32 recomendado para calidad; fp16 soportado en TEI |
| Idiomas soportados | turco (`tr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en ModernBERT: un encoder transformer que procesa conjuntamente la consulta y el documento y emite un unico logit de relevancia por par. La base es `ytu-ce-cosmos/modernbert-tr-base`, adaptada al turco, y el cabezal de clasificacion se entrena para la tarea de ranking de texto (`text-ranking`).

El entrenamiento consiste en destilacion de las puntuaciones de relevancia de `Qwen/Qwen3-Reranker-8B` sobre datos turcos de question answering y recuperacion de informacion, usando una perdida listwise KL. Los conjuntos de datos empleados incluyen `msmarco-tr`, `squad-tr`, `fiqa-tr`, `nfcorpus-tr`, `quora-tr` y `scifact-tr`, ademas de pares de contraargumento en turco procedentes de ArguAna traducidos automaticamente con TranslateGemma-27B. La model card indica que todos los datos de entrenamiento se comprobaron mediante hash de texto contra cada split de test de MTEB en turco para evitar contaminacion.

## Capacidades

- Puntuacion de relevancia de pares `(consulta, documento)` como cross-encoder, devolviendo un logit por par.
- Reordenamiento (reranking) de listas de candidatos generadas por un retriever de primera etapa.
- Soporte de secuencias largas de hasta 8192 tokens en el ejemplo de uso, aunque el rendimiento puede degradarse en contextos largos por falta de datos de ese tipo durante el entrenamiento.
- Integracion con `transformers` (`AutoModelForSequenceClassification`), `sentence-transformers` (`CrossEncoder`), ONNX Runtime, Text Embeddings Inference (TEI) y `transformers.js`.
- Uso en pipelines de busqueda y RAG en turco.
- No es un modelo generativo: no produce texto, no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- RAG en turco: el modelo reordena los fragmentos recuperados por un retriever vectorial antes de pasarlos al LLM generador. Con 150 millones de parametros y soporte de hasta 8192 tokens, puede procesar pasajes largos sin truncar agresivamente y mejorar la precision de la evidencia entregada al generador.
- Busqueda empresarial interna: como segunda etapa sobre un indice BM25 o denso, reordena los top-100 candidatos y mejora el NDCG@10 en consultas turcas. La mejora media de +9,20 puntos sobre la primera etapa lo hace adecuado para corpus de documentacion tecnica o normativa.
- Atencion al cliente basada en FAQ: dado un conjunto de respuestas candidatas, el cross-encoder puntua cual responde mejor a la consulta del usuario. La integracion con TEI permite exponerlo como servicio HTTP `/rerank` con `dtype float16`.
- Sistemas de soporte a la evidencia cientifica: en tareas como SciFactTR el modelo alcanza 86,34 de NDCG@10, por lo que es util para verificar afirmaciones contra articulos antes de mostrarlas al usuario.
- Reordenamiento en el navegador o en el edge: la disponibilidad de pesos ONNX y el soporte de `transformers.js` permiten ejecutar el reranker en clientes ligeros o entornos sin GPU.
- Moderacion y priorizacion de contenido: puntuar la relevancia de publicaciones o comentarios frente a una consulta o tema de interes para ordenar colas de revision.
- Evaluacion de calidad de recuperadores: usar el modelo como juez de relevancia para comparar configuraciones de retriever en experimentos offline en turco.

## Benchmarks y rendimiento

Resultados declarados por el autor (NDCG@10, reranking del top-100 de un retriever de primera etapa con `max_seq=512`):

| Tarea | Primera etapa NDCG@10 | Con reranker | Delta |
|---|---|---|---|
| ArguAnaTR | 37,01 | 54,75 | +17,74 |
| SquadTRRetrieval | 75,94 | 90,11 | +14,17 |
| SciFactTR | 77,07 | 86,34 | +9,27 |
| TQuadRetrieval | 87,48 | 94,00 | +6,52 |
| CQADupstackGamingRetrievalTR | 56,44 | 61,10 | +4,66 |
| XQuADRetrieval | 95,03 | 97,86 | +2,83 |
| Media de delta | | | +9,20 |

Los valores de NDCG@10 coinciden con los declarados en el `model-index` de la model card. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en fp16 para los 149 millones de parametros, mas el coste de activaciones segun la longitud de secuencia. En fp32, alrededor de 1,2 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para fp16 con secuencias moderadas; para secuencias cercanas a 8192 tokens conviene una GPU con 8-16 GB (RTX 3060/4070, A10, L4). En entornos de alto throughput, A100 o H100 permiten procesar lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores; incluso puede ejecutarse en CPU con ONNX Runtime para cargas bajas.
- Opciones de despliegue: `transformers`, `sentence-transformers`, ONNX Runtime, Text Embeddings Inference (TEI) con `text-embeddings-router --dtype float16`, y `transformers.js` para entornos JavaScript.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ModernBERT-TR Reranker | 149,4 M | hasta 8192 tokens (ejemplo de uso) | Cross-encoder turco destilado de Qwen3-Reranker-8B | Apache 2.0 | Hugging Face (espejo `turkishai`, original `ytu-ce-cosmos`) |
| Qwen3-Reranker-8B | 8 B | no disponible en la informacion | Reranker generativo multilingue | no disponible en la informacion | Hugging Face (`Qwen/Qwen3-Reranker-8B`) |
| ModernBERT-TR Embed | no disponible en la informacion | no disponible en la informacion | Bi-encoder de primera etapa para turco | no disponible en la informacion | Hugging Face (`ytu-ce-cosmos/modernbert-tr-embed`) |

La comparativa se limita a los modelos mencionados en la model card. No se dispone de datos de otros rerankers turcos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los NDCG reportados corresponden a reranking del top-100 sobre un retriever de primera etapa concreto; las puntuaciones absolutas dependen de la calidad de esa primera etapa.
- La cuantizacion int8 en ONNX reordena las puntuaciones de forma notablemente lossy para un reranker; se recomienda fp32 en escenarios sensibles a la calidad del ranking.
- El rendimiento puede degradarse en entradas de contexto largo por la falta de datos de ese tipo durante el entrenamiento.
- El modelo solo esta entrenado y evaluado en turco; no se garantiza su comportamiento en otros idiomas.
- Al ser un cross-encoder, el coste de inferencia crece linealmente con el numero de candidatos a reordenar; no es adecuado como retriever de primera etapa sobre corpus grandes.
- No es un modelo generativo: no debe usarse para tareas de generacion de texto, razonamiento o agentes.
- La licencia Apache 2.0 permite uso comercial, pero el repositorio `turkishai/modernbert-tr-reranker` es un espejo comunitario; conviene citar y referenciar el repositorio original `ytu-ce-cosmos/modernbert-tr-reranker`.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las puntuaciones de relevancia pueden ser erroneas en dominios fuera de la distribucion de entrenamiento (por ejemplo, textos legales o medicos muy especializados).

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/turkishai/modernbert-tr-reranker
- Repositorio original: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-reranker
- Modelo base: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-base
- Retriever de primera etapa: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-embed
- Modelo profesor de destilacion: https://huggingface.co/Qwen/Qwen3-Reranker-8B
- Paper de listwise KL citado en la model card: https://proceedings.mlr.press/v130/reddi21a.html

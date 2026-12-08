# veripazari/modernbert-tr-reranker

## Resumen

ModernBERT-TR Reranker es un modelo cross-encoder de reordenación (reranking) especializado en turco, desarrollado originalmente por ytu-ce-cosmos y archivado por VeriPazarı. Su función es puntuar la relevancia de pares (consulta, documento) para refinar los resultados de un sistema de recuperación de información en dos etapas. Con 149,3 millones de parámetros, se construye sobre el encoder ModernBERT turco y se destila a partir de Qwen3-Reranker-8B, lo que le permite aproximar la calidad de un modelo mucho mayor con un coste de inferencia muy inferior.

El modelo resuelve un problema concreto: los recuperadores densos de primera etapa devuelven candidatos ordenados por similitud de embeddings, pero esa señal es ruidosa. Un cross-encoder que procesa conjuntamente consulta y documento captura interacciones finas que la similitud coseno no ve. En los conjuntos turcos de MTEB, el reranker aporta una mejora media de +9,20 puntos de NDCG@10 sobre el recuperador de primera etapa, con incrementos de hasta +17,74 puntos en ArguAnaTR.

Es relevante ahora porque el ecosistema de recuperación en turco está mucho menos maduro que en inglés, y este modelo ofrece una pieza de infraestructura ligera (1,3 GB de repo, exportable a ONNX) que encaja en pipelines RAG y de búsqueda semántica sin requerir GPUs de gran tamaño. Su licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en ModernBERT (transformer encoder bidireccional) |
| Parametros totales | 149.365.249 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 8192 tokens en la tokenización de ejemplo; el autor advierte de falta de datos de texto largo en el entrenamiento |
| Tipos de cuantizacion | ONNX int8 (el autor advierte de pérdida de calidad); fp32 recomendado para ranking sensible; fp16 en TEI |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un cross-encoder: recibe un par (consulta, documento) concatenado y emite un logit de relevancia mediante una cabeza de clasificación de secuencias (`AutoModelForSequenceClassification`). Se apoya en `ytu-ce-cosmos/modernbert-tr-base`, un encoder ModernBERT adaptado al turco. ModernBERT incorpora mejoras sobre el transformer clásico como atención con rotación posicional (RoPE), alternancia de atención global y local, y un contexto nativo amplio; el autor no detalla la configuración exacta de capas ni la ventana local en esta ficha.

El entrenamiento se basa en destilación del modelo Qwen3-Reranker-8B: las puntuaciones de relevancia del profesor se transfieren al cross-encoder de 150M mediante una pérdida listwise KL (referencia Reddi et al., 2021) sobre datos turcos de pregunta-respuesta y recuperación. Los datos de destilación incluyen msmarco-tr, squad-tr, fiqa-tr, nfcorpus-tr, quora-tr y scifact-tr, más pares de contraargumento en turco traducidos con TranslateGemma-27B para ArguAna. Todos los conjuntos de entrenamiento pasaron un control de hash de texto contra las particiones de test de MTEB turco para evitar contaminación.

## Capacidades

- Puntuación de relevancia consulta-documento para reordenación en recuperación de información.
- Integración como cross-encoder en `sentence-transformers` (`CrossEncoder`).
- Carga directa con `transformers` mediante `AutoModelForSequenceClassification`.
- Exportación ONNX para inferencia con ONNX Runtime (grafo completo en `onnx/`).
- Compatible con Text Embeddings Inference (TEI) mediante el endpoint `/rerank`.
- Compatible con transformers.js para ejecución en navegador o Node.
- Manejo de entradas de hasta 8192 tokens en la tokenización, aunque con reservas sobre texto largo (ver limitaciones).
- No soporta tool calling, agentes, visión, audio ni generación de texto: es exclusivamente un modelo de ranking.

## Casos de uso

- Búsqueda semántica en turco en dos etapas: un recuperador denso (por ejemplo, `ytu-ce-cosmos/modernbert-tr-embed`) devuelve los 100 mejores candidatos y este modelo los reordena; el autor reporta mejoras medias de +9,20 NDCG@10 en MTEB turco.
- RAG (generación aumentada por recuperación) sobre documentación corporativa en turco: el reranker filtra los pasajes irrelevantes antes de inyectarlos en el contexto del LLM, reduciendo ruido y coste de tokens.
- Atención al cliente con base de conocimiento: dado un corpus de FAQs o artículos de ayuda en turco, reordena las respuestas candidatas para que el agente o el LLM reciba las más pertinentes.
- Búsqueda jurídica o académica en turco: reordenación de sentencias, artículos o papers donde la precisión del top-k es crítica y el vocabulario técnico exige interacción fina entre consulta y documento.
- Filtrado de duplicados y near-duplicates: puntuar pares de documentos para descartar resultados redundantes en pipelines de deduplicación.
- Evaluación y ajuste de recuperadores: usar el reranker como juez de relevancia para medir la calidad de un índice o comparar configuraciones de chunking.
- Despliegue en el edge o en navegador: gracias a la exportación ONNX y a transformers.js, puede ejecutarse en cliente para búsqueda local sin enviar datos a un servidor.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre MTEB turco, reordenando el top-100 del recuperador de primera etapa con `max_seq=512`:

| Tarea | NDCG@10 primera etapa | NDCG@10 con reranker | Delta |
|---|---|---|---|
| ArguAnaTR | 37,01 | 54,75 | +17,74 |
| SquadTRRetrieval | 75,94 | 90,11 | +14,17 |
| SciFactTR | 77,07 | 86,34 | +9,27 |
| TQuadRetrieval | 87,48 | 94,00 | +6,52 |
| CQADupstackGamingRetrievalTR | 56,44 | 61,10 | +4,66 |
| XQuADRetrieval | 95,03 | 97,86 | +2,83 |
| Media Delta | — | — | +9,20 |

No se han publicado en la información disponible resultados comparativos con otros rerankers turcos ni métricas absolutas sobre el corpus completo sin primera etapa.

## Requisitos de hardware

- VRAM estimada: en fp32, aproximadamente 0,6 GB para los pesos (149M × 4 bytes) más activaciones; en fp16, unos 0,3 GB. Con lotes pequeños cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: RTX 3060/4060 o superiores para producción con buen throughput; A100/H100 solo necesarias para lotes muy grandes o alta concurrencia.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4 GB de VRAM, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: `transformers`, `sentence-transformers`, ONNX Runtime, Text Embeddings Inference (TEI) con `--dtype float16`, transformers.js.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser un cross-encoder, el coste escala linealmente con el número de pares a puntuar; reordenar 100 candidatos implica 100 pasadas por el modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modernbert-tr-reranker | 149M | hasta 8192 (con reservas) | turco | Apache 2.0 | Hugging Face, ONNX, TEI |
| Qwen3-Reranker-8B (profesor) | 8B | no disponible en la información | multilingüe | no disponible en la información | Hugging Face |
| ytu-ce-cosmos/modernbert-tr-embed | no disponible en la información | no disponible | turco | no disponible en la información | Hugging Face |

No se dispone en la información proporcionada de datos de rendimiento de los modelos comparables sobre MTEB turco, por lo que no es posible establecer una comparación cuantitativa directa. El propio autor indica que el modelo destila a Qwen3-Reranker-8B con una fracción de los parámetros, lo que sugiere una relación calidad/coste favorable, pero sin cifras verificables.

## Limitaciones y advertencias

- Los NDCG reportados dependen del recuperador de primera etapa: son métricas de reordenación del top-100, no absolutas. Con otro recuperador los resultados variarán.
- El autor advierte de falta de textos largos en el entrenamiento, por lo que el rendimiento en contextos largos (aunque la tokenización admita hasta 8192) puede degradarse.
- La cuantización int8 en ONNX puede introducir pérdida de calidad en el ranking; para casos sensibles se recomienda fp32.
- Solo soporta turco; no es multilingüe.
- Riesgo de alucinación no aplica en sentido generativo (no produce texto), pero sí puede asignar puntuaciones altas a documentos superficialmente similares.
- Sesgos: no documentados por el autor; al derivarse de datos de destilación de Qwen3-Reranker-8B y de conjuntos traducidos automáticamente, puede heredar sesgos de esas fuentes y artefactos de traducción.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los datos de entrenamiento originales (msmarco, squad, fiqa, etc.) si se redistribuye el modelo.
- El repositorio tiene pocas descargas (48) y ningún like en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.
- La model card está en turco y es una traducción/archivo de la original; ante discrepancias, consultar el repositorio de ytu-ce-cosmos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/veripazari/modernbert-tr-reranker
- Modelo original: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-reranker
- Modelo base: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-base
- Recuperador de primera etapa: https://huggingface.co/ytu-ce-cosmos/modernbert-tr-embed
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-Reranker-8B
- Paper de referencia de la pérdida listwise KL: https://proceedings.mlr.press/v130/reddi21a.html
- Plataforma del archivador: https://veripazari.com.tr

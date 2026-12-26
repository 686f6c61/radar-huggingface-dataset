# ridloabelian/nusarag-mmbert-embed-onnx

## Resumen

NusaRAG-mmBERT-Embed v1 es un modelo de embeddings densos para recuperación (retrieval) en indonesio y lenguas regionales de Indonesia, publicado por el usuario ridloabelian. Se construye mediante fine-tuning de jhu-clsp/mmBERT-small, un modelo de arquitectura ModernBERT con contexto nativo de 8.192 tokens y dimensión oculta de 384, especializado en consultas asimétricas propias de RAG: argot de WhatsApp y abreviaturas extremas, mezcla de lenguas regionales (javanés, sundanés, minang, batak, makassar) con inglés e indonesio, y pasajes regulatorios de más de 800 palabras donde la respuesta aparece más allá del token 512.

El modelo aplica Matryoshka Representation Learning con dimensiones anidadas 384 → 256 → 128 → 64, de modo que puede recortarse la dimensión del embedding sin reentrenar, y se distribuye en dos formatos: pesos FP16 en safetensors para SentenceTransformers, y un ONNX cuantizado selectivamente en QUInt8 de 162,85 MB para despliegue en CPU y edge con 26,4 ms por consulta y una paridad de coseno media de 0,99457 frente a FP16. Su relevancia radica en cubrir un hueco habitual: los retrievers multilingües de ventana corta (128-512 tokens) colapsan en pasajes largos y en argot informal indonesio, mientras que este modelo mantiene nDCG@10 de 0,7163-0,7378 incluso en trampas de contexto largo.

La licencia MIT y la disponibilidad en ONNX INT8 lo hacen directamente desplegable en pipelines de RAG con presupuesto de memoria reducido, sin depender de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con RoPE), base jhu-clsp/mmBERT-small |
| Parametros totales | 140.493.696 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens nativos |
| Tipos de cuantizacion | FP16 (safetensors), QUInt8 selectivo (ONNX INT8) |
| Idiomas soportados | id, jv, su, ms, en |
| Licencia | MIT |
| Formato de pesos | safetensors (model.safetensors) y ONNX (onnx/nusarag-mmbert-embed-v1-int8.onnx) |
| Dimension de embedding | 384d con Matryoshka (384 / 256 / 128 / 64) |
| Tamano del repositorio | 0,5 GB |
| Libreria | sentence-transformers |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder ModernBERT de 140,5 millones de parámetros con tamaño de repo de 0,5 GB, atención con RoPE que soporta de forma nativa 8.192 tokens de contexto y dimensión oculta de 384. El fine-tuning se realizó con Matryoshka Representation Learning sobre dimensiones 384 → 256 → 128 → 64 y con una pérdida de tipo Hard-Negative InfoNCE, orientada a consultas de usuario indonesias asimétricas: argot y abreviaturas extremas de WhatsApp, mezcla de código indonesio-inglés con lenguas regionales y pasajes regulatorios o legales largos donde la evidencia está enterrada más allá del token 512.

Los datos de entrenamiento provienen de los conjuntos ridloabelian/nusarag-bench y google-research-datasets/tydiqa, con minería de negativos duros mediante BM25 sobre los splits. La evaluación se hizo con los splits de NusaRAG-Bench y una porción de TyDiQA-ID sin fugas (se eliminaron 49 solapamientos entre train y validación). El modelo se distribuye con definiciones de prompt internas para "query" y "document", lo que permite codificar consultas y documentos de forma asimétrica sin plantillas manuales. La cuantización ONNX no se hizo de forma ingenua: un QUInt8 con reduce_range=True únicamente excluyendo las 44 MatMul dinámicas de atención sufría recorte de valores atípicos en las proyecciones have down mlp.Wo de GeGLU (coseno FP32 vs QUInt8 de 0,8876), por lo que se llevó a cabo una auditoría selectiva de cinco candidatos sobre una sonda mixta de 24 elementos (8 consultas de argot, 8 documentos cortos y 8 documentos largos de 1.536 tokens) para obtener la receta publicada.

## Capacidades

- Generación de embeddings de oración y pasaje para similitud semántica y recuperación densa (feature-extraction).
- Recuperación asimétrica consulta-documento con prompt integrado "query" / "document".
- Contexto largo de 8.192 tokens para codificar documentos extensos sin truncado.
- Representaciones Matryoshka recortables a 384, 256, 128 o 64 dimensiones sin reentrenar.
- Multilingüe en indonesio (id), javanés (jv), sundanés (su), malayo (ms) e inglés (en), incluyendo mezcla de código indonesio-inglés.
- Robustez ante argot informal y abreviaturas extremas de mensajería (WhatsApp).
- Inferencia en CPU y edge mediante el ONNX INT8 incluido (162,85 MB, 26,4 ms/consulta).
- Compatible con Text Embeddings Inference (endpoints_compatible) y con SentenceTransformers.
- No es un modelo generativo: no realiza tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- RAG sobre normativa y documentación legal indonesia: el modelo codifica pasajes regulatorios de más de 800 palabras con ventana de 8.192 tokens, de modo que la evidencia situada más allá del token 512 sigue siendo recuperable; en el split de trampas de contexto largo obtiene nDCG@10 de 0,7163-0,7378 frente al colapso de los modelos de 128 tokens.
- Atención al cliente con mensajes informales: el fine-tuning sobre argot de WhatsApp y abreviaturas permite indexar conversaciones de usuario y recuperar pasajes relevantes con nDCG@10 de 0,819-0,8368 en el split de slang asimétrico.
- Recuperación multirregional en Indonesia: soporta consultas que mezclan javanés, sundanés, minang, batak o makassar con indonesio e inglés, con 0,824-0,8352 de nDCG@10 en el split regional code-mix, adecuado para bases de conocimiento provinciales o bilingües.
- Búsqueda de preguntas y respuestas sobre TyDiQA-ID: como retriever de primera etapa en un pipeline de QA en indonesio, alcanza 0,9396-0,9416 de nDCG@10 en validación de TyDiQA-ID.
- Despliegue en edge o servidor sin GPU: el ONNX INT8 de 162,85 MB con 26,4 ms por consulta en CPU permite servir recuperación densa en servicios con presupuesto reducido, manteniendo 0,984-0,99457 de paridad de coseno con FP16.
- Indexación con presupuesto de almacenamiento ajustado: gracias a Matryoshka, se puede usar la versión de 64d (0,7352-0,7461 de nDCG@10 en slang y code-mix) en una primera etapa rápida y reordenar con la de 384d o con un modelo reranker.
- Higiene de datos y deduplicación semántica en corpus indonesios: la dimensión 384d FP16/INT8 permite calcular similitud entre documentos largos sin truncar a 512 tokens.
- Integración en pipelines de búsqueda híbrida: la model card recomienda combinarlo con BM25 o con ridloabelian/nusarag-qwen3-reranker-0.6b para mejorar la precisión de segunda etapa sobre paráfrasis y cláusulas de exclusión sutiles.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados externamente) en NusaRAG-Bench + TyDiQA-ID sin fugas. Métrica: nDCG@10, con Recall@10 entre paréntesis donde la model card lo aporta.

| Modelo / precision | test_asymmetric_slang (n=500) | test_regional_codemix (n=500) | test_long_context_traps (n=300, respuesta >=660 palabras) | tydiqa_id_validation (n=565) |
|---|---|---|---|---|
| mmBERT-small sin entrenar | 0,2947 | 0,2334 | 0,0000 | 0,2066 |
| BM25Okapi (línea base léxica) | 0,8791 (0,9440 R@10) | 0,8734 (0,9460 R@10) | 0,8890 (0,9433 R@10) | 0,9166 (0,9646 R@10) |
| LazarusNLP/all-indo-e5-small-v4 (128 tokens) | 0,8266 (0,9560 R@10) | 0,8100 (0,9540 R@10) | 0,0488 (0,0000 R@1 / 0,1367 R@10) | 0,9747 (0,9965 R@10) |
| NusaRAG-mmBERT (PyTorch FP16, 384d) | 0,8368 (0,9560 R@10) | 0,8352 (0,9520 R@10) | 0,7078 (0,8200 R@10) | 0,9416 (0,9805 R@10) |
| NusaRAG-mmBERT (PyTorch FP16, 256d) | 0,8204 (0,9520 R@10) | 0,8208 (0,9640 R@10) | 0,7378 (0,8433 R@10) | 0,9401 (0,9788 R@10) |
| NusaRAG-mmBERT (INT8 ONNX, 384d) | 0,8190 (0,9480 R@10) | 0,8240 (0,9500 R@10) | 0,6952 (0,8167 R@10) | 0,9396 (0,9770 R@10) |
| NusaRAG-mmBERT (INT8 ONNX, 256d) | 0,8058 (0,9420 R@10) | 0,8144 (0,9520 R@10) | 0,7163 (0,8367 R@10) | 0,9381 (0,9805 R@10) |
| NusaRAG-mmBERT (INT8 ONNX, 128d) | 0,7990 (0,9200 R@10) | 0,8108 (0,9320 R@10) | 0,6703 (0,8000 R@10) | 0,9298 (0,9752 R@10) |
| NusaRAG-mmBERT (INT8 ONNX, 64d) | 0,7352 (0,8760 R@10) | 0,7461 (0,8840 R@10) | 0,5804 (0,7133 R@10) | 0,8949 (0,9611 R@10) |

Observaciones del autor: los modelos densos de ventana corta (128 tokens) colapsan en las trampas de contexto largo (0,0488 de nDCG@10 y 0,0000 de Recall@1 para all-indo-e5-small-v4), mientras que NusaRAG-mmBERT alcanza 0,7378 (FP16 256d) y 0,7163 (ONNX 256d) y captura el documento relevante en Top-10 en alrededor del 95% de las consultas de argot y regionales. BM25Okapi es fuerte en la primera etapa léxica sobre agregados de dominio sintéticos, por lo que se recomienda fusión híbrida BM25 + NusaRAG o el emparejamiento con el reranker del mismo autor. Importante: estos resultados son declarados por el autor y figuran como "verified: false" en el model-index.

## Requisitos de hardware

- VRAM estimada para inferencia FP16: alrededor de 0,3 GB solo para los pesos (140,5 millones de parámetros), más el overhead de activaciones según el batch y la longitud de secuencia; para 8.192 tokens conviene prever varios GB adicionales durante el prefill.
- VRAM estimada para inferencia ONNX INT8: 162,85 MB de pesos, apta para CPU y dispositivos con memoria muy limitada.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM es suficiente para FP16; el modelo es de gama pequeña, por lo que A100, H100, L4 o RTX 4090 resultan sobredimensionadas salvo por volumen de throughput.
- Cabe en GPU de consumo: sí, en tarjetas consumer como RTX 3060, RTX 4060, RTX 4070 o superiores, y en la práctica también en CPU mediante el ONNX INT8.
- Opciones de despliegue: SentenceTransformers (PyTorch), ONNX Runtime, Text Embeddings Inference (endpoints_compatible) y llama.cpp/Ollama no están indicados en la información disponible; la model card incluye un inference_example.py en Python puro como fallback.
- Latencia y throughput: 26,4 ms por consulta en CPU con el ONNX INT8; el resto de cifras de latencia y throughput no están disponibles.
- Paridad de cuantización: coseno medio de 0,99457 entre FP32 y QUInt8 selectivo, con mínimo de 0,987048 en consultas de argot, documentos cortos y documentos largos de 1.536 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Retriever indonesio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaRAG-mmBERT-Embed v1 (ONNX/FP16) | 140,5 M (384d, Matryoshka 384/256/128/64) | 8.192 tokens | Sí, con splits propios y ONNX INT8 | MIT | Hugging Face, ONNX incluido |
| jhu-clsp/mmBERT-small | 140,5 M (dimensión oculta 384) | 8.192 tokens | Base sin fine-tuning de retrieval | no disponible en la información | Hugging Face |
| LazarusNLP/all-indo-e5-small-v4 | no disponible en la información | 128 tokens | Sí; 0,9747 nDCG@10 en TyDiQA-ID, 0,0488 en contexto largo | no disponible en la información | Hugging Face |
| BM25Okapi | no aplica (léxico) | sin límite de contexto | No es denso; 0,8890 en contexto largo pero requiere coincidencia léxica | no aplica | Librería estándar |
| ridloabelian/nusarag-qwen3-reranker-0.6b | 0,6 B (reranker) | no disponible | Complemento de segunda etapa, no retriever | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Los benchmarks del model-index están marcados como no verificados ("verified: false"); proceden del autor y no han sido reproducidos de forma independiente.
- BM25Okapi supera al modelo en los splits de slang (0,8791 frente a 0,8368) y regional code-mix (0,8734 frente a 0,8352), y también en contexto largo (0,8890 frente a 0,7378); el modelo no debe asumirse superior a una búsqueda léxica en todos los escenarios.
- En TyDiQA-ID, all-indo-e5-small-v4 obtiene mejor nDCG@10 (0,9747 frente a 0,9416); el modelo destaca sobre todo en contexto largo y en consultas informales, no en QA formal.
- Uso de la dimensión 64d degrada notablemente la calidad (0,5804 en contexto largo y 0,7352 en slang); solo es recomendable en primera etapa o como índice comprimido con reordenación posterior.
- El modelo está limitado a cinco idiomas (id, jv, su, ms, en); el rendimiento en otras lenguas no está documentado.
- Las consultas de evaluación están en indonesio; el comportamiento fuera de ese dominio lingüístico y de los registros evaluados no está garantizado.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución de aviso de copyright; no hay restricciones de uso comercial documentadas.
- Al ser un modelo de embeddings, no genera texto ni decide: los errores de alucinación deben gestionarse en el generador posterior del pipeline RAG.
- La cuantización ONNX requiere la receta selectiva del autor; una cuantización QUInt8 ingenua degrada la paridad (coseno 0,8876 frente a 0,99457).
- Sesgos específicos de datos no documentados; el argot y las lenguas regionales cubiertas se limitan a los presentes en NusaRAG-Bench y TyDiQA.
- No se ha documentado rendimiento en vLLM, llama.cpp ni Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusarag-mmbert-embed-onnx
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset de evaluación: https://huggingface.co/datasets/ridloabelian/nusarag-bench
- Dataset TyDiQA: https://huggingface.co/datasets/google-research-datasets/tydiqa
- Reranker complementario: https://huggingface.co/ridloabelian/nusarag-qwen3-reranker-0.6b
- Script de inferencia: inference_example.py (incluido en el repositorio del modelo)
- Artículo referenciado (arXiv:2612.31735): no se ha encontrado enlace directo en la información disponible; referencia en los tags del modelo.

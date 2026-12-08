# ridloabelian/nusarag-mmbert-embed-onnx

## Resumen

NusaRAG-mmBERT-Embed v1 es un modelo de embeddings densos (retriever bi-encoder) especializado en recuperación de información aumentada (RAG) para indonesio y sus variantes regionales. Lo desarrolla el usuario independiente ridloabelian y se construye mediante fine-tuning de `jhu-clsp/mmBERT-small`, un modelo de arquitectura ModernBERT con 140,5 millones de parámetros y una ventana de contexto nativa de 8.192 tokens. El objetivo es resolver un problema concreto: los retrievers densos habituales para indonesio truncan las entradas a 128-512 tokens, lo que provoca un colapso casi total cuando la respuesta relevante aparece en pasajes legales o regulatorios largos.

El modelo incorpora Matryoshka Representation Learning, de modo que un único embedding de 384 dimensiones puede recortarse a 256, 128 o 64 dimensiones manteniendo un rendimiento razonable, lo que abarata el almacenamiento y la búsqueda en índices vectoriales. Se distribuye en dos formatos: pesos FP16 en safetensors para SentenceTransformers y un ONNX cuantizado selectivamente a int8 de 162,85 MB pensado para inferencia en CPU y en el navegador.

La relevancia actual radica en que cubre registros lingüísticos que los modelos multilingües genéricos manejan mal: jerga de WhatsApp, abreviaturas extremas, mezcla de código indonesio-inglés y lenguas regionales como javanés, sundanés, minang, batak y makassar. La licencia MIT facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder bi-direccional, RoPE nativo) |
| Parametros totales | 140.493.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | FP16 (safetensors), int8 selectivo (ONNX QUInt8) |
| Idiomas soportados | indonesio (id), javanes (jv), sundanés (su), malayo (ms), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16), ONNX (int8) |

## Arquitectura y entrenamiento

El modelo parte de `jhu-clsp/mmBERT-small`, un encoder ModernBERT de 384 dimensiones ocultas con atención RoPE que soporta de forma nativa 8.192 tokens. Sobre esa base se aplica fine-tuning con Matryoshka Representation Learning, que entrena el embedding para que sus primeras 256, 128 y 64 dimensiones sean recortables sin reentrenar, y con una pérdida Hard-Negative InfoNCE. Los negativos duros se minaron con BM25 sobre el corpus, y en el caso de TyDiQA-ID se eliminaron 49 solapamientos entre train y validación antes del minado para evitar filtración.

El entrenamiento se orienta a consultas asimétricas de usuario indonesio: jerga de WhatsApp, abreviaturas extremas, mezcla indonesio-inglés y lenguas regionales, frente a pasajes de documento largos (más de 800 palabras) donde la respuesta está más allá del token 512. El modelo define prompts integrados `"query"` y `"document"` para el modo asimétrico. La cuantización ONNX no es ingenua: se auditaron cinco recetas y se seleccionó `C2_no_reduce_fp32_attn_mlp_wo`, que mantiene 66 nodos en FP32 (las proyecciones de atención y las down-projections `mlp.Wo` de GeGLU) para evitar el clipping de activaciones que degradaba la paridad coseno a 0,8876 con cuantización completa. La receta final alcanza una paridad coseno media de 0,99457 y mínima de 0,987048.

## Capacidades

- Generación de embeddings densos para búsqueda semántica y recuperación (feature-extraction, sentence-similarity).
- Recuperación asimétrica consulta-documento con prompts `"query"` y `"document"`.
- Matryoshka: un solo embedding recortable a 384, 256, 128 o 64 dimensiones.
- Manejo de contexto largo: hasta 8.192 tokens, con rendimiento mantenido en pasajes de más de 660 palabras.
- Comprensión de jerga indonesia de WhatsApp y abreviaturas extremas.
- Comprensión de mezcla de código indonesio-inglés en dominios corporativo y financiero.
- Cobertura de lenguas regionales: javanés, sundanés, minang, batak, makassar.
- Inferencia en CPU y en navegador mediante ONNX int8 (26,4 ms por consulta en CPU).
- No soporta tool calling, agentes ni generación de texto: es un encoder de embeddings, no un modelo generativo.

## Casos de uso

- RAG sobre documentación regulatoria y legal indonesia: el modelo mantiene 0,7378 nDCG@10 (FP16 d256) en pasajes de más de 660 palabras donde los retrievers de 128 tokens caen a 0,0488. Se usaría como primera etapa de recuperación sobre un corpus de normativa.
- Atención al cliente en indonesio coloquial: indexar FAQ y tickets históricos con jerga de WhatsApp y abreviaturas, y recuperar la respuesta correcta ante consultas informales. El modelo captura el documento oro en Top-10 en aproximadamente el 95 % de las consultas de jerga.
- Búsqueda en lenguas regionales: desplegar búsqueda semántica sobre contenido en javanés, sundanés o malayo sin necesidad de un modelo por idioma, gracias a la cobertura multilingüe del fine-tuning.
- Despliegue en el borde o en navegador: el ONNX int8 de 162,85 MB con 26,4 ms por consulta en CPU permite búsqueda semántica local en aplicaciones web o móviles sin GPU.
- Indexación económica a gran escala: usar el recorte Matryoshka a 128 o 64 dimensiones para reducir el tamaño del índice vectorial; a 64 dimensiones el modelo aún alcanza 0,7352 nDCG@10 en jerga y 0,8949 en TyDiQA-ID.
- Pipeline híbrido BM25 + denso: combinar la recuperación léxica (fuerte en solapamiento de términos exactos) con este retriever denso para consultas parafraseadas, y opcionalmente añadir el reranker `ridloabelian/nusarag-qwen3-reranker-0.6b`.
- Filtrado semántico en dominios financieros con mezcla indonesio-inglés: emparejar consultas de usuarios con cláusulas contractuales o productos financieros.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (nDCG@10, con Recall@10 entre paréntesis cuando se indica).

| Modelo / precision | test_asymmetric_slang (n=500) | test_regional_codemix (n=500) | test_long_context_traps (n=300) | tydiqa_id_validation (n=565) |
|---|---|---|---|---|
| mmBERT-small sin ajustar | 0,2947 | 0,2334 | 0,0000 | 0,2066 |
| BM25Okapi (baseline léxico) | 0,8791 (0,9440 R@10) | 0,8734 (0,9460 R@10) | 0,8890 (0,9433 R@10) | 0,9166 (0,9646 R@10) |
| all-indo-e5-small-v4 (128 tok) | 0,8266 (0,9560 R@10) | 0,8100 (0,9540 R@10) | 0,0488 (0,1367 R@10) | 0,9747 (0,9965 R@10) |
| NusaRAG-mmBERT FP16 384d | 0,8368 (0,9560 R@10) | 0,8352 (0,9520 R@10) | 0,7078 (0,8200 R@10) | 0,9416 (0,9805 R@10) |
| NusaRAG-mmBERT FP16 256d | 0,8204 (0,9520 R@10) | 0,8208 (0,9640 R@10) | 0,7378 (0,8433 R@10) | 0,9401 (0,9788 R@10) |
| NusaRAG-mmBERT INT8 ONNX 384d | 0,8190 (0,9480 R@10) | 0,8240 (0,9500 R@10) | 0,6952 (0,8167 R@10) | 0,9396 (0,9770 R@10) |
| NusaRAG-mmBERT INT8 ONNX 256d | 0,8058 (0,9420 R@10) | 0,8144 (0,9520 R@10) | 0,7163 (0,8367 R@10) | 0,9381 (0,9805 R@10) |
| NusaRAG-mmBERT INT8 ONNX 128d | 0,7990 (0,9200 R@10) | 0,8108 (0,9320 R@10) | 0,6703 (0,8000 R@10) | 0,9298 (0,9752 R@10) |
| NusaRAG-mmBERT INT8 ONNX 64d | 0,7352 (0,8760 R@10) | 0,7461 (0,8840 R@10) | 0,5804 (0,7133 R@10) | 0,8949 (0,9611 R@10) |

Nota del autor: la evaluación se realizó sobre `ridloabelian/nusarag-bench` y TyDiQA-ID con separación estricta de clusters, consultas y pasajes. La ventaja principal frente a `all-indo-e5-small-v4` está en contexto largo (0,7378 frente a 0,0488 nDCG@10), mientras que este último mantiene mejor rendimiento en TyDiQA-ID (0,9747 frente a 0,9416).

## Requisitos de hardware

- VRAM estimada para FP16: aproximadamente 0,3 GB de pesos más activaciones; cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna sirve; RTX 4090, A100 o H100 no son necesarias y solo aportan throughput. Una RTX 3060 o superior es suficiente.
- Cabe en GPU consumer: sí, en todas las GPU consumer con 2 GB o más de VRAM, y también en CPU.
- Despliegue: sentence-transformers (PyTorch), ONNX Runtime con `CPUExecutionProvider` o `CUDAExecutionProvider`, text-embeddings-inference (tag `text-embeddings-inference` y `endpoints_compatible`), y exportación a GGUF para llama.cpp no está documentada.
- Latencia: 26,4 ms por consulta en CPU con ONNX int8. El throughput en GPU no está publicado.
- Almacenamiento: repo de 0,5 GB; el ONNX int8 ocupa 162,85 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ventaja principal | Licencia |
|---|---|---|---|---|
| NusaRAG-mmBERT-Embed v1 | 140,5 M | 8.192 | Contexto largo y jerga indonesia; Matryoshka y ONNX int8 | MIT |
| LazarusNLP/all-indo-e5-small-v4 | no disponible | 128 | Mejor en TyDiQA-ID (0,9747 nDCG@10); colapsa en contexto largo (0,0488) | no disponible |
| BM25Okapi (baseline léxico) | n/a | n/a | Fuerte en solapamiento de términos exactos; no capta paráfrasis | n/a |
| mmBERT-small sin ajustar | 140,5 M | 8.192 | Base multilingüe; rendimiento muy bajo sin fine-tuning | no disponible |

## Limitaciones y advertencias

- El modelo es un encoder de embeddings: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- BM25Okapi supera al modelo en las tres suites de jerga y contexto largo en nDCG@10 (por ejemplo, 0,8791 frente a 0,8368 en slang); el modelo aporta valor sobre todo en paráfrasis y contexto largo, y el autor recomienda combinarlo con BM25 o con un reranker.
- `all-indo-e5-small-v4` supera a este modelo en TyDiQA-ID (0,9747 frente a 0,9416), por lo que en preguntas cortas de dominio general puede no ser la mejor opción.
- El recorte Matryoshka a 64 dimensiones degrada notablemente el rendimiento (0,7352 en slang, 0,5804 en contexto largo).
- La cuantización int8 introduce una pérdida pequeña pero medible: la paridad coseno mínima es 0,987048 y el nDCG@10 baja entre 0,01 y 0,02 puntos en la mayoría de suites.
- La cobertura de lenguas regionales se limita a lo visto en entrenamiento (javanés, sundanés, minang, batak, makassar); otras lenguas de Indonesia no están garantizadas.
- Riesgo de sesgo y alucinación de recuperación: al ser un retriever, puede devolver pasajes léxicamente plausibles pero semánticamente incorrectos; conviene un reranker en producción.
- Licencia MIT: permite uso comercial, pero el modelo base `jhu-clsp/mmBERT-small` debe verificarse por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente de los resultados.
- Los benchmarks son autoinformados por el autor sobre su propio conjunto `nusarag-bench`, lo que introduce un posible sesgo de diseño.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusarag-mmbert-embed-onnx
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Reranker complementario: https://huggingface.co/ridloabelian/nusarag-qwen3-reranker-0.6b
- Dataset de evaluación: https://huggingface.co/datasets/ridloabelian/nusarag-bench
- Dataset TyDiQA: https://huggingface.co/datasets/google-research-datasets/tydiqa
- Modelo comparado: https://huggingface.co/LazarusNLP/all-indo-e5-small-v4
- Ejemplo de inferencia: https://huggingface.co/ridloabelian/nusarag-mmbert-embed-onnx/blob/main/inference_example.py

# ridloabelian/nusarag-mmbert-embed-onnx

## Resumen

NusaRAG-mmBERT-Embed v1 es un modelo de recuperación densa (text embeddings) especializado en indonesio, desarrollado por el usuario de Hugging Face ridloabelian y publicado con licencia MIT. Está pensado para sistemas RAG (Retrieval-Augmented Generation) sobre consultas asimétricas de usuario en indonesio coloquial, jerga de WhatsApp, abreviaturas extremas, mezcla de códigos indonesio-inglés y pasajes regulatorios largos de más de 800 palabras. Deriva de jhu-clsp/mmBERT-small, un transformer de arquitectura ModernBERT con contexto nativo de 8.192 tokens y dimensión oculta de 384.

El modelo resuelve un problema concreto: los retrievers densos indonesios habituales tienen ventanas de contexto de 128 a 512 tokens y fallan cuando la respuesta está enterrada en documentos largos o cuando la consulta usa registros muy informales. NusaRAG-mmBERT aplica Matryoshka Representation Learning (384 → 256 → 128 → 64 dimensiones) y entrenamiento con InfoNCE y negativos duros sobre consultas asimétricas. Se distribuye tanto en pesos safetensors FP16 para SentenceTransformers como en un ONNX INT8 selectivo de 162,85 MB listo para navegador o edge, con una latencia declarada de 26,4 ms por consulta en CPU.

Es relevante ahora porque combina contexto largo (8K), multilingüismo regional (indonesio, javanés, sundanés, malayo e inglés) y despliegue ligero en entornos sin GPU, algo poco habitual en retrievers de este tamaño (140,49 millones de parámetros).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder, RoPE nativo para contexto largo) |
| Parametros totales | 140.493.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | FP16 (PyTorch safetensors) e INT8 selectivo QUInt8 (ONNX) |
| Idiomas soportados | id (indonesio), jv (javanés), su (sundanés), ms (malayo), en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (INT8) |
| Dimension de embedding | 384 (Matryoshka: 256, 128, 64) |
| Tarea | sentence-similarity / feature-extraction |
| Modelo base | jhu-clsp/mmBERT-small |
| Tamano del repositorio | 0,5 GB |
| Libreria | sentence-transformers |

## Arquitectura y entrenamiento

El modelo se construye sobre jhu-clsp/mmBERT-small, un encoder de arquitectura ModernBERT con atención de contexto largo mediante RoPE y una dimensión oculta de 384. Sobre esa base se ha realizado un ajuste fino con Matryoshka Representation Learning, que entrena la representación de forma anidada para que los primeros 256, 128 y 64 componentes sigan siendo utilizables como embeddings completos, a costa de una degradación controlada de calidad. El objetivo de entrenamiento declarado es Hard-Negative InfoNCE, con negativos duros minados mediante BM25, orientado a consultas asimétricas de usuario final.

Los datos de entrenamiento no se detallan en número de tokens en la información disponible. La model card menciona que el entrenamiento cubre jerga y abreviaturas extremas de WhatsApp, lenguas regionales y code-mixing indo-inglés (javanés, sundanés, minang, batak, makassar junto con inglés corporativo y financiero), y pasajes regulatorios y legales de más de 800 palabras donde la respuesta aparece más allá del token 512. La evaluación se realiza sobre NusaRAG-Bench, con separaciones estrictas de clúster, consulta y pasaje (solapamiento cero), y sobre TyDiQA-ID con eliminación de 49 solapamientos de entrenamiento antes de minar negativos duros.

La cuantización ONNX se realizó mediante un estudio selectivo: un QUInt8 ingenuo con reduce_range=True provocaba recorte de valores atípicos en las proyecciones MLP.Wo de GeGLU de ModernBERT, con una similitud coseno de 0,8876 frente a FP32. La receta selectiva final alcanza una paridad coseno media de 0,99457 (mínimo 0,987048) frente a FP32.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación densa.
- Recuperación asimétrica consulta-documento con prompts integrados "query" y "document".
- Contexto largo de hasta 8.192 tokens, adecuado para pasajes regulatorios y legales largos.
- Embeddings comprimibles en dimensiones Matryoshka (384, 256, 128, 64) manteniendo capacidad de recuperación.
- Manejo de jerga indonesia, abreviaturas extremas y registros informales de mensajería.
- Code-mixing indonesio-inglés y cobertura de lenguas regionales (javanés, sundanés, malayo).
- Distribución en ONNX INT8 para inferencia en CPU y entornos edge o navegador.
- Compatibilidad con text-embeddings-inference y endpoints de Hugging Face.
- No está documentado como modelo generativo: no realiza tool calling, razonamiento multi-paso ni atención sobre audio o visión.

## Casos de uso

- Búsqueda semántica en documentación regulatoria: el modelo cubre pasajes de más de 800 palabras donde la respuesta está más allá del token 512; un retriever con ventana de 128 tokens colapsa en esta tarea (0,0488 nDCG@10) frente a los 0,7378 con FP16 d256, por lo que es apto para normativa financiera, legal o de salud en indonesio.
- Atención al cliente sobre WhatsApp: las consultas en jerga y abreviaturas extremas alcanzan 0,8368 nDCG@10 en FP16 en el conjunto de slang asimétrico; se usaría como primer recuperador para enlazar la consulta del usuario con artículos de ayuda.
- RAG multilingüe regional: cubre javanés, sundanés, malayo e inglés, útil para bases de conocimiento que mezclan lenguas locales con terminología inglesa en un corpus único.
- Despliegue en navegador o edge: el ONNX INT8 selectivo de 162,85 MB permite ejecutar la recuperación completamente en cliente, con paridad coseno media 0,99457 y latencia de 26,4 ms por consulta en CPU.
- Búsqueda híbrida de precisión: la model card recomienda combinarlo con BM25 o con el reranker ridloabelian/nusarag-qwen3-reranker-0.6b para eliminar falsos positivos por coincidencia léxica superficial.
- Indexación de bajo coste en producción: la reducción Matryoshka a 64 dimensiones (0,7352 nDCG@10 en slang INT8) permite almacenar índices vectores con coste de memoria 6 veces menor que en 384 dimensiones.
- Moderación o clasificación de contenido: los embeddings soportan comparación de similitud para deduplicación de preguntas y detección de consultas recurrentes en sistemas de tickets.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre NusaRAG-Bench y TyDiQA-ID, con métrica nDCG@10 y R@10 entre paréntesis:

| Modelo / precisión | test_asymmetric_slang (n=500) | test_regional_codemix (n=500) | test_long_context_traps (n=300) | tydiqa_id_validation (n=565) |
|---|---|---|---|---|
| mmBERT-small sin ajuste | 0,2947 | 0,2334 | 0,0000 | 0,2066 |
| BM25Okapi (línea base léxica) | 0,8791 (0,9440) | 0,8734 (0,9460) | 0,8890 (0,9433) | 0,9166 (0,9646) |
| all-indo-e5-small-v4 (128 tokens) | 0,8266 (0,9560) | 0,8100 (0,9540) | 0,0488 (R@1 0,0000 / R@10 0,1367) | 0,9747 (0,9965) |
| NusaRAG-mmBERT FP16 384d | 0,8368 (0,9560) | 0,8352 (0,9520) | 0,7078 (0,8200) | 0,9416 (0,9805) |
| NusaRAG-mmBERT FP16 256d | 0,8204 (0,9520) | 0,8208 (0,9640) | 0,7378 (0,8433) | 0,9401 (0,9788) |
| NusaRAG-mmBERT INT8 ONNX 384d | 0,8190 (0,9480) | 0,8240 (0,9500) | 0,6952 (0,8167) | 0,9396 (0,9770) |
| NusaRAG-mmBERT INT8 ONNX 256d | 0,8058 (0,9420) | 0,8144 (0,9520) | 0,7163 (0,8367) | 0,9381 (0,9805) |
| NusaRAG-mmBERT INT8 ONNX 128d | 0,7990 (0,9200) | 0,8108 (0,9320) | 0,6703 (0,8000) | 0,9298 (0,9752) |
| NusaRAG-mmBERT INT8 ONNX 64d | 0,7352 (0,8760) | 0,7461 (0,8840) | 0,5804 (0,7133) | 0,8949 (0,9611) |

## Requisitos de hardware

- Pesos FP16 safetensors: 140,49 millones de parámetros, aproximadamente 280 MB en semiprecisión; la VRAM con activaciones y batch moderado ronda 0,5 a 1 GB en GPU, y es viable en CPU.
- ONNX INT8 selectivo: 162,85 MB, con latencia declarada de 26,4 ms por consulta en CPU, sin necesidad de GPU.
- Cabe en GPU de consumo: cualquier GPU con 2 GB o más de VRAM, incluidas RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas; el modelo no requiere A100 ni H100.
- Opciones de despliegue: sentence-transformers en PyTorch, onnxruntime (CPU o GPU) para el ONNX INT8, Text Embeddings Inference (compatible con endpoints), y servidores ligeros con Python puro de respaldo (inference_example.py). No se menciona soporte de vLLM ni llama.cpp, lógicos en modelos generativos pero no en un encoder.
- El índice vectorial puede construirse con 384 dimensiones (1.536 bytes por vector en FP32) o con Matryoshka a 64 dimensiones (256 bytes por vector), reduciendo el coste de almacenamiento a una cuarta parte de 384d.
- Throughput estimado: no disponible; solo se publica latencia de 26,4 ms por consulta en CPU con ONNX INT8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 slang / largo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaRAG-mmBERT-Embed (este) | 140,49 M | 8.192 tokens | 0,8368 FP16 / 0,7378 FP16 d256 (largo) | MIT | HF (safetensors + ONNX INT8) |
| all-indo-e5-small-v4 | no disponible | 128 tokens | 0,8266 / 0,0488 (largo) | no disponible | HF |
| BM25Okapi | no aplica | sin límite de tokens (léxico) | 0,8791 / 0,8890 (largo) | Apache 2.0 | Implementación estándar |

BM25 supera en nDCG@10 en consultas con coincidencia léxica exacta, pero no captura paráfrasis ni sinónimos; el modelo declara que la combinación híbrida con BM25 o con el reranker nusarag-qwen3-reranker-0.6b da la mejor precisión de dos etapas. En documentos largos, el retriever de 128 tokens de all-indo-e5-small-v4 cae a 0,0488 nDCG@10 frente a 0,7378 del modelo, diferencia de más de 14 puntos. En TyDiQA-ID, all-indo-e5-small-v4 obtiene mejor resultado (0,9747 frente a 0,9416), según los datos del autor.

## Limitaciones y advertencias

- Los resultados de benchmark son declarados por el autor y no están verificados (verified: false), y el autor, las consultas de las pruebas y los datos proceden del mismo origen; posibles sesgos de optimización sobre NusaRAG-Bench.
- El conjunto de pruebas es sintético en parte (n=300 a 500 por tarea) y está centrado en indonesio; la generalización a otros dominios o idiomas no se ha validado.
- En TyDiQA-ID, all-indo-e5-small-v4 rinde mejor que NusaRAG-mmBERT; en consultas estandarizadas no coloquiales, el modelo base más pequeño puede ser la opción más precisa.
- La reducción Matryoshka a 64 dimensiones reduce la recuperación en slang a 0,7352 nDCG@10 (INT8), un 10% menos que en 384d; usar la dimensión reducida solo si el coste de memoria lo exige.
- El ONNX INT8 reduce la calidad frente a FP16 en todas las tareas (pérdida típica de 0,01 a 0,03 puntos nDCG@10); si se busca precisión máxima, usar FP16.
- Puede heredar sesgos de mmBERT-small en lenguas minorizadas como javanés o sundanés, y no se informa de auditorías de sesgo.
- Como modelo de embeddings, no genera texto ni tiene capacidad de detección de alucinación; los errores se manifiestan como recuperación del documento incorrecto, no como texto inventado.
- Uso comercial permitido bajo licencia MIT, siempre que se conserve el aviso de copyright; comprobar la licencia del modelo base jhu-clsp/mmBERT-small (no detallada en la información proporcionada).
- No soporta tool calling, razonamiento multi-paso ni entradas multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusarag-mmbert-embed-onnx
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Reranker recomendado: https://huggingface.co/ridloabelian/nusarag-qwen3-reranker-0.6b
- Conjunto de evaluación: https://huggingface.co/datasets/ridloabelian/nusarag-bench
- TyDiQA: https://huggingface.co/datasets/google-research-datasets/tydiqa
- Paper de referencia (arXiv:2612.31735): https://arxiv.org/abs/2612.31735

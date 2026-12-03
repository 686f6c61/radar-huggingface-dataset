# ThakiCloud/ThakiEdu-Embedding-KO-v0.1

## Resumen

ThakiEdu-Embedding-KO-v0.1 es un modelo de embeddings de frases especializado en la recuperación de artículos de leyes coreanas (statute retrieval), desarrollado por ThakiCloud. Se trata de un fine-tune de BAAI/bge-m3, un transformer XLM-RoBERTa de 24 capas y 1024 dimensiones que emplea pooling CLS seguido de normalización L2. El modelo se publica como vista previa de investigación (research preview) y su propósito declarado es mejorar la recuperación de fragmentos normativos en coreano dentro de corpus legales de gran tamaño.

La relevancia del modelo es acotada y muy específica: sobre un corpus de 207.591 artículos legales alcanza Recall@10 de 0,804 frente a 0,277 del bge-m3 original, una mejora de +0,526 puntos con un intervalo de confianza del 95% de [0,483, 0,572]. Sin embargo, en seis benchmarks públicos de recuperación general en coreano promedia 0,023 puntos de nDCG@10 por debajo del modelo base, con una caída significativa en MIRACL (−0,105). No es, por tanto, una mejora generalista de embeddings, sino un especialista en recuperación de normativa.

Con 567.754.752 parámetros, ventana máxima de 512 tokens, licencia MIT y pesos en safetensors y ONNX FP32, el modelo está pensado para integrarse en pipelines de recuperación legal (RAG sobre legislación coreana) más que como sustituto del embedding base en dominios generales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer XLM-RoBERTa (24 capas, 1024 dimensiones), pooling CLS + normalización L2 |
| Parámetros totales | 567.754.752 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | ONNX FP32 incluido; no se publica build INT8 (el export INT8 dio solapamiento medio @10 de 0,904 frente a FP32, sin equivalencia de ranking establecida) |
| Idiomas soportados | Coreano (ko) |
| Licencia | MIT |
| Formato de pesos | Safetensors (sentence-transformers) y ONNX FP32 (`onnx/model_fp32.onnx` + `model_fp32.onnx_data`) |

## Arquitectura y entrenamiento

El modelo parte de BAAI/bge-m3, un encoder XLM-RoBERTa de 24 capas con representaciones de 1024 dimensiones. ThakiCloud lo ajusta mediante fine-tuning para una tarea concreta de recuperación de artículos de ley en coreano. La configuración de inferencia fija pooling CLS y normalización L2, sin prefijo de instrucción, y una longitud máxima de 512 tokens. El formato de consulta empleado tanto en entrenamiento como en evaluación es `pregunta + "\n" + primeros 1000 caracteres del pasaje`, un detalle crítico porque el modelo depende de ese contexto inicial para rendir.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en modelos de embeddings). La evaluación se realizó sobre 458 consultas con un único artículo dorado cada una, con el corpus completo de 207.591 artículos. Se entrenaron tres semillas (28, 29 y 30), con Recall@10 estable en el rango 0,799–0,806, aunque Recall@1 varió entre 0,373 y 0,465. El checkpoint publicado es la semilla 29, seleccionada con una regla fijada antes de observar resultados (mediana de Recall@10 entre semillas). El modelo se distribuye además con un export ONNX FP32 cuya similitud coseno frente a la versión sentence-transformers es 1,0 en el conjunto de comprobación del autor.

## Capacidades

- Generación de embeddings de frases y pasajes en coreano para búsqueda semántica y recuperación densa.
- Recuperación especializada de artículos de ley coreanos cuando la consulta incluye pregunta más el inicio del pasaje.
- Similitud semántica entre consultas y documentos legales (pipeline `sentence-similarity`).
- Inferencia en CPU mediante ONNX Runtime (modelo FP32) además de sentence-transformers.
- Compatibilidad con Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles.
- Soporte multilingüe: limitado al coreano según la model card (idioma declarado `ko`); el backbone XLM-RoBERTa es multilingüe, pero no se documenta rendimiento en otros idiomas.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio: es un modelo de embeddings, no generativo.

## Casos de uso

- RAG sobre legislación coreana: indexar los 207.591 artículos de un corpus normativo y recuperar el artículo relevante para una consulta formulada como pregunta más extracto, aprovechando el Recall@10 de 0,804. Es el escenario para el que fue entrenado y donde supera claramente al bge-m3 base.
- Asistentes jurídicos internos: alimentar un pipeline de recuperación que devuelva el artículo exacto antes de que un LLM redacte la respuesta, con la ventaja de que la recuperación es determinista y auditable.
- Búsqueda en bases de datos normativas para despachos y departamentos legales: consultas semánticas sobre articulado en lugar de coincidencia exacta de términos.
- Sistemas de cumplimiento normativo (compliance): localizar la cláusula aplicable a una situación descrita en lenguaje natural, siempre que la consulta incluya el inicio del pasaje.
- Evaluación comparativa de embeddings legales: servir como referencia especializada frente a bge-m3 en experimentos de recuperación de normativa coreana.
- Despliegue en CPU sin GPU: el export ONNX FP32 permite ejecutar la recuperación en servidores sin acelerador, útil para entornos con presupuesto de hardware limitado.
- Filtrado y deduplicación de articulado: calcular similitudes entre artículos para detectar duplicados o normas relacionadas dentro de un corpus legal.

## Benchmarks y rendimiento

Recuperación de artículos de ley (458 consultas, un artículo dorado por consulta):

| Modelo | Corpus | R@1 | R@10 | R@50 | nDCG@10 |
|---|---|---|---|---|---|
| ThakiEdu-Embedding-KO (semilla 29) | 207.591 artículos (v2 completo) | 0,373 | 0,804 | 0,871 | 0,595 |
| Mismo modelo | submuestra de 12.000 artículos | 0,596 | 0,887 | 0,915 | 0,756 |
| Embedding previo (r2) | v2 completo | 0,076 | 0,304 | 0,393 | 0,189 |
| BAAI/bge-m3 original | v2 completo | 0,074 | 0,277 | 0,384 | 0,179 |

Recuperación general en coreano (nDCG@10, seis benchmarks independientes):

| Conjunto | ThakiEdu-Embedding-KO (s29) | BAAI/bge-m3 | Δ | IC 95% |
|---|---|---|---|---|
| Ko-StrategyQA | 0,7856 | 0,7935 | −0,0078 | [−0,0183, 0,0026] |
| AutoRAG | 0,7933 | 0,8023 | −0,0130 | [−0,0546, 0,0293] |
| MIRACL-HN (ko) | 0,5960 | 0,7014 | −0,1054 | [−0,1320, −0,0793] |
| PublicHealthQA (ko) | 0,7857 | 0,8072 | −0,0216 | [−0,0593, 0,0177] |
| XPQA (kor-kor) | 0,3596 | 0,3613 | −0,0017 | [−0,0157, 0,0131] |
| Belebele (kor_Hang) | 0,9427 | 0,9308 | +0,0119 | [0,0042, 0,0200] |
| Media de 6 conjuntos | 0,7105 | 0,7327 | −0,0229 | [−0,0341, −0,0121] |

Medias de referencia de 6 conjuntos bajo el mismo arnés: Qwen3-Embedding-4B 0,7521; bge-m3 0,7327; multilingual-e5-base 0,7096; Qwen3-Embedding-0.6B 0,7034; multilingual-e5-small 0,6887.

Entrada solo con la pregunta (mismas 458 consultas, sin pasaje):

| Modelo | R@10 (pregunta+pasaje) | R@10 (solo pregunta) | nDCG@10 (solo pregunta) |
|---|---|---|---|
| ThakiEdu-Embedding-KO (s29) | 0,8035 | 0,2293 | 0,1527 |
| BAAI/bge-m3 | 0,2751 | 0,2249 | 0,1514 |
| multilingual-e5-small | 0,4105 | 0,2642 | 0,1680 |

QA sobre documentos administrativos (AI Hub machine-reading, 800 consultas / 1.500 documentos): R@10 de 0,985 frente a 0,981 de bge-m3 y 0,988 de r2; sin diferencia significativa.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos safetensors FP32 (567,7 M de parámetros) el modelo ocupa aproximadamente 2,3 GB; en FP16 alrededor de 1,1 GB. No se publica build INT8.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede alojar el modelo en FP16; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes. El modelo es pequeño para el estándar actual.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer modernas con 4 GB o más.
- Opciones de despliegue: sentence-transformers, ONNX Runtime (CPU, FP32), Text Embeddings Inference (TGI para embeddings) y endpoints compatibles.
- Latencia y throughput: no se publican cifras de latencia ni de throughput en la información disponible. Con 512 tokens de longitud máxima y 24 capas, se espera un coste de inferencia bajo, pero no hay mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media nDCG@10 (6 conjuntos KO) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThakiEdu-Embedding-KO v0.1 | 567,7 M | 512 | 0,7105 | MIT | Hugging Face |
| BAAI/bge-m3 | No disponible en la información | 512 (en este arnés) | 0,7327 | No disponible en la información | Hugging Face |
| Qwen3-Embedding-4B | 4 B (aprox.) | No disponible | 0,7521 | No disponible en la información | Hugging Face |
| Qwen3-Embedding-0.6B | 0,6 B (aprox.) | No disponible | 0,7034 | No disponible en la información | Hugging Face |
| multilingual-e5-base | No disponible en la información | No disponible | 0,7096 | No disponible en la información | Hugging Face |

En recuperación de normativa coreana, ThakiEdu-Embedding-KO supera ampliamente a bge-m3 (R@10 0,804 frente a 0,277); en recuperación general queda por debajo de bge-m3, Qwen3-Embedding-4B y Qwen3-Embedding-0.6B, y ligeramente por encima de multilingual-e5-base.

## Limitaciones y advertencias

- Los resultados de recuperación de normativa son in-distribution: las consultas de evaluación provienen del mismo pool de desarrollo que las de entrenamiento (se eliminó el solapamiento pregunta/respuesta, pero se comparte la distribución de leyes y estilo). No es un holdout sellado y no se ha ejecutado ningún benchmark público independiente de recuperación de normativa.
- En recuperación general en coreano está por debajo del bge-m3 original (media de 6 conjuntos −0,0229; MIRACL −0,1054 con IC [−0,1320, −0,0793]). Fuera de normativa conviene usar el bge-m3 original.
- Sin ventaja en consultas cortas de solo pregunta: R@10 cae a 0,2293 frente a 0,2249 de bge-m3. La mejora solo se confirma con el formato pregunta + inicio del pasaje.
- La ventaja en normativa depende del formato de consulta documentado; con una pregunta escueta el modelo pierde su especialización.
- El número de la submuestra de 12.000 artículos (0,887) es aproximadamente 8 puntos optimista; debe usarse la cifra del corpus completo.
- Variabilidad entre semillas: R@1 oscila entre 0,373 y 0,465 según la semilla, aunque R@10 es estable.
- No se distribuye build INT8 y el export INT8 probado no garantizó equivalencia de ranking (solapamiento medio @10 de 0,904, mínimo 0,80).
- El modelo es de vista previa de investigación (research preview); no hay garantías de soporte ni de estabilidad de API.
- Riesgo de alucinación: no aplica en sentido generativo (no produce texto), pero sí puede recuperar artículos incorrectos o desactualizados si el corpus no se mantiene al día.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Licencia MIT: permite uso comercial, pero el modelo base bge-m3 y los conjuntos de evaluación tienen sus propias licencias (PublicHealthQA es CC BY-NC-SA 3.0 y solo se usó para evaluación).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/ThakiEdu-Embedding-KO-v0.1
- Model card en coreano: https://huggingface.co/ThakiCloud/ThakiEdu-Embedding-KO-v0.1/blob/main/MODEL_CARD.ko.md
- Modelo base BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
- Repositorio sentence-transformers: https://github.com/UKPLab/sentence-transformers
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference

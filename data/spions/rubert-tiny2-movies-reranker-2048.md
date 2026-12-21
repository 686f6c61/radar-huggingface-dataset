# spions/rubert-tiny2-movies-reranker-2048

## Resumen

RuBERT-tiny2-movies-reranker-2048 es un cross-encoder de clasificación de pares (text-classification) afinado por el usuario spions a partir de cointegrated/rubert-tiny2. Su tarea es puntuar si dos registros de películas o series en ruso describen la misma obra, devolviendo una puntuación por par (sigmoid del logit). Está pensado para reordenar (rerank) una lista corta de candidatos obtenidos de BM25 o de una búsqueda vectorial, dentro de un pipeline de record linkage o deduplicación de catálogos.

El modelo tiene 29,2 millones de parámetros y una ventana de 2.048 tokens compartida por ambos registros, incluyendo tokens especiales. La arquitectura es BERT (RuBERT-tiny2) con cabeza de clasificación binaria. Es relevante para equipos que necesitan resolver entidades de catálogos cinematográficos rusos con un modelo pequeño, desplegable en CPU o GPU de consumo, y con licencia MIT que permite uso comercial.

Se distribuye en formato safetensors con tokenizer completo, es compatible con text-embeddings-inference y endpoints, y su repo ocupa 0,7 GB. El autor ha publicado dos iteraciones (Distill v1 + 25k y Distill v1 + 25k + TVH 42.8k) con métricas detalladas en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (RuBERT-tiny2) con cabeza de clasificación de secuencia |
| Parametros totales | 29.194.081 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens compartidos por ambos registros (incluye tokens especiales) |
| Tipos de cuantizacion | no disponible (repo en safetensors; cuantizaciones GGUF/INT8 no publicadas por el autor) |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en RuBERT-tiny2 (BERT de 29,2 M de parámetros) con una cabeza de clasificación binaria (`AutoModelForSequenceClassification`). Recibe el par de registros concatenados con el tokenizer del modelo y produce un logit único por par, al que se aplica sigmoid para obtener una puntuación de coincidencia entre 0 y 1. La longitud máxima de entrenamiento y evaluación es de 2.048 tokens, compartidos entre ambos textos.

El entrenamiento se ha realizado en varias fases. La fase inicial (Distill v1) parte de los pesos originales de RuBERT-tiny2 y se entrena sobre 135.792 pares con binary cross-entropy sobre etiquetas duras y soft targets procedentes de BGE LoRA (temperatura de destilación 2, peso igual para la pérdida de etiqueta dura y la de destilación), durante 5 épocas y 10.610 pasos de optimizador con learning rate 1e-4 en Kaggle. La release anterior (Distill v1 + 25k, época 2) continuó el entrenamiento sobre 25.000 pares tvh5 etiquetados con logits de BGE LoRA, learning rate 1e-5, microbatch 4 y 16 pasos de acumulación de gradiente. La release actual (Distill v1 + 25k + TVH 42.8k, época 2) continuó durante 2 épocas sobre 42.807 pares TVH etiquetados con etiquetas de un juez LLM directamente (sin logits de BGE), learning rate 5e-6, microbatch 4 y 16 pasos de acumulación. El conjunto clean_v2 se construyó eliminando pares repetidos independientemente del orden de las tarjetas y excluyendo pares con textos idénticos; el agrupamiento por texto exacto de tarjeta antes del split evita fugas entre particiones.

## Capacidades

- Clasificación binaria de pares de registros de películas/series en ruso (misma obra o no).
- Reranking de candidatos generados por BM25 o búsqueda por embeddings: devuelve una puntuación continua por par.
- Manejo de registros con campos parciales (título, título original, género, director, reparto, sinopsis); los campos ausentes se omiten.
- Ventana de 2.048 tokens compartida entre ambos registros, suficiente para sinopsis largas de ambos lados.
- No es un modelo generativo: no produce texto, no hace tool calling, no soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multimodales (ni visión ni audio).
- Capacidad multilingüe limitada: entrenado y evaluado en ruso; otros idiomas no están soportados oficialmente.
- Salida directa como logit clasificable; el autor recomienda aplicar sigmoid y usar la salida como score de ranking.

## Casos de uso

- Deduplicación de catálogos cinematográficos: fusionar registros duplicados de la misma película o serie procedentes de distintas fuentes (bases de datos, agregadores, catálogos de streaming) en ruso, usando el modelo como etapa final de reranking tras BM25 o búsqueda vectorial.
- Record linkage entre bases de datos: emparejar fichas de películas de dos catálogos distintos (por ejemplo, un catálogo interno y una fuente externa) evaluando pares candidatos con la puntuación de coincidencia y aplicando un umbral decidido sobre ejemplos revisados manualmente.
- Reranking en motores de búsqueda de catálogo: reordenar los 20-50 candidatos devueltos por un retriever léxico o denso para mejorar la precisión de la primera página de resultados de búsqueda de títulos.
- Normalización de metadatos: identificar cuándo dos entradas con títulos distintos (título original frente a título localizado, transliteraciones, años distintos) corresponden a la misma obra antes de consolidar campos como director o reparto.
- Desambiguación de remakes y adaptaciones: distinguir entre versiones de la misma obra (por ejemplo, Solaris de 1972 frente a Solaris de 2002) aprovechando que el modelo lee director, reparto y año en el mismo contexto de 2.048 tokens.
- Enriquecimiento de catálogos de streaming: antes de asignar sinopsis, géneros o reparto a una ficha, comprobar con el reranker si la ficha candidata coincide con la entrada existente, reduciendo errores de atribución.
- Control de calidad en pipelines de ingestión: marcar automáticamente pares sospechosos de duplicado para revisión humana cuando la puntuación cae en una banda intermedia (por ejemplo, entre 0,3 y 0,7), con umbrales calibrados sobre un conjunto revisado.

## Benchmarks y rendimiento

Datos publicados en la model card para la release actual (Distill v1 + 25k + TVH 42.8k, época 2), umbral 0,5 y longitud máxima 2.048 tokens:

| Test | Pares | Precision | Recall | F1 | ROC-AUC | FP | FN |
|---|---:|---:|---:|---:|---:|---:|---:|
| clean_v2 | 16.974 | 0,9219 | 0,9618 | 0,9414 | 0,9744 | 817 | 383 |
| distill_v1_fresh | 3.124 | 0,8232 | 0,8169 | 0,8201 | 0,9116 | 274 | 286 |
| distill_v2_fresh | 5.350 | 0,8330 | 0,9205 | 0,8746 | 0,8935 | 613 | 264 |

Comparativa interna sobre clean_v2 (16.974 pares, umbral 0,5):

| Modelo | Accuracy | Precision | Recall | F1 | ROC-AUC | FP | FN |
|---|---:|---:|---:|---:|---:|---:|---:|
| Distill v1 + 25k, época 2 | 93,29 % | 92,97 % | 95,89 % | 94,41 % | 0,9763 | 727 | 412 |
| Distill v1 + 25k, época 1 | 93,13 % | 91,60 % | 97,30 % | 94,36 % | 0,9757 | 895 | 271 |
| Distill v1 | 93,27 % | 91,97 % | 97,09 % | 94,46 % | 0,9742 | 850 | 292 |
| RuBERT V5 | 91,25 % | 90,39 % | 95,32 % | 92,79 % | 0,9632 | 1.016 | 469 |

En el nuevo test TVH, la release anterior obtenía F1 0,8290 con 527 falsos positivos y 597 falsos negativos; la release actual intercambia más falsos positivos por menos falsos negativos. No se han publicado comparaciones contra modelos externos de la misma tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 29,2 M de parámetros en fp32 ocupa aproximadamente 117 MB de pesos, y en fp16/bf16 unos 58 MB. Con un batch de pares de hasta 2.048 tokens, el pico de activaciones es el factor dominante y suele mantenerse por debajo de 1-2 GB en GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100). El modelo no requiere GPUs de datacenter.
- Cabe en CPU: sí, con throughput razonable para lotes pequeños; es una opción viable para servicios de baja concurrencia o procesamiento por lotes.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference (el repo está marcado como compatible), endpoints de Hugging Face, y exportación a ONNX o cuantización a int8 mediante herramientas estándar (no publicadas por el autor).
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dependen del hardware, del batch y de la longitud real de los pares; el caso peor son pares de 2.048 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| spions/rubert-tiny2-movies-reranker-2048 | 29,2 M | 2.048 tokens (par) | Cross-encoder de pares de películas en ruso | MIT | Hugging Face |
| cointegrated/rubert-tiny2 (modelo base) | ~29 M | 2.048 tokens (estándar BERT) | Encoder de texto en ruso | MIT | Hugging Face |
| spions/bge-reranker-v2-m3-movies-lora | no disponible | no disponible | Reranker de películas (LoRA sobre BGE) | no disponible | Hugging Face |
| RuBERT V5 (release anterior del mismo repo) | 29,2 M | 2.048 tokens (par) | Cross-encoder de pares de películas en ruso | MIT | Hugging Face (tag/commit) |

El modelo base RuBERT-tiny2 no está afinado para la tarea de matching; el LoRA sobre BGE-reranker-v2-m3 es un reranker de mayor tamaño usado como profesor en la destilación, no un sustituto directo. RuBERT V5 es la iteración anterior del mismo autor y queda por debajo en clean_v2 (F1 92,79 % frente a 94,41 %).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse con datos de catálogos de películas en ruso, puede heredar sesgos de cobertura de esos catálogos (obras poco representadas, cine no ruso/soviético infrarrepresentado).
- Riesgo de alucinación: no aplica en sentido generativo (no produce texto), pero sí hay riesgo de falsos positivos y falsos negativos; en el test TVH la release actual tiene 527 falsos positivos y 597 falsos negativos con umbral 0,5.
- Limitaciones de contexto e idioma: solo ruso; la ventana de 2.048 tokens es compartida por ambos registros, por lo que sinopsis muy largas pueden truncarse. El modelo no está entrenado para otros idiomas.
- Restricciones de licencia: MIT permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales conocidas.
- Caveats para producción: el umbral 0,5 no debe usarse sin calibrar; el autor recomienda elegir el umbral sobre ejemplos representativos revisados manualmente antes de fusionar registros automáticamente. La salida sigmoid debe tratarse como score de ranking, no como probabilidad calibrada. La release actual prioriza recall (menos falsos negativos) a costa de más falsos positivos en el test TVH; si el coste de un falso positivo es alto, conviene subir el umbral o usar la release anterior. No se han publicado benchmarks frente a modelos externos, por lo que la comparación con alternativas de la misma categoría no está disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spions/rubert-tiny2-movies-reranker-2048
- Modelo base RuBERT-tiny2: https://huggingface.co/cointegrated/rubert-tiny2
- Release anterior (commit): https://huggingface.co/spions/rubert-tiny2-movies-reranker-2048/tree/9e24c2132a9be369331d830f8cbbc8d49dbf487a
- Release Distill v1 (commit): https://huggingface.co/spions/rubert-tiny2-movies-reranker-2048/tree/96be60a9c5f0dfbebcec4fb829639b53aac20423
- Release época 1 (commit): https://huggingface.co/spions/rubert-tiny2-movies-reranker-2048/tree/304a2c85e318720ec62cb9fe9be7edcd856943fd
- Release RuBERT V5 (commit): https://huggingface.co/spions/rubert-tiny2-movies-reranker-2048/tree/c64bd4f1c002b22bdee11db92b37f03827d1e29c
- Profesor BGE LoRA: https://huggingface.co/spions/bge-reranker-v2-m3-movies-lora
- Kaggle run (época 2, TVH): https://www.kaggle.com/code/spions/rubert-epoch2-tvh-supervised-finetune
- Kaggle experiment (Distill v1): https://www.kaggle.com/code/spions/rubert-distill-v1-fresh-3epochs-distill

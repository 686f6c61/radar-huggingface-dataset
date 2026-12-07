# omkar334/reranker-ModernBERT-base-gooaq-bce

## Resumen

`omkar334/reranker-ModernBERT-base-gooaq-bce` es un cross-encoder de reordenamiento (reranker) construido sobre `answerdotai/ModernBERT-base` y afinado por completo (full fine-tuning) sobre el conjunto de datos GooAQ. Lo desarrolla el usuario omkar334 como referencia (baseline) de fine-tuning completo frente a su variante LoRA, y su funcion es puntuar pares consulta-documento para reordenar los resultados de un sistema de recuperacion de dos etapas (retrieval + reranking).

El modelo cuenta con 149.605.633 parametros (aproximadamente 149,6 millones), una ventana de contexto que hereda de ModernBERT-base (hasta 8.192 tokens, segun la arquitectura base) y una licencia Apache 2.0 que permite uso comercial. Se distribuye en formato safetensors y es compatible con la libreria `sentence-transformers` y con Text Embeddings Inference (TEI) para despliegue en produccion.

Su relevancia es principalmente metodologica: el autor lo publica junto a una variante LoRA para comparar ambas estrategias de ajuste. Los resultados muestran que el fine-tuning completo con lr 5e-5 supera ligeramente a LoRA en el conjunto de dominio (GooAQ dev) pero ambos rinden de forma practicamente identica en recuperacion fuera de dominio. El propio autor advierte que no es un reranker de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT-base), cross-encoder con cabeza de clasificacion binaria |
| Parametros totales | 149.605.633 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de ModernBERT-base) |
| Tipos de cuantizacion | no disponible (pesos en safetensors fp32/bf16; admite cuantizacion via herramientas externas) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Funcion | text-ranking (cross-encoder reranker) |
| Modelo base | answerdotai/ModernBERT-base |
| Dataset de entrenamiento | sentence-transformers/gooaq (primeros 100k pares) |
| Tamano del repositorio | 1,2 GB |

## Arquitectura y entrenamiento

El modelo es un cross-encoder: recibe un par (consulta, documento) concatenado y produce una puntuacion de relevancia mediante una cabeza de clasificacion. Se parte de `answerdotai/ModernBERT-base`, un encoder transformer moderno, y se aplica fine-tuning completo de todos los parametros. La funcion de perdida es `BinaryCrossEntropyLoss` con `pos_weight=5`, lo que compensa el desbalance entre ejemplos positivos y negativos.

El entrenamiento usa los primeros 100.000 pares del dataset `sentence-transformers/gooaq`, reservando 1.000 para validacion, con 5 negativos duros minados por pregunta mediante `static-retrieval-mrl-en-v1`. Se realizo 1 epoca con batch size 64 en bf16, learning rate 5e-5 (el mejor de 1e-5, 2e-5 y 5e-5 sobre el dev set de GooAQ) y semilla 2. El checkpoint publicado corresponde a la semilla mediana de su configuracion por la media de 11 datasets, no a la mejor semilla. Los scripts de entrenamiento estan en el repositorio de sentence-transformers (`examples/cross_encoder/training/rerankers/training_gooaq_bce.py`).

## Capacidades

- Reordenamiento de pares consulta-documento mediante puntuacion de relevancia (cross-encoder).
- Integracion con la API `CrossEncoder` de `sentence-transformers` (`model.predict([(query, doc)])`).
- Compatible con Text Embeddings Inference (TEI) y con endpoints de Hugging Face.
- Entrenado exclusivamente en ingles; no se documenta soporte multilingue.
- No soporta tool calling, agentes ni generacion de texto: es un modelo de ranking, no un modelo generativo.
- No dispone de modo de razonamiento (thinking) ni capacidades de vision o audio.

## Casos de uso

- Reordenamiento en pipelines RAG: se recuperan candidatos con BM25 o un retriever denso y se reordenan con este cross-encoder antes de pasarlos al LLM generador, mejorando la precision del contexto.
- Busqueda documental interna: puntuar pares pregunta-respuesta sobre corpus en ingles para priorizar los fragmentos mas relevantes.
- Evaluacion de sistemas de recuperacion: servir como referencia (baseline) de fine-tuning completo al comparar contra variantes LoRA u otras estrategias de ajuste.
- Filtrado de candidatos en motores de busqueda: reordenar los top-100 resultados de BM25 en dominios cercanos a preguntas factuales (estilo MS MARCO, NQ, NFCorpus).
- Experimentacion academica: receta reproducible para estudiar el compromiso entre fine-tuning completo y LoRA en tareas de ranking.
- Clasificacion de relevancia en pares pregunta-respuesta: umbralizar la puntuacion para descartar documentos irrelevantes antes de etapas costosas.

## Benchmarks y rendimiento

Resultados reportados por el autor (media de 5 semillas; este checkpoint es la semilla mediana). Las metricas de recuperacion son nDCG@10 reordenando los top-100 candidatos de BM25 de NanoBEIR, en fp32.

| Modelo | GooAQ dev | NanoBEIR (3 datasets) | NanoBEIR (11 datasets) |
|---|---|---|---|
| BM25 sin reranker | - | 0,455 | 0,572 |
| Fine-tuning completo, lr 2e-5 | 0,7736 ± 0,0019 | 0,447 ± 0,063 | 0,456 ± 0,064 |
| Fine-tuning completo, lr 5e-5 (este modelo) | 0,7760 ± 0,0029 | 0,498 ± 0,038 | 0,501 ± 0,039 |
| LoRA, lr 2e-4 | 0,7663 ± 0,0019 | 0,498 ± 0,029 | 0,508 ± 0,022 |

Este checkpoint concreto (semilla publicada): GooAQ dev 0,7769; NanoBEIR 3 datasets 0,540 (MSMARCO 0,582, NFCorpus 0,450, NQ 0,587); los 11 datasets 0,516. Los "3 datasets" son NanoMSMARCO, NanoNFCorpus y NanoNQ.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en fp16/bf16 y alrededor de 1,2 GB en fp32 para los pesos; el consumo real depende del batch y de la longitud de secuencia.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para volumenes moderados.
- GPU recomendadas para produccion de alto throughput: A100, H100, L40S o T4 para lotes pequenos.
- Opciones de despliegue: `sentence-transformers` (CrossEncoder), Text Embeddings Inference (TEI), Hugging Face Inference Endpoints. No se documenta soporte nativo en llama.cpp/Ollama al ser un cross-encoder.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (NanoBEIR 11) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (full finetune lr 5e-5) | 149,6 M | no disponible | 0,501 (media 5 semillas) / 0,516 (checkpoint) | Apache 2.0 | Hugging Face |
| omkar334/reranker-ModernBERT-base-gooaq-lora | no disponible (adaptador LoRA) | no disponible | 0,508 (media 5 semillas) | Apache 2.0 | Hugging Face |
| BM25 (sin reranker) | no aplica | no aplica | 0,572 | no aplica | ampliamente disponible |

No se dispone de datos de otros rerankers comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado solo en GooAQ, con un unico backbone y 5 semillas; no es un reranker de proposito general.
- Mejora a BM25 en los 3 datasets de la receta (MSMARCO, NFCorpus, NQ) pero es peor que BM25 en la media de los 11 datasets de NanoBEIR (SciFact, ClimateFEVER, HotpotQA, etc.).
- Solo soporta ingles; no hay evidencia de comportamiento multilingue.
- Riesgo de sobreajuste al dominio de preguntas factuales de GooAQ.
- El checkpoint publicado es la semilla mediana, no la mejor; los resultados pueden variar entre ejecuciones.
- Licencia Apache 2.0 permite uso comercial, pero el autor desaconseja su uso en produccion fuera de dominios cercanos al de entrenamiento.
- No es un modelo generativo: no produce texto ni admite tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omkar334/reranker-ModernBERT-base-gooaq-bce
- Variante LoRA: https://huggingface.co/omkar334/reranker-ModernBERT-base-gooaq-lora
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset GooAQ: https://huggingface.co/datasets/sentence-transformers/gooaq
- Documentacion de CrossEncoder: https://sbert.net/docs/cross_encoder/usage/usage.html

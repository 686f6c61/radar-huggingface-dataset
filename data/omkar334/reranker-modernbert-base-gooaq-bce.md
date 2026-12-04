# omkar334/reranker-ModernBERT-base-gooaq-bce

## Resumen

El modelo `omkar334/reranker-ModernBERT-base-gooaq-bce` es un cross-encoder de reranking (pipeline `text-ranking`) construido mediante fine-tuning completo de `answerdotai/ModernBERT-base` sobre el conjunto de datos GooAQ. Lo publica el usuario omkar334 como baseline de fine-tuning completo frente a su variante LoRA (`omkar334/reranker-ModernBERT-base-gooaq-lora`), con el objetivo de comparar ambas estrategias de adaptacion sobre la misma tarea y los mismos datos. No es un modelo generativo: recibe pares (consulta, documento) y devuelve una puntuacion de relevancia.

Con 149.605.633 parametros y un repositorio de 0,6 GB, el modelo emplea la arquitectura ModernBERT, un transformer encoder con soporte de contexto largo nativo (hasta 8192 tokens en el modelo base) y atencion con rotacion posicional alternativa. El checkpoint esta entrenado exclusivamente en ingles y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia es fundamentalmente metodologica: la propia model card advierte que sus resultados en NanoBEIR quedan por debajo de `cross-encoder/ms-marco-MiniLM-L6-v2` (0,6072 de media), por lo que no debe considerarse un reranker de referencia. Su interes esta en documentar el compromiso entre fine-tuning completo y LoRA sobre un mismo corpus, con resultados medidos de forma reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder, cross-encoder) |
| Parametros totales | 149.605.633 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base ModernBERT soporta hasta 8192 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; compatible con cuantizacion via herramientas externas) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en ModernBERT-base, un transformer encoder que procesa conjuntamente la consulta y el documento para producir una puntuacion escalar de relevancia. Se parte de los pesos de `answerdotai/ModernBERT-base` y se realiza un fine-tuning completo (todos los parametros) durante una epoca sobre los primeros 100.000 pares de `sentence-transformers/gooaq`, reservando 1.000 pares como conjunto de validacion. Para cada pregunta se minaron cinco negativos duros con `static-retrieval-mrl-en-v1`.

La funcion de perdida es `BinaryCrossEntropyLoss` con `pos_weight=5`, lo que compensa el desequilibrio entre positivos y negativos. El entrenamiento usa batch de 64, precision bf16, semilla 12 y una tasa de aprendizaje de 2e-5 (los valores por defecto del script `training_gooaq_bce.py` de sentence-transformers). Se trata de una unica ejecucion con una sola semilla, sin barrido de hiperparametros. El modelo se publica como referencia comparativa frente a la variante LoRA entrenada con el mismo corpus y receta equivalente.

## Capacidades

- Puntuacion de relevancia consulta-documento para reranking en pipelines de recuperacion de informacion.
- Reranking de listas de candidatos (la evaluacion del autor usa top-100 en NanoBEIR y 30 candidatos minados en GooAQ).
- Integracion con la libreria `sentence-transformers` mediante la clase `CrossEncoder`.
- Compatibilidad con Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints de Hugging Face (tag `endpoints_compatible`).
- Procesamiento de texto en ingles unicamente.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento; es un modelo discriminativo.

## Casos de uso

- Reranking en busqueda semantica: tras una primera fase de recuperacion densa o lexica, el modelo reordena los candidatos puntuando cada par consulta-documento; su tamano (150M) permite ejecutarlo sobre CPU o GPU modesta con baja latencia.
- Busqueda en documentacion tecnica interna: indexar manuales o wikis en ingles, recuperar un top-k amplio y usar este cross-encoder para afinar el orden antes de presentar resultados al usuario.
- Filtrado de respuestas en sistemas de preguntas y respuestas: dado un conjunto de respuestas candidatas a una pregunta, puntuar su relevancia y descartar las que queden por debajo de un umbral.
- Evaluacion comparativa de estrategias de fine-tuning: sirve como baseline de fine-tuning completo frente a la variante LoRA del mismo autor, util en experimentos internos sobre adaptacion de encoders.
- Prototipado rapido de pipelines RAG: al integrarse con `sentence-transformers` y TEI, puede desplegarse como etapa de reranking en un sistema de generacion aumentada por recuperacion en fase de pruebas.
- Clasificacion de pares texto-texto: la cabeza de cross-encoder puede reutilizarse para tareas de similitud o entailment ligero tras un ajuste adicional, aunque el checkpoint publicado esta orientado a ranking.

## Benchmarks y rendimiento

Resultados publicados en la model card (NanoBEIR nDCG@10 con reranking de top-100):

| Modelo | MSMARCO | NFCorpus | NQ | Media |
|---|---|---|---|---|
| ModernBERT-base LoRA (`omkar334/reranker-ModernBERT-base-gooaq-lora`) | 0,6209 | 0,4004 | 0,5404 | 0,5205 |
| ModernBERT-base full finetune (este modelo) | 0,4447 | 0,3749 | 0,3946 | 0,4047 |

Resultados en el dev reservado de GooAQ (reranking de 30 candidatos minados, medidos al final del entrenamiento):

| Modelo | nDCG@10 GooAQ dev |
|---|---|
| LoRA | 0,7663 |
| Full finetune (este modelo) | 0,7740 |

El autor indica que la re-evaluacion de los mismos pesos introduce variacion: la media del fine-tuning completo oscilo entre 0,3957 y 0,4067 segun se evaluara en memoria, con recarga fp32 o desde el Hub; la del modelo LoRA entre 0,5205 y 0,5209. Asimismo, senala que la media de NanoBEIR de este checkpoint queda por debajo de `cross-encoder/ms-marco-MiniLM-L6-v2` (0,6072).

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,3 GB solo para pesos; con activaciones y batch pequeno, menos de 1 GB.
- En fp32: alrededor de 0,6 GB para los pesos.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para cargas moderadas.
- GPUs de datacenter (A100, H100) innecesarias para inferencia; solo relevantes para reentrenamiento.
- Opciones de despliegue: `sentence-transformers` (CrossEncoder), Text Embeddings Inference (TEI), endpoints de Hugging Face; compatible con cuantizacion via ONNX u otras herramientas externas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NanoBEIR medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (ModernBERT-base full finetune) | 149,6M | no disponible | 0,4047 | Apache 2.0 | Hugging Face |
| `omkar334/reranker-ModernBERT-base-gooaq-lora` | mismo base (adaptadores LoRA) | no disponible | 0,5205 | Apache 2.0 | Hugging Face |
| `cross-encoder/ms-marco-MiniLM-L6-v2` | ~22M | 512 tokens | 0,6072 | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado unicamente con GooAQ y evaluado en tres subconjuntos de NanoBEIR: la cobertura de dominios es estrecha.
- Una sola semilla y una sola ejecucion, sin busqueda de hiperparametros; los resultados pueden no ser estables.
- Rendimiento inferior a `cross-encoder/ms-marco-MiniLM-L6-v2` en NanoBEIR; no es un reranker de estado del arte y no deberia usarse como referencia de calidad en produccion.
- Solo ingles; no se ha validado su comportamiento en otros idiomas.
- Al ser un modelo discriminativo, no genera texto y no puede emplearse para tareas generativas.
- Riesgo de sesgos heredados de GooAQ y de ModernBERT-base; no se documentan evaluaciones de sesgo en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de entrenamiento.
- No se han publicado resultados de latencia ni de throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omkar334/reranker-ModernBERT-base-gooaq-bce
- Variante LoRA del mismo autor: https://huggingface.co/omkar334/reranker-ModernBERT-base-gooaq-lora
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Dataset de entrenamiento: https://huggingface.co/datasets/sentence-transformers/gooaq
- Documentacion de CrossEncoder en sentence-transformers: https://sbert.net/docs/cross_encoder/usage/usage.html

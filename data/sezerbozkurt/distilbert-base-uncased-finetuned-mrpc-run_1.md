# sezerbozkurt/distilbert-base-uncased-finetuned-mrpc-run_1

## Resumen

`distilbert-base-uncased-finetuned-mrpc-run_1` es un ajuste fino de DistilBERT, la variante destilada de BERT desarrollada por Hugging Face, publicado por el usuario sezerbozkurt. El modelo parte de los pesos de `distilbert-base-uncased` y se ha entrenado para clasificación de texto, presumiblemente sobre la tarea MRPC (Microsoft Research Paraphrase Corpus) del benchmark GLUE, aunque la model card no confirma explícitamente el dataset. Se trata de un experimento de ajuste fino generado automáticamente con la librería `Trainer` de Transformers.

Con 66,9 millones de parámetros, el modelo es ligero y está pensado para inferencia rápida en CPU o GPU de gama baja. La relevancia de este checkpoint es limitada: no aporta innovaciones arquitectónicas, no incluye datos de entrenamiento documentados y sus métricas de evaluación son modestas (accuracy de 0,6838 sobre el conjunto de validación declarado). Es útil como referencia de un ajuste fino estándar sobre DistilBERT, pero no como modelo de producción.

La ficha se basa exclusivamente en la información pública disponible en Hugging Face y en la model card. No hay papers, blogs ni demos asociados, y el autor no ha documentado el dataset, los idiomas ni los casos de uso previstos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilación de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de DistilBERT) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas externas) |
| Idiomas soportados | no disponible (el tokenizador es uncased en inglés, pero el autor no lo declara) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

DistilBERT es un transformer encoder de 6 capas (frente a las 12 de BERT-base) obtenido por destilación de conocimiento desde BERT-base. Mantiene el vocabulario WordPiece de 30.522 tokens y una dimensión oculta de 768, con 12 cabezas de atención. El modelo base fue entrenado en inglés y su tokenizador es `uncased`, por lo que el texto se normaliza a minúsculas y se eliminan los acentos.

El ajuste fino se realizó con el `Trainer` de Transformers durante 2 épocas, con `learning_rate` de 2e-05, `train_batch_size` y `eval_batch_size` de 128, semilla 42, optimizador AdamW fused y scheduler lineal. No se documenta el dataset de entrenamiento (la model card indica "unknown dataset"), ni el número de tokens, ni si hubo RLHF/DPO (no aplica a un clasificador). La pérdida de validación bajó de 0,5946 a 0,5587 entre épocas, mientras la accuracy se mantuvo en 0,6838. El checkpoint se generó con Transformers 5.24.0, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3.

## Capacidades

- Clasificación de texto binaria o multiclase (cabeza de clasificación sobre el `[CLS]` token).
- Generación de embeddings contextuales del encoder (útil para features y similitud semántica).
- Inferencia rápida en CPU y GPU de gama baja por su reducido tamaño.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo thinking, visión ni audio.
- Capacidades multilingües no documentadas; el tokenizador es inglés `uncased`.
- No es un modelo generativo: no produce texto libre.

## Casos de uso

- Clasificación de pares de frases (paráfrasis, duplicados, similitud): el modelo se ajustó sobre una tarea tipo MRPC, por lo que es directamente aplicable a detectar si dos oraciones son equivalentes semánticamente, con la salvedad de su accuracy moderada.
- Filtrado de duplicados en pipelines de datos: usar el encoder para generar embeddings y combinar con un umbral de similitud coseno para deduplicar registros en un corpus.
- Moderación de contenido binaria: ajustar la cabeza de clasificación sobre un dataset propio de textos tóxicos o spam, aprovechando que el encoder ya está preentrenado.
- Clasificación de tickets de soporte: etiquetar consultas entrantes por categoría en un sistema de atención al cliente con latencia baja en CPU.
- Análisis de sentimiento en reseñas cortas: fine-tuning adicional sobre un dataset de opiniones, dado el bajo coste computacional del modelo.
- Extracción de features para modelos downstream: usar las representaciones del encoder como entrada a un clasificador ligero (regresión logística, SVM) en entornos con recursos limitados.
- Prototipado rápido de tareas de clasificación: servir como baseline antes de invertir en modelos mayores, gracias a su tamaño de 67M de parámetros.

## Benchmarks y rendimiento

La model card declara resultados sobre el conjunto de evaluación, pero el `model-index` está vacío (`results: []`). Los únicos datos disponibles son los de la tabla de entrenamiento:

| Metrica | Epoca 1 | Epoca 2 |
|---|---|---|
| Validation loss | 0,5946 | 0,5587 |
| Accuracy | 0,6838 | 0,6838 |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible. No se dispone de comparación con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 270 MB para los pesos (67M parámetros × 4 bytes), más overhead de activaciones y tokenizador; en la práctica, menos de 1 GB.
- En fp16: aproximadamente 135 MB para los pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en GTX 1050 Ti, RTX 3060, T4, A10, A100 o H100 sin problema.
- Cabe holgadamente en GPU de consumo (RTX 2060, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, `text-embeddings-inference` (el tag `text-embeddings-inference` está presente), ONNX Runtime, o cuantización con `optimum` para CPU.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera latencia de milisegundos por muestra en GPU moderna y decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| distilbert-base-uncased-finetuned-mrpc-run_1 | 66,9M | 512 | apache-2.0 | Hugging Face |
| distilbert-base-uncased | 66,9M | 512 | apache-2.0 | Hugging Face |
| bert-base-uncased | 110M | 512 | apache-2.0 | Hugging Face |
| roberta-base | 125M | 512 | mit | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada. La comparación se limita a parámetros, contexto y licencia. DistilBERT ofrece aproximadamente un 40 % menos de parámetros que BERT-base con una pérdida de rendimiento declarada por sus autores originales de en torno al 3 % en GLUE, aunque este checkpoint concreto no reporta métricas comparables.

## Limitaciones y advertencias

- La model card indica explícitamente "unknown dataset": no se sabe sobre qué datos se ajustó, lo que impide evaluar su validez fuera del dominio de entrenamiento.
- Accuracy de 0,6838 en validación: modesta para una tarea de clasificación de pares de frases; no apta para producción sin validación adicional.
- El `model-index` está vacío y no hay métricas por tarea; no se puede verificar el rendimiento en GLUE.
- Riesgo de alucinación no aplica (no es generativo), pero sí de clasificaciones erróneas por sobreajuste al dataset desconocido.
- Tokenizador `uncased` en inglés: no soporta bien otros idiomas ni texto con acentos o mayúsculas significativas.
- Ventana de contexto de 512 tokens: textos más largos se truncan.
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni documentación de procedencia de los datos de ajuste.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en la comunidad ni validación externa.
- El repositorio ocupa 8,3 GB pese a los 67M de parámetros, lo que sugiere artefactos de entrenamiento (checkpoints intermedios, optimizer states) que conviene revisar antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/sezerbozkurt/distilbert-base-uncased-finetuned-mrpc-run_1
- Modelo base: https://huggingface.co/distilbert-base-uncased
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la búsqueda web.

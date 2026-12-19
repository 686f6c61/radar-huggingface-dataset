# quangluan/enlightment-embedder-v4-onnx

## Resumen

Enlightment Embedder v4 ONNX es un modelo de embeddings de frases (sentence embeddings) derivado de AITeamVN/Vietnamese_Embedding, publicado por el usuario quangluan en Hugging Face. Está diseñado para tareas de similitud semántica y extracción de características densas, orientado a la recuperación de información y búsqueda semántica en vietnamita, con especial énfasis en corpus de contenido budista (como se deduce de los ejemplos de la model card). El modelo se distribuye en formato ONNX, lo que facilita su despliegue en entornos de inferencia optimizados.

La arquitectura subyacente es XLM-RoBERTa, un transformer encoder multilingüe, y el modelo se ha afinado mediante entrenamiento con pérdidas de tipo MultipleNegativesRankingLoss y CachedMultipleNegativesRankingLoss sobre un conjunto de datos de 1.727 ejemplos. El paquete ocupa 2,3 GB en el repositorio, lo que sugiere pesos en precisión completa o mixta junto con los artefactos ONNX. No se dispone de información sobre licencia ni idiomas declarados explícitamente en los metadatos.

La relevancia de este modelo radica en su especialización en vietnamita para tareas de recuperación semántica, un nicho con pocos modelos dedicados. Sin embargo, la ausencia de licencia y de documentación detallada limita su evaluación para producción, y los benchmarks declarados no están verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX (cuantizacion especifica no disponible) |
| Idiomas soportados | no disponibles (base vietnamita, inferido por el modelo base) |
| Licencia | no disponible |
| Formato de pesos | ONNX (repo de 2,3 GB) |

## Arquitectura y entrenamiento

El modelo se basa en XLM-RoBERTa, un transformer encoder multilingüe preentrenado, y ha sido afinado a partir de AITeamVN/Vietnamese_Embedding. El entrenamiento emplea pérdidas de ranking con múltiples negativos (MultipleNegativesRankingLoss y su variante con caché, CachedMultipleNegativesRankingLoss), técnicas estándar para modelos de embeddings de frases que buscan maximizar la similitud coseno entre pares positivos y minimizar la de negativos. El conjunto de datos de entrenamiento contiene 1.727 ejemplos, un volumen reducido que sugiere un ajuste fino orientado a un dominio concreto (probablemente textos budistas en vietnamita, según los ejemplos de la model card).

No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en modelos de embeddings). La innovación destacable es la conversión a ONNX para despliegue optimizado, y el uso de pérdidas con caché para manejar lotes grandes en el ajuste fino.

## Capacidades

- Generación de embeddings densos de frases para similitud semántica y recuperación de información.
- Extracción de características (feature-extraction) a nivel de frase o párrafo.
- Búsqueda semántica y ranking de documentos en vietnamita.
- Soporte de similitud coseno para comparar consultas y documentos.
- Capacidades multilingües heredadas de XLM-RoBERTa (aunque el ajuste se centra en vietnamita; no se declaran idiomas oficialmente).
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento (thinking mode), visión ni audio.

## Casos de uso

- Búsqueda semántica en corpus budistas en vietnamita: el modelo permite indexar textos doctrinales y recuperar pasajes relevantes ante consultas en lenguaje natural, gracias a su ajuste sobre ejemplos de este dominio.
- Sistemas de preguntas y respuestas (RAG) sobre documentación vietnamita: se usaría para generar embeddings de fragmentos y consultas, alimentando un recuperador que seleccione contexto para un LLM generativo.
- Clasificación de textos por similitud: agrupar documentos o detectar duplicados en colecciones vietnamitas mediante comparación de embeddings coseno.
- Recomendación de contenido: sugerir lecturas o artículos similares a partir de la similitud entre embeddings de ítems.
- Deduplicación de datasets: identificar registros casi idénticos en corpus vietnamitas antes de entrenar otros modelos.
- Motor de búsqueda interna para aplicaciones web: integrar el modelo ONNX en un servicio de recuperación de baja latencia para consultas en vietnamita.
- Análisis de similitud entre preguntas y respuestas: evaluar la cobertura de un FAQ comparando embeddings de preguntas de usuarios con respuestas candidatas.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el model-index (no verificados) corresponden a la tarea de recuperación de información sobre el dataset "phat hoc ir val":

| Metrica | Valor |
|---|---|
| Cosine Accuracy@1 | 0,7608 |
| Cosine Accuracy@3 | 0,8875 |
| Cosine Accuracy@5 | 0,9175 |
| Cosine Accuracy@10 | 0,9467 |
| Cosine Precision@1 | 0,7608 |
| Cosine Precision@3 | 0,2958 |
| Cosine Precision@5 | 0,1835 |
| Cosine Precision@10 | 0,0947 |
| Cosine Recall@1 | 0,7608 |
| Cosine Recall@3 | 0,8875 |
| Cosine Recall@5 | 0,9175 |
| Cosine Recall@10 | 0,9467 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los valores anteriores no están verificados por un tercero.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 2,3 GB, lo que sugiere que los pesos en FP32 rondan los 1,1-1,2 GB (para un modelo base de ~278M parámetros como XLM-RoBERTa base) más los artefactos ONNX. La VRAM real dependerá de la cuantización ONNX elegida.
- GPU recomendadas: no disponible. Para un encoder de este tamaño, cualquier GPU consumer con 4-8 GB de VRAM es suficiente en inferencia.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4070, RTX 4090 y similares, siempre que se use la versión ONNX adecuada.
- Opciones de despliegue: ONNX Runtime, Text Embeddings Inference (TEI, etiqueta text-embeddings-inference presente), sentence-transformers (librería declarada), y potencialmente llama.cpp si se convierte a GGUF (no confirmado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Enlightment Embedder v4 ONNX | no disponible (base XLM-RoBERTa) | no disponible | Accuracy@1 0,7608 en phat hoc ir val (no verificado) | no disponible | Hugging Face, ONNX |
| AITeamVN/Vietnamese_Embedding (modelo base) | no disponible | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| XLM-RoBERTa base (encoder multilingüe) | ~278M | 512 tokens (típico) | no disponible | MIT (habitual en XLM-R) | Hugging Face |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es un riesgo importante para producción.
- Idiomas no declarados oficialmente: aunque el modelo base es vietnamita, no hay confirmación de cobertura multilingüe ni de calidad en otros idiomas.
- Benchmarks no verificados: los resultados del model-index están marcados como "verified: false"; deben tomarse con cautela.
- Dataset de entrenamiento pequeño (1.727 ejemplos): riesgo de sobreajuste al dominio budista y baja generalización fuera de él.
- Riesgo de alucinación: al ser un modelo de embeddings (no generativo), no genera texto, pero puede producir representaciones pobres para consultas fuera de dominio.
- Longitud de contexto no documentada: no se conoce el límite máximo de tokens por frase; XLM-RoBERTa suele limitarse a 512 tokens, pero no está confirmado.
- Sin información sobre sesgos: no se han publicado análisis de sesgo.
- Formato ONNX: requiere verificar la compatibilidad de la cuantización con el runtime objetivo antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/quangluan/enlightment-embedder-v4-onnx
- Modelo base: https://huggingface.co/AITeamVN/Vietnamese_Embedding
- Paper XLM-RoBERTa (arxiv:1908.10084): https://arxiv.org/abs/1908.10084
- Paper MultipleNegativesRankingLoss / Sentence-BERT (arxiv:2101.06983): https://arxiv.org/abs/2101.06983
- Paper SimCSE (arxiv:1807.03748): https://arxiv.org/abs/1807.03748

# SentienIO/decider-modernbert

## Resumen

Decider ModernBERT v4 (v0.2) es un modelo de clasificación de texto en inglés desarrollado por SentienIO, especializado en inferencia de lenguaje natural (NLI) de tres vías: determinar si una afirmación se deduce del contexto aportado (support), lo contradice (contradiction) o si la evidencia es insuficiente (insufficient evidence). El modelo se presenta como una herramienta para verificación de hechos y detección de alucinaciones en pipelines RAG, devolviendo probabilidades calibradas en lugar de una etiqueta rígida.

Arquitectónicamente es un fine-tuning de `tasksource/ModernBERT-base-nli`, un encoder transformer de tipo ModernBERT con 149,6 millones de parámetros, licencia Apache 2.0 y pesos en safetensors. El modelo parte de un checkpoint NLI del proyecto y se entrena con 114.455 pares de evidencia y afirmación con objetivos suaves de tres clases, complementados con ejemplos de replay en cada época.

Su relevancia práctica reside en la calibración: el autor publica umbrales de corte de soporte ajustados para balanced accuracy (0,3919 global) y benchmarks sobre HoVer, RAGTruth y SciTail comparados contra alternativas como Jev 1.14, Kev 4B r10 y Laya. El modelo está pensado para ejecutarse tanto en GPU como en CPU, con un peso FP32 de 598 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder ModernBERT (fine-tuning de tasksource/ModernBERT-base-nli) |
| Parametros totales | 149.607.171 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como valor explícito; el checkpoint define `decision_max_length` en su configuración y trunca evidencia primero |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32, 598 MB) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | tasksource/ModernBERT-base-nli |
| Etiquetas de salida | entailment (support), contradiction, insufficient evidence |
| Umbral de soporte global | 0,3919 |
| Revisiones | v0.2 |

## Arquitectura y entrenamiento

El modelo es un cross-encoder de clasificación basado en ModernBERT, derivado de un checkpoint NLI del proyecto que a su vez parte de `tasksource/ModernBERT-base-nli`. Recibe pares (evidencia, afirmación) y produce una distribución softmax de tres clases: soporte, contradicción e insuficiencia. La configuración del checkpoint expone `decision_max_length` para el truncado y el mapeo `label2id` para localizar el índice de entailment.

El entrenamiento utilizó 114.455 pares de evidencia y afirmación con objetivos suaves de tres vías. Cada época completa añadió 49.052 muestras extraídas de un pool de 42.660 ejemplos de replay. La selección de checkpoints se hizo sobre datos de desarrollo del proyecto y los umbrales de soporte se calibraron para balanced accuracy usando 6.031 ejemplos de validación y 3.270 ejemplos duros de desarrollo. Los umbrales se congelaron antes de las ejecuciones públicas completas. El checkpoint seleccionado corresponde a la época 3,5 y al paso de optimizador 35.770. El truncado se aplica primero a la evidencia y, si la afirmación por sí sola impide que el par quepa, se usa truncado longest-first, con el riesgo de perder evidencia tardía.

## Capacidades

- Clasificación NLI de tres vías: soporte, contradicción e insuficiencia de evidencia.
- Detección de alucinaciones en respuestas generadas, comparando la respuesta contra el prompt de generación como evidencia.
- Verificación de hechos contra documentos de referencia (HoVer, SciTail).
- Evaluación de afirmaciones multi-documento, donde el modelo rinde mejor que la variante Decider por defecto.
- Puntuación calibrada con umbrales globales y por caso de uso en `thresholds.json`.
- Ejecución en CPU en FP32 con batches pequeños (el ejemplo de la model card usa CPU).
- No soporta tool calling, agentes, visión ni audio: es un clasificador, no un modelo generativo.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Detección de alucinaciones en sistemas RAG: se pasa el prompt de generación como evidencia y la respuesta del LLM como afirmación; si `1 - P(support) >= 0.5`, la respuesta se marca como alucinada. El modelo está entrenado y evaluado específicamente en RAGTruth para este escenario.
- Verificación de hechos en artículos o respuestas: dado un texto fuente y una afirmación extraída, el modelo devuelve la probabilidad de que la afirmación se deduzca del texto, útil para moderación editorial o fact-checking asistido.
- Filtrado de salidas en pipelines de generación: colocado como guardarraíl tras un LLM generativo, descarta respuestas no soportadas por el contexto recuperado antes de mostrarlas al usuario.
- Evaluación de calidad de resúmenes: comparar cada frase del resumen con el documento original para detectar afirmaciones no soportadas.
- Puntuación de consistencia en bases de conocimiento: comprobar si una entrada nueva se contradice con la documentación existente usando la clase de contradicción.
- Evaluación offline de modelos generativos: usar el clasificador como scorer automático en suites de evaluación de fidelidad, sustituyendo anotación humana en pruebas de regresión.
- Clasificación de pares pregunta-respuesta en atención al cliente: verificar que la respuesta de un bot se sostiene sobre la documentación de producto antes de enviarla.

## Benchmarks y rendimiento

Resultados publicados en la model card (predicciones congeladas en GPU BF16, scorer fijado, umbral 0,5):

| Modelo (a 0,5) | HoVer accuracy | RAGTruth F1 alucinación | SciTail accuracy |
|---|---:|---:|---:|
| Decider (por defecto) | 57,98% | **53,39%** | 78,60% |
| Decider ModernBERT v4 | **73,15%** | 48,25% | **85,28%** |
| Jev 1.14 | 76,75% | 75,12% | — |
| Kev 4B r10 | 59,68% | 67,52% | — |
| Laya | 55,75% | 48,82% | — |

En los umbrales globales publicados:

| Modelo | Umbral | HoVer accuracy | RAGTruth F1 alucinación | SciTail accuracy |
|---|---:|---:|---:|---:|
| Decider | 0,3873 | 58,60% | 52,92% | 78,69% |
| Decider ModernBERT v4 | 0,3919 | 72,60% | 40,68% | 85,09% |

Detalles: en RAGTruth, de 943 positivos, Decider detectó 737 y ModernBERT 511. En SciTail (2.126 pares, CPU FP32, batches de 16), Decider acertó 1.671 y ModernBERT 1.813; AUROC de 0,8577 y 0,9036 respectivamente. En el subconjunto no visto durante el entrenamiento (1.526 pares), los aciertos fueron 1.185 y 1.293. En HoVer, ModernBERT obtuvo precisión 70,22% y recall 27,70% en la variante por defecto; la tabla de desglose de ModernBERT aparece truncada en la información disponible. Al bajar el umbral al valor global, el recall de alucinaciones de ModernBERT cae del 54,19% al 40,62%.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en FP32 (598 MB de pesos); en FP16/BF16 aproximadamente 300 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo. El ejemplo oficial se ejecuta en CPU.
- Cabe en GPU consumer: sí, en todas las GPU modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (>=5.24.1,<6, Python 3.11+), text-embeddings-inference (tag `text-embeddings-inference`), endpoints compatibles. No se documenta soporte explícito de vLLM, llama.cpp u Ollama para este checkpoint.
- Latencia y throughput: no disponibles como cifras publicadas. El autor indica que la variante Decider por defecto es más rápida en CPU que ModernBERT.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HoVer (0,5) | RAGTruth F1 (0,5) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Decider ModernBERT v4 | 149,6 M | no disponible | 73,15% | 48,25% | Apache 2.0 | Hugging Face |
| Decider (por defecto) | no disponible (basado en cross-encoder/nli-MiniLM2-L6-H768, 6 capas) | no disponible | 57,98% | 53,39% | no disponible en la información | Hugging Face |
| Jev 1.14 | no disponible | no disponible | 76,75% | 75,12% | no disponible | leaderboard |
| Kev 4B r10 | 4 B (según nombre) | no disponible | 59,68% | 67,52% | no disponible | leaderboard |
| Laya | no disponible | no disponible | 55,75% | 48,82% | no disponible | leaderboard |

ModernBERT v4 supera a la variante Decider por defecto en HoVer y SciTail, pero rinde peor en detección de alucinaciones RAGTruth. Frente a Jev 1.14 y Kev 4B r10, queda por detrás en RAGTruth F1 y por debajo de Jev en HoVer.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas.
- Es un clasificador, no un generador: no produce texto, no razona de forma multi-paso ni soporta tool calling.
- Riesgo de falsos negativos alto en detección de alucinaciones: recall del 27,70% en HoVer y 511 de 943 positivos detectados en RAGTruth a umbral 0,5.
- El truncado descarta evidencia tardía, lo que puede degradar la clasificación en documentos largos.
- El umbral global (0,3919) reduce el recall de alucinaciones respecto a 0,5; elegir el umbral adecuado es crítico para producción.
- Los benchmarks públicos proceden de un leaderboard fijado y de evaluaciones del propio autor; no hay validación independiente publicada.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha: ecosistema y soporte comunitario inexistentes.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni limitaciones adicionales más allá de la licencia estándar.
- No se documentan sesgos específicos ni composición demográfica del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SentienIO/decider-modernbert
- Checkpoint por defecto Decider: https://huggingface.co/SentienIO/decider/tree/v0.2
- Notebook de ejemplo: https://huggingface.co/SentienIO/decider-modernbert/resolve/v0.2/decider.ipynb?download=true
- Modelo base upstream: https://huggingface.co/tasksource/ModernBERT-base-nli
- Base del Decider por defecto: https://huggingface.co/cross-encoder/nli-MiniLM2-L6-H768
- Leaderboard snapshot (Decision Index): https://huggingface.co/spaces/multimodalart/jev-decision-index/blob/ef514b2341041e31d20ac0515271d5b3582b3022/data/index.json
- Scorer del Decision Index: https://github.com/apolinario/decision-index/tree/25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d
- Split HoVer: https://github.com/hover-nlp/hover/tree/39b84697f196308f398a251a7aea9b82ae0f0562
- Split RAGTruth: https://github.com/ParticleMedia/RAGTruth/tree/c103204b9ce28d6bbad859304bf30de72b8ed8fe
- Dataset SciTail: https://huggingface.co/datasets/allenai/scitail

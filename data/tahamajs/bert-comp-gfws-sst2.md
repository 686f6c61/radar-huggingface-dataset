# tahamajs/bert-comp-gfws-sst2

## Resumen

`tahamajs/bert-comp-gfws-sst2` es un checkpoint comprimido y "curado" con LoRA de `google-bert/bert-base-uncased`, afinado para clasificación de sentimiento en GLUE SST-2. Lo publica el autor tahamajs dentro del proyecto NeuralOps, una librería de compresión de modelos que aplica operadores SVD con ponderación de Fisher/covarianza (GFWS) para reducir el número de parámetros de forma físicamente efectiva, no solo mediante pruning disperso.

El modelo parte de BERT-base (109.483.778 parámetros, 12 capas, dimensión oculta 768) y lo comprime a rango k=256, dejando 67.016.450 parámetros, lo que supone una reducción del 38,79% y un ratio de compresión físico de 1,63x. Tras la compresión se aplica un proceso de "healing" con LoRA de rango 8 (50 pasos, learning rate 2e-4, presupuesto de 45 segundos), que recupera parte de la precisión perdida.

Es relevante como ejemplo práctico de pipeline de compresión con evaluación multi-rango (k=256, 128, 64, 32) y como referencia para quienes investigan técnicas de compresión SVD aplicadas a transformers pequeños. La precisión final en validación de SST-2 es 77,64%, frente al baseline del profesor de 91,63%, una pérdida de paridad de 13,99 puntos porcentuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas, dimensión oculta 768), comprimido con SVD ponderado GFWS |
| Parametros totales | 67.016.450 (comprimido); modelo base original 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limitación estándar de BERT-base: 512 tokens, no declarada en la model card) |
| Tipos de cuantizacion | no disponible (solo se distribuye checkpoint en `pytorch_model.bin`, sin variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), no safetensors |

## Arquitectura y entrenamiento

La arquitectura es BERT-base-uncased, un transformer encoder de 12 capas con 768 dimensiones ocultas y 109.483.778 parámetros, sobre el que se aplica el compresor `GFWSCompressor` (familia SVD, clave de registro `gfws`) de la librería NeuralOps. GFWS significa Fisher-weighted / Covariance-weighted SVD: un operador que pondera la descomposición de valores singulares según la importancia de los parámetros estimada a partir de la matriz de Fisher o de la covarianza de activaciones, de modo que la truncación de rango elimina las direcciones menos relevantes para la tarea. El checkpoint empaquetado corresponde al rango k=256.

El afinamiento de tarea se realizó sobre GLUE SST-2 y la recuperación posterior a la compresión se hizo con LoRA de rango 8 durante 50 pasos con learning rate 2e-4, activada automáticamente cuando la compresión cero-shot degrada más de 2,0 puntos con una reducción superior a 1,10x. El checkpoint incluye los factores de bajo rango y los adaptadores LoRA ya integrados en el state dict. La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de SST-2 (872 muestras). No se detalla en la información disponible el número total de tokens de entrenamiento del ajuste fino ni la composición completa del dataset más allá de GLUE SST-2.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés, tarea específica para la que fue afinado.
- Generación de logits de clasificación mediante `BertForSequenceClassification` con `num_labels=2`.
- Razonamiento limitado al dominio de clasificación de texto; no es un modelo generativo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no, solo inglés.
- Capacidades especiales: ninguna declarada (sin visión, audio ni modo thinking).

## Casos de uso

- Análisis de sentimiento en reseñas de producto en inglés: el modelo clasifica texto en positivo/negativo con un checkpoint de 127,9 MB, adecuado para entornos con memoria limitada donde no cabe un BERT-base completo.
- Moderación de comentarios en foros angloparlantes: filtrado rápido de tono negativo en pipelines de preprocesado, aprovechando el bajo coste de inferencia del modelo comprimido.
- Clasificación de tickets de soporte por polaridad: integración en flujos de triaje para priorizar quejas frente a comentarios neutros o positivos.
- Investigación en compresión de modelos: sirve como referencia reproducible de la técnica GFWS con evaluación multi-rango documentada (k=256, 128, 64, 32), útil para comparar métodos SVD frente a pruning o destilación.
- Despliegue en dispositivos de borde o CPU: con 67 millones de parámetros y pesos de 127,9 MB, puede ejecutarse en entornos sin GPU dedicada para clasificación de baja latencia.
- Benchmark educativo de pipelines NeuralOps: ejemplo funcional de reconstrucción del modelo comprimido y carga del state dict con `strict=False`, útil para validar integraciones de la librería.
- Análisis de sentimiento en lotes de datos históricos: procesamiento offline de corpus en inglés donde la precisión del 77,64% sea aceptable a cambio de menor huella de memoria.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre GLUE SST-2, split de validación (872 muestras), evaluados en RTX 3090:

| Rank (k) | Ratio físico | Params comprimidos (reducción) | Zero-shot Acc | Acc con LoRA | Paridad vs profesor (91,63%) |
|:---:|:---:|---:|---:|---:|---:|
| **256** | 1,63x | 67.016.450 (-38,8%) | 65,94% | **77,64%** | -13,99% |
| 128 | 2,39x | 45.782.786 (-58,2%) | 53,33% | 72,25% | -19,38% |
| 64 | 3,11x | 35.165.954 (-67,9%) | 49,08% | 73,39% | -18,24% |
| 32 | 3,67x | 29.857.538 (-72,7%) | 49,08% | 68,46% | -23,17% |

El checkpoint empaquetado en el repositorio es el de k=256, con 77,64% de accuracy en validación SST-2. El baseline del profesor (BERT-base sin comprimir) alcanza 91,63%.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (127,9 MB de pesos más activaciones y buffers); en la práctica cabe en cualquier GPU consumer.
- GPU recomendadas: RTX 3090 (la usada por el autor para evaluación), RTX 4090, A100 o H100; también funciona en GPUs de gama baja y en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM (GTX 1050, RTX 2060, etc.).
- Opciones de despliegue: PyTorch nativo con `transformers` + `neuralops` (requiere reconstruir la topología comprimida antes de cargar el state dict); no se distribuyen variantes GGUF, por lo que llama.cpp/Ollama no están soportados de forma directa sin conversión manual. vLLM y TGI no están validados en la información disponible.
- Latencia y throughput estimados: no disponibles; el autor solo reporta un presupuesto de 45 segundos para el healing LoRA, no métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `tahamajs/bert-comp-gfws-sst2` (k=256) | 67,0 M | no disponible | 77,64% | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor) | 109,5 M | 512 | 91,63% (declarado por el autor) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased` | 66,0 M | 512 | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| `prajjwal1/bert-tiny` | 4,4 M | 512 | no disponible en esta ficha | MIT | Hugging Face |

La comparación directa con DistilBERT es la más pertinente por tamaño (66 M frente a 67 M), pero no se dispone de su resultado SST-2 en la información proporcionada; se indica como no disponible en lugar de estimarlo.

## Limitaciones y advertencias

- Pérdida de precisión notable: 13,99 puntos porcentuales frente al profesor en SST-2 (77,64% vs 91,63%); no apto para producción donde se requiera máxima exactitud.
- Solo inglés: el vocabulario y el ajuste fino son de `bert-base-uncased`; no cubre otros idiomas.
- Tarea única: clasificación binaria de sentimiento; no genera texto ni soporta instrucciones.
- Riesgo de alucinación: bajo en el sentido generativo (no genera texto libre), pero puede producir clasificaciones erróneas en dominios distintos de SST-2 por sobreajuste al dataset.
- Sesgos: no documentados en la model card; hereda los sesgos del corpus GLUE SST-2 y de BERT-base.
- Licencia MIT: permite uso comercial, pero el modelo base `google-bert/bert-base-uncased` está bajo Apache 2.0, cuyos términos deben respetarse igualmente.
- Dependencia de la librería NeuralOps: la carga requiere reconstruir la topología comprimida con `compress_model` antes de aplicar el state dict con `strict=False`; un `from_pretrained` estándar no funciona directamente.
- Formato de pesos en `.bin` (pickle) en lugar de safetensors: implica riesgos de seguridad al cargar checkpoints de terceros y menor eficiencia de carga.
- Resultados no verificados: el autor marca la métrica como `verified: false`; el 77,64% no ha sido reproducido de forma independiente.
- Sin variantes cuantizadas ni GGUF: el despliegue en llama.cpp u Ollama requeriría conversión manual no documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-gfws-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor GFWS: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/gfws_d_compressor.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue

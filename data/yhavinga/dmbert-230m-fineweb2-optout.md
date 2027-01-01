# yhavinga/dmbert-230m-fineweb2-optout

## Resumen

`dmbert-230m-fineweb2-optout` es un encoder ModernBERT en neerlandés de 230 millones de parámetros desarrollado por el usuario yhavinga, entrenado desde cero con modelado de lenguaje enmascarado (MLM) sobre la porción neerlandesa de FineWeb-2, filtrada para excluir textos con opt-out de minería de texto y datos (TDM) y patrones adicionales de datos personales. El entrenamiento abarcó aproximadamente 163.300 millones de tokens en 1.306.000 pasos (unas 2,2 pasadas sobre el corpus) con longitud de secuencia de 1.024, usando JAX/Flax sobre una Cloud TPU v4-32.

Es un encoder base, no un modelo generativo: está pensado para ser ajustado (fine-tuning) en clasificación de secuencias, clasificación de tokens (NER, POS), respuesta a preguntas extractiva o recuperación de información. Su relevancia actual radica en dos factores: la arquitectura ModernBERT (atención lineal y soporte nativo de contexto de 8.192 tokens en el diseño original) y que es la primera variante neerlandesa de la familia dmbert disponible abiertamente sin gating tras aplicar filtrado de opt-out TDM y datos personales.

Forma parte de la colección Dutch ModernBERT (`dmbert`) junto a variantes de 317M y 230M entrenadas sobre CulturaX y FineWeb-2.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, atención lineal) |
| Parametros totales | 263.009.664 según metadatos del Hub (denominado 230M en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens en pretraining; la arquitectura ModernBERT soporta hasta 8.192 (dato de diseño no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se listan cuantizaciones publicadas) |
| Idiomas soportados | neerlandés (nl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1,1 GB en el repo) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ModernBERT, un encoder transformer con atención lineal y mejoras de eficiencia respecto a BERT clásico. Tiene forma 22 capas × 1.024 dimensiones según la tabla de la familia dmbert, lo que concuerda con los 263 millones de parámetros reportados por el Hub (la model card lo redondea a 230M). Fue entrenado con modelado de lenguaje enmascarado durante aproximadamente 163.300 millones de tokens (1.306.000 pasos, unas 2,2 pasadas sobre el corpus) con longitud de secuencia de 1.024, usando JAX/Flax sobre Cloud TPU v4-32.

El corpus de pretraining es la porción neerlandesa (`nld_Latn`) de FineWeb-2, filtrada para eliminar contenido con opt-out de minería de texto y datos y patrones adicionales de datos personales. No se menciona entrenamiento con RLHF, DPO ni datos de instrucciones: es exclusivamente un modelo base MLM. El tokenizador es SentencePiece con espacios iniciales adjuntos a las palabras (`▁`), lo que tiene implicaciones prácticas para la construcción de máscaras y el cálculo de offsets de caracteres. Existe un artículo asociado: "Dutch ModernBERT: Pretraining, Design Ablations, and Text-and-Data-Mining Opt-Out Filtering" (arXiv:2612.48583).

## Capacidades

- Modelado de lenguaje enmascarado (fill-mask) en neerlandés.
- Base para ajuste fino en clasificación de secuencias (p. ej. análisis de sentimiento, detección de toxicidad).
- Base para clasificación de tokens: NER y POS tagging en neerlandés.
- Base para respuesta a preguntas extractiva (evaluado en SQuAD-NL v1.1).
- Base para tareas de recuperación y embeddings.
- Soporte de offsets de caracteres exactos en tokenización (`return_offsets_mapping=True`) para textos simples, pares y ventanas deslizantes de QA.
- Soporte de truncación configurable (`truncation_side`, por defecto `"left"` según la model card).
- No soporta generación de texto, tool calling, agentes ni capacidades multimodales (es un encoder).

## Casos de uso

- Clasificación de reseñas en neerlandés: ajuste fino de `AutoModelForSequenceClassification` sobre datasets como DBRD (evaluado en la model card con 95,86% de accuracy a 1.024 tokens); adecuado porque el modelo parte de pesos entrenados en neerlandés y requiere pocos ejemplos etiquetados para converger.
- NER y POS tagging en producción: la cabeza de clasificación de tokens aprovecha los offsets de caracteres exactos del tokenizador para alinear etiquetas con el texto original, útil en pipelines de extracción de entidades en documentos neerlandeses.
- Respuesta a preguntas extractiva sobre documentos: con contexto de 1.024 tokens durante pretraining y soporte de ventanas deslizantes (`return_overflowing_tokens=True`), puede integrarse en sistemas de QA sobre manuales o contratos en neerlandés (82,79 F1 en SQuAD-NL).
- Sistemas de moderación de contenido: la variante entrenada con filtrado de PII y opt-out TDM es adecuada para clasificar toxicidad o contenido sensible evitando datos con restricciones de minería.
- Recuperación semántica y búsqueda: los embeddings del encoder pueden usarse para indexar corpus neerlandeses; el filtrado de opt-out TDM reduce el riesgo legal en despliegues comerciales.
- Clasificación de documentos legales o administrativos: modelos dmbert de la misma familia se entrenaron filtrando dominios como `hebban.nl`, lo que indica un diseño orientado a corpus controlados; este modelo es útil cuando se necesita una licencia Apache 2.0 sin gating.
- Análisis de encuestas abiertas: clasificación multietiqueta de respuestas cortas en neerlandés con ajuste fino y truncación a ≤1.024 tokens.

## Benchmarks y rendimiento

Resultados de la model card (media de tres semillas 42, 43, 44; celdas con `[max − min]` en puntos porcentuales):

| Tarea | Métrica | dmbert-317m-culturax | dmbert-317m-fineweb2-optout | dmbert-230m-culturax | dmbert-230m-fineweb2-optout (este) | RobBERT-2023-base | RobBERT-2026 |
|---|---|---:|---:|---:|---:|---:|---:|
| DBRD, 1.024 tokens | accuracy | 96.64 [0.85] | 96.53 [0.19] | 96.12 [0.28] | 95.86 [1.14] | — | — |
| DBRD, 512 tokens | accuracy | 96.43 [0.85] | 96.50 [0.43] | 96.05 [0.52] | 96.02 [0.90] | 94.93 [0.80] | 93.15 [3.03] |
| SICK-NL | accuracy | 88.09 [1.17] | 87.97 [1.15] | 87.23 [0.76] | 84.19 [1.64] | 83.95 [0.72] | 78.32 [0.95] |
| SQuAD-NL v1.1 | F1 | 87.00 [0.90] | 85.22 [1.61] | 84.74 [0.60] | 82.79 [1.33] | 84.43 [0.64] | 76.99 [0.91] |
| SQuAD-NL v1.1 | exact match | 75.23 [0.93] | 73.57 [1.61] | 72.70 (dato truncado en la model card) | no disponible (dato truncado) | no disponible | no disponible |

Las celdas marcadas como "no disponible" corresponden a filas que aparecen truncadas en la información proporcionada. Los resultados de RobBERT se obtuvieron mediante puertos Flax verificados por logits bajo el mismo pipeline.

## Requisitos de hardware

- Inferencia en fp32: los 263M parámetros ocupan aproximadamente 1,0 GB de VRAM; en fp16/bf16 aproximadamente 0,53 GB.
- Inferencia en cuantización de 8 bits: aproximadamente 0,26 GB; en 4 bits, aproximadamente 0,13 GB (estimación por tamaño, no confirmada por benchmarks del autor).
- Cabe en cualquier GPU consumer con ≥2 GB de VRAM (RTX 3060, RTX 4090, etc.) para inferencia.
- GPU recomendadas para fine-tuning: RTX 4090 o superiores para secuencias cortas; A100/H100 para lotes grandes y secuencias de 1.024+ tokens.
- Despliegue: compatible con `transformers` (pipeline `fill-mask` y `AutoModelForMaskedLM`), así como vLLM, TGI, llama.cpp u Ollama según compatibilidad de ModernBERT en cada herramienta (no confirmado en la model card).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Acceso | DBRD (512) | SQuAD-NL F1 |
|---|---|---:|---|---|---:|---:|
| dmbert-230m-fineweb2-optout | 263M (230M nominal) | 1.024 en pretraining | Apache 2.0 | Abierto | 96.02 | 82.79 |
| dmbert-317m-fineweb2-optout | 317M | 1.024 | Apache 2.0 | Abierto | 96.50 | 85.22 |
| dmbert-230m-culturax | 230M | 1.024 | Apache 2.0 | Gated (`auto`) | 96.05 | 84.74 |
| RobBERT-2023-base | 125M | 512 (BERT clásico) | no disponible en la info | Abierto | 94.93 | 84.43 |
| RobBERT-2026 (NeoBERT) | 275M | no disponible en la info | no disponible en la info | Abierto | 93.15 | 76.99 |

La variante de 317M FineWeb-2 optout supera a este modelo en todas las tareas mostradas; RobBERT-2023-base obtiene mejor SQuAD-NL F1 (84,43 frente a 82,79) pero peor DBRD.

## Limitaciones y advertencias

- Es un modelo base MLM: no genera texto coherente ni sigue instrucciones; debe ajustarse antes de usarse en tareas supervisadas.
- Solo cubre neerlandés; el rendimiento en otros idiomas no está evaluado y se espera bajo.
- Sesgos: al entrenarse sobre FineWeb-2 filtrado por opt-out TDM y PII, el corpus puede estar sesgado hacia dominios que permiten minería de datos; no hay análisis de sesgos publicado en la información disponible.
- Riesgo de alucinación: limitado en un encoder, pero las predicciones MLM pueden ser incorrectas en dominios especializados.
- Espaciado del tokenizador: en fill-mask, escribir `de<mask>van` sin espacios para evitar discrepancias de tokens con el pretraining; con puntuación tras `<mask>`, usar sustitución directa de IDs.
- `truncation_side` por defecto es `"left"`; si se necesita conservar el prefijo, cambiarlo a `"right"`. Siempre pasar `max_length <= 1024`.
- Los offsets de caracteres de palabras no iniciales incluyen el espacio inicial (`▁`).
- Licencia Apache 2.0, sin restricciones de uso comercial conocidas; el filtrado de opt-out TDM reduce pero no elimina el riesgo legal del corpus de origen.
- Los resultados de benchmarks provienen de ajuste fino con hiperparámetros fijos (epoch 3, sin early stopping); el rendimiento en despliegues reales con otros hiperparámetros puede diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yhavinga/dmbert-230m-fineweb2-optout
- Colección Dutch ModernBERT (dmbert): https://huggingface.co/collections/yhavinga/dutch-modernbert-dmbert-6ad88daa5fd4ce2106e7901a
- Variante 317M CulturaX: https://huggingface.co/yhavinga/dmbert-317m-culturax
- Variante 317M FineWeb-2 optout: https://huggingface.co/yhavinga/dmbert-317m-fineweb2-optout
- Variante 230M CulturaX: https://huggingface.co/yhavinga/dmbert-230m-culturax
- Artículo: Dutch ModernBERT: Pretraining, Design Ablations, and Text-and-Data-Mining Opt-Out Filtering: https://arxiv.org/abs/2612.48583
- Artículo ModernBERT: https://arxiv.org/abs/2412.13663
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Referencias adicionales listadas en tags: arXiv:1910.00896, arXiv:2405.18392
- RobBERT-2023-base: https://huggingface.co/DTAI-KULeuven/robbert-2023-dutch-base
- RobBERT-2026: https://huggingface.co/pdelobelle/robbert-2026

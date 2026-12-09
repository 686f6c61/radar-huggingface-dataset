# suryatmodulus/false-negative-filter

## Resumen

false-negative-filter es un modelo de clasificación de texto desarrollado por el usuario suryatmodulus, obtenido mediante fine-tuning del modelo base `answerdotai/ModernBERT-large` (configuración `ModernBertForSequenceClassification`). Su función es binaria: decidir si una fila de datos debe conservarse (`retain`, etiqueta 1) o eliminarse (`remove`, etiqueta 0) en un pipeline de filtrado de falsos negativos, es decir, de ejemplos que deberían haberse descartado y no se descartaron. Está pensado para tareas de curación de datos (paper, quote, statement, citation_triplets y claim_evidence).

El modelo tiene 395.833.346 parámetros totales, un repositorio de 1,6 GB en formato safetensors y una ventana máxima de entrada de 1.024 tokens con truncación `longest_first`. Se distribuye a través de la librería transformers y es compatible con text-embeddings-inference y endpoints. Las etiquetas de entrenamiento fueron generadas por un profesor (Gemini 3.1 Pro) con un prompt específico, no por anotación humana directa.

Es relevante porque aborda un problema muy concreto en la construcción de datasets: la detección de ejemplos negativos mal etiquetados o irrelevantes que degradan la calidad de un corpus. La model card publica métricas de concordancia con el profesor (AUC, kappa de Cohen, precisión y recall) por tarea y umbrales de decisión específicos, lo que permite reproducir el comportamiento de filtrado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder), `ModernBertForSequenceClassification` |
| Parámetros totales | 395.833.346 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (truncación `longest_first`) |
| Tipos de cuantización | no disponible (pesos safetensors en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en ModernBERT-large, un transformer encoder con atención de soporte para secuencias largas y mecanismos de eficiencia propios de la familia ModernBERT. La cabeza de clasificación es `ModernBertForSequenceClassification` con dos etiquetas: `0` = `remove` y `1` = `retain`. La entrada sigue el formato `remove_retain_neutral_structured_v1`, con un máximo de 1.024 tokens y truncación `longest_first`.

El entrenamiento se realizó sobre 56.294 filas (12.346 de paper, 22.469 de quote y 21.479 de statement; 15.583 `remove` y 40.711 `retain`), con 1.782 filas de validación. Las etiquetas de profesor las generó Gemini 3.1 Pro con el prompt `strict_false_negative_remove_retain_v5`. Se entrenaron 4 épocas con learning rate 1e-5, scheduler lineal, warmup ratio 0,06, optimizador `adamw_torch` con weight decay 0,01, batch size 8 por dispositivo con 2 pasos de acumulación, precisión bfloat16 y gradient checkpointing, todo en una única GPU. El mejor checkpoint se seleccionó por AUC de validación (época 2, AUC 0,883) con semilla 20260508.

## Capacidades

- Clasificación binaria de texto (`remove` / `retain`) en tareas de filtrado de falsos negativos.
- Detección de ejemplos negativos mal etiquetados en corpus de paper, quote, statement, citation_triplets y claim_evidence.
- Decisión mediante umbral sobre la probabilidad de `retain` (`softmax(logits)[1]`), con umbrales específicos por tarea.
- Procesamiento de entradas de hasta 1.024 tokens con truncación configurable.
- Integración con pipelines de transformers y con text-embeddings-inference.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Curación de datasets de artículos científicos: el modelo clasifica filas del tipo `paper` y elimina las que no aportan, usando el umbral específico (0,90234375) para decidir si una fila se conserva.
- Limpieza de citas textuales en corpus: en la tarea `quote`, aplica un umbral bajo (0,166015625) y permite filtrar citas irrelevantes manteniendo alta concordancia con el profesor (0,873).
- Filtrado de afirmaciones en bases de conocimiento: en `statement`, con AUC 0,914 y F1 de `remove` de 0,660, es adecuado para descartar afirmaciones no respaldadas.
- Depuración de tripletas de citación: en `citation_triplets_mix2` y `mix5`, distingue negativos generados por BM25 de otros negativos, con umbrales diferenciados para cada subconjunto.
- Verificación de claim-evidence: en `claim_evidence`, con AUC 0,868, ayuda a eliminar pares afirmación-evidencia mal emparejados antes de alimentar un sistema de recuperación.
- Preprocesado en pipelines de generación aumentada por recuperación (RAG): filtra pasajes candidatos antes de la indexación para reducir ruido en la base vectorial.
- Control de calidad en anotación automática: al comparar las predicciones con etiquetas de profesor, sirve para auditar lotes de datos etiquetados por LLM.

## Benchmarks y rendimiento

Los datos disponibles son métricas de concordancia con las etiquetas de Gemini 3.1 Pro, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se presentan por tarea:

| Tarea | Filas | AUC | Concordancia | Kappa de Cohen | Precisión remove | Recall remove | F1 remove | F1 retain |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| paper | 150 | 0,811 | 0,840 | 0,476 | 0,667 | 0,500 | 0,571 | 0,902 |
| quote | 63 | 0,747 | 0,873 | 0,382 | 1,000 | 0,273 | 0,429 | 0,929 |
| statement | 329 | 0,914 | 0,900 | 0,605 | 0,865 | 0,533 | 0,660 | 0,941 |
| citation_triplets_mix2_no_specter2 | 600 | 0,783 | 0,897 | 0,325 | 0,432 | 0,339 | 0,380 | 0,944 |
| citation_triplets_mix2 (bm25) | 221 | 0,752 | 0,873 | 0,371 | 0,524 | 0,379 | 0,440 | 0,929 |
| citation_triplets_mix2 (otros) | 379 | 0,797 | 0,926 | 0,327 | 0,471 | 0,296 | 0,364 | 0,961 |
| citation_triplets_mix5_no_threshold | 600 | 0,847 | 0,857 | 0,471 | 0,551 | 0,562 | 0,557 | 0,915 |
| citation_triplets_mix5 (bm25) | 212 | 0,839 | 0,816 | 0,471 | 0,583 | 0,596 | 0,589 | 0,881 |
| citation_triplets_mix5 (otros) | 388 | 0,839 | 0,871 | 0,454 | 0,491 | 0,571 | 0,528 | 0,925 |
| claim_evidence | 1000 | 0,868 | 0,902 | 0,260 | 0,800 | 0,177 | 0,290 | 0,947 |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,8 GB en bfloat16 para los pesos (395,8 M de parámetros), más memoria para activaciones y batch; en la práctica es inferior a 2 GB para batches pequeños.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100, H100, RTX 4090, RTX 3090 y similares son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y superiores, e incluso en GPUs de gama baja con cuantización.
- Opciones de despliegue: transformers (librería nativa), text-embeddings-inference, endpoints compatibles; no se documenta soporte explícito de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| suryatmodulus/false-negative-filter | 395,8 M | 1.024 tokens | Clasificación binaria de filtrado | no disponible | Hugging Face |
| answerdotai/ModernBERT-large (base) | ~395 M | 8.192 tokens (según modelo base) | Encoder general | no disponible | Hugging Face |
| Modelos de clasificación de filtrado de datos | no disponible | no disponible | Clasificación binaria | no disponible | no disponible |

No se dispone de información sobre modelos comparables específicos de filtrado de falsos negativos en la documentación proporcionada.

## Limitaciones y advertencias

- Las etiquetas de entrenamiento provienen de Gemini 3.1 Pro, no de anotación humana; el modelo hereda los sesgos y errores del profesor.
- Las métricas de concordancia se calcularon sobre las mismas filas usadas para seleccionar los umbrales, por lo que pueden estar sobreestimadas.
- El recall de `remove` es bajo en varias tareas (por ejemplo, 0,177 en claim_evidence y 0,273 en quote), lo que implica que se escapan falsos negativos.
- La ventana de contexto es de solo 1.024 tokens, insuficiente para documentos largos sin truncación.
- No se especifican los idiomas soportados; el comportamiento multilingüe es desconocido.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial.
- El modelo está especializado en tareas concretas (paper, quote, statement, citation_triplets, claim_evidence) y su rendimiento fuera de ellas es incierto; existe un umbral por defecto (0,982) para tareas no listadas.
- Riesgo de alucinación no aplica directamente al ser un clasificador, pero sí de clasificaciones erróneas en dominios distintos al de entrenamiento.
- No se han publicado datos de sesgo demográfico ni de robustez ante dominios o distribuciones diferentes.

## Enlaces

- Hugging Face: https://huggingface.co/suryatmodulus/false-negative-filter
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large

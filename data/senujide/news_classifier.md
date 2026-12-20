# Senujide/news_classifier

## Resumen

Senujide/news_classifier es un modelo de clasificación de texto basado en distilbert-base-uncased, afinado por el usuario Senujide sobre un conjunto de datos propio de noticias del diario ceilandés Daily Mirror. Su tarea es asignar cada artículo a una de cinco categorías: Business, Opinion, Political gossip, Sports y World news. El modelo está pensado para un caso de uso muy acotado (clasificación temática de noticias en inglés de un medio concreto) y no para propósito general.

Arquitectura DistilBERT (transformer encoder destilado de BERT), con 66.957.317 parámetros según los metadatos del Hub y un repositorio de 0,3 GB en formato safetensors. La model card reporta métricas de validación en el mejor epoch (epoch 4 de 5): accuracy del 90,2 %, F1 ponderado del 90,13 %, precision ponderada del 90,24 % y recall ponderado del 90,2 %. No se especifica la longitud de contexto efectiva más allá del límite estándar de DistilBERT (512 tokens), ni la licencia.

Su relevancia es limitada: se trata de un fine-tuning pequeño, con una única descarga y sin likes en el momento de la consulta, útil como ejemplo de pipeline de clasificación de noticias o como base para experimentos con datasets propios, pero no como modelo de referencia en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder, destilado de BERT) |
| Parametros totales | 66.957.317 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; límite estándar de DistilBERT de 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización estándar de transformers) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de distilbert-base-uncased, un encoder transformer de 6 capas obtenido por destilación de BERT-base, y se ha afinado para clasificación de secuencias con 5 clases. La model card indica que el entrenamiento se realizó durante 5 epochs sobre un dataset propio de noticias del Daily Mirror (Sri Lanka), y que las métricas reportadas corresponden al mejor epoch (epoch 4).

No se detalla el número de ejemplos del dataset, la composición exacta, el tamaño de los splits, la tasa de aprendizaje ni si se aplicaron técnicas de regularización o aumento de datos. Tampoco se menciona el uso de RLHF, DPO ni ninguna innovación técnica adicional más allá del propio fine-tuning supervisado estándar de Hugging Face Transformers.

## Capacidades

- Clasificación de texto en inglés en 5 categorías: Business, Opinion, Political gossip, Sports y World news.
- Salida de etiqueta única por fragmento de texto, mediante la pipeline `text-classification` de Transformers.
- Compatible con Text Embeddings Inference y endpoints compatibles según los tags del Hub.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de razonamiento (thinking mode), visión, audio ni generación de texto libre.
- Capacidad multilingüe limitada al inglés (tag `en`).

## Casos de uso

- Clasificación automática de titulares y cuerpos de noticias del Daily Mirror: el modelo asigna una de las cinco categorías a cada artículo, lo que permite etiquetar automáticamente el archivo histórico del medio y alimentar secciones o recomendadores.
- Enrutado de contenidos en un CMS: integrar la pipeline en el flujo de publicación para sugerir la sección (Business, Sports, etc.) al editor antes de publicar, reduciendo el trabajo manual de categorización.
- Monitorización de cobertura temática: procesar lotes diarios de noticias y agregar el conteo por categoría para generar informes de distribución temática del medio.
- Filtrado de contenido para investigación: separar artículos de opinión y political gossip del resto para estudios de análisis de discurso o seguimiento de agenda política.
- Prototipado de pipelines de NLP: servir como ejemplo funcional de fine-tuning de DistilBERT con métricas de validación publicadas, útil en tutoriales o pruebas de concepto de clasificación de noticias.
- Detección de desequilibrios en datasets: usar el clasificador para identificar artículos mal etiquetados o ambiguos en un corpus propio antes de reentrenar el modelo.

## Benchmarks y rendimiento

Los únicos datos disponibles son las métricas de validación reportadas por el autor en la model card para el epoch 4:

| Metrica | Valor |
|---|---|
| Accuracy | 90,2 % |
| F1-Score (weighted) | 90,13 % |
| Precision (weighted) | 90,24 % |
| Recall (weighted) | 90,2 % |

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) ni comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (66,9 M de parámetros, aproximadamente 268 MB de pesos), y en torno a 150-200 MB en cuantización de 8 bits.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, aunque no necesita aceleración dedicada.
- Cabe en CPU y en GPU consumer de gama baja sin problemas; el cuello de botella será el throughput de la pipeline, no la memoria.
- Opciones de despliegue: Transformers (`pipeline`), Text Embeddings Inference (según tags del Hub), y exportación a ONNX o cuantización con herramientas estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, la inferencia en CPU es viable para lotes pequeños.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Senujide/news_classifier | 66,9 M | 512 tokens (estándar DistilBERT) | 90,2 % accuracy en su dataset propio | no disponible | Hugging Face Hub |
| distilbert-base-uncased | 66,9 M | 512 tokens | No aplica (modelo base sin fine-tuning) | Apache 2.0 | Hugging Face Hub |
| bert-base-uncased | 110 M | 512 tokens | No aplica (modelo base sin fine-tuning) | Apache 2.0 | Hugging Face Hub |

La comparativa se limita a modelos base de la misma familia, ya que no se han identificado en la información disponible clasificadores de noticias comparables con métricas publicadas. El modelo de Senujide es un fine-tuning específico del Daily Mirror y no es directamente comparable con clasificadores genéricos de noticias.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrenó exclusivamente con noticias del Daily Mirror (Sri Lanka), por lo que puede presentar sesgos de dominio y de estilo editorial del medio; su comportamiento fuera de ese corpus no está evaluado.
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede asignar etiquetas incorrectas con alta confianza en textos fuera de dominio.
- Limitaciones de contexto e idioma: solo inglés y, presumiblemente, el límite de 512 tokens de DistilBERT; textos más largos requieren truncado o segmentación.
- Restricciones de licencia: la licencia no está especificada en el Hub ni en la model card, lo que impide confirmar si el uso comercial está permitido; conviene contactar con el autor antes de usarlo en producción.
- Caveats para producción: el dataset de entrenamiento no está documentado (tamaño, splits, posible solapamiento), las métricas son de validación interna y no hay evaluación en test independiente; con una sola descarga y cero likes, el modelo no tiene validación comunitaria.
- El nombre del repositorio (`news_classifier`) no refleja el alcance real (noticias del Daily Mirror), lo que puede llevar a expectativas erróneas.

## Enlaces

- Hugging Face: https://huggingface.co/Senujide/news_classifier
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Documentación de Transformers (pipeline text-classification): https://huggingface.co/docs/transformers/main/en/main_classes/pipelines#transformers.pipeline

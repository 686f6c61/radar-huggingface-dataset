# paulaliyong/ner-wikiann-es

## Resumen

ner-wikiann-es es un modelo de reconocimiento de entidades nombradas (NER) para castellano, publicado por el usuario paulaliyong en Hugging Face. Se trata de un fine-tuning del modelo BERT base en castellano de la Universidad de Chile (dccuchile/bert-base-spanish-wwm-cased), entrenado con la librería Transformers y generado automáticamente mediante el Trainer. El modelo resuelve la tarea de token classification, es decir, la asignación de etiquetas BIO a cada token de un texto para identificar entidades como personas, organizaciones o localizaciones.

El nombre del modelo sugiere que el entrenamiento se realizó sobre el corpus WikiANN en castellano, un conjunto de datos multilingüe de entidades nombradas derivado de Wikipedia. Sin embargo, la model card no confirma explícitamente el dataset utilizado ni las etiquetas del esquema, y declara que la información sobre datos de entrenamiento y usos previstos "necesita más información".

Se trata de un modelo de 109.265.671 parámetros (aproximadamente 109 millones), con arquitectura BERT base y pesos en formato safetensors. Su relevancia es limitada: cuenta con 29 descargas, 0 likes, no declara licencia y no publica resultados de benchmarks. Es un artefacto de fine-tuning de bajo perfil, útil únicamente como referencia o experimento, no como modelo de producción sin una evaluación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder bidireccional) |
| Parametros totales | 109.265.671 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BERT admite hasta 512 tokens, dato no declarado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base es de castellano; la model card no lo declara) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de dccuchile/bert-base-spanish-wwm-cased, un BERT base entrenado con whole word masking sobre corpus en castellano. La arquitectura es un transformer encoder bidireccional con aproximadamente 109 millones de parámetros, adaptado para token classification mediante una cabeza de clasificación sobre la salida del encoder. No se trata de un modelo generativo ni de un modelo MoE; es un encoder discriminativo.

El entrenamiento se realizó durante 3 épocas con un learning rate de 5e-05, batch size de 32 (tanto en entrenamiento como en evaluación), semilla 42, optimizador AdamW con betas (0.9, 0.999) y epsilon 1e-08, y scheduler lineal. La pérdida de validación evolución de 0.2016 en la época 1 a 0.1839 en la época 2 y 0.1999 en la época 3, lo que sugiere un ligero sobreajuste en la última época. El dataset de entrenamiento no se especifica ("unknown dataset" según la model card), aunque el nombre del modelo apunta a WikiANN en castellano. No se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo técnicas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Reconocimiento de entidades nombradas (NER) sobre texto en castellano, presumiblemente con etiquetas tipo PER, ORG, LOC y MISC según el esquema WikiANN, aunque el esquema exacto no se declara.
- Clasificación a nivel de token (token classification), adecuada para tareas de etiquetado secuencial.
- No es un modelo generativo: no produce texto libre.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-step.
- Capacidades multilingües no declaradas; el modelo base es específico de castellano.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Extracción de entidades en documentos en castellano: el modelo puede etiquetar personas, organizaciones y localizaciones en textos administrativos o periodísticos, siempre que se valide previamente el esquema de etiquetas y la calidad sobre el dominio objetivo.
- Enriquecimiento de metadatos en bases documentales: aplicar el modelo sobre corpus de noticias o informes para poblar índices de búsqueda con entidades nombradas.
- Preprocesamiento para pipelines de RAG: identificar entidades en fragmentos de texto para mejorar la recuperación o la desambiguación de consultas.
- Anonimización parcial de textos: detectar nombres de personas u organizaciones antes de aplicar reglas de redacción, con revisión humana obligatoria.
- Etiquetado asistido en proyectos de anotación: usar las predicciones como preanotación para acelerar el trabajo de anotadores humanos, dado el bajo coste computacional del modelo.
- Experimentación académica y comparación de fine-tunings: servir como referencia de un fine-tuning BERT sobre WikiANN en castellano para reproducir o comparar resultados.
- Clasificación de entidades en formularios o correos: detectar organizaciones o localizaciones en campos de texto libre, con validación previa del rendimiento real.

## Benchmarks y rendimiento

La model card declara un model-index sin resultados (results: []). El único dato numérico publicado es la pérdida de validación de 0.1999 en la evaluación, junto con la evolución de pérdidas de entrenamiento y validación por época:

| Epoca | Training loss | Validation loss |
|---|---|---|
| 1.0 | 0.2976 | 0.2016 |
| 2.0 | 0.1530 | 0.1839 |
| 3.0 | 0.0965 | 0.1999 |

No se han publicado resultados de benchmarks (F1, precisión, recall, MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.4-0.5 GB en fp32 para los 109 millones de parámetros, y en torno a 0.2-0.3 GB en fp16 o int8. Cifras estimadas a partir del número de parámetros, no declaradas por el autor.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está sobredimensionado para GPUs de gama alta.
- Cabe en cualquier GPU consumer actual e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (pipeline de token-classification), Text Embeddings Inference no aplica, ONNX Runtime, o exportación a llama.cpp no aplica (no es un modelo generativo). vLLM y TGI no están pensados para este tipo de encoder, aunque TGI podría no soportarlo directamente.
- Latencia y throughput: no disponibles; al ser un BERT base, el throughput en GPU moderna es alto (miles de tokens por segundo), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| paulaliyong/ner-wikiann-es | 109M | no disponible | NER castellano | no disponible | Hugging Face, 29 descargas |
| dccuchile/bert-base-spanish-wwm-cased | 110M aprox. | 512 tokens | Modelo base (MLM) | no disponible en esta ficha | Hugging Face, muy popular |
| Modelos NER castellano de referencia (p. ej. fine-tunings sobre WikiANN) | variable | 512 tokens | NER castellano | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo (F1) para este modelo, por lo que la comparativa se limita a parámetros, contexto y disponibilidad. No se han identificado en la información proporcionada alternativas concretas con resultados publicados que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- La model card está generada automáticamente y declara explícitamente que faltan datos sobre descripción, usos previstos, datos de entrenamiento y limitaciones.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier uso en producción.
- No se declara el esquema de etiquetas ni el dataset exacto, por lo que no se puede garantizar qué tipos de entidades detecta ni con qué granularidad.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y falsos negativos en la etiquetación; sin métricas F1 publicadas no se puede estimar su fiabilidad.
- El modelo base es de castellano; no hay evidencia de soporte para otras lenguas ni para variantes dialectales.
- La pérdida de validación aumenta en la época 3, lo que sugiere sobreajuste; el checkpoint final puede no ser el mejor.
- El modelo tiene muy poca tracción (29 descargas, 0 likes) y no ha sido validado por la comunidad.
- No debe usarse en producción sin una evaluación propia sobre el dominio objetivo y sin revisión humana en tareas sensibles (anonimización, cumplimiento normativo).

## Enlaces

- Hugging Face: https://huggingface.co/paulaliyong/ner-wikiann-es
- Modelo base: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.

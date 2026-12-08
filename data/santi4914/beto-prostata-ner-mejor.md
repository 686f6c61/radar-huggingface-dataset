# Santi4914/beto-prostata-ner-mejor

## Resumen

`beto-prostata-ner-mejor` es un modelo de reconocimiento de entidades nombradas (NER) en castellano, afinado a partir del checkpoint base `dccuchile/bert-base-spanish-wwm-cased` (BETO), un encoder BERT con tokenización *whole word masking* y casing preservado entrenado sobre corpus en español. El autor, Santi4914, lo publica como resultado de un taller académico de Procesamiento de Lenguaje Natural de la Universidad del Valle, y lo orienta a la extracción de entidades sobre un corpus denominado "próstata".

Se trata de un modelo pequeño y especializado: 109.276.437 parámetros en formato safetensors (un BERT-base, ~0,4 GB en el repositorio), sin información publicada sobre licencia, idiomas declarados ni pipeline. Su relevancia es, por tanto, acotada: sirve como ejemplo reproducible de un fine-tuning NER con métricas de test reportadas (F1 de 0,9696), pero no como modelo de propósito general.

La ficha se ha elaborado únicamente con los datos disponibles en la model card y en los metadatos de Hugging Face; cualquier aspecto no documentado se marca explícitamente como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (BETO, `dccuchile/bert-base-spanish-wwm-cased`) |
| Parametros totales | 109.276.437 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la del BERT base de referencia es 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base es de castellano) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de clasificación de tokens sobre BETO (`bert-base-spanish-wwm-cased`), es decir, un encoder BERT de 12 capas con vocabulario en castellano y tokenización *whole word masking* con distinción de mayúsculas. La cabeza de NER se entrena sobre el denominado "dataset próstata" del Taller 2 de PLN de la Universidad del Valle; no se especifica el esquema de etiquetas, el número de entidades ni el tamaño del corpus.

Según la model card, se realizó una búsqueda de hiperparámetros limitada al tamaño de batch: se probaron batches de 8, 16 y 32, con 6 épocas de entrenamiento, seleccionando batch 8 por F1 de validación y quedándose con la época 6 como mejor época. No se documentan la tasa de aprendizaje, el optimizador, la composición del dataset, el número de tokens de entrenamiento ni si hubo etapas de RLHF/DPO (no aplicables a un NER). El autor adjunta un fichero `desempeno_batches.json` con precisión, recall y F1 de test para los tres batches.

## Capacidades

- Reconocimiento de entidades nombradas (NER) sobre texto en castellano del dominio del corpus de entrenamiento.
- Clasificación a nivel de token: asigna una etiqueta BIO (u otro esquema, no documentado) a cada token de entrada.
- Extracción de entidades en documentos del ámbito del dataset "próstata" (probablemente dominio biomédico, no confirmado).
- No se documenta soporte de tool calling ni function calling.
- No se documenta capacidad de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe más allá del castellano del modelo base.
- No se documenta modo *thinking*, visión ni audio.
- No se documenta generación de texto: es un encoder discriminativo, no un modelo generativo.

## Casos de uso

- Extracción de entidades en informes clínicos de próstata: el modelo puede etiquetar términos relevantes (patologías, procedimientos, medidas) en textos del dominio para los que fue afinado, siempre que el esquema de etiquetas coincida con el del entrenamiento.
- Preanotación en pipelines de anotación manual: sirve como primer paso para que anotadores humanos revisen y corrijan entidades, reduciendo el coste de etiquetado en corpus biomédicos en castellano.
- Enriquecimiento de historiales electrónicos: indexar entidades extraídas para búsqueda semántica o filtrado de pacientes en un sistema de información hospitalaria, con revisión humana obligatoria por tratarse de un modelo académico.
- Prototipado académico y docencia: ejemplo reproducible de fine-tuning NER con BETO, útil para comparar configuraciones de batch y épocas con las métricas reportadas.
- Evaluación comparativa de encoders en castellano: como baseline NER de ~109 M de parámetros frente a otros modelos BETO o RoBERTa-es en tareas de extracción de entidades.
- Extracción de entidades en textos de divulgación médica sobre próstata: identificar términos anatómicos o patológicos en artículos y notas para construir glosarios o taxonomías.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (conjunto de test del dataset "próstata"):

| Metrica | Valor |
|---|---|
| Precision (test) | 0,9687 |
| Recall (test) | 0,9706 |
| F1 (test) | 0,9696 |
| Batch seleccionado | 8 |
| Epocas | 6 (mejor: 6) |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparaciones con otros modelos en el mismo corpus.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~0,44 GB solo para pesos (109 M × 4 bytes), más activaciones y overhead; en la práctica cabe en cualquier GPU consumer con 4 GB o más.
- En fp16: ~0,22 GB de pesos; cuantización a int8 no documentada pero técnicamente viable con herramientas estándar.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes, A100/H100 o RTX 4090/3090; para inferencia individual, GTX 1660, RTX 3050 o incluso CPU.
- Cabe en GPU consumer: sí, en todas las GPU con al menos 2-4 GB de VRAM.
- Opciones de despliegue: `transformers` (PyTorch), `onnxruntime`, `vLLM` no aplica (no es generativo), `llama.cpp`/`Ollama` no soportan BERT NER de forma nativa; `TGI` no está orientado a este tipo de modelo. La vía estándar es `pipeline("token-classification")` de Hugging Face.
- Latencia y throughput: no disponibles; para un BERT-base en GPU moderna se espera del orden de milisegundos por secuencia corta, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Santi4914/beto-prostata-ner-mejor | 109,3 M | no disponible | NER dominio próstata | no disponible | Hugging Face |
| dccuchile/bert-base-spanish-wwm-cased (BETO) | ~110 M | 512 tokens | Modelo base (MLM) | no disponible en esta ficha | Hugging Face |
| PlanTL-GOB-ES/roberta-base-bne | ~125 M | 512 tokens | Modelo base en castellano | no disponible en esta ficha | Hugging Face |
| Modelos NER genéricos en castellano (p. ej. `mrm8488/bert-spanish-cased-finetuned-ner`) | ~110 M | 512 tokens | NER general | no disponible en esta ficha | Hugging Face |

No se dispone de métricas comparables en el mismo corpus para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo académico sin licencia declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor antes de utilizarlo en producción.
- Entrenado sobre un único dataset ("próstata") de un taller universitario; el dominio y el esquema de etiquetas son desconocidos, por lo que su generalización fuera de ese corpus es incierta.
- Riesgo de alucinación y de falsos positivos/negativos en entidades fuera de la distribución de entrenamiento; las métricas de 0,97 de F1 corresponden solo al conjunto de test del propio dataset.
- Sin información sobre sesgos: no se documenta evaluación de sesgos demográficos, de género ni de dominio.
- Sin información sobre idiomas soportados ni sobre el tamaño de contexto efectivo; se hereda del BERT base, presumiblemente 512 tokens, pero no está confirmado.
- No es un modelo generativo: no debe usarse para chat, resumen ni generación de texto.
- En aplicaciones clínicas, cualquier extracción debe pasar por revisión humana; el modelo no está validado clínicamente.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni de validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Santi4914/beto-prostata-ner-mejor
- Modelo base BETO: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
- Repositorio BETO (GitHub): https://github.com/dccuchile/beto
- Documentación de `pipeline("token-classification")` de Transformers: https://huggingface.co/docs/transformers/main_classes/pipelines#transformers.TokenClassificationPipeline
- Fichero de métricas por batch citado en la model card: `desempeno_batches.json` (incluido en el repositorio del modelo)

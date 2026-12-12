# ntr2026/clasificador-muchocine

## Resumen

clasificador-muchocine es un modelo de clasificación de texto en castellano obtenido mediante fine-tuning de dccuchile/bert-base-spanish-wwm-cased, el conocido BERT base entrenado con whole word masking sobre corpus en español. Lo publica el usuario ntr2026 en Hugging Face y su propósito, a juzgar por el identificador y la etiqueta "classification", es clasificar textos relacionados con la plataforma de críticas de cine MuchoCine, presumiblemente sentimiento o categorías de reseñas.

El modelo tiene 109.854.725 parámetros (un BERT base estándar con vocabulario en español), se distribuye en formato safetensors con un repositorio de 0,9 GB y se entrenó durante 3 épocas con AdamW fused, learning rate de 5e-05 y batch de 64. La model card es la generada automáticamente por el Trainer de Transformers, por lo que la información sobre datos, etiquetas y usos previstos es muy escasa.

Es relevante ahora porque demuestra el patrón habitual de fine-tuning de BERT español para tareas de clasificación con pocos recursos, y porque su evaluación declarada (accuracy 0,9989, loss 0,0081) sugiere un ajuste muy fuerte sobre un conjunto de evaluación pequeño o poco diverso. Conviene tratar esas cifras con cautela, ya que no hay información sobre el dataset ni sobre particiones independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, variante spanish-wwm-cased) |
| Parametros totales | 109.854.725 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BERT admite 512 tokens, pero la model card no lo declara) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion dinamica estandar de PyTorch, no documentada por el autor) |
| Idiomas soportados | no disponible (el modelo base es en español, pero el autor no lo declara) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,9 GB |
| Libreria | transformers |
| Pipeline | text-classification |
| Modelo base | dccuchile/bert-base-spanish-wwm-cased |

## Arquitectura y entrenamiento

La arquitectura es la de BERT base: 12 capas de encoder Transformer, atención multi-cabeza bidireccional y tokenizador WordPiece con whole word masking y distinción de mayúsculas, heredada de dccuchile/bert-base-spanish-wwm-cased. Sobre esa base se ha añadido una cabeza de clasificación (clasificador lineal sobre el token [CLS]) y se ha ajustado el conjunto completo, como indica la etiqueta generated_from_trainer.

Los hiperparámetros documentados son: learning rate 5e-05, batch de entrenamiento y evaluación de 64, 3 épocas, semilla 42, optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal. El entrenamiento consta de 1962 pasos totales, lo que implica aproximadamente 654 pasos por época y, con batch 64, alrededor de 41.856 ejemplos de entrenamiento. No se documenta el dataset ("None dataset"), la composición de las etiquetas, si hubo validación cruzada ni si se aplicaron técnicas de regularización adicionales. Las versiones de framework declaradas son Transformers 5.27.1, PyTorch 2.14.1+cu130, Datasets 5.2.0 y Tokenizers 0.23.3.

## Capacidades

- Clasificación de texto en español: asigna una etiqueta a una secuencia de entrada mediante la cabeza de clasificación ajustada.
- Especialización probable en reseñas o textos de cine, dado el nombre del modelo (clasificador-muchocine), aunque el autor no detalla las clases.
- Inferencia por lotes con la API estándar de transformers (pipeline text-classification).
- Compatibilidad con text-embeddings-inference y endpoints compatibles, según las etiquetas del repositorio.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un encoder discriminativo.
- Capacidades multilingües: no disponibles; el modelo base está entrenado en español.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Clasificación de sentimiento en reseñas de cine: el modelo puede etiquetar críticas de usuarios como positivas o negativas, aprovechando el ajuste sobre textos del dominio MuchoCine y la ventana de 512 tokens del BERT base para reseñas de longitud media.
- Moderación de comentarios en plataformas de contenido audiovisual: clasificación automática de reseñas tóxicas o fuera de temática, con latencia baja por ser un modelo de 110 millones de parámetros.
- Enrutado de tickets de soporte: si las clases entrenadas incluyen categorías temáticas, puede usarse como primer filtro para dirigir consultas de usuarios a departamentos concretos.
- Etiquetado de datasets a gran escala: al ser un encoder pequeño, permite procesar millones de documentos en GPU de consumo para preanotar corpus de reseñas antes de revisión humana.
- Análisis de opinión de producto en pipelines de BI: integrado en un servicio de inferencia (por ejemplo, con text-embeddings-inference o un servidor FastAPI), puede alimentar dashboards con la distribución de sentimiento por película o plataforma.
- Detección de spam o reseñas no auténticas: si el conjunto de entrenamiento incluyó esa clase, el modelo puede filtrar opiniones artificiales en plataformas de críticas.
- Clasificación de documentos en español en entornos con recursos limitados: al caber en CPU y en GPU de consumo, es adecuado para despliegues on-premise sin infraestructura dedicada.

## Benchmarks y rendimiento

El model-index del autor no contiene resultados. La model card declara métricas de validación durante el entrenamiento:

| Epoca | Step | Validation loss | Accuracy |
|---|---|---|---|
| 1.0 | 654 | 0.0401 | 0.9889 |
| 2.0 | 1308 | 0.0106 | 0.9982 |
| 3.0 | 1962 | 0.0081 | 0.9989 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos de referencia. Las cifras anteriores corresponden al conjunto de evaluación interno del autor, cuya composición y tamaño no se documentan.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,44 GB de pesos (110 M de parámetros × 4 bytes), más activaciones; en la práctica, alrededor de 1 GB con batch pequeño.
- VRAM estimada en fp16: aproximadamente 0,22 GB de pesos; en int8, alrededor de 0,11 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 y H100 son sobredimensionadas para este modelo, que también funciona en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers con pipeline text-classification, text-embeddings-inference (según etiquetas del repo), ONNX Runtime, TorchScript, y exportación a GGUF para llama.cpp aunque no está documentada por el autor.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera un throughput de miles de secuencias por segundo en GPU moderna con batch grande, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ntr2026/clasificador-muchocine | 109,9 M | no disponible (base BERT: 512) | no disponible | Hugging Face, 17 descargas | Fine-tuning específico de dominio, sin benchmarks publicados |
| dccuchile/bert-base-spanish-wwm-cased | 109,9 M | 512 | no disponible en la informacion | Hugging Face, ampliamente usado | Modelo base; requiere fine-tuning para clasificación |
| PlanTL-GOB-ES/roberta-base-bne | 125 M | 512 | no disponible en la informacion | Hugging Face | RoBERTa entrenado con corpus BNE; alternativa habitual para clasificación en español |
| finiteautomata/beto-sentiment-analysis | 110 M | 512 | no disponible en la informacion | Hugging Face | BETO ajustado para sentimiento en español; comparable en tarea si el objetivo es análisis de opinión |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La model card es la generada automáticamente por el Trainer y no documenta el dataset, las clases ni los usos previstos; no se puede verificar qué etiquetas produce el modelo.
- La accuracy declarada (0,9989) procede de un conjunto de evaluación interno sin descripción; es probable que exista fuga de datos o que el conjunto sea muy pequeño o poco diverso, por lo que no debe tomarse como indicador de rendimiento en producción.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas fuera de la distribución de entrenamiento, especialmente con textos largos, ironía o vocabulario no visto.
- Licencia no disponible: no se puede confirmar el uso comercial; hay que contactar con el autor o asumir los términos del modelo base, que tampoco se detallan en la información disponible.
- El modelo base está orientado al español; no hay evidencia de soporte multilingüe.
- Ventana de contexto limitada al máximo del BERT base (512 tokens); textos más largos requieren truncado o segmentación.
- Con 17 descargas y 0 likes, no hay evidencia de uso en producción ni validación por la comunidad.
- No se documentan sesgos; al ser un fine-tuning sobre un dominio concreto (cine), puede heredar sesgos del corpus de reseñas y del corpus del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ntr2026/clasificador-muchocine
- Modelo base: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased

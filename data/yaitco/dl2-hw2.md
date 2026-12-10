# YaItco/DL2-HW2

## Resumen

DL2-HW2 es un modelo de clasificación de tokens (token classification) obtenido mediante fine-tuning del modelo de embeddings BAAI/bge-small-en-v1.5, desarrollado por el usuario YaItco. Se trata de un ejercicio de entrenamiento (probablemente una tarea académica o de aprendizaje, a juzgar por el identificador DL2-HW2 y la model card autogenerada sin completar) que adapta un encoder BERT pequeño a una tarea de etiquetado a nivel de token, presumiblemente reconocimiento de entidades nombradas u otra tarea similar de etiquetado secuencial.

El modelo parte de la arquitectura BERT de bge-small-en-v1.5, con 33.215.625 parámetros totales, y ha sido entrenado durante 3 épocas con un learning rate de 2e-5, batch size de 8 y el optimizador AdamW fused. Alcanza métricas de evaluación notables (F1 de 0,9257, precisión de 0,9145, recall de 0,9371 y accuracy de 0,9796), aunque el dataset de entrenamiento y evaluación no está especificado en la model card.

Su relevancia es limitada: se trata de un modelo de nicho con solo 15 descargas y sin documentación sobre el conjunto de datos, los idiomas soportados ni los usos previstos. Resulta útil únicamente como referencia de un fine-tuning sobre bge-small-en-v1.5 para tareas de etiquetado de tokens, pero carece de la información necesaria para evaluar su idoneidad en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), fine-tuning de BAAI/bge-small-en-v1.5 |
| Parametros totales | 33.215.625 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura BERT de bge-small-en-v1.5, un encoder transformer de pequeño tamaño (33,2 millones de parámetros) originalmente diseñado para generar embeddings de frases en inglés. Sobre esta base se ha realizado un fine-tuning para token classification, lo que implica añadir una cabeza de clasificación sobre las representaciones contextuales del encoder para etiquetar cada token de la secuencia de entrada.

El entrenamiento se llevó a cabo durante 3 épocas con un learning rate de 2e-5, batch size de 8 (tanto en entrenamiento como en evaluación), semilla 42, optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-8, y un scheduler lineal. El dataset de entrenamiento no está especificado ("unknown dataset" según la model card), al igual que la composición del mismo, el número de tokens o si se aplicaron técnicas de RLHF o DPO. Las versiones de framework utilizadas fueron Transformers 5.17.0, PyTorch 2.14.0+cu132, Datasets 5.0.1 y Tokenizers 0.23.2.

## Capacidades

- Clasificación de tokens: etiquetado a nivel de token sobre secuencias de texto, típicamente para reconocimiento de entidades nombradas (NER), etiquetado POS u otras tareas de etiquetado secuencial.
- Generación de texto: no soportada (es un encoder, no un modelo generativo).
- Razonamiento, código y matemáticas: no soportados de forma nativa.
- Tool calling / function calling: no soportado.
- Soporte de agentes y multi-step reasoning: no soportado.
- Capacidades multilingües: no disponibles (el modelo base es de inglés, pero no se especifica el alcance del fine-tuning).
- Capacidades especiales: no se documentan modos de pensamiento, visión ni audio.

## Casos de uso

- Reconocimiento de entidades nombradas (NER): el modelo puede etiquetar tokens para extraer entidades (personas, organizaciones, lugares) en pipelines de procesamiento de lenguaje natural, aprovechando su naturaleza de token classification.
- Etiquetado de secuencias en dominios específicos: si el dataset de fine-tuning corresponde a un dominio concreto (no documentado), podría emplearse para etiquetar términos especializados en textos de ese ámbito.
- Preprocesamiento para extracción de información: servir como componente de un pipeline mayor que identifique entidades antes de pasarlas a un modelo generativo o a una base de datos.
- Anonimización de textos: el etiquetado de tokens permite detectar y enmascarar datos personales en documentos, siempre que las etiquetas del modelo correspondan a ese tipo de entidades.
- Clasificación de términos en búsqueda: etiquetar consultas o documentos para mejorar la recuperación de información en sistemas de búsqueda semántica.
- Prototipado académico: útil como ejemplo de fine-tuning de bge-small-en-v1.5 para tareas de etiquetado, replicable en entornos con recursos limitados por su tamaño reducido.

## Benchmarks y rendimiento

El autor declara en la model card los siguientes resultados en el conjunto de evaluación:

| Métrica | Valor |
|---|---|
| Loss | 0,0874 |
| Precision | 0,9145 |
| Recall | 0,9371 |
| F1 | 0,9257 |
| Accuracy | 0,9796 |

Evolución por época:

| Época | Training loss | Validation loss | Precision | Recall | F1 | Accuracy |
|---|---|---|---|---|---|---|
| 1 | 0,0682 | 0,0905 | 0,9024 | 0,9324 | 0,9172 | 0,9785 |
| 2 | 0,0456 | 0,0879 | 0,9129 | 0,9369 | 0,9247 | 0,9792 |
| 3 | 0,0389 | 0,0874 | 0,9145 | 0,9371 | 0,9257 | 0,9796 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (33,2 millones de parámetros, aproximadamente 133 MB de pesos), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en CPU sin problemas para lotes pequeños.
- Cabe en GPU consumer: sí, en cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: transformers (pipeline de token-classification), ONNX Runtime, TGI (con soporte de clasificación), o exportación a otros runtimes de inferencia.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo, la latencia por secuencia debería ser de pocos milisegundos en GPU y de decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DL2-HW2 | 33,2 M | no disponible | Token classification | MIT | Hugging Face (15 descargas) |
| BAAI/bge-small-en-v1.5 | 33,4 M | 512 tokens | Embeddings de frases | MIT | Hugging Face (ampliamente usado) |
| dslim/bert-base-NER | 108 M | 512 tokens | NER | MIT | Hugging Face |
| Jean-Baptiste/roberta-large-ner-english | 355 M | 512 tokens | NER | MIT | Hugging Face |

La comparación directa con modelos NER de referencia no es posible sin conocer el dataset de evaluación de DL2-HW2, ya que las métricas declaradas (F1 0,9257) corresponden a un conjunto de evaluación no especificado y no son comparables con los benchmarks estándar de CoNLL-2003 u otros.

## Limitaciones y advertencias

- Dataset de entrenamiento y evaluación no documentado: la model card indica "unknown dataset", por lo que no se puede verificar la validez de las métricas ni la generalización del modelo.
- Idiomas no especificados: el modelo base es de inglés, pero no se confirma el alcance lingüístico del fine-tuning.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede producir etiquetas incorrectas en tokens fuera de la distribución de entrenamiento.
- Sesgos conocidos: no documentados; al no conocerse el dataset, no se pueden evaluar sesgos de dominio o demográficos.
- Licencia MIT: permite uso comercial, pero al ser un modelo sin documentación ni validación externa, no se recomienda su uso en producción sin una evaluación propia.
- Modelo de nicho con solo 15 descargas y sin mantenimiento documentado: no hay garantías de soporte ni actualizaciones.
- Longitud de contexto no confirmada: aunque el modelo base soporta 512 tokens, no se especifica si el fine-tuning mantiene esa ventana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YaItco/DL2-HW2
- Modelo base BAAI/bge-small-en-v1.5: https://huggingface.co/BAAI/bge-small-en-v1.5

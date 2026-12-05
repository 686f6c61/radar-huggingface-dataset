# pmarsan/clasificador-muchocine2

## Resumen

`pmarsan/clasificador-muchocine2` es un modelo de clasificación de texto en español obtenido mediante fine-tuning de `dccuchile/bert-base-spanish-wwm-cased`, el BERT base entrenado por el grupo DCC de la Universidad de Chile sobre corpus en castellano. El modelo lo publica el usuario pmarsan en Hugging Face y está orientado, por su nombre, a la clasificación de reseñas o textos del dominio de cine (Muchocine), aunque la model card no documenta explícitamente la tarea ni las etiquetas de salida.

Se trata de un encoder transformer de tipo BERT con 109.854.725 parámetros, pesos en safetensors y un tamaño de repositorio de 0,4 GB. El autor reporta en la model card una accuracy de 0,9989 y una pérdida de validación de 0,0076 tras 3 épocas de entrenamiento, resultados que deben interpretarse con cautela porque no se especifica el conjunto de evaluación ni el número de clases.

Su relevancia es acotada: es un modelo pequeño, de nicho y sin métricas desglosadas (el model-index no incluye resultados), útil como ejemplo de fine-tuning de BERT español para clasificación o como base para tareas de análisis de sentimiento en dominios cinematográficos, pero no como modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (BERT base spanish WWM cased) |
| Parámetros totales | 109.854.725 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BERT admite hasta 512 tokens, no confirmado en la model card) |
| Tipos de cuantización | no disponible (pesos safetensors en fp32; cuantización posible vía herramientas externas) |
| Idiomas soportados | no disponible (el modelo base está entrenado en español) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Librería | transformers |
| Modelo base | dccuchile/bert-base-spanish-wwm-cased |
| Tamaño del repositorio | 0,4 GB |
| Fecha de creación | 2026-12-05 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo de `dccuchile/bert-base-spanish-wwm-cased`, un BERT base con vocabulario en español y enmascaramiento de palabras completas (whole word masking). La arquitectura es un transformer encoder bidireccional con cabeza de clasificación sobre el token `[CLS]`. No hay innovaciones arquitectónicas propias: se trata de un ajuste supervisado estándar para clasificación de secuencias.

Los hiperparámetros documentados son: learning rate 5e-05, batch size de entrenamiento y evaluación de 64, semilla 42, optimizador AdamW (variante fused, betas 0,9/0,999, epsilon 1e-08), scheduler lineal y 3 épocas. El entrenamiento se realizó con Transformers 5.26.0, PyTorch 2.14.1+cu130, Datasets 5.2.0 y Tokenizers 0.23.3. La model card indica que el dataset de entrenamiento es "unknown" y no detalla composición, número de tokens ni si hubo técnicas de regularización adicionales. No se menciona RLHF, DPO ni ningún proceso de alineación, algo esperable en un encoder de clasificación.

## Capacidades

- Clasificación de texto en español: asigna una etiqueta a una secuencia de entrada (tarea de clasificación de secuencias, presumiblemente binaria o multiclase, aunque el número de clases no se documenta).
- Análisis de sentimiento o categorización de reseñas, por el dominio implícito en el nombre del modelo (Muchocine).
- Codificación contextual de frases en castellano, aprovechable como extractor de embeddings si se usa el modelo base o una capa intermedia.
- No soporta generación de texto: es un encoder, no un modelo causal.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agente.
- No dispone de modo thinking ni de capacidades de visión o audio.
- Capacidades multilingües limitadas al español del modelo base; no se documentan otros idiomas.

## Casos de uso

- Análisis de sentimiento de reseñas cinematográficas: el modelo puede clasificar críticas de películas en positivas o negativas, dado que su nombre y base apuntan al corpus Muchocine; su tamaño (110 M de parámetros) permite procesar lotes grandes en CPU o GPU modesta.
- Moderación de comentarios en plataformas de cine: clasificación automática de reseñas tóxicas o fuera de temática, siempre que se reentrene o valide con etiquetas adecuadas, ya que las clases reales del modelo no están documentadas.
- Etiquetado de corpus para investigación: uso como anotador automático de grandes volúmenes de texto en español para preetiquetar datasets que luego se revisan manualmente.
- Extracción de señales en pipelines de recomendación: convertir el texto de una reseña en una etiqueta que alimente un sistema de recomendación de películas o series.
- Clasificación de tickets o feedback de usuario en español: con validación previa, el encoder puede adaptarse a categorías de atención al cliente en dominios textuales similares.
- Base para fine-tuning posterior: al ser un BERT español pequeño y con pesos safetensors, sirve como punto de partida para tareas de clasificación más específicas con pocos datos.
- Despliegue en entornos con recursos limitados: su tamaño permite servirlo con Text Embeddings Inference (el tag `text-embeddings-inference` está presente) o con transformers en una sola GPU consumer.

## Benchmarks y rendimiento

El model-index oficial no incluye resultados. La model card reporta únicamente métricas del conjunto de evaluación interno, sin especificar su composición:

| Métrica | Valor reportado |
|---|---|
| Loss (validación, época 3) | 0,0076 |
| Accuracy (validación, época 3) | 0,9989 |
| Loss (validación, época 1) | 0,0436 |
| Accuracy (validación, época 1) | 0,9893 |
| Loss (validación, época 2) | 0,0132 |
| Accuracy (validación, época 2) | 0,9980 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, GLUE, etc.) en la información disponible. La accuracy de 0,9989 debe tomarse con precaución: sin conocer el conjunto de evaluación, el número de clases ni la distribución de etiquetas, no es comparable con otras publicaciones.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB solo para pesos, más activaciones; en la práctica cabe en cualquier GPU con 2 GB o más.
- VRAM estimada en fp16: alrededor de 0,22 GB para pesos; cuantización a int8 reduciría aún más el consumo, aunque no se documentan artefactos cuantizados oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobredimensionada para este modelo; también funciona en CPU con latencia aceptable para lotes pequeños.
- Cabe en GPU consumer y en entornos sin GPU: es un modelo de 110 M de parámetros, por lo que la inferencia en CPU es viable para volúmenes moderados.
- Opciones de despliegue: transformers (pipeline `text-classification`), Text Embeddings Inference (tag presente en el repositorio), y potencialmente ONNX o TorchScript mediante exportación manual; no se documentan integraciones con vLLM, llama.cpp u Ollama, que no aplican a un encoder BERT.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pmarsan/clasificador-muchocine2 | 109,9 M | no disponible | Clasificación de texto (español) | no disponible | Hugging Face |
| dccuchile/bert-base-spanish-wwm-cased | ~110 M | 512 tokens (BERT estándar) | Modelo base (MLM) | no disponible en esta ficha | Hugging Face |
| BERT-base multilingüe (bert-base-multilingual-cased) | ~178 M | 512 tokens | Modelo base (MLM) | Apache 2.0 (según publicación original) | Hugging Face |
| RoBERTa-base BNE (Plan TL / BSC) | ~125 M | 512 tokens | Modelo base (MLM, español) | no disponible en esta ficha | Hugging Face |

La comparación se limita a encoders de tamaño similar; no se dispone de métricas comparables para este modelo concreto, por lo que la comparativa es estructural y no de rendimiento.

## Limitaciones y advertencias

- La model card está generada automáticamente y contiene secciones sin completar ("More information needed"): no se documentan la tarea exacta, las etiquetas de salida, el dataset de entrenamiento ni las limitaciones previstas por el autor.
- La accuracy de 0,9989 puede reflejar un conjunto de evaluación pequeño, poco diverso o con desbalanceo de clases; no es evidencia suficiente de calidad en producción.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas fuera de la distribución de entrenamiento.
- El dominio probable (reseñas de cine) limita la generalización a otros tipos de texto sin reentrenamiento.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de integrarlo en un producto.
- El modelo base `dccuchile/bert-base-spanish-wwm-cased` tiene su propia licencia, que también debe verificarse.
- Sin información sobre sesgos: al ser un modelo entrenado sobre reseñas, puede heredar sesgos de género, origen o temática presentes en el corpus.
- Longitud de contexto no confirmada en la model card; el límite práctico es el del tokenizador BERT (512 tokens), insuficiente para documentos largos sin truncado o segmentación.
- No apto para generación, razonamiento, agentes ni tareas multilingües más allá del español.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pmarsan/clasificador-muchocine2
- Modelo base: https://huggingface.co/dccuchile/bert-base-spanish-wwm-cased
- Repositorio del grupo DCC (BERT español): https://github.com/dccuchile/beto
- Documentación de Transformers para clasificación de texto: https://huggingface.co/docs/transformers/tasks/sequence_classification
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference

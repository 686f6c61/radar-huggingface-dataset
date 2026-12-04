# TincyJo/Sentiment_analysis_finetuning

## Resumen

Sentiment_analysis_finetuning es un modelo de clasificación de texto obtenido mediante fine-tuning supervisado de distilbert-base-uncased, la variante destilada de BERT desarrollada por Hugging Face. Lo publica el usuario TincyJo en Hugging Face y su propósito declarado es el análisis de sentimiento, aunque la model card no concreta el conjunto de datos de entrenamiento ni el esquema de etiquetas utilizado. El modelo se generó automáticamente con la clase Trainer de la librería transformers, lo que explica que la mayor parte de la documentación quede como "More information needed".

Arquitectónicamente es un transformer encoder de tipo BERT destilado, con 66.955.010 parámetros totales y una cabeza de clasificación tokenizada para text-classification. No incorpora mecanismos de generación, tool calling ni razonamiento multi-paso: es un clasificador discriminativo puro, pensado para inferencia rápida y económica sobre texto en inglés.

Su relevancia práctica es limitada pero clara: sirve como ejemplo reproducible de fine-tuning de DistilBERT para sentimiento, con métricas declaradas de accuracy 0,8667 y F1 0,8701 sobre un conjunto de evaluación no especificado. Por su tamaño (0,5 GB de repositorio) y su licencia Apache 2.0, es desplegable en CPU y en GPU de consumo con latencia muy baja, lo que lo hace útil como baseline o como componente ligero en pipelines de clasificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilación de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base admite 512 tokens, dato no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización dinámica INT8 posible vía transformers/PyTorch, no documentada por el autor) |
| Idiomas soportados | no disponible (el modelo base distilbert-base-uncased es predominantemente inglés, dato no declarado por el autor) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de distilbert-base-uncased, un transformer encoder de 6 capas y 66 millones de parámetros obtenido por destilación de conocimiento desde BERT-base. Sobre esa base se añade una cabeza de clasificación (text-classification) y se realiza un fine-tuning supervisado con los siguientes hiperparámetros declarados: learning rate 2e-5, batch size de entrenamiento y evaluación de 16, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-8 en su variante fused de PyTorch, scheduler lineal y 2 épocas.

No se documenta el número de tokens de entrenamiento, la composición del dataset, el número de etiquetas ni si hubo etapas de RLHF o DPO (improcedentes en un clasificador de este tipo). Las versiones de framework empleadas fueron Transformers 5.23.0, PyTorch 2.14.1+cu130, Datasets 4.8.5 y Tokenizers 0.23.3. No se declara ninguna innovación técnica adicional más allá del propio proceso de destilación heredado del modelo base.

## Capacidades

- Clasificación de texto: asigna una etiqueta de sentimiento a una secuencia de entrada mediante la cabeza de clasificación.
- Análisis de sentimiento supervisado: propósito declarado del fine-tuning, aunque sin esquema de etiquetas documentado.
- Inferencia sobre texto en inglés: heredada del tokenizador uncased del modelo base (no confirmado explícitamente por el autor).
- Compatibilidad con Text Embeddings Inference y endpoints de Hugging Face, según los tags del repositorio.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking ni capacidades multimodales.

## Casos de uso

- Clasificación de sentimiento en reseñas de producto: el modelo recibe el texto de la reseña y devuelve una etiqueta de polaridad; su tamaño de 67 M de parámetros permite procesar lotes grandes en CPU con coste mínimo.
- Moderación de comentarios en foros: filtrado previo de mensajes con tono negativo antes de una revisión humana, aprovechando la baja latencia del encoder destilado.
- Enriquecimiento de pipelines de analítica: etiquetado automático de grandes volúmenes de texto histórico para construir series temporales de sentimiento por producto o canal.
- Baseline en experimentos de NLP: punto de partida reproducible (hiperparámetros y semilla documentados) para comparar con fine-tunings propios sobre DistilBERT.
- Clasificación en entornos con recursos limitados: despliegue en contenedores pequeños o dispositivos edge al no requerir GPU dedicada.
- Componente de un sistema de encuestas: clasificación de respuestas abiertas de clientes para agregar métricas de satisfacción sin intervención manual.
- Servicio de inferencia ligero: exposición vía Text Embeddings Inference o endpoints de Hugging Face para integrarlo como microservicio de clasificación.

## Benchmarks y rendimiento

Los únicos resultados disponibles son los declarados por el autor sobre un conjunto de evaluación no especificado:

| Metrica | Valor |
|---|---|
| Loss (evaluación) | 0,3550 |
| Accuracy | 0,8667 |
| F1 | 0,8701 |

El model-index del repositorio está vacío (`results: []`), por lo que no hay comparaciones oficiales con otros modelos ni desglose por clase. No se han publicado resultados de benchmarks estándar (MMLU, GLUE, SST-2, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: en torno a 0,27 GB solo para pesos (67 M de parámetros × 4 bytes), más activaciones mínimas; cabe holgadamente en cualquier GPU.
- VRAM estimada en FP16: aproximadamente 0,13 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100); el modelo no aprovecha aceleradores de gran escala.
- Cabe en GPU de consumo y también en CPU: la inferencia en CPU es viable para lotes moderados.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints de Hugging Face; no se documenta soporte GGUF ni Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por secuencia en GPU moderna, pero es una estimación no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentiment_analysis_finetuning | 66,96 M | no disponible | Accuracy 0,8667 / F1 0,8701 (eval no especificada) | Apache 2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | ~67 M | 512 tokens | Métricas no consultadas en esta ficha | Apache 2.0 | Hugging Face |
| bert-base-uncased | ~110 M | 512 tokens | Métricas no consultadas en esta ficha | Apache 2.0 | Hugging Face |

La comparación cuantitativa con alternativas no está disponible: el autor no publica resultados frente a otros modelos y el conjunto de evaluación no está identificado, por lo que las cifras de accuracy y F1 no son directamente comparables con las de clasificadores de sentimiento públicos.

## Limitaciones y advertencias

- Dataset de entrenamiento desconocido: la model card indica "unknown dataset", por lo que se desconoce la distribución, el dominio y el esquema de etiquetas; las métricas declaradas no son interpretables fuera de ese conjunto.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificaciones erróneas fuera de la distribución de entrenamiento.
- Idiomas no declarados: el modelo base es uncased en inglés; el uso en castellano u otros idiomas no está validado.
- Sin información sobre sesgos: no se documenta ningún análisis de sesgo demográfico, de dominio o de léxico.
- Documentación incompleta: secciones de descripción, usos previstos y datos de entrenamiento marcadas como "More information needed".
- Sin garantías de producción: al no especificarse el conjunto de evaluación ni el número de etiquetas, no se recomienda su uso directo en producción sin una validación propia sobre datos del dominio objetivo.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; no obstante, la licencia del modelo base (distilbert-base-uncased, también Apache 2.0) debe respetarse.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TincyJo/Sentiment_analysis_finetuning
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Documentación de DistilBERT (Hugging Face): https://huggingface.co/docs/transformers/model_doc/distilbert
- Librería transformers: https://github.com/huggingface/transformers
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference

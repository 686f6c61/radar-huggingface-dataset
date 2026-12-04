# nishadva/Sentiment_analysis_finetuning

## Resumen

Sentiment_analysis_finetuning es un modelo de clasificación de texto obtenido mediante ajuste fino (fine-tuning) de distilbert-base-uncased, la versión destilada de BERT publicada por Hugging Face. Lo desarrolla el usuario nishadva y está pensado para tareas de análisis de sentimiento, es decir, asignar una etiqueta de polaridad a un fragmento de texto. Con 66.955.010 parámetros, es un modelo encoder-only de tamaño reducido, adecuado para inferencia de baja latencia y despliegue en hardware modesto.

El modelo se entrenó durante 2 épocas con un learning rate de 2e-05, batch size de 16 y el optimizador AdamW fused, según los hiperparámetros registrados automáticamente por el Trainer de Transformers. El autor declara en la model card unos resultados en el conjunto de evaluación de 0,86 de accuracy y 0,8645 de F1, con una pérdida de 0,5598. No obstante, la model card no especifica el dataset de entrenamiento ni el de evaluación, lo que limita la interpretabilidad de esas métricas.

Es relevante ahora como ejemplo de flujo de trabajo típico de ajuste fino de encoders pequeños para clasificación: rápido de entrenar, barato de servir y compatible con el ecosistema Transformers y Text Embeddings Inference. Su utilidad práctica queda condicionada por la ausencia de documentación sobre los datos y la tarea exacta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (DistilBERT, destilado de BERT) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (DistilBERT base admite hasta 512 tokens, pero la model card no lo declara) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | no disponible (el modelo base es mayoritariamente ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un DistilBERT, un transformer encoder-only de 6 capas obtenido por destilación de BERT-base, con 66,9 millones de parámetros y una cabeza de clasificación de secuencias añadida para la tarea de text-classification. La arquitectura sigue el esquema estándar de atención multi-cabeza bidireccional, sin decoder ni generación autorregresiva, por lo que solo produce etiquetas, no texto.

El ajuste fino se realizó con 2 épocas, learning rate 2e-05, batch size de 16 en entrenamiento y evaluación, semilla 42, scheduler lineal y AdamW fused. No se documenta el número de tokens de entrenamiento, la composición del dataset, si hubo aumentación de datos ni si se aplicaron técnicas de regularización adicionales. Tampoco se indica si el conjunto de evaluación es independiente del de entrenamiento. Las versiones de framework registradas son Transformers 4.57.6, PyTorch 2.14.1+cu130, Datasets 3.6.0 y Tokenizers 0.22.2.

## Capacidades

- Clasificación de texto: asigna una etiqueta de sentimiento a una secuencia de entrada.
- Análisis de sentimiento binario o multiclase: la model card no especifica el número de etiquetas ni sus nombres.
- Inferencia de baja latencia gracias a su tamaño reducido (66,9 M de parámetros).
- Compatible con el pipeline text-classification de Transformers.
- Compatible con Text Embeddings Inference y endpoints de Hugging Face (según los tags del repositorio).
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el modelo base está entrenado principalmente en inglés y no se declara soporte de otros idiomas.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo puede clasificar reseñas cortas en inglés en positivas o negativas, con un coste de inferencia muy bajo y sin necesidad de GPU dedicada.
- Monitorización de opiniones en redes sociales: procesar grandes volúmenes de mensajes en lotes, aprovechando el bajo consumo de memoria del encoder para escalar horizontalmente.
- Enrutamiento de tickets de soporte: clasificar el tono de un mensaje entrante para priorizar casos negativos o escalarlos a un agente humano.
- Filtrado de comentarios en comunidades: detectar automáticamente comentarios con polaridad negativa para revisión manual, como primera etapa de un pipeline de moderación.
- Análisis de encuestas abiertas: etiquetar respuestas de texto libre para agregar métricas de satisfacción, con la ventaja de que el modelo cabe en CPU y permite procesar miles de respuestas por minuto.
- Prototipado rápido de clasificadores: servir como línea base ajustable en proyectos que necesiten un clasificador de sentimiento antes de invertir en modelos mayores o en anotación propia.
- Extracción de señales en pipelines de analítica: integrar el modelo como paso de preprocesamiento que convierte texto en etiquetas numéricas para dashboards o sistemas de alertas.

## Benchmarks y rendimiento

El model-index de la model card no contiene resultados estructurados. Los únicos datos declarados por el autor son las métricas del conjunto de evaluación:

| Metrica | Valor |
|---|---|
| Loss | 0,5598 |
| Accuracy | 0,86 |
| F1 | 0,8645 |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, GLUE, SST-2 u otros). No se especifica el dataset de evaluación, por lo que estos valores no son comparables directamente con los de otros modelos de análisis de sentimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en fp32 (66,9 M de parámetros × 4 bytes), alrededor de 0,15 GB en fp16 y menos de 0,1 GB en cuantización de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona sin problemas en T4, L4, RTX 3060, RTX 4090, A100 y H100, aunque estas últimas están sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU y CPU.
- Opciones de despliegue: pipeline de Transformers, Text Embeddings Inference (tag del repo), endpoints de Hugging Face, ONNX Runtime y TorchScript. No se declara soporte de GGUF ni de llama.cpp.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por secuencia en GPU y de decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentiment_analysis_finetuning | 66,9 M | no disponible | Clasificación de sentimiento | apache-2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 tokens | Clasificación de sentimiento (SST-2) | apache-2.0 | Hugging Face |
| roberta-base | 125 M | 512 tokens | Clasificación de texto (requiere fine-tuning) | mit | Hugging Face |
| cardiffnlp/twitter-roberta-base-sentiment-latest | 125 M | 512 tokens | Sentimiento en redes sociales | mit | Hugging Face |

La comparación con alternativas consolidadas es desfavorable en términos de documentación: los modelos de referencia publican el dataset de entrenamiento, las etiquetas y los resultados en benchmarks estándar, mientras que este modelo no lo hace. En parámetros y coste de inferencia es equivalente a otros DistilBERT ajustados.

## Limitaciones y advertencias

- Dataset de entrenamiento y evaluación no documentados: no se puede verificar la calidad, el dominio ni el equilibrio de los datos.
- Etiquetas no especificadas: se desconoce si la clasificación es binaria o multiclase y cuáles son los nombres de las etiquetas.
- Métricas no comparables: accuracy y F1 de 0,86 y 0,8645 no son interpretables sin conocer el conjunto de evaluación.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí riesgo de clasificaciones erróneas en textos fuera de dominio.
- Sesgos: el modelo base está entrenado mayoritariamente en inglés y puede heredar sesgos de género, raza o registro lingüístico presentes en los datos de preentrenamiento.
- Limitación de idioma: no se declara soporte de castellano ni de otros idiomas distintos del inglés.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- Sin historial de uso: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.
- Model card generada automáticamente: el propio autor indica que debe revisarse; secciones como "Intended uses" y "Training and evaluation data" están vacías.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nishadva/Sentiment_analysis_finetuning
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Documentación de DistilBERT (paper): https://arxiv.org/abs/1910.01108
- Documentación de Transformers para text-classification: https://huggingface.co/docs/transformers/tasks/sequence_classification
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference

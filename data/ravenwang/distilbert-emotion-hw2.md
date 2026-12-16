# RavenWang/distilbert-emotion-hw2

## Resumen

RavenWang/distilbert-emotion-hw2 es un modelo de clasificación de texto en inglés obtenido mediante fine-tuning de distilbert/distilbert-base-uncased sobre el conjunto de datos dair-ai/emotion. Clasifica textos cortos en seis emociones: sadness, joy, love, anger, fear y surprise. El modelo tiene 66.958.086 parámetros y un tamaño de repositorio de 0,3 GB, lo que lo hace ligero y adecuado para despliegues con recursos limitados.

El fine-tuning se realizó durante una época con tamaño de lote 8, optimizador AdamW, tasa de aprendizaje 3e-5 y semilla 42, sobre los 16.000 ejemplos de entrenamiento del dataset. El autor reporta una precisión de validación del 93,60% y un F1 ponderado del 93,61%. Su relevancia radica en que ofrece una alternativa compacta para tareas de análisis de sentimiento a nivel de emoción en textos breves en inglés, con integración directa en el pipeline text-classification de Transformers y compatibilidad con text-embeddings-inference y endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado de BERT) |
| Parametros totales | 66.958.086 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima recomendada en entrenamiento; el modelo base soporta hasta 512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de distilbert/distilbert-base-uncased, un transformer encoder de 6 capas obtenido por destilación de BERT-base, con una cabeza de clasificación de secuencia para seis clases. El fine-tuning se llevó a cabo sobre los 16.000 ejemplos de entrenamiento del dataset dair-ai/emotion, con una época, tamaño de lote 8, optimizador AdamW, tasa de aprendizaje 3e-5 y semilla 42. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas adicionales de alineación.

La innovación técnica principal es la propia destilación de DistilBERT, que reduce el número de capas y parámetros respecto a BERT-base manteniendo una capacidad razonable para tareas de clasificación. El autor recomienda usar truncación y una longitud máxima de entrada de 128 tokens para reproducir las condiciones de entrenamiento.

## Capacidades

- Clasificación de texto en inglés en seis emociones: sadness, joy, love, anger, fear y surprise.
- Generación de etiquetas de emoción con puntuaciones de probabilidad mediante el pipeline text-classification de Transformers.
- Procesamiento de textos cortos con una emoción dominante.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Análisis de sentimiento en reseñas de productos: el modelo clasifica reseñas breves en inglés en una de las seis emociones, permitiendo agregar métricas de satisfacción por categoría de producto.
- Monitorización de redes sociales: procesamiento por lotes de publicaciones cortas en inglés para detectar emociones dominantes (por ejemplo, anger o fear) y activar alertas tempranas.
- Enrutamiento de tickets de soporte: clasificación automática de mensajes breves de usuarios para dirigirlos al equipo adecuado según la emoción detectada (frustración, sorpresa, etc.).
- Moderación de comunidades: detección de mensajes con carga emocional negativa (anger, sadness) para revisión humana prioritaria.
- Encuestas de satisfacción: análisis de respuestas abiertas cortas en inglés para extraer la emoción predominante y complementar métricas cuantitativas.
- Investigación en psicología computacional: etiquetado automático de corpus breves en inglés con emociones para estudios exploratorios, dado el bajo coste computacional del modelo.
- Clasificación en pipelines de streaming: al ser un modelo de 67 millones de parámetros, puede ejecutarse en CPU o GPU consumer para procesar flujos continuos de texto corto con baja latencia.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precisión de validación | 93,60% |
| F1 ponderado | 93,61% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 268 MB para los pesos (67M parámetros × 4 bytes), más overhead de activaciones; en fp16 aproximadamente 134 MB.
- Cabe en cualquier GPU consumer, incluidas GTX 1060, RTX 2060, RTX 3060, RTX 4090, así como en CPU.
- GPU recomendadas para producción de alto throughput: T4, L4, A10G, A100 o H100, aunque el modelo es lo suficientemente pequeño para no requerirlas.
- Opciones de despliegue: Transformers (pipeline text-classification), text-embeddings-inference, endpoints compatibles; no se documenta soporte específico para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RavenWang/distilbert-emotion-hw2 | 66,96M | 128 tokens (recomendado) | no disponible | Hugging Face |
| distilbert/distilbert-base-uncased | 66,96M | 512 tokens | Apache 2.0 | Hugging Face |
| bhadresh-savani/distilbert-base-uncased-emotion | ~67M | 512 tokens | no disponible | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82M | 512 tokens | no disponible | Hugging Face |

La comparativa se basa en modelos de la misma categoría (clasificación de emociones en inglés con encoder destilado). Los datos de rendimiento de los modelos alternativos no se han incluido porque no estaban en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre dair-ai/emotion, hereda los sesgos de ese dataset.
- Riesgo de alucinación: bajo en sentido estricto (es un clasificador, no un generador), pero las predicciones pueden ser poco fiables en ironía, emociones mixtas y texto fuera de dominio, según advierte el autor.
- Limitación de contexto: el autor recomienda truncar a 128 tokens; textos más largos pueden perder información relevante.
- Limitación de idioma: solo inglés; no se garantiza rendimiento en otros idiomas.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, por lo que no puede confirmarse el uso comercial sin consultar al autor.
- Caveat para producción: el modelo se entrenó durante una sola época sobre 16.000 ejemplos; la generalización a dominios distintos del dataset de entrenamiento no está validada.
- El modelo está pensado para textos cortos con una emoción dominante; no es adecuado para clasificación multi-etiqueta ni para documentos largos.

## Enlaces

- Hugging Face: https://huggingface.co/RavenWang/distilbert-emotion-hw2
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset: https://huggingface.co/datasets/dair-ai/emotion

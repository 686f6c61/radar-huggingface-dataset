# vinojcardoza/bert-base-uncased-feedback-sentiment-classification

## Resumen

`bert-base-uncased-feedback-sentiment-classification` es un modelo de clasificación de sentimiento en tres clases (Negative, Neutral, Positive) desarrollado por el usuario vinojcardoza. Se trata de un fine-tuning de `google-bert/bert-base-uncased` sobre el dataset propio `vinojcardoza/feedback-sentiment-classification`, orientado a comentarios cortos de comercio electrónico en ingles.

El modelo resuelve una tarea acotada: asignar a cada comentario una etiqueta de sentimiento con una probabilidad asociada. Su utilidad practica radica en que procesa hasta 512 tokens, se ejecuta en CPU con frameworks ligeros (Transformers, Candle) y su tamano (109,5 millones de parametros, 0,4 GB en safetensors) permite desplegarlo en entornos modestos sin GPU dedicada.

Es relevante ahora por su publicacion reciente (diciembre de 2026) y porque expone de forma transparente sus metricas por clase, incluyendo un Macro F1 de 0,723 que advierte de un desequilibrio severo del dataset (el 89 % del split de test es Positive). Esa transparencia lo hace util como caso de estudio de evaluacion honesta en clasificacion desbalanceada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), variante base uncased |
| Parametros totales | 109.484.547 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors FP32; admite cuantizacion via herramientas externas no documentadas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder bidireccional, y anade una cabeza de clasificacion lineal sobre el token `[CLS]` con tres salidas (Negative, Neutral, Positive). El tokenizador aplica minusculas automaticamente y la configuracion de `tokenizer.json` ya incorpora padding y truncacion a 512 tokens.

El entrenamiento se realizo durante 4 epocas con un batch size de 32 y una tasa de aprendizaje de 2e-5 con decaimiento lineal. El split de entrenamiento contiene 4.418 comentarios (890 Negative, 541 Neutral y 2.987 Positive), de los cuales 1.703 son sinteticos. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa; al ser un modelo discriminativo, esas tecnicas no aplican.

## Capacidades

- Clasificacion de texto en tres clases de sentimiento: Negative, Neutral y Positive.
- Analisis de comentarios cortos de comercio electronico en ingles (entregas, danos, retrasos, calidad del producto).
- Manejo de enunciados mixtos, como "Item is good but delivered late", que el modelo clasifica como Neutral.
- Inferencia en Python mediante `transformers` y en Rust mediante `candle` (ejemplos completos publicados en la model card).
- Entrada de hasta 512 tokens; para textos mas largos el autor recomienda `truncation=True`.
- No soporta generacion de texto, tool calling, agentes ni capacidades multimodales: es exclusivamente un clasificador.

## Casos de uso

- Moderacion y triaje de opiniones en tiendas online: el modelo etiqueta rapidamente cada resena como positiva, neutra o negativa para priorizar las que requieren atencion humana (devoluciones, incidencias de envio).
- Sistema de alertas de incidencias: al clasificar como Negative comentarios como "Item received damaged", se puede disparar un flujo de soporte sin revision manual previa.
- Analisis de sentimiento en dashboards de e-commerce: agregar las etiquetas en lotes para medir la proporcion de comentarios negativos por producto o periodo.
- Enrutamiento de tickets de atencion al cliente: derivar Neutral y Negative a colas distintas segun el sentimiento detectado.
- Etiquetado masivo de feedback para recolectar datos de entrenamiento: usar el modelo como preetiquetador de comentarios no anotados antes de la revision humana.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con Candle o Transformers, encaja en pipelines ligeros o servicios de baja latencia sin infraestructura especializada.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test del dataset `vinojcardoza/feedback-sentiment-classification` (629 comentarios):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9364 |
| Macro F1 | 0,723 |
| Weighted F1 | 0,9283 |

Desglose por clase:

| Clase | Precision | Recall | F1 | Comentarios |
|---|---|---|---|---|
| Negative | 0,750 | 0,600 | 0,667 | 15 |
| Neutral | 0,710 | 0,423 | 0,530 | 52 |
| Positive | 0,952 | 0,993 | 0,972 | 562 |
| Macro media | 0,804 | 0,672 | 0,723 | 629 |
| Weighted media | 0,927 | 0,936 | 0,928 | 629 |

En el split de validacion el autor declara 0,951 de accuracy, 0,784 de Macro F1 y 0,945 de Weighted F1. No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- El modelo completo ocupa 0,4 GB en safetensors FP32, por lo que la VRAM necesaria es minima: aproximadamente 0,5-1 GB segun el framework y el batch.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, incluso integradas) y funciona en CPU con Candle o Transformers.
- Opciones de despliegue: `transformers` en Python, `candle` en Rust (ejemplo oficial en la model card), y soporte etiquetado para text-embeddings-inference y endpoints-compatible segun los tags del Hub.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| bert-base-uncased-feedback-sentiment-classification (este) | 109,5 M | 512 tokens | Apache 2.0 | Hugging Face (70 descargas) |
| google-bert/bert-base-uncased | 110 M | 512 tokens | Apache 2.0 | Base sin cabeza de clasificacion |
| Analisis de sentimiento generico en ingles via roBERTa/distilbert fine-tuned | no disponible | no disponible | no disponible | no disponible |

La model card no documenta comparaciones frente a alternativas por lo que no disponible un benchmark cruzado.

## Limitaciones y advertencias

- Desequilibrio severo del dataset: el 89 % del test es Positive; predecir siempre Positive daria 0,893 de accuracy, por lo que el Accuracy de 0,936 es enganoso y el Macro F1 (0,723) y los F1 por clase son las metricas relevantes.
- Bajo rendimiento en Neutral (recall 0,423, F1 0,530) y en Negative (F1 0,667): los sentimientos no positivos se detectan con fiabilidad limitada.
- El split de test tiene solo 15 comentarios Negative y 52 Neutral, lo que hace fragiles las metricas por clase.
- 1.703 de los 4.418 ejemplos de entrenamiento son sinteticos, lo que puede introducir sesgos de distribucion.
- Solo entrenado para comentarios cortos de comercio electronico en ingles; su uso en otros dominios o idiomas no esta validado.
- Riesgo de falsos positivos/negativos en textos ambiguos o muy largos (se truncan a 512 tokens).
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales.
- No existe evaluacion verificada (`verified: false` en el model-index): todas las metricas las declara el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vinojcardoza/bert-base-uncased-feedback-sentiment-classification
- Dataset: https://huggingface.co/datasets/vinojcardoza/feedback-sentiment-classification
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Framework Candle: https://github.com/huggingface/candle

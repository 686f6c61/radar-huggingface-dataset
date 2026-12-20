# vinojcardoza/bert-base-uncased-feedback-sentiment-classification

## Resumen

`vinojcardoza/bert-base-uncased-feedback-sentiment-classification` es un modelo de clasificación de texto basado en `google-bert/bert-base-uncased`, afinado por el usuario vinojcardoza para clasificar comentarios cortos de comercio electrónico en inglés en tres clases: Negative, Neutral y Positive. El problema que resuelve es el triaje automático de feedback de clientes, una tarea habitual en plataformas de e-commerce donde el volumen de reseñas hace inviable la revisión manual.

El modelo tiene 109.484.547 parámetros (BERT-base, 12 capas, encoder bidireccional) y una ventana de entrada de 512 tokens. El repositorio ocupa 0,4 GB en formato safetensors y se distribuye con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia es limitada pero práctica: es un clasificador pequeño, rápido y desplegable en CPU, entrenado sobre un dataset propio de 4.418 comentarios (de los cuales 1.703 son sintéticos) y evaluado sobre 629 comentarios reales. El autor advierte explícitamente de que el conjunto de test está muy desbalanceado (89 % Positive), por lo que la accuracy de 0,936 debe leerse junto con el macro F1 de 0,723.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional, 12 capas) |
| Parametros totales | 109.484.547 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion dinamica via PyTorch/ONNX) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Etiquetas de salida | 0 = Negative, 1 = Neutral, 2 = Positive |
| Modelo base | google-bert/bert-base-uncased |
| Dataset de entrenamiento | vinojcardoza/feedback-sentiment-classification |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tuning estándar de BERT-base uncased con una cabeza de clasificación de secuencia sobre el token `[CLS]`. No incorpora innovaciones arquitectónicas: es un encoder transformer de 12 capas y 768 dimensiones de hidden state, con tokenizador WordPiece en minúsculas. La entrada admite hasta 512 tokens y el autor recomienda usar `truncation=True` para textos más largos.

El entrenamiento se realizó durante 4 épocas con batch size 32, learning rate 2e-5 con decaimiento lineal, optimizador AdamW (`adamw_torch_fused`), weight decay 0,01 y semilla 42, usando Transformers 5.27.1, PyTorch 2.16.0, Datasets 5.2.0 y Tokenizers 0.23.3. El split de entrenamiento contiene 4.418 comentarios (890 Negative, 541 Neutral, 2.987 Positive), de los cuales 1.703 son sintéticos. No se menciona uso de RLHF, DPO ni técnicas de aumento de datos más allá de la generación sintética de ejemplos.

## Capacidades

- Clasificación de sentimiento en tres clases (Negative, Neutral, Positive) sobre comentarios cortos de e-commerce en inglés.
- Procesamiento de textos de hasta 512 tokens; el tokenizador aplica minúsculas automáticamente, por lo que no es necesario preprocesar la entrada.
- Salida con puntuaciones de confianza por clase, apta para umbrales de decisión personalizados.
- Integración directa con el pipeline `text-classification` de Transformers y con Text Embeddings Inference (`text-embeddings-inference` figura en los tags).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto: es exclusivamente un clasificador.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Triaje de reseñas en plataformas de e-commerce: el modelo clasifica cada comentario entrante en Negative, Neutral o Positive y permite enrutar automáticamente las reseñas negativas a un equipo de atención al cliente. Es adecuado por su baja latencia y porque el entrenamiento se hizo sobre vocabulario específico de feedback de compras.
- Monitorización de sentimiento en tiempo casi real: al ser un modelo de 109 M de parámetros, puede ejecutarse en CPU y procesar lotes grandes de comentarios por segundo, lo que permite paneles de sentimiento actualizados con frecuencia.
- Filtrado previo de reseñas para moderación: los comentarios clasificados como Negative con alta confianza pueden pasar a revisión humana o a un flujo de recuperación de clientes, reduciendo el volumen que llega a los agentes.
- Análisis de campañas post-compra: clasificar automáticamente las respuestas de encuestas de satisfacción y agregar la distribución de sentimiento por producto, canal o periodo.
- Enriquecimiento de datasets para entrenamiento posterior: usar las etiquetas del modelo como preetiquetado débil sobre grandes volúmenes de comentarios no anotados antes de una revisión humana.
- Detección de incidencias logísticas: comentarios como "Item received damaged" o "Item is good but delivered late" se clasifican de forma fiable, lo que permite construir alertas sobre problemas de envío o embalaje.
- Clasificación por lotes en pipelines de datos: integrable en un job de Spark o en un script de Python con `pipeline` para procesar ficheros CSV de reseñas históricas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test del dataset `vinojcardoza/feedback-sentiment-classification` (629 comentarios, ninguno totalmente sintético):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9364 |
| Macro F1 | 0,7230 |
| Weighted F1 | 0,9283 |

Desglose por clase en test:

| Clase | Precision | Recall | F1 | Comentarios |
|---|---|---|---|---|
| Negative | 0,750 | 0,600 | 0,667 | 15 |
| Neutral | 0,710 | 0,423 | 0,530 | 52 |
| Positive | 0,952 | 0,993 | 0,972 | 562 |
| Macro average | 0,804 | 0,672 | 0,723 | 629 |
| Weighted average | 0,927 | 0,936 | 0,928 | 629 |

En validación, el autor reporta 0,951 de accuracy, 0,784 de macro F1 y 0,945 de weighted F1. El propio autor advierte de que el 89 % del test es Positive y que predecir siempre Positive ya daría 0,893 de accuracy, por lo que el macro F1 y las métricas por clase son las cifras informativas. No se han publicado resultados de benchmarks en la información disponible más allá de estos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB de pesos más activaciones; en fp16/bf16 baja a unos 0,22 GB. En la práctica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM (GTX 1050, RTX 3060, RTX 4090, A100, H100). El modelo no aprovecha GPUs de gama alta de forma significativa por su tamaño.
- Cabe en GPU consumer: sí, en todas las GPU consumer modernas e incluso en iGPU con suficiente memoria compartida.
- Despliegue en CPU: viable y habitual; con 109 M de parámetros y secuencias cortas se obtienen decenas o centenares de inferencias por segundo en un núcleo moderno, aunque no se han publicado cifras concretas de latencia o throughput.
- Opciones de despliegue: `transformers` pipeline, Text Embeddings Inference (el tag `text-embeddings-inference` está presente), endpoints de Hugging Face, ONNX Runtime y TorchScript. No se indica soporte oficial de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vinojcardoza/bert-base-uncased-feedback-sentiment-classification | 109,5 M | 512 tokens | Sentimiento 3 clases en feedback de e-commerce (en) | Apache 2.0 | Hugging Face |
| google-bert/bert-base-uncased | 110 M | 512 tokens | Modelo base sin cabeza de clasificación | Apache 2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-sst-2-english | 66 M | 512 tokens | Sentimiento binario (en) | Apache 2.0 | Hugging Face |
| cardiffnlp/twitter-roberta-base-sentiment-latest | ~125 M | 512 tokens | Sentimiento 3 clases en redes sociales (en) | no disponible en esta ficha | Hugging Face |

La comparativa con alternativas concretas no está respaldada por datos de benchmarks en la información disponible; la tabla recoge solo características estructurales conocidas.

## Limitaciones y advertencias

- Sesgo de clase severo: el 89 % del test es Positive. El recall de Neutral es 0,423 y el de Negative 0,600, por lo que el modelo falla de forma notable en las clases minoritarias. No debe usarse como único criterio en decisiones sensibles.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación, especialmente en comentarios mixtos del tipo "Item is good but delivered late".
- Dominio restringido: entrenado sobre comentarios cortos de e-commerce en inglés; el rendimiento fuera de ese dominio (reseñas largas, otros sectores, jerga) no está documentado.
- Idioma: solo inglés. No hay evidencia de comportamiento en castellano ni en otros idiomas.
- Longitud: textos de más de 512 tokens se truncan; el autor recomienda pasar `truncation=True`.
- Datos sintéticos: 1.703 de los 4.418 ejemplos de entrenamiento son sintéticos, lo que puede introducir sesgos de distribución no medidos.
- Licencia: Apache 2.0, sin restricciones para uso comercial, pero el modelo base y el dataset también son Apache 2.0 y conviene conservar los avisos de atribución.
- Despliegue en producción: el modelo no está verificado por terceros (`verified: false` en los resultados del model-index) y las métricas son autoinformadas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vinojcardoza/bert-base-uncased-feedback-sentiment-classification
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset de entrenamiento: https://huggingface.co/datasets/vinojcardoza/feedback-sentiment-classification
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

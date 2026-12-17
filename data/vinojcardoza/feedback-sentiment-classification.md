# vinojcardoza/feedback-sentiment-classification

## Resumen

`vinojcardoza/feedback-sentiment-classification` es un modelo de clasificación de sentimiento en inglés obtenido mediante ajuste fino completo de `google-bert/bert-base-uncased` sobre el conjunto de datos `vinojcardoza/feedback-sentiment-classification`. El autor es vinojcardoza y el modelo resuelve una tarea acotada: clasificar comentarios breves de clientes de comercio electrónico en tres etiquetas (negative, neutral y positive). Se publica bajo licencia Apache 2.0 con pesos en safetensors y un total de 109.484.547 parámetros.

Su relevancia es práctica más que arquitectónica: es un clasificador ligero, entrenable y desplegable en CPU, pensado para integrarse en pipelines de análisis de opiniones donde no se requiere generación de texto. La arquitectura es BERT base (transformer encoder bidireccional, 12 capas, 768 dimensiones ocultas), con una ventana de contexto de 512 tokens y tokenización WordPiece en minúsculas (uncased). Al estar ajustado sobre un dataset pequeño y muy desbalanceado (70 % de ejemplos positivos en test), su rendimiento es sólido en la clase mayoritaria pero claramente inferior en la clase neutral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder bidireccional, 12 capas, 768 dimensiones ocultas) |
| Parametros totales | 109.484.547 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (límite estándar de BERT base) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; admite cuantización dinámica a int8 mediante las herramientas estándar de Transformers/PyTorch) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y aplica un ajuste fino completo (no LoRA ni adaptadores) con una cabeza de clasificación de tres clases. El entrenamiento se realizó con el split de entrenamiento del dataset (4.050 filas), evaluando cada época sobre un split de validación de 450 filas. Los hiperparámetros declarados son: 4 épocas, learning rate 2e-5, batch size 32, weight decay 0.01, semilla 42 y framework Transformers 5.27.1.

No se documenta el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de su uso como feedback corto de comercio electrónico en inglés. El texto de entrenamiento fue pasado a minúsculas y se le eliminaron stopwords, lo que condiciona el preprocesado recomendado en inferencia. No se menciona RLHF, DPO ni técnicas de decodificación especulativa, algo esperable en un clasificador encoder.

## Capacidades

- Clasificación de texto en tres clases: negative (id 0), neutral (id 1) y positive (id 2).
- Análisis de sentimiento sobre comentarios breves de clientes en inglés.
- Inferencia por lotes mediante la pipeline `text-classification` de Transformers.
- Compatible con Text Embeddings Inference y endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- No soporta generación de texto, razonamiento multi-paso, tool calling, agentes, visión ni audio.
- Capacidad multilingüe limitada al inglés; no se han publicado evaluaciones en otros idiomas.

## Casos de uso

- Clasificación automática de reseñas de comercio electrónico: el modelo asigna una etiqueta de sentimiento a cada comentario corto, permitiendo agregar métricas de satisfacción por producto o vendedor en un pipeline por lotes.
- Enrutado de tickets de soporte: los comentarios negativos pueden dirigirse a un equipo de atención prioritaria y los positivos a un flujo de cierre automático, aprovechando la alta precisión en la clase positive (F1 0.979).
- Monitorización de opiniones en tiempo real: al ser un modelo de 109 M de parámetros, puede ejecutarse en CPU con latencias de milisegundos por muestra, lo que facilita el despliegue en servicios de bajo coste.
- Detección de quejas en formularios post-compra: el modelo puede marcar automáticamente los comentarios negativos para revisión humana, reduciendo el volumen de lectura manual.
- Análisis de encuestas NPS con preguntas abiertas cortas: se puede aplicar a respuestas textuales breves para segmentar detractores, pasivos y promotores.
- Filtrado previo en pipelines de moderación: como primera etapa para separar comentarios negativos de positivos antes de un análisis más costoso con un LLM generativo.
- Etiquetado asistido para nuevos datasets: el modelo puede preetiquetar grandes volúmenes de feedback para revisión posterior por anotadores humanos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test (500 filas) del dataset `vinojcardoza/feedback-sentiment-classification`. Las métricas están marcadas como no verificadas (`verified: false`).

| Metrica | Valor |
|---|---|
| Accuracy | 0.906 |
| Macro F1 | 0.7956 |
| Weighted F1 | 0.9064 |

Desglose por clase:

| Clase | Precision | Recall | F1 | Support |
|---|---|---|---|---|
| negative | 0.823 | 0.790 | 0.806 | 100 |
| neutral | 0.585 | 0.620 | 0.602 | 50 |
| positive | 0.977 | 0.980 | 0.979 | 350 |

Matriz de confusión (filas = etiqueta real, columnas = etiqueta predicha):

| | negative | neutral | positive |
|---|---|---|---|
| **negative** | 79 | 18 | 3 |
| **neutral** | 14 | 31 | 5 |
| **positive** | 3 | 4 | 343 |

El propio autor advierte que el conjunto de test es un 70 % positivo, por lo que accuracy y weighted F1 están dominados por esa clase; Macro F1 (0.796) es la métrica más representativa del rendimiento equilibrado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,45 GB en fp32 (109 M de parámetros × 4 bytes) y alrededor de 0,22 GB en fp16. En la práctica, con activaciones y overhead del runtime, cabe holgadamente en menos de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; funciona igualmente en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.), e incluso en iGPU y CPU.
- Opciones de despliegue: Transformers (pipeline `text-classification`), Text Embeddings Inference (etiqueta `text-embeddings-inference`), endpoints de Hugging Face, y exportación a ONNX o TorchScript para inferencia optimizada.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera inferencia en milisegundos por muestra en GPU y decenas de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| vinojcardoza/feedback-sentiment-classification | 109,5 M | 512 tokens | Apache 2.0 | Fine-tune específico para feedback de e-commerce en inglés; Macro F1 0.796 en su propio test |
| google-bert/bert-base-uncased | 110 M | 512 tokens | Apache 2.0 | Modelo base sin cabeza de clasificación; requiere fine-tuning para sentimiento |
| distilbert-base-uncased-finetuned-sst-2-english | 67 M | 512 tokens | Apache 2.0 | Clasificador binario (positivo/negativo) entrenado en SST-2; no cubre la clase neutral |
| cardiffnlp/twitter-roberta-base-sentiment-latest | 125 M | 512 tokens | MIT | Clasificador de sentimiento en tres clases entrenado en Twitter; dominio distinto al feedback de e-commerce |

La comparativa se basa en características públicas conocidas de los modelos alternativos; no se dispone de resultados de benchmarks cruzados en la información proporcionada.

## Limitaciones y advertencias

- La clase neutral es la más débil (F1 0.602) y se confunde con frecuencia con negative (14 de 50 ejemplos neutrales predichos como negative).
- El dataset de test está desbalanceado (70 % positive), por lo que las métricas globales sobreestiman el rendimiento real en clases minoritarias.
- El texto de entrenamiento se pasó a minúsculas y se le eliminaron stopwords; el modelo puede rendir mejor con el mismo preprocesado, aunque el autor indica que funciona sobre frases normales.
- Entrenado solo con feedback corto de comercio electrónico en inglés; la transferencia a otros dominios, textos largos o idiomas distintos no está garantizada.
- Riesgo de alucinación no aplica en sentido estricto (es un clasificador, no un generador), pero sí existe riesgo de clasificación errónea en casos ambiguos o fuera de dominio.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se publica sin garantías y las métricas declaradas no están verificadas (`verified: false`).
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vinojcardoza/feedback-sentiment-classification
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset de entrenamiento: https://huggingface.co/datasets/vinojcardoza/feedback-sentiment-classification

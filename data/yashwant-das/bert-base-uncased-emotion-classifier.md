# yashwant-das/bert-base-uncased-emotion-classifier

## Resumen

El modelo `bert-base-uncased-emotion-classifier` es un ajuste fino de `google-bert/bert-base-uncased` desarrollado por el usuario yashwant-das para la clasificación de emociones en texto en inglés. Resuelve una tarea de clasificación de etiqueta única sobre seis categorías emocionales (sadness, joy, love, anger, fear, surprise) y se ha entrenado sobre el conjunto de datos `dair-ai/emotion`, derivado de mensajes de Twitter. El modelo está pensado como componente ligero para pipelines de análisis de sentimiento y emociones en producción.

Arquitectura transformer encoder de tipo BERT base, con 109.486.854 parámetros totales y una longitud máxima de secuencia de 512 tokens con vocabulario uncased. El repositorio ocupa 0,4 GB y los pesos se distribuyen en formato safetensors, lo que facilita su carga con la librería `transformers` y su despliegue en infraestructura modesta.

Su relevancia actual reside en que ofrece un clasificador de emociones de seis clases con un rendimiento declarado de 0,9006 de accuracy y 0,8988 de F1 ponderado sobre el split de validación, con licencia Apache 2.0 y un coste computacional muy bajo. Es una alternativa práctica frente a modelos generativos de mayor tamaño cuando solo se necesita etiquetado de emociones rápido y determinista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, `BertForSequenceClassification`) |
| Parametros totales | 109.486.854 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion a int8/fp16 mediante herramientas estandar, no documentada por el autor) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas con atención bidireccional y vocabulario uncased, y añade una cabeza de clasificación de secuencia con seis salidas correspondientes a las etiquetas de emoción. La longitud máxima de entrada es de 512 tokens. No se trata de un modelo generativo ni de una arquitectura MoE o híbrida: es un encoder denso orientado a clasificación.

El ajuste fino se realizó sobre el split `train` de 16.000 filas de `dair-ai/emotion`, dividido de forma estratificada en 11.200 ejemplos de entrenamiento (70%), 1.600 de validación (10%) y 3.200 de test (20%). Se entrenó con el `Trainer` de Hugging Face (transformers 4.57.6, accelerate 1.16.0) sobre Apple MPS, durante 2 épocas y 350 pasos globales, con learning rate 2e-5, batch size de 64 en entrenamiento y evaluación, weight decay 0.01 y evaluación por época. La pérdida final de entrenamiento fue 0.6494 y el tiempo de entrenamiento 112,28 segundos. No se documenta uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Clasificación de emociones en texto en inglés en seis categorías: sadness, joy, love, anger, fear y surprise.
- Clasificación de etiqueta única (`single_label_classification`), es decir, asigna una sola emoción por entrada.
- Procesamiento de entradas de hasta 512 tokens con tokenizador uncased.
- Inferencia rápida y determinista, adecuada para alto throughput en pipelines de etiquetado.
- Integración nativa con `transformers` mediante `pipeline("text-classification")` y `AutoModelForSequenceClassification`.
- Compatible con text-embeddings-inference y endpoints compatibles según los tags del Hub.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe: no disponible; el modelo está entrenado solo en inglés.

## Casos de uso

- Análisis de sentimiento y emoción en redes sociales: el modelo puede etiquetar tuits y comentarios en inglés en las seis emociones, aprovechando que el dataset de entrenamiento proviene de mensajes de Twitter y que su contexto de 512 tokens cubre publicaciones típicas.
- Moderación de comunidades: permite detectar mensajes con carga de anger o fear para priorizar revisiones humanas, con una latencia baja al ser un encoder de 109 millones de parámetros.
- Enrutamiento de tickets de soporte: clasificar el tono emocional de las reclamaciones entrantes para dirigirlas al equipo adecuado o activar protocolos de escalado según la emoción detectada.
- Monitorización de reputación de marca: procesar grandes volúmenes de menciones en inglés y agregar la distribución de emociones por producto o campaña, gracias a su bajo coste de inferencia.
- Investigación en ciencias sociales: etiquetar corpus de texto en inglés con emociones para estudios cuantitativos, con la ventaja de que la licencia Apache 2.0 permite uso académico y comercial sin restricciones.
- Preprocesamiento en pipelines de NLP: usar la emoción como característica adicional en sistemas de recomendación, análisis de opinión o detección de crisis, integrándolo con `transformers` en flujos existentes.
- Filtrado de contenido en aplicaciones de salud mental: identificar mensajes con señales de sadness o fear para derivar a recursos de apoyo, siempre con supervisión humana y sin sustituir la evaluación clínica.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente) sobre el split de validación de 1.600 ejemplos de `dair-ai/emotion`:

| Epoca | Validation loss | Accuracy | Weighted F1 |
|---|---|---|---|
| 1 | 0.4690 | 0.8419 | 0.8259 |
| 2 | 0.2784 | 0.9006 | 0.8988 |

Métricas finales declaradas en el model-index: accuracy 0.9006 y weighted F1 0.8988 sobre `dair-ai/emotion` (split validation). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en fp32 para los 109 millones de parámetros, y menos de 0,3 GB en fp16 o int8.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4060, RTX 4090, así como A100 o H100 para despliegues de alto throughput.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM; también funciona en CPU y en Apple MPS (el autor entrenó en MPS).
- Opciones de despliegue: `transformers` con `pipeline`, `AutoModelForSequenceClassification`, Text Embeddings Inference (TEI), endpoints compatibles del Hub, y exportación a ONNX para servir con runtime optimizado.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamaño del modelo se espera latencia de milisegundos por lote en GPU y throughput alto con batching, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yashwant-das/bert-base-uncased-emotion-classifier | 109,5 M | 512 tokens | Clasificación de emociones (6 clases) | Apache 2.0 | Hugging Face |
| google-bert/bert-base-uncased | 110 M | 512 tokens | Modelo base, sin cabeza de clasificación | Apache 2.0 | Hugging Face |
| bhadresh-savani/bert-base-uncased-emotion | ~110 M | 512 tokens | Clasificación de emociones (6 clases) | Apache 2.0 | Hugging Face |
| distilbert-base-uncased | 66 M | 512 tokens | Modelo base destilado | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativos verificados entre estos modelos en la información proporcionada; la comparación se limita a parámetros, contexto, tarea y licencia.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés y con vocabulario uncased; el rendimiento puede degradarse en otros idiomas o en texto con mayúsculas significativas.
- El dataset de origen son mensajes de Twitter, por lo que el dominio de aplicación óptimo es texto corto e informal; documentos largos o de otros dominios pueden reducir la precisión.
- Entradas superiores a 512 tokens se truncan, lo que puede perder información relevante en textos largos.
- Puede heredar sesgos sociales, culturales y demográficos del modelo base y del dataset de entrenamiento.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos o con emociones mixtas, ya que solo asigna una etiqueta por entrada.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda validar el modelo en el dominio concreto antes de producción.
- No debe usarse como sustituto de evaluación clínica o psicológica en aplicaciones de salud mental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yashwant-das/bert-base-uncased-emotion-classifier
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset de entrenamiento: https://huggingface.co/datasets/dair-ai/emotion
- Repositorio de transformers: https://github.com/huggingface/transformers
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference

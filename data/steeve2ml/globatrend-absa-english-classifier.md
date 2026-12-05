# Steeve2ml/globatrend-absa-english-classifier

## Resumen

Globatrend-absa-english-classifier es un modelo de clasificación de secuencias basado en DistilBERT, ajustado (fine-tuning) para análisis de sentimiento basado en aspectos (ABSA, aspect-based sentiment analysis). Lo desarrolla Steeve2ml como parte de un proyecto de portfolio denominado GlobaTrend Insights. El modelo resuelve un problema concreto: en lugar de asignar un sentimiento global a una reseña, predice la polaridad (negativa, neutra o positiva) para un aspecto específico mencionado en el texto, como "delivery" o "customer service".

Técnicamente es un encoder transformer DistilBERT de 66.955.779 parámetros, entrenado sobre el split nativo de SemEval-2014 Task 4 (reseñas de restaurantes) disponible en el dataset `tomaarsen/setfit-absa-semeval-restaurants`. La entrada sigue la convención de pares de frases: el texto completo de la reseña y el término de aspecto se tokenizan conjuntamente.

Su relevancia práctica es acotada pero clara: permite construir pipelines que responden no solo a "¿está contento el cliente?" sino a "¿de qué está contento o descontento?". Es un modelo pequeño, ligero y con licencia MIT, adecuado para inferencia en CPU o GPU de consumo, aunque limitado al inglés y a dominios próximos al de restaurantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT), clasificación de pares de frases |
| Parametros totales | 66.955.779 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (límite del tokenizador DistilBERT: 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; convertible a int8/fp16 con herramientas estándar) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-uncased`, una versión destilada de BERT con 6 capas y 66 millones de parámetros, y se ajusta como clasificador de secuencias sobre pares de frases (reseña + término de aspecto). La cabeza de clasificación produce tres clases de polaridad: negativa, neutra y positiva. La etiqueta "conflict" del dataset original de SemEval-2014 se remapea a "neutral" durante el entrenamiento, de modo que no existe una clase dedicada a opiniones mixtas sobre un mismo aspecto.

El entrenamiento usa el split nativo de train del dataset SemEval-2014 Task 4 de reseñas de restaurantes, con etiquetas de polaridad a nivel de aspecto. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (no procede en un clasificador de este tipo). Tampoco se detallan innovaciones técnicas adicionales más allá del ajuste estándar de clasificación por pares.

## Capacidades

- Clasificación de sentimiento a nivel de aspecto en inglés: dada una reseña y un término de aspecto, devuelve la polaridad de ese aspecto.
- Entrada en formato de par de frases mediante `tokenizer(text, aspect)`, con truncamiento a la longitud máxima del tokenizador.
- Diseñado para combinarse con un paso previo de extracción de aspectos (el proyecto usa una heurística basada en POS tagging en inglés).
- Salida de tres clases: negativa, neutra y positiva.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No es multilingüe: solo inglés.
- No tiene modo de razonamiento (thinking mode), visión ni audio.

## Casos de uso

- Análisis de reseñas de restaurantes: para cada reseña se extraen los aspectos mencionados y se clasifica la polaridad de cada uno, generando un desglose `{aspecto: sentimiento}` que permite identificar qué dimensiones del servicio fallan.
- Monitorización de opiniones en e-commerce: aplicar el modelo a reseñas de producto para separar el sentimiento sobre "envío", "precio" o "calidad" y alimentar dashboards de satisfacción por dimensión.
- Priorización de incidencias en atención al cliente: clasificar quejas por aspecto y polaridad para enrutar automáticamente los casos negativos sobre "delivery" o "refund" a los equipos correspondientes.
- Enriquecimiento de datasets de opinión: etiquetar corpus de reseñas a nivel de aspecto para entrenar o validar modelos posteriores, aprovechando su bajo coste computacional.
- Análisis de encuestas con preguntas abiertas: procesar respuestas en texto libre en inglés y obtener sentimiento por aspecto mencionado, útil para estudios de satisfacción internos.
- Prototipado rápido en CPU: al ser un DistilBERT de 67 millones de parámetros, permite iterar en local sin GPU dedicada durante la fase de diseño de un pipeline ABSA.
- Filtrado de reseñas para escalado humano: marcar automáticamente los aspectos con polaridad negativa para revisión manual, reduciendo el volumen de lectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara métricas de accuracy y F1 en los tags, pero no incluye valores numéricos. Tampoco se documentan resultados del split de test en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para los 66,9 millones de parámetros; en torno a 250-300 MB en int8.
- Cabe holgadamente en cualquier GPU de consumo (GTX 1060, RTX 3060, RTX 4090) y también en CPU.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU con al menos 2 GB de VRAM es suficiente. Para lotes grandes, una T4 o A10 es más que suficiente.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference (el repo es compatible con endpoints), exportación a ONNX, y cuantización con herramientas estándar de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por muestra en GPU y decenas de milisegundos en CPU, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Steeve2ml/globatrend-absa-english-classifier | 66,9 M | no disponible (límite 512 tokens del tokenizador) | ABSA en inglés | MIT | Hugging Face |
| distilbert-base-uncased | 66,9 M | 512 tokens | Modelo base, sin ajuste ABSA | Apache 2.0 | Hugging Face |
| Modelos ABSA basados en BERT/RoBERTa de la familia SemEval | no disponible | 512 tokens | ABSA en inglés | variable | Hugging Face |

La comparación con alternativas específicas de ABSA no está disponible en la información proporcionada. El modelo base DistilBERT es el referente directo en cuanto a tamaño y coste.

## Limitaciones y advertencias

- Degrada en reseñas largas con múltiples cláusulas y sentimientos cambiantes: en una reseña de cuatro cláusulas el modelo clasificó correctamente los dos aspectos negativos pero predijo negativo para los dos positivos, sugiriendo que el tono global contamina la predicción por aspecto. Funciona mejor con reseñas cortas y enfocadas.
- La polaridad "conflict" del dataset original se remapea a "neutral", por lo que las opiniones genuinamente mixtas sobre un mismo aspecto se reportan como neutras en lugar de señalarse como conflictivas.
- Solo inglés: no es multilingüe. El proyecto menciona un modelo XLM-R experimental con resultados inestables que no se publica como listo para producción.
- No es un extractor de aspectos: requiere un paso previo externo para identificar los términos de aspecto, y la heurística de extracción del proyecto es solo para inglés.
- Dominio restringido: entrenado con reseñas de restaurantes (SemEval-2014); la transferencia a otras categorías de e-commerce puede ser imperfecta sin ajuste adicional.
- Riesgo de alucinación: bajo en el sentido generativo, pero existe riesgo de clasificaciones erróneas por contaminación del tono global de la reseña.
- Licencia MIT: permite uso comercial, pero se recomienda validar en el dominio propio antes de desplegar en producción.
- No apta para decisiones de alto impacto sin validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Steeve2ml/globatrend-absa-english-classifier
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Dataset de entrenamiento: https://huggingface.co/datasets/tomaarsen/setfit-absa-semeval-restaurants
- SemEval-2014 Task 4 (referencia del dataset original): no disponible en la información proporcionada como enlace directo
- Modelo relacionado del mismo proyecto (`globatrend-sentiment-distilbert`): no disponible como enlace directo en la información proporcionada

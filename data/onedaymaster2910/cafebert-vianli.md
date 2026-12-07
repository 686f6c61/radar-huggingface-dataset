# OneDayMaster2910/cafebert-vianli

## Resumen

cafebert-vianli es un modelo de inferencia de lenguaje natural (NLI) en vietnamita, obtenido mediante ajuste fino completo (full fine-tuning) del modelo base uitnlp/CafeBERT sobre el conjunto de datos uitnlp/ViANLI. Lo publica el usuario OneDayMaster2910 en Hugging Face bajo licencia Apache 2.0. La tarea que resuelve es la clasificación de pares premisa-hipótesis en tres clases: entailment (implicación), neutral y contradiction (contradicción).

El modelo parte de CafeBERT, un encoder de la familia XLM-RoBERTa adaptado al vietnamita, y actualiza todos los pesos del backbone y de la cabeza de clasificación durante el entrenamiento, sin recurrir a LoRA ni a congelación de capas. Cuenta con 559.893.507 parámetros totales y una longitud máxima de secuencia de 256 tokens durante el entrenamiento.

Es relevante como referencia práctica para tareas NLI en vietnamita dentro de pipelines de procesamiento de lenguaje, aunque sus métricas publicadas en el conjunto de test (accuracy del 45,70 % y Macro F1 del 45,67 %) sitúan su rendimiento muy cerca del azar en una tarea de tres clases, lo que conviene tener en cuenta antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa, base uitnlp/CafeBERT) con cabeza de clasificación de secuencias |
| Parametros totales | 559.893.507 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer de tipo XLM-RoBERTa heredado de uitnlp/CafeBERT, con una cabeza de clasificación de tres etiquetas (entailment, neutral, contradiction) añadida para la tarea NLI. El ajuste fino es completo: se actualizan todos los parámetros del backbone y de la cabeza, sin PEFT ni capas congeladas.

El entrenamiento se realizó sobre el split de train de uitnlp/ViANLI (8.012 muestras: 2.615 de entailment, 2.924 de neutral y 2.473 de contradiction) durante 8 épocas, con learning rate 2e-05, optimizador adamw_torch, longitud máxima de 256 tokens y semilla 42. La selección de checkpoint se hizo por Macro F1 sobre un split de validación de 1.000 muestras. La curva de entrenamiento muestra sobreajuste claro: la pérdida de entrenamiento baja de 4,2364 a 0,5626 mientras la de validación sube de 2,1059 a 4,4405 entre la época 1 y la 8.

## Capacidades

- Clasificación de pares premisa-hipótesis en vietnamita con tres etiquetas: entailment, neutral y contradiction.
- Inferencia de lenguaje natural (NLI) sobre textos cortos, con truncamiento a 256 tokens.
- Procesamiento de texto en vietnamita exclusivamente; no se declara soporte multilingüe.
- Integración con la API de Transformers mediante pipeline de text-classification o AutoModelForSequenceClassification.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, tool calling ni razonamiento multi-paso.

## Casos de uso

- Detección de contradicciones en bases de conocimiento: comparar pares de frases extraídas de un corpus vietnamita para marcar afirmaciones incompatibles antes de consolidar datos.
- Verificación de respuestas en sistemas de preguntas y respuestas: dado un pasaje como premisa y una respuesta candidata como hipótesis, clasificar si la respuesta se deduce del pasaje.
- Moderación de contenido basada en hechos: contrastar afirmaciones de usuarios con textos de referencia y señalar contradicciones directas.
- Enriquecimiento de datasets NLI: usar el modelo como etiquetador auxiliar para preanotar pares premisa-hipótesis en vietnamita y revisar manualmente después.
- Filtrado en pipelines de resumen: comprobar si cada frase del resumen está implicada por el documento original y descartar las que lo contradigan.
- Evaluación de consistencia en traducción o parafraseo: comparar la frase original con su paráfrasis o traducción de vuelta para detectar cambios de significado.
- Componente de investigación en NLP vietnamita: servir como línea base reproducible para comparar con otros encoders ajustados sobre ViANLI.

## Benchmarks y rendimiento

Resultados publicados por el autor en el split de test de ViANLI (1.000 muestras):

| Metrica | Valor |
|---|---|
| Accuracy | 45,70 % |
| Macro F1 | 45,67 % |
| Macro Precision | 45,71 % |
| Macro Recall | 45,70 % |
| Mejor Macro F1 en validación | 47,04 % |

Evolución por época (validación):

| Epoca | Train loss | Validation loss | Validation accuracy | Validation Macro F1 |
|---|---|---|---|---|
| 1 | 4,2364 | 2,1059 | 44,20 % | 35,59 % |
| 2 | 3,3236 | 2,1802 | 43,70 % | 43,58 % |
| 3 | 2,7276 | 2,3214 | 45,80 % | 45,88 % |
| 4 | 1,7054 | 2,5876 | 46,50 % | 46,42 % |
| 5 | 1,4051 | 3,1446 | 47,00 % | 47,04 % |
| 6 | 0,7923 | 3,7728 | 46,50 % | 46,41 % |
| 7 | 0,7614 | 4,2714 | 46,50 % | 46,29 % |
| 8 | 0,5626 | 4,4405 | 46,30 % | 46,08 % |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,2 GB solo para pesos, más overhead de activaciones y tokenizador; en fp16 alrededor de 1,1 GB.
- El tamaño reducido permite ejecución en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y similares con al menos 4 GB de VRAM.
- También es viable en CPU para volúmenes moderados, dado el tamaño del modelo y la longitud máxima de 256 tokens.
- Opciones de despliegue: Transformers con pipeline de text-classification, AutoModelForSequenceClassification, y servidores de inferencia compatibles con modelos de la familia XLM-RoBERTa (por ejemplo, Text Generation Inference no aplica por ser clasificación; vLLM y llama.cpp no están orientados a este tipo de encoder, aunque existen alternativas como ONNX Runtime o TorchServe).
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cafebert-vianli | 559.893.507 | 256 tokens | NLI vietnamita (3 clases) | Apache 2.0 | Hugging Face |
| uitnlp/CafeBERT (base) | no disponible | no disponible | Modelo base vietnamita | no disponible | Hugging Face |
| XLM-RoBERTa base | no disponible en la informacion | no disponible | Modelo multilingüe base | no disponible | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Rendimiento próximo al azar: con tres clases equilibradas, un clasificador aleatorio obtendría en torno al 33 % de accuracy; el 45,70 % publicado indica una capacidad discriminativa muy limitada.
- Sobreajuste evidente: la pérdida de validación crece de forma monotónica a partir de la época 2, y el mejor checkpoint se alcanza en la época 5 con Macro F1 del 47,04 %.
- Solo vietnamita: no se declara soporte para otros idiomas, incluido el castellano.
- Contexto corto: las entradas se truncan a 256 tokens, lo que limita el uso con premisas largas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas sistemáticas en pares ambiguos o de dominio distinto al de ViANLI.
- Sesgos: no se documentan análisis de sesgo; el modelo hereda los del corpus ViANLI y del modelo base CafeBERT.
- Licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento (ViANLI y XNLI) tienen sus propias condiciones, que deben consultarse en los repositorios originales.
- No recomendado para producción sin una evaluación previa sobre el dominio objetivo y, preferiblemente, un reentrenamiento con más datos o un ajuste más controlado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OneDayMaster2910/cafebert-vianli
- Modelo base CafeBERT: https://huggingface.co/uitnlp/CafeBERT
- Dataset ViANLI: https://huggingface.co/datasets/uitnlp/ViANLI
- Dataset XNLI: https://huggingface.co/datasets/facebook/xnli

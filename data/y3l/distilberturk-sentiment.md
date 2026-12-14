# y3l/DistilBERTurk-sentiment

## Resumen

DistilBERTurk-sentiment es un modelo de clasificación de sentimiento en turco desarrollado por el usuario y3l, obtenido mediante fine-tuning del modelo base dbmdz/distilbert-base-turkish-cased (68,1 millones de parámetros, variante cased). Resuelve un problema concreto: asignar un texto en turco a una de cuatro clases (negativo, neutro, positivo e irrelevante), incorporando esta última categoría para filtrar entradas fuera de dominio como ruido, código, URLs, logs, texto en otros idiomas o spam.

Su rasgo diferencial es la calibración mediante temperature scaling (T = 0,8329), que produce probabilidades calibradas y permite usar el modelo como enrutador en cascada: filtrar entradas irrelevantes o derivar casos de baja confianza a un modelo mayor. Está pensado para escenarios de comercio electrónico y análisis de opiniones en producción, donde la fiabilidad de la puntuación de confianza importa tanto como la precisión de la etiqueta.

El modelo se distribuye con licencia cc-by-sa-4.0, un tamaño de repositorio de 0,3 GB y pesos en safetensors, lo que facilita su despliegue en entornos con recursos limitados. Su relevancia actual radica en combinar un tamaño reducido (apto para CPU y GPUs de consumo) con métricas de calibración explícitas, algo poco habitual en modelos de sentimiento de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo DistilBERT (destilado de BERT, encoder de 6 capas) |
| Parametros totales | 68.091.652 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo base DistilBERT, típicamente 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de dbmdz/distilbert-base-turkish-cased, un DistilBERT en turco con casing (distingue mayúsculas y minúsculas) de 68,1 millones de parámetros. Sobre él se añade una cabeza de clasificación de secuencias con cuatro clases de salida. El entrenamiento se realizó con 100.000 ejemplos equilibrados (25.000 por clase) provenientes del dataset winvoker/turkish-sentiment-analysis-dataset, complementado con una clase `irrelevant` construida a partir de filas `dataset == "random"` del conjunto original y de cinco subgrupos fuera de dominio generados de forma disjunta entre los splits de entrenamiento, validación, calibración y test. Se entrenaron 2 épocas.

La innovación técnica principal es la calibración posterior mediante temperature scaling con T = 0,8329, ajustada sobre un conjunto separado de 2.000 ejemplos. Esto reduce el error de calibración esperado (ECE) a 0,0212 y el Brier score a 0,0947, permitiendo umbrales de confianza fiables. El autor documenta que la limpieza de texto es idéntica en entrenamiento e inferencia (normalización NFC, corrección de la i con punto combinante y espaciado de puntuación), un detalle relevante para reproducir el comportamiento en producción.

## Capacidades

- Clasificación de sentimiento en turco en cuatro clases: `negative` (0), `neutral` (1), `positive` (2) e `irrelevant` (3).
- Producción de probabilidades calibradas mediante temperature scaling, aptas para umbrales de decisión.
- Filtrado de entradas fuera de dominio: ruido, código, SQL, URLs, logs, texto en otros idiomas, recetas, preguntas, comandos, SMS de OTP y spam.
- Función de enrutador (router) en cascada: derivar casos de baja confianza a un modelo mayor.
- Capacidad de decisión con umbral de confianza configurable (el autor sugiere 0,65 como ejemplo, a validar con datos propios).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento.
- Capacidades multilingües limitadas al turco; el resto de idiomas se tratan como `irrelevant`.

## Casos de uso

- Moderación y filtrado de reseñas en comercio electrónico: clasificar automáticamente opiniones de producto en positivas, neutras o negativas, y descartar como `irrelevant` el spam, los SMS de verificación y el ruido, reduciendo el volumen que llega a revisión humana.
- Enrutador en cascada hacia un LLM mayor: usar las probabilidades calibradas para derivar solo los casos de baja confianza a un modelo más grande, con el consiguiente ahorro de coste y latencia.
- Análisis de sentimiento en tiempo real en atención al cliente: procesar mensajes de chat multi-turno con latencias P50 de 6,7 ms y P95 de 8,5 ms en M1 Pro, adecuado para respuestas interactivas.
- Monitorización de reputación de marca en redes sociales: clasificar menciones en turco y separar las que no expresan sentimiento (neutras) de las que sí lo hacen, con umbral de confianza para evitar falsos positivos.
- Detección de reseñas falsas o irrelevantes: la clase `irrelevant` permite identificar entradas que no son opiniones reales (código, URLs, logs, texto extranjero) antes de alimentar un pipeline de análisis.
- Clasificación previa en pipelines de datos: etiquetar grandes volúmenes de texto turco en CPU o GPU de consumo gracias al reducido tamaño del modelo (0,3 GB de repositorio), como paso de preprocesado para tareas posteriores.
- Control de calidad de encuestas y formularios: filtrar respuestas que no contienen una opinión válida y detectar respuestas neutras objetivas frente a quejas o elogios.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre un conjunto de test independiente de 54.525 ejemplos, no usado en entrenamiento, validación ni calibración. Medidos en un MacBook Pro con chip M1 Pro.

| Metrica | Modelo base (cabeza sin entrenar) | DistilBERTurk-sentiment |
|---|---|---|
| Accuracy | 10,91 % | 94,12 % |
| Macro-F1 | 0,0934 | 0,9198 |
| Brier score (menor es mejor) | 0,7683 | 0,0947 |
| ECE, 10 bins (menor es mejor) | 0,1603 | 0,0212 |
| Confianza media | 26,94 % | 96,23 % |
| Latencia P50 / P95 | 9,3 / 16,9 ms | 6,7 / 8,5 ms |

Nota: la columna del modelo base corresponde a una cabeza de clasificación inicializada aleatoriamente, no a un modelo entrenado; sirve como punto de partida, no como comparación de mejora. El autor advierte que el 10,91 % está por debajo del 25 % esperable en una predicción aleatoria de cuatro clases.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (68,1 M de parámetros, aproximadamente 272 MB en fp32); no se han publicado cifras de cuantización.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; el modelo es viable en CPU. El autor reporta mediciones en Apple M1 Pro.
- Cabe en GPU de consumo: sí, en cualquier RTX (incluso series antiguas) y en iGPU; también en CPU.
- Opciones de despliegue: transformers (pipeline de text-classification), Text Embeddings Inference (el tag `text-embeddings-inference` está presente), endpoints compatibles; no se documenta soporte explícito de vLLM, llama.cpp u Ollama.
- Latencia y throughput: P50 de 6,7 ms y P95 de 8,5 ms en M1 Pro según el autor; no se han publicado cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| DistilBERTurk-sentiment | 68,1 M | no disponible | cc-by-sa-4.0 | Cuatro clases con `irrelevant`, calibrado con temperature scaling |
| dbmdz/distilbert-base-turkish-cased | 68,1 M | no disponible | no disponible | Modelo base sin cabeza de clasificación entrenada |
| winvoker/turkish-sentiment-analysis-dataset (modelos entrenados sobre él) | no disponible | no disponible | no disponible | Conjunto de datos de referencia; no se dispone de comparativas publicadas de otros modelos |

No se dispone de datos de benchmarks de modelos alternativos comparables en la información proporcionada.

## Limitaciones y advertencias

- El pipeline estándar de transformers devuelve probabilidades sin calibrar (T = 1,0); para usar umbrales de confianza es necesario aplicar la temperatura T = 0,8329 y la limpieza de texto documentada.
- La clase `irrelevant` se construyó con subgrupos sintéticos y filas `random` del dataset; su comportamiento ante dominios fuera de muestra puede degradarse.
- El modelo está entrenado exclusivamente en turco; textos en otros idiomas se clasifican como `irrelevant`, lo que puede no ser deseable en aplicaciones multilingües.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos o con sarcasmo.
- Sesgos conocidos: no se documentan análisis de sesgo por género, origen o dialecto; el dataset de origen puede introducir sesgos de dominio (comercio electrónico).
- Licencia cc-by-sa-4.0: permite uso comercial, pero obliga a compartir las obras derivadas bajo la misma licencia y a atribuir; revisar implicaciones antes de integrarlo en productos propietarios.
- El umbral de confianza de 0,65 es solo un ejemplo del autor; debe validarse con datos propios antes de usarlo en producción.
- No se documentan límites de longitud de contexto; el modelo base DistilBERT suele limitarse a 512 tokens, pero no se confirma en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/y3l/DistilBERTurk-sentiment
- Modelo base: https://huggingface.co/dbmdz/distilbert-base-turkish-cased
- Dataset: https://huggingface.co/datasets/winvoker/turkish-sentiment-analysis-dataset
- Artículo del autor sobre el flujo de trabajo: https://www.ufuk.party/yazilar/karar-modeli

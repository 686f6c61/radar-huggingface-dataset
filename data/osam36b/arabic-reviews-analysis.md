# osam36b/arabic-reviews-analysis

## Resumen

Arabic Reviews Sentiment Analysis es un clasificador de sentimiento para resenas en arabe desarrollado por el usuario osam36b y publicado en Hugging Face. No es un modelo de lenguaje neuronal, sino un pipeline clasico de scikit-learn que combina un vectorizador TF-IDF a nivel de palabra con una regresion logistica multinomial de tres clases (`Mixed`, `Negative`, `Positive`).

El pipeline se entreno sobre el Arabic Reviews Dataset, un conjunto de aproximadamente 100.000 resenas en arabe balanceadas entre las tres clases. El repositorio pesa 0,2 GB e incluye tanto el modelo serializado (`arabic_reviews_model.joblib`, 4,71 MB) como copias de los datos de entrenamiento en bruto y procesados.

Su relevancia es practica: ofrece una linea base ligera, reproducible y de codigo abierto (licencia MIT) para tareas de analisis de sentimiento en arabe, un idioma con menos recursos que el ingles y donde los modelos neuronales de gran tamano pueden resultar costosos de desplegar para clasificacion de texto corto. El vocabulario del vectorizador contiene 99.145 terminos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline clasico de scikit-learn: TfidfVectorizer (word-level, normalizacion L2, smooth IDF) + LogisticRegression multinomial |
| Parametros totales | No disponible (no es una red neuronal; el modelo serializado ocupa 4,71 MB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo basado en bolsa de palabras; sin ventana de contexto definida) |
| Tipos de cuantizacion | No aplica (no hay pesos neuronales que cuantizar) |
| Idiomas soportados | Arabe (ar) |
| Licencia | MIT |
| Formato de pesos | joblib (`arabic_reviews_model.joblib`) |
| Tamano del vocabulario | 99.145 terminos |
| Clases de salida | Mixed, Negative, Positive |
| Version de scikit-learn | 1.10.0 |
| Hiperparametro max_iter | 100 |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un `Pipeline` de scikit-learn con dos pasos secuenciales. El primero es un `TfidfVectorizer` a nivel de palabra con normalizacion L2 y suavizado de IDF, que construye un vocabulario de 99.145 terminos. El segundo es una `LogisticRegression` multinomial configurada con `max_iter=100` que clasifica cada vector TF-IDF en una de las tres clases de sentimiento.

El entrenamiento se realizo sobre el Arabic Reviews Dataset (`osam36b/arabic-reviews-dataset`), compuesto por unas 100.000 resenas en arabe balanceadas entre las clases `Mixed`, `Negative` y `Positive`. No se documenta el numero exacto de tokens, la composicion detallada del corpus ni el uso de tecnicas de ajuste como RLHF o DPO, que no aplican a este tipo de modelo. El repositorio incluye dos copias de los datos: `original_arabic_reviews.csv` (51,8 MB) y `cleaned_arabic_reviews.csv` (126,5 MB), esta ultima con columnas adicionales de limpieza y stemming.

## Capacidades

- Clasificacion de texto en arabe en tres clases de sentimiento: `Mixed`, `Negative` y `Positive`.
- Devolucion de probabilidades por clase mediante `predict_proba`, en el orden `['Mixed', 'Negative', 'Positive']`.
- Inferencia rapida y ligera sobre CPU, sin necesidad de GPU.
- Integracion directa en pipelines de Python mediante `joblib.load` y scikit-learn.
- Sin soporte de tool calling, function calling ni agentes.
- Sin capacidades multimodales (no procesa vision, audio ni video).
- Sin modo de razonamiento ni generacion de texto libre: solo clasificacion.

## Casos de uso

- Analisis de resenas de productos o servicios en arabe: el pipeline clasifica resenas individuales en positivas, negativas o mixtas, lo que permite agregar metricas de satisfaccion por producto o categoria. Su ligereza lo hace adecuado para procesar lotes de decenas de miles de resenas en CPU.
- Monitorizacion de reputacion en redes sociales: clasificacion de menciones o comentarios en arabe para detectar sentimiento negativo y activar alertas. La inferencia por elemento es de milisegundos, lo que permite procesamiento en tiempo casi real.
- Enrutamiento de tickets de atencion al cliente: las resenas o mensajes negativos pueden dirigirse automaticamente a equipos de soporte prioritario, mientras que los mixtos se derivan a revision humana.
- Analisis de opiniones en plataformas de viajes y hostelería: el ejemplo de la model card (una resena sobre un hotel) ilustra el uso tipico para clasificar comentarios de huespedes en arabe y detectar quejas recurrentes.
- Etiquetado previo para entrenamiento de modelos neuronales: este baseline puede usarse para pre-etiquetar grandes volumenes de texto en arabe y acelerar la creacion de conjuntos de datos anotados.
- Filtrado de contenido en foros o marketplaces: deteccion de comentarios negativos o mixtos para moderacion o para priorizar revisiones manuales.
- Linea base de referencia en investigacion de NLP en arabe: permite comparar nuevos modelos neuronales frente a un baseline clasico reproducible con licencia MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo no requiere GPU. El archivo `arabic_reviews_model.joblib` ocupa 4,71 MB y se ejecuta en CPU.
- GPU recomendadas: no aplica. Cualquier CPU moderna es suficiente.
- Cabe en GPU consumer: no aplica (ejecucion en CPU).
- Opciones de despliegue: `joblib.load` en Python con scikit-learn 1.10.0 o superior; integrable en servicios web (FastAPI, Flask) o pipelines de datos (pandas, Spark con UDFs). No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo neuronal.
- Latencia y throughput: no disponibles en la informacion proporcionada. Dado el tamano del pipeline, cabe esperar inferencia de milisegundos por elemento en CPU, pero no hay mediciones publicadas.
- Memoria RAM: el repositorio completo ocupa 0,2 GB, mayormente por los CSV de datos; en inferencia solo se carga el archivo joblib de 4,71 MB mas el vocabulario en memoria.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni modelos comparables en la informacion disponible. Como referencias de categoria, existen clasificadores de sentimiento en arabe basados en transformers (por ejemplo, variantes de AraBERT o XLM-R ajustadas para analisis de sentimiento), pero no se dispone de datos de rendimiento en esta informacion para establecer una comparativa numerica. La diferencia cualitativa es clara: este modelo es un baseline clasico (TF-IDF + regresion logistica) de 4,71 MB, ejecutable en CPU, frente a modelos neuronales de cientos de millones de parametros que requieren GPU o cuantizacion y tienen una licencia y disponibilidad distintas segun cada proyecto.

## Limitaciones y advertencias

- Es un modelo de bolsa de palabras: no captura orden, negacion contextual ni dependencias de largo alcance mas alla de la presencia de terminos en el vocabulario.
- Sesgos conocidos: no disponibles; no se documenta analisis de sesgo del corpus de entrenamiento.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si puede producir clasificaciones erroneas en textos con sarcasmo, dialectos arabes no representados en el entrenamiento o vocabulario fuera del conjunto de 99.145 terminos.
- Limitacion de idioma: solo arabe (ar); no soporta otros idiomas ni mezcla de codigos.
- Restriccion de version: el pipeline se serializo con scikit-learn 1.10.0; versiones anteriores emiten `InconsistentVersionWarning` al deserializar y pueden comportarse de forma inesperada.
- Caveat en los datos: `cleaned_arabic_reviews.csv` contiene cada resena duplicada (una copia procesada seguida del original); si se re-entrena con ese archivo hay que deduplicar primero.
- Orden de clases: `predict_proba` devuelve las probabilidades en el orden `['Mixed', 'Negative', 'Positive']`; no confundir la posicion con la etiqueta.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no hay restricciones adicionales documentadas.
- Para produccion con textos largos o dominios muy distintos al de resenas, conviene validar el rendimiento con datos propios antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/osam36b/arabic-reviews-analysis
- Dataset de entrenamiento: https://huggingface.co/datasets/osam36b/arabic-reviews-dataset
- Ficha del dataset (referenciada en la model card): https://huggingface.co/datasets/osam36b/arabic-reviews-dataset

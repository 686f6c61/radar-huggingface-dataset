# omayib/tralala-trilili

## Resumen

Tralala-Trilili es un clasificador de texto publicado por omayib en Hugging Face que predice el nivel de popularidad de una letra de canción en indonesio a partir de su contenido. Se distribuye como un pipeline serializado de scikit-learn (formato joblib, 0,1 GB de repositorio) y clasifica las letras en tres clases: Kurang (baja), Cukup (media) y Sangat populer (alta), según el promedio de reproducciones diarias en las listas de Spotify Indonesia.

No es un modelo generativo: es un estimador clásico TF-IDF más regresión logística entrenado con 1.024 canciones y validado sobre 247 canciones en un conjunto dorado. Su relevancia reside en que demuestra un flujo reproducible de extremo a extremo (extracción de letras desde LRCLIB, etiquetado por cuartiles de streams diarios, validación automática con puerta de calidad y reentrenamiento diario) que sirve como referencia para tareas de clasificación tabular de texto en producción, con requisitos de hardware mínimos (solo CPU, menos de 50 MB de RAM).

El modelo se inspira en el trabajo de Lubis y Huda (2025) sobre predicción de popularidad musical con SVM. Su rendimiento es modesto: macro-F1 de 0,446 en el conjunto de prueba, frente a 0,222 de una línea base de clase mayoritaria, lo que refleja el limitado poder predictivo de la letra de una canción como señal de su éxito comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn: TF-IDF (con sublinear tf) y regresión logística con class_weight="balanced" |
| Parametros totales | no disponible (modelo no neuronal; el repositorio ocupa 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (vectorización TF-IDF sin ventana definida) |
| Tipos de cuantizacion | no disponible (no procede; es un artefacto joblib) |
| Idiomas soportados | indonesio (id) |
| Licencia | MIT |
| Formato de pesos | joblib (virality_model.joblib) |

## Arquitectura y entrenamiento

El modelo es un pipeline de scikit-learn compuesto por una etapa de vectorización TF-IDF con `sublinear_tf` y un clasificador de regresión logística con pesos de clase balanceados. Según la model card, fue seleccionado a partir de una comparación de siete métodos, entre ellos SVM con SMOTE y ajuste fino de IndoBERT, como la opción de calidad comparable y coste de inferencia más bajo en CPU.

El entrenamiento utilizó 1.271 canciones indonesias únicas con letras obtenidas de LRCLIB, divididas en 1.024 de entrenamiento y 247 en un conjunto dorado seleccionado de forma determinista mediante un hash de artista y título, lo que garantiza que ninguna versión del modelo lo utilice para aprendizaje. La etiqueta se calcula como el total de reproducciones dividido por el número de días en la lista diaria de Spotify Indonesia, y se discretiza por cuartiles con umbrales de 13.917 y 187.802 streams diarios. La entrada debe estar preprocesada mediante `clean_lyrics` (minúsculas, sin puntuación ni marcadores de verso, estribillo o créditos). La model card no informa sobre técnicas de regularización o de ajuste de hiperparámetros más allá de los valores indicados.

## Capacidades

- Clasificación de texto de tres clases sobre letras de canciones en indonesio: Kurang, Cukup y Sangat populer.
- Salida probabilística mediante `predict_proba`, con vector `[p_kurang, p_cukup, p_sangat]`.
- Integración en pipelines de producción mediante `joblib.load` y descarga desde el Hub.
- Reentrenamiento y validación automatizados por pipeline diario, con puerta de calidad (tolerancia de -0,02 en F1 frente a la versión en producción).
- Inferencia solo en CPU con menos de 50 MB de RAM.
- No ofrece generación de texto, tool calling, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Priorización editorial de catálogo musical: un agregador de música en Indonesia puede puntuar automáticamente letras candidatas para decidir en qué promociones invertir, usando la probabilidad de "Sangat populer" como indicador para la mesa de selección.
- Recomendación de playlists basada en contenido: plataformas de streaming regional pueden combinar la predicción de popularidad con metadatos de género y artista para ordenar listas generadas automáticamente, aunque conviene cruzarla con señales no textuales.
- Estudio reproducible de clasificación de texto en clase: académicos y estudiantes pueden usar el pipeline completo (limpieza de letras, vectorización, validación, umbrales por cuartiles) como plantilla metodológica para experimentos similares.
- Monitorización de tendencias en la industria discográfica: sellos y editoriales indonesios pueden filtrar lotes de letras nuevas y detectar cuáles comparten el perfil léxico de las canciones que más han sonado, para orientar reuniones de promoción.
- Control de calidad de la puerta de validación en MLOps: ingenieros de plataformas pueden replicar el mecanismo de validación del modelo (comparación de F1 candidato frente a producción, hash determinista del conjunto dorado) en sus propios servicios de clasificación.
- Filtrado de material para catálogos de karaoke o apps de letras: servicios que ingieren repertorio indonesio pueden etiquetar automáticamente canciones por potencial de audiencia para ordenar búsquedas y portadas.
- Curación de conjuntos de datos: investigadores pueden generar etiquetas débiles de popularidad para corpus musicales amplios antes de entrenar modelos más costosos.

## Benchmarks y rendimiento

| Model | CV macro-F1 | Accuracy | Balanced acc | Macro-P | Macro-R | Macro-F1 |
|---|---|---|---|---|---|---|
| TF-IDF + LogReg (class_weight) | 0,461 | 0,470 | 0,455 | 0,444 | 0,455 | 0,446 |
| Baseline clase mayoritaria | — | 0,498 | 0,333 | 0,166 | 0,333 | 0,222 |

La puerta de validación del último reentrenamiento (23 de diciembre de 2026, 247 muestras de prueba) reporta `passed: true`, con accuracy 0,4696, balanced accuracy 0,4546, precision 0,4435, recall 0,4546 y F1 0,4459, idénticos a la versión en producción (diferencia de F1 de 0,000 frente a una tolerancia de -0,02).

## Requisitos de hardware

- Inferencia únicamente en CPU, con menos de 50 MB de RAM según la model card; no requiere GPU.
- Cabe en cualquier equipo, incluidos portátiles modestos y entornos de contenedor sin acelerador.
- Despliegue habitual mediante `joblib.load` desde disco o desde el Hub de Hugging Face; compatible con servicios Python (FastAPI, Flask) y scripts por lotes. No se aplica vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de pesos neuronales.
- Latencia y throughput no disponibles en la información proporcionada, aunque la arquitectura TF-IDF más regresión logística implica costes de inferencia de milisegundos por lote en CPU.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Macro-F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tralala-Trilili (omayib) | TF-IDF y regresión logística | no disponible | no disponible | 0,446 | MIT | Hugging Face |
| IndoBERT ajustado fino | Transformer BERT (citado en el benchmark del autor) | no disponible | no disponible | no disponible | no disponible | no disponible |
| SVM con SMOTE | SVM clásico con sobremuestreo | no disponible | no disponible | no disponible | no disponible | no disponible |
| Línea base mayoritaria | Predicción constante | 0 | no disponible | 0,222 | no disponible | referencia del benchmark |

La model card indica que el modelo se eligió frente a siete métodos, incluidos SVM con SMOTE e IndoBERT ajustado fino, por ofrecer calidad comparable con coste menor en CPU, pero no publica las métricas individuales de esos competidores.

## Limitaciones y advertencias

- La señal de popularidad extraíble de la letra es moderada: el artista, la promoción, los arreglos y las tendencias en redes sociales tienen más peso; el propio autor lo advierte.
- Accuracy de 0,470 y macro-F1 de 0,446: por debajo de la línea base de clase mayoritaria en accuracy (0,498), aunque la supera en F1 al estar equilibrado por clases.
- La exactitud cae cuando el artista no está presente en los datos de entrenamiento.
- Sesgo de supervivencia: el corpus solo contiene canciones que entraron alguna vez en la lista diaria de Spotify Indonesia.
- El conjunto es pequeño (1.271 canciones); no está claro que generalice a catálogos más amplios ni a otros mercados.
- Solo indonesio y solo letras preprocesadas con `clean_lyrics`; el rendimiento puede degradarse con otra limpieza.
- Aplicaciones en contexto de popularidad deben tratar la salida como indicio, no como certeza; no es apta para decisiones contractuales o financieras sobre canciones.
- Licencia MIT, sin restricciones conocidas para uso comercial, aunque conviene verificar la procedencia de las letras de LRCLIB en despliegues propios.
- Sesgos sociales o culturales específicos no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omayib/tralala-trilili
- Datos de referencia (kworb, lista diaria de Spotify Indonesia): https://kworb.net/spotify/country/id_daily_totals.html
- Fuente de letras: https://lrclib.net
- Artículo citado: Lubis, Q. L. A., & Huda, A. A. (2025). Implementation of SVM Algorithm to Predict Song Popularity based on Sentiment Analysis of Lyrics. Journal of Applied Informatics and Computing (JAIC), 9(2), 265–272. http://jurnal.polibatam.ac.id/index.php/JAIC
- Aplicación Streamlit "Tralala-Trilili": mencionada en la model card, sin URL disponible.
- Código y dataset vinculados por hash de git y revisión del Hub: no disponibles como URI públicos en la información proporcionada.

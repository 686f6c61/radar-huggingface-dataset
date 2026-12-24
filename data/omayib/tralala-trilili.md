# omayib/tralala-trilili

## Resumen

Tralala-Trilili es un clasificador de texto en indonesio que predice el nivel de popularidad de una letra de canción (Kurang, Cukup o Sangat populer) a partir de su contenido. Lo desarrolla el usuario omayib y se publica en Hugging Face como un pipeline de scikit-learn serializado con joblib, no como un modelo neuronal. El problema que resuelve es la estimación automática del potencial de una letra en el mercado musical indonesio, usando como referencia el histórico diario de streams de Spotify Indonesia.

Técnicamente es un pipeline TF-IDF (con tf sublinear) seguido de regresión logística con `class_weight="balanced"`. Se entrenó sobre 1.271 canciones indonesias únicas (1.024 de entrenamiento y 247 de test dorado) con letras obtenidas de LRCLIB y etiquetas derivadas de los streams diarios en lista. Es relevante ahora por su enfoque operativo: un pipeline diario reentrena y valida el modelo con un *validation gate* automático, y el artefacto se integra en una aplicación Streamlit.

El modelo es extremadamente ligero (menos de 50 MB de RAM, solo CPU) y su rendimiento es moderado: accuracy de 0,470 y macro-F1 de 0,446 en el conjunto de test dorado, ligeramente por encima de un baseline de clase mayoritaria en accuracy (0,498) pero muy superior en macro-F1 (0,222). Está pensado como indicador orientativo, no como predictor fiable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn: TF-IDF (sublinear tf) + regresion logistica con class_weight="balanced" |
| Parametros totales | no disponible (modelo lineal sobre vocabulario TF-IDF; no se publica el numero de features) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de bolsa de palabras; no hay ventana de contexto definida) |
| Tipos de cuantizacion | no aplica (artefacto joblib, no se cuantiza) |
| Idiomas soportados | indonesio (id) |
| Licencia | MIT |
| Formato de pesos | joblib (fichero `virality_model.joblib`) |

## Arquitectura y entrenamiento

El modelo es un clasificador supervisado clásico de procesamiento de lenguaje natural. La entrada es una letra ya limpiada (minúsculas, sin puntuación ni marcadores de verso/estribillo/créditos, mediante `src/text_utils.clean_lyrics`). La entrada se vectoriza con TF-IDF usando tf sublinear y se alimenta a una regresión logística con ponderación de clases equilibrada. La salida es una distribución de probabilidad sobre tres clases: Kurang, Cukup y Sangat populer.

El conjunto de datos consta de 1.271 canciones indonesias únicas, divididas en 1.024 de entrenamiento y 247 de test dorado. Las letras provienen de LRCLIB y las etiquetas se calculan a partir del total de streams dividido por el número de días en la lista diaria de Spotify Indonesia. La etiquetación se hace por cuartiles con umbrales de 13.917 y 187.802 streams/día. El conjunto de test dorado se selecciona de forma determinista mediante hash de (artista, título) y nunca se usó para entrenar ninguna versión, lo que permite comparar versiones de forma justa.

El autor indica que se hizo un benchmark de siete métodos (incluyendo SVM con SMOTE y ajuste fino de IndoBERT) y se eligió esta combinación por ofrecer calidad equivalente con un coste de CPU mínimo. El entrenamiento se ejecuta en un pipeline diario que valida automáticamente la nueva versión contra la de producción mediante un *validation gate*; la versión publicada se entrenó el 22 de diciembre de 2026 (commit de código `5d100fabd04bc038d8f079528b17a94525791e72`, revisión de dataset `2442e3a639941d521272c0e51e90d223b8735299`). No se menciona uso de RLHF ni DPO.

## Capacidades

- Clasificación de texto en indonesio en tres clases de popularidad (Kurang, Cukup, Sangat populer).
- Salida probabilística mediante `predict_proba`, con vector de tres probabilidades por letra.
- Procesamiento en CPU con necesidades de memoria muy reducidas (menos de 50 MB de RAM).
- Integración sencilla en aplicaciones Python mediante joblib y `huggingface_hub`.
- Diseñado para texto de letras de canciones; no está entrenado para otros dominios.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- No dispone de modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- **Aplicación de análisis de catálogo musical:** ingestión de letras de un catálogo propio y asignación de una probabilidad de popularidad para priorizar promoción o playlists. El modelo devuelve una distribución sobre tres clases, útil para ordenar candidatas.
- **Herramienta de apoyo a la decisión en sellos discográficos:** filtrado previo de maquetas antes de una revisión humana, aprovechando la ventaja de coste (CPU y menos de 50 MB de RAM) para procesar lotes grandes.
- **Integración en la aplicación Streamlit Tralala-Trilili:** el propio autor lo usa como backend para la demo pública, con carga directa del fichero joblib desde el Hub.
- **Monitorización de tendencias en Spotify Indonesia:** combinando las predicciones sobre letras nuevas con el histórico de kworb.net para detectar cambios en el perfil lírico de los éxitos.
- **Investigación académica sobre predicción de popularidad:** línea base reproducible y de bajo coste frente a enfoques neuronales como IndoBERT, dado que el test dorado es fijo y determinista.
- **Filtrado previo en pipelines de generación musical:** uso como primera etapa para descartar letras con baja probabilidad de Cukup o Sangat populer antes de modelos más caros.

## Benchmarks y rendimiento

Resultados publicados en el conjunto de test dorado (247 canciones):

| Modelo | CV macro-F1 | Accuracy | Balanced acc | Macro-P | Macro-R | Macro-F1 |
|---|---|---|---|---|---|---|
| TF-IDF + LogReg (class_weight) | 0,460 | 0,470 | 0,455 | 0,444 | 0,455 | 0,446 |
| Baseline clase mayoritaria | no disponible | 0,498 | 0,333 | 0,166 | 0,333 | 0,222 |

El *validation gate* registra para la versión candidata accuracy 0,4696, balanced accuracy 0,4546, precision 0,4435, recall 0,4546 y F1 0,4459. La versión en producción anterior tenía accuracy 0,4332, balanced accuracy 0,4387, precision 0,4226, recall 0,4387 y F1 0,4207. La mejora de F1 es de +0,025.

## Requisitos de hardware

- VRAM: 0 GB; el modelo se ejecuta solo en CPU.
- RAM estimada: menos de 50 MB según el autor.
- GPU: no requiere GPU; funciona en cualquier máquina capaz de ejecutar scikit-learn y joblib.
- Despliegue: carga directa con joblib y `hf_hub_download`; no aplica a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la información proporcionada; dado el tamaño del artefacto (repo de 0,1 GB) y la naturaleza del pipeline, el coste por inferencia es bajo, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Macro-F1 | Licencia | Hardware |
|---|---|---|---|---|---|
| Tralala-Trilili | TF-IDF + regresión logística | no disponible | 0,446 | MIT | CPU, < 50 MB RAM |
| SVM + SMOTE (evaluado por el autor) | Clasificador SVM clásico | no disponible | no disponible (descartado por coste/calidad equivalente) | no disponible | CPU |
| IndoBERT ajustado (evaluado por el autor) | Transformer BERT para indonesio | no disponible | no disponible (descartado por coste) | no disponible | GPU recomendada si se despliega el modelo completo |

No se dispone de comparativas numéricas detalladas frente a otros modelos de clasificación lírica en indonesio más allá del benchmark interno de siete métodos mencionado por el autor.

## Limitaciones y advertencias

- La señal de popularidad contenida en la letra es moderada: artistas, promoción, arreglos y tendencias en redes sociales tienen un peso importante y el modelo no los captura.
- La accuracy (0,470) es inferior al baseline de clase mayoritaria (0,498), aunque el macro-F1 (0,446 frente a 0,222) sí mejora claramente; las métricas por clase deben interpretarse con cautela.
- Sesgo de supervivencia: los datos solo incluyen canciones que entraron en la lista diaria de Spotify Indonesia, por lo que el modelo no ha visto canciones que nunca llegaron a listas.
- El rendimiento empeora para artistas ausentes en los datos de entrenamiento.
- Entrenado solo en indonesio y sobre letras; no debe usarse en otros idiomas ni dominios.
- Licencia MIT: permite uso comercial y modificación, pero debe conservarse el aviso de copyright y la atribución.
- El autor pide explícitamente usar las salidas como indicación, no como certeza.
- La dependencia del pipeline diario de reentrenamiento significa que el artefacto publicado puede cambiar con el tiempo; conviene fijar una revisión concreta en producción.

## Enlaces

- Hugging Face: https://huggingface.co/omayib/tralala-trilili
- Fuente de datos de popularidad (kworb.net, Spotify Indonesia): https://kworb.net/spotify/country/id_daily_totals.html
- Fuente de letras (LRCLIB): https://lrclib.net
- Artículo de referencia: Lubis, Q. L. A. & Huda, A. A. (2025). Implementation of SVM Algorithm to Predict Song Popularity based on Sentiment Analysis of Lyrics. JAIC, 9(2), 265–272. http://jurnal.polibatam.ac.id/index.php/JAIC
- Repositorio de código: no disponible en la información proporcionada (se cita el commit `5d100fabd04bc038d8f079528b17a94525791e72`).

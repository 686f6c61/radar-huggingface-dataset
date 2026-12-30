# shehrozeali/spotify-tracks-dataset-analysis

## Resumen
Este repositorio de Hugging Face, identificado como `shehrozeali/spotify-tracks-dataset-analysis`, no contiene un modelo de lenguaje ni pesos de red neuronal: es un proyecto de analisis de datos que implementa un dashboard interactivo en Streamlit para descubrir patrones musicales mediante el algoritmo de clustering DBSCAN sobre el Spotify Tracks Dataset. Lo desarrolla el usuario shehrozeali y se publica con fecha de creacion y actualizacion del 30 de diciembre de 2026.

El proyecto aborda un problema de agrupamiento no supervisado en datos de audio: a partir de ocho caracteristicas continuas (danceability, energy, loudness, speechiness, acousticness, instrumentalness, valence y tempo) extraidas de aproximadamente 114.000 pistas, DBSCAN identifica clusters de forma arbitraria sin necesidad de fijar el numero de grupos y marca las pistas atipicas como ruido (etiqueta -1). Incluye normalizacion con StandardScaler, proyecciones PCA 2D, graficos radar de perfil acustico, exploracion de outliers y una guia empirica del parametro epsilon mediante una curva de codos k-NN.

Su relevancia es limitada en el contexto de modelos de IA generativa: no es un modelo entrenado, no tiene parametros, no ofrece inferencia de texto ni de audio, y el repositorio ocupa 0,0 GB. Resulta util como material docente o de analisis exploratorio de datos musicales, no como modelo desplegable en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica; proyecto de analisis de datos con DBSCAN y Streamlit, no es un modelo neuronal |
| Parametros totales | No disponible (no es un modelo con pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio contiene codigo y un CSV; tamano 0,0 GB) |

## Arquitectura y entrenamiento
No existe entrenamiento de red neuronal. El flujo metodologico del proyecto consta de: deduplicacion e higiene de datos (eliminacion de registros nulos y de 24.259 filas duplicadas por `track_id`), seleccion estricta de ocho metricas de audio continuas excluyendo nombres de pista, artistas, identificadores y generos, estandarizacion con `StandardScaler` (media 0, desviacion 1) para evitar que variables de mayor magnitud como tempo (50-220 BPM) o loudness (-60 a 0 dB) dominen a las acotadas en 0,0-1,0, y clustering DBSCAN con vecindades euclideas por pares.

DBSCAN clasifica los puntos en nucleo (al menos `min_samples` vecinos dentro de epsilon), borde (asignados a clusters alcanzables) y ruido (etiqueta -1). La aplicacion permite ajustar en tiempo real epsilon y `min_samples`, y muestra una curva de distancia k-NN (codo) para elegir epsilon de forma empirica.

## Capacidades
- Descubrimiento de clusters de forma arbitraria en espacio de ocho dimensiones sin especificar el numero de grupos.
- Deteccion automatica de anomalias y pistas atipicas mediante la etiqueta de ruido -1.
- Normalizacion y preprocesamiento de caracteristicas de audio con StandardScaler.
- Reduccion de dimensionalidad con PCA a dos componentes, con varianza explicada y metadatos al pasar el cursor.
- Perfilado acustico de clusters mediante graficos radar y mapas de calor.
- Ajuste dinamico de hiperparametros epsilon y min_samples con guia de codo k-NN.
- Exploracion de catalogo de pistas y analisis de distribuciones de caracteristicas en outliers.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso
- Analisis exploratorio de catalogos musicales: agrupar 114.000 pistas por similitud acustica y observar cuantos clusters emergen sin fijar k, util para entender la estructura del catalogo antes de disenar sistemas de recomendacion.
- Deteccion de pistas atipicas o de nicho: el analisis de ruido identifica temas de spoken word, vanguardia o tempo extremo que quedan fuera de los grupos densos, utiles para curaduria editorial y deteccion de fraude en streams.
- Segmentacion para playlists automaticas: los perfiles acusticos por cluster (graficos radar) sirven para definir reglas de generacion de playlists tematicas mas coherentes que el genero declarado.
- Docencia y formacion en machine learning no supervisado: el dashboard expone paso a paso preprocesamiento, escalado, eleccion de epsilon y resultados, ideal como material practico de DBSCAN frente a K-Means.
- Validacion de pipelines de datos: la fase de deduplicacion y normalizacion permite auditar la calidad del Spotify Tracks Dataset antes de reutilizarlo en otros modelos.
- Investigacion sobre sesgo de genero o de popularidad: al excluir generos y mantener las metricas de audio, se puede estudiar si los clusters reflejan patrones acusticos objetivos frente a etiquetas subjetivas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- No requiere GPU: el entrenamiento de DBSCAN sobre unas 90.000 filas en ocho dimensiones se ejecuta en CPU en cuestiones de segundos o minutos, segun los parametros.
- Memoria RAM estimada: por debajo de 2-4 GB para cargar el CSV y el dashboard en Streamlit; el calculo de vecindades por pares puede elevar el pico de memoria.
- Cualquier portatil moderno con Python 3.9 o superior es suficiente; no hay modelos que cargar en VRAM.
- Despliegue local con `streamlit run app.py` (URL por defecto `http://localhost:8501`); no hay soporte de vLLM, llama.cpp, Ollama ni TGI, porque no es un modelo de inferencia.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Caracteristica | Este repositorio | K-Means sobre datos de audio | Modelos de embeddings musicales (p. ej. CLAP) |
|---|---|---|---|
| Tipo | Pipeline de clustering con dashboard | Algoritmo de particion | Modelo neuronal de audio-texto |
| Parametros | No aplica | No aplica | Cientos de millones (orientativo, no verificado) |
| Numero de clusters | Automatico, detecta ruido | Requiere k predefinido | Requiere definicion posterior |
| Licencia | No disponible | No aplica | Segun repositorio no disponible |
| Despliegue | CPU, Streamlit | CPU | GPU recomendada |

La comparativa con modelos de IA generativa no disponible: el proyecto no pertenece a esa categoria.

## Limitaciones y advertencias
- No es un modelo de IA entrenado: no se puede cargar con transformers, llama.cpp ni ninguna libreria de inferencia.
- El repositorio figura con 0,0 GB, lo que sugiere que no incluye el CSV de 114.000 pistas ni el resto del codigo en la version publicada; la recreacion dependeria de obtener el dataset por otra via.
- Licencia no disponible: antes de cualquier uso, incluso academico, conviene contactar con el autor para confirmar condiciones.
- DBSCAN es sensible a epsilon y `min_samples`, y en alta dimension los clusters pueden quedar dominados por ruido; el proyecto propone la curva de codo como guia, pero no aporta evaluacion cuantitativa de calidad de clusters (silhouette, Davies-Bouldin u otras).
- Las ocho metricas de audio son estimaciones algorimicas del propio Spotify, no medidas fisicas, y pueden contener sesgos de catalogo y de genero musical.
- No hay informacion sobre idiomas, sesgos demograficos, alucinacion ni latencia porque el objeto no genera texto.
- La unica referencia externa hallada en la busqueda web (un articulo sobre generacion de capitulos de YouTube) no guarda relacion con este repositorio.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/shehrozeali/spotify-tracks-dataset-analysis
- Resultado de busqueda web (sin relacion aparente): https://editbuddy.app/blog/how-to-auto-generate-youtube-chapters

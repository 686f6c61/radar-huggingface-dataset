# rxavier/spica-tagger

## Resumen

Spica tagger es un modelo de regresión tabular publicado por el usuario rxavier en Hugging Face que predice seis atributos de audio de Spotify (valence, energy, danceability, instrumentalness, acousticness y loudness) a partir de descriptores de bajo nivel de AcousticBrainz. No procesa audio en tiempo de inferencia: la entrada son 377 valores de descriptores de bajo nivel y un bloque vectorial de 133 dimensiones (mfcc, gfcc, barkbands, erbbands y melbands), y la salida se obtiene con unas pocas multiplicaciones de matrices.

El modelo se entrenó sobre 702.325 grabaciones (559.703 de entrenamiento, 72.222 de validación y 70.400 de test), con partición 80/10/10 agrupada por artista. Los objetivos son las salidas del modelo de Spotify, emparejadas con grabaciones de MusicBrainz mediante ISRC y coincidencia exacta de artista y título. Las características son descriptores CC0 de AcousticBrainz.

Es relevante porque permite obtener etiquetas de atributos musicales sobre grandes catálogos sin ejecutar modelos de audio pesados: basta con disponer de los descriptores ya calculados. El autor ofrece además una implementación en NumPy que lee directamente `model.safetensors`, pensada para workers que no quieren cargar PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor tabular (multiplicaciones de matrices sobre descriptores y vectores) |
| Parametros totales | 394.502 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de secuencia) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no procesa texto ni audio) |
| Licencia | other (uso en investigación, sin licencia concedida sobre los datos de Spotify subyacentes) |
| Formato de pesos | safetensors; librería pytorch |

## Arquitectura y entrenamiento

La arquitectura es un regresor tabular que combina dos bloques de entrada obligatorios: 377 descriptores de bajo nivel de AcousticBrainz y un bloque vectorial de 133 dimensiones compuesto por mfcc, gfcc, barkbands, erbbands y melbands. La salida son seis valores en el orden `valence, energy, danceability, instrumentalness, acousticness, loudness`, registrado en `config.json:targets`. Los descriptores de bajo nivel usan la misma estandarización robusta (mediana / q84-q16) que la publicación `rxavier/spica-ranker`, y el bloque vectorial usa la misma media y desviación típica de la partición de entrenamiento que ese ranker. El orden de las columnas está en `config.json:feature_columns` y `config.json:vector_columns`, y la estandarización y el escalado de objetivos también están en ese fichero.

El entrenamiento empleó 702.325 grabaciones con partición agrupada por artista 80/10/10. Los objetivos se obtuvieron de las salidas del modelo de Spotify, emparejadas con grabaciones de MusicBrainz por ISRC y, como respaldo, por coincidencia exacta de artista y título para el resto. Se omitieron deliberadamente `liveness`, `tempo` y `speechiness` (test R² ≈ 0,33, 0,24 y 0,65 en un modelo de 9 objetivos): no los usa Spica y transferían mal desde estas características; eliminarlos mejoró los seis objetivos restantes entre +0,005 y +0,013. No se indica en la información disponible si hubo RLHF ni DPO, ni el uso de técnicas de decodificación especulativa o atención lineal.

## Capacidades

- Predicción de seis atributos musicales de Spotify: valence, energy, danceability, instrumentalness, acousticness y loudness.
- Entrada tabular a partir de descriptores de AcousticBrainz; no procesa audio ni texto.
- Inferencia con PyTorch mediante la clase `SpicaTagger.from_pretrained` del paquete `spica_tagger`.
- Inferencia sin PyTorch mediante `numpy_tagger.py`, que lee `model.safetensors` directamente y está pensada para el worker de análisis de Spica.
- Métricas publicadas por objetivo (test): valence MAE 0,097 / R² 0,773 / r 0,879; energy MAE 0,063 / R² 0,889 / r 0,943; danceability MAE 0,055 / R² 0,836 / r 0,914; instrumentalness MAE 0,104 / R² 0,775 / r 0,880; acousticness MAE 0,054 / R² 0,929 / r 0,964; loudness MAE 1,698 / R² 0,780 / r 0,883.
- Soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingües y thinking mode: no disponibles (no aplica a un regresor tabular).

## Casos de uso

- Etiquetado masivo de catálogos musicales: si ya se dispone de los descriptores de AcousticBrainz de cada grabación, el modelo asigna valence, energy y danceability con unas pocas multiplicaciones de matrices, sin cargar un modelo de audio pesado.
- Análisis de playlists y recomendación: combinar las seis salidas como vector de características para ordenar o filtrar pistas; los valores de R² entre 0,773 y 0,929 en test indican una correlación alta con las salidas de Spotify.
- Workers de análisis en producción sin PyTorch: el camino `numpy_tagger.py` lee `model.safetensors` directamente, lo que reduce el peso del entorno de despliegue en el worker de Spica.
- Investigación musicológica sobre grandes colecciones: aplicar los atributos normalizados a corpus con descriptores AcousticBrainz ya calculados para estudiar tendencias de energy o acousticness por década, género o artista.
- Reproducción de rankings internos: al compartir estandarización con `rxavier/spica-ranker`, las salidas sirven para alimentar y comparar rankings en el sistema Spica sin recalcular escalados.
- Filtrado de música instrumental frente a vocal: la salida de instrumentalness (MAE 0,104, R² 0,775) permite construir listas de escucha de estudio o de fondo y separar repertorios en pipelines de catálogo.

## Benchmarks y rendimiento

Resultados del autor en la partición de test (70.400 grabaciones):

| Objetivo | MAE | R² | r |
|---|---:|---:|---:|
| valence | 0,097 | 0,773 | 0,879 |
| energy | 0,063 | 0,889 | 0,943 |
| danceability | 0,055 | 0,836 | 0,914 |
| instrumentalness | 0,104 | 0,775 | 0,880 |
| acousticness | 0,054 | 0,929 | 0,964 |
| loudness | 1,698 | 0,780 | 0,883 |

En el modelo previo de 9 objetivos, los tres atributos descartados obtenían en test R² ≈ 0,33 (`liveness`), 0,24 (`tempo`) y 0,65 (`speechiness`). No se han publicado comparaciones contra otros modelos de etiquetado musical en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; con 394.502 parámetros, los pesos ocupan del orden de kilobytes en float32. La memoria real dominada por la entrada (377 + 133 valores por pista) es despreciable.
- GPU recomendadas: no se requiere GPU; cualquier CPU sirve para inferencia.
- Cabe en GPU de consumo: sí, en cualquier tarjeta consumer o incluso en CPU.
- Opciones de despliegue: PyTorch (clase `SpicaTagger` del paquete `spica_tagger`) o NumPy puro con `numpy_tagger.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un regresor tabular.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor indica que la inferencia se reduce a unas pocas multiplicaciones de matrices.

## Comparativa con modelos similares

No disponible. En la información proporcionada no se identifican modelos comparables de regresión tabular sobre descriptores de AcousticBrainz con los que contrastar parámetros, contexto o licencia. El único modelo referenciado es `rxavier/spica-ranker`, del mismo autor, que comparte estandarización y bloques de características; no se publican sus especificaciones en la información disponible.

## Limitaciones y advertencias

- Licencia restrictiva: los objetivos derivan de datos de Spotify y no están licenciados para redistribución por el autor; el modelo se publica para uso en investigación y no se concede licencia sobre los datos subyvencentes de Spotify. Antes de usarlo en producción hay que revisar las implicaciones.
- Dependencia de la entrada: no procesa audio; requiere los 377 descriptores de bajo nivel y el bloque vectorial de 133 dimensiones de AcousticBrainz. Ambas entradas son obligatorias.
- Atributos no soportados: no predice `liveness`, `tempo` ni `speechiness`; quien necesite esos valores debe usar otro modelo.
- Riesgo de alucinación: no aplica como tal por ser un regresor, pero los errores de predicción existen y están cuantificados (MAE de 0,055 en danceability a 1,698 en loudness, y R² de 0,773 a 0,929).
- Sesgos: los objetivos son salidas del modelo de Spotify, por lo que hereda sus sesgos de etiquetado y su cobertura; el emparejamiento con MusicBrainz por ISRC y artista/título puede introducir errores en el conjunto de entrenamiento.
- Idiomas: no aplica; el modelo no procesa texto ni audio.
- Contexto: no aplica; no es un modelo de secuencia.
- Caveat de producción: el orden de características y la estandarización deben tomarse de `config.json` (`feature_columns`, `vector_columns`, `targets`, `dropped_targets`) para reproducir resultados; no se han publicado datos de latencia ni de throughput en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rxavier/spica-tagger
- Modelo relacionado con las etiquetas de entrenamiento: `rxavier/spica-tags` (referenciado en la model card; sin URL explícita)
- Ranker relacionado con la estandarización: `rxavier/spica-ranker` (referenciado en la model card; sin URL explícita)
- AcousticBrainz (descriptores CC0): sin URL en la información proporcionada

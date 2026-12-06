# rxavier/spica-tagger

## Resumen

Spica tagger es un regresor tabular de muy pequeño tamaño (327.177 parámetros) desarrollado por rxavier que predice nueve atributos de audio de Spotify (valence, energy, danceability, instrumentalness, acousticness, speechiness, liveness, tempo y loudness) a partir de 377 descriptores de bajo nivel procedentes de AcousticBrainz. No procesa audio en tiempo de inferencia: recibe directamente el vector de características y aplica una serie de multiplicaciones matriciales, lo que lo convierte en una pieza extremadamente ligera dentro de un pipeline de análisis musical.

El modelo se entrenó sobre 273.981 grabaciones con una partición agrupada por artista (80/10/10), emparejando las salidas del modelo propio de Spotify con grabaciones de MusicBrainz mediante ISRC. La relevancia práctica es doble: por un lado ofrece una alternativa reproducible y de código abierto para reconstruir etiquetas tipo Spotify sin depender de su API, y por otro demuestra un patrón de despliegue curioso, ya que incluye una implementación en NumPy pura que lee directamente el fichero `model.safetensors` sin necesidad de PyTorch.

Sus métricas son sólidas en la mayoría de objetivos (R² entre 0,66 y 0,91 para siete de las nueve etiquetas), pero el propio autor advierte que `tempo` y `liveness` son débiles (R² ≤ 0,36) y no deberían usarse. La licencia es "other" y no cubre la redistribución de los datos subyacentes de Spotify, por lo que su uso está restringido a investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor tabular (perceptrón multicapa sobre 377 características) |
| Parametros totales | 327.177 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de secuencia) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no procesa texto) |
| Licencia | other (uso de investigación; sin licencia sobre los datos de Spotify subyacentes) |
| Formato de pesos | safetensors (compatible con PyTorch y con la implementación NumPy incluida) |

## Arquitectura y entrenamiento

La arquitectura es un regresor tabular que mapea un vector de 377 características de AcousticBrainz a nueve salidas escalares. El autor no detalla el número exacto de capas ni las dimensiones ocultas, pero el recuento de parámetros (327.177) es coherente con un perceptrón multicapa de dos o tres capas ocultas y una capa de salida de nueve unidades. La estandarización de las características y el escalado de los objetivos están embebidos en `config.json`, junto con el orden de las columnas de características (`feature_columns`), de modo que el usuario solo necesita proporcionar los valores crudos de AcousticBrainz.

El entrenamiento se realizó sobre 273.981 grabaciones con una partición agrupada por artista para evitar fugas de información entre train y test. Las etiquetas objetivo son las salidas del modelo de Spotify, unidas a grabaciones de MusicBrainz mediante ISRC; las características son los descriptores de bajo nivel de AcousticBrainz, publicados bajo CC0. No se menciona en la model card el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un regresor de este tipo. La innovación técnica destacable es la inclusión de `numpy_tagger.py`, una reimplementación del forward pass que lee `model.safetensors` directamente y permite desplegar el modelo sin cargar torch en memoria.

## Capacidades

- Predicción de nueve atributos de audio: valence, energy, danceability, instrumentalness, acousticness, speechiness, liveness, tempo y loudness.
- Inferencia puramente tabular: no requiere audio, solo el vector de 377 descriptores de AcousticBrainz.
- Implementación dual: PyTorch (`SpicaTagger`) y NumPy pura (`numpy_tagger.SpicaTagger`).
- Normalización y escalado de objetivos integrados en `config.json`, sin preprocesado adicional por parte del usuario.
- Procesamiento por lotes: el método `score` acepta una lista de diccionarios con la clave `features`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Enriquecimiento de catálogos musicales: dado un conjunto de grabaciones con descriptores de AcousticBrainz ya calculados, el modelo genera etiquetas de valence, energy y danceability para sistemas de recomendación sin depender de la API de Spotify.
- Filtrado y segmentación de playlists: usar `energy`, `acousticness` e `instrumentalness` para clasificar automáticamente temas en listas de estudio, relax o fiesta, aprovechando que el modelo no necesita volver a procesar el audio.
- Análisis musicológico a escala: calcular correlaciones entre atributos perceptuales (valence, speechiness) y metadatos de MusicBrainz en corpus de cientos de miles de grabaciones, con la ventaja de que el modelo cabe en cualquier entorno.
- Despliegue en workers ligeros: gracias a la ruta NumPy, integrar el tagger en un servicio de análisis que no quiera arrastrar las dependencias de PyTorch, reduciendo el tamaño de la imagen de contenedor.
- Investigación sobre sesgos en modelos de Spotify: comparar las predicciones del regresor con las salidas originales para estudiar cómo se comportan las etiquetas propietarias en subconjuntos de artistas o géneros concretos.
- Prototipado rápido de pipelines MIR: usar el modelo como baseline barato antes de invertir en modelos de audio de mayor tamaño, ya que la inferencia es prácticamente instantánea.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test (partición agrupada por artista):

| Objetivo | MAE | R² | r |
|---|---:|---:|---:|
| valence | 0,103 | 0,746 | 0,864 |
| energy | 0,065 | 0,887 | 0,942 |
| danceability | 0,057 | 0,822 | 0,907 |
| instrumentalness | 0,121 | 0,713 | 0,844 |
| acousticness | 0,065 | 0,912 | 0,955 |
| speechiness | 0,026 | 0,661 | 0,813 |
| liveness | 0,099 | 0,358 | 0,599 |
| tempo | 17,596 | 0,233 | 0,483 |
| loudness | 1,677 | 0,798 | 0,893 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: prácticamente nula; el modelo ocupa unos pocos megabytes en memoria (327.177 parámetros en float32 ≈ 1,3 MB).
- GPU recomendadas: ninguna en particular; funciona igual de bien en CPU.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: PyTorch estándar o la implementación NumPy incluida en el repositorio (sin torch).
- Latencia y throughput: no disponibles de forma explícita, pero al tratarse de un perceptrón multicapa sobre 377 entradas, la inferencia por muestra es del orden de microsegundos en CPU y el procesamiento por lotes escala de forma lineal.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spica tagger | Regresor tabular | 327.177 | No aplica | other (investigación) | Hugging Face |
| Modelos MIR de audio (p. ej. basados en CNN sobre espectrogramas) | Redes convolucionales | Millones | No aplica | Varía | Varía |
| APIs propietarias de etiquetado musical (Spotify, AcousticBrainz) | Servicios cerrados | No disponible | No aplica | Propietaria | API |

No se dispone de información sobre modelos comparables directos en la documentación proporcionada.

## Limitaciones y advertencias

- `tempo` y `liveness` presentan un rendimiento débil (R² de 0,233 y 0,358 respectivamente); el propio autor recomienda no utilizarlos.
- Las etiquetas objetivo son salidas del modelo de Spotify, no anotaciones humanas, por lo que el regresor hereda los sesgos y errores de ese modelo propietario.
- La licencia es "other" y no otorga derechos sobre los datos de Spotify subyacentes; el modelo se publica únicamente para investigación.
- Requiere que el usuario disponga previamente del vector de 377 características de AcousticBrainz; el modelo no procesa audio en bruto.
- No hay información sobre sesgos demográficos o geográficos, pero al entrenarse sobre un corpus emparejado por ISRC con MusicBrainz, la cobertura puede estar sesgada hacia géneros y regiones sobrerrepresentadas en esa base de datos.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí de predicciones poco fiables fuera de la distribución de entrenamiento.
- No soporta texto, audio, visión ni interacción conversacional; es una herramienta de regresión puntual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rxavier/spica-tagger
- AcousticBrainz (características CC0): https://acousticbrainz.org/
- MusicBrainz (emparejamiento por ISRC): https://musicbrainz.org/

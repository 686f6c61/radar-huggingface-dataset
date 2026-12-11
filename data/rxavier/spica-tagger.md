# rxavier/spica-tagger

## Resumen

Spica tagger es un modelo de regresión tabular desarrollado por rxavier que predice nueve atributos de audio de Spotify (valence, energy, danceability, instrumentalness, acousticness, speechiness, liveness, tempo y loudness) a partir de descriptores de bajo nivel de AcousticBrainz. No procesa audio en inferencia: recibe dos bloques de características ya extraídas (377 descriptores escalares y un bloque vectorial de 133 dimensiones con mfcc, gfcc, barkbands, erbbands y melbands) y aplica una serie de multiplicaciones matriciales. Con solo 395.273 parámetros, es un modelo extremadamente ligero pensado para integrarse en pipelines de análisis musical sin dependencias pesadas.

El modelo se entrenó sobre 273.981 grabaciones con una partición 80/10/10 agrupada por artista, lo que evita fugas de información entre conjuntos. Los objetivos son las propias salidas del modelo de Spotify, unidas a grabaciones de MusicBrainz mediante ISRC, mientras que las características provienen de los descriptores CC0 de AcousticBrainz. La inclusión del bloque vectorial mejora métricas concretas respecto al bloque escalar solo, como instrumentalness (R² 0,713 a 0,744) y acousticness (0,912 a 0,923).

Su relevancia actual reside en que ofrece una alternativa reproducible y ligera para etiquetado musical automático, con una implementación en NumPy que evita cargar PyTorch en el worker de análisis. Es un componente de infraestructura más que un modelo generativo: una pieza tabular de bajo coste computacional para enriquecer catálogos musicales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresor tabular (multi-salida, capas densas sobre características estandarizadas) |
| Parametros totales | 395.273 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular: 377 + 133 valores) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no procesa texto) |
| Licencia | other (investigación; sin licencia sobre los datos de Spotify subyacentes) |
| Formato de pesos | safetensors (con implementación alternativa en NumPy) |

## Arquitectura y entrenamiento

El modelo es un regresor tabular multi-salida que toma dos bloques de entrada obligatorios: 377 descriptores de bajo nivel de AcousticBrainz y un bloque vectorial de 133 dimensiones (mfcc, gfcc, barkbands, erbbands, melbands). La estandarización de características y el escalado de objetivos están almacenados en `config.json`, junto con el orden de columnas (`feature_columns` y `vector_columns`), de modo que el usuario solo necesita proporcionar los valores crudos de AcousticBrainz. La inferencia consiste en unas pocas multiplicaciones matriciales, sin procesamiento de audio.

El entrenamiento utilizó 273.981 grabaciones con una partición 80/10/10 agrupada por artista para evitar fugas. Los objetivos son las salidas del modelo de Spotify, unidas a MusicBrainz por ISRC; las características son descriptores CC0 de AcousticBrainz. El autor documenta que el bloque vectorial mejora instrumentalness y acousticness sobre las mismas filas de validación, y advierte que tempo y liveness siguen siendo débiles (R² ≤ 0,36). No se mencionan técnicas de RLHF, DPO ni decodificación especulativa, ya que no es un modelo generativo.

## Capacidades

- Predicción de nueve atributos de audio: valence, energy, danceability, instrumentalness, acousticness, speechiness, liveness, tempo y loudness.
- Entrada exclusivamente tabular: requiere los 377 descriptores de bajo nivel y el bloque vectorial de 133 dimensiones; ambos bloques son obligatorios.
- Implementación en PyTorch (`SpicaTagger`) y en NumPy puro (`numpy_tagger.py`), que lee `model.safetensors` directamente sin depender de torch.
- Estandarización y escalado de objetivos incluidos en `config.json`, por lo que acepta valores crudos de AcousticBrainz.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No procesa audio, imagen ni texto en inferencia.

## Casos de uso

- Enriquecimiento de catálogos musicales: dado un pipeline que ya extrae descriptores de AcousticBrainz, el modelo añade etiquetas tipo Spotify (valence, energy, danceability) a cada pista con un coste de cómputo mínimo.
- Sistemas de recomendación musical: las nueve salidas pueden alimentar un ranker o un filtro de similitud entre pistas sin necesidad de llamar a APIs externas de atributos de audio.
- Generación de playlists por estado de ánimo: valence y energy permiten clasificar pistas en cuadrantes emocionales para listas automáticas.
- Moderación y filtrado de contenido: speechiness e instrumentalness ayudan a distinguir pistas vocales de instrumentales en flujos de catalogación.
- Análisis por lotes en workers ligeros: la ruta NumPy evita cargar PyTorch, lo que permite desplegar el tagger en contenedores pequeños o funciones serverless.
- Investigación en music information retrieval: sirve como línea base reproducible para comparar modelos de predicción de atributos de audio, con partición agrupada por artista ya definida.
- Deduplicación y control de calidad de metadatos: loudness y acousticness permiten detectar inconsistencias entre la ficha de una pista y sus características acústicas reales.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de validación (partición agrupada por artista):

| Objetivo | MAE | R² | r |
|---|---:|---:|---:|
| valence | 0,102 | 0,751 | 0,867 |
| energy | 0,065 | 0,887 | 0,942 |
| danceability | 0,058 | 0,820 | 0,906 |
| instrumentalness | 0,112 | 0,744 | 0,863 |
| acousticness | 0,060 | 0,923 | 0,961 |
| speechiness | 0,026 | 0,655 | 0,810 |
| liveness | 0,099 | 0,353 | 0,595 |
| tempo | 17,774 | 0,226 | 0,476 |
| loudness | 1,677 | 0,799 | 0,894 |

El autor indica que tempo y liveness son débiles (R² ≤ 0,36) y no deberían usarse. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: prácticamente nula; el modelo tiene 395.273 parámetros (del orden de 1,6 MB en fp32) y cabe en cualquier GPU, CPU o incluso en memoria de un contenedor mínimo.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. Una GPU solo aportaría ventaja en lotes muy grandes.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU, y también funciona en CPU sin problema.
- Opciones de despliegue: PyTorch (`SpicaTagger.from_pretrained`) o NumPy puro (`numpy_tagger.py`), que evita la dependencia de torch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo tabular.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, la inferencia es de microsegundos a milisegundos por muestra en CPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, existirían otros regresores tabulares entrenados sobre descriptores de AcousticBrainz o sobre embeddings de audio (por ejemplo, modelos de predicción de atributos de Spotify), pero no se han publicado datos comparativos en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| spica-tagger | 395.273 | no aplica (tabular) | other (investigación) | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los objetivos son salidas del modelo propietario de Spotify, no etiquetas humanas; el modelo aprende a imitar ese modelo, con sus sesgos y errores incorporados.
- tempo y liveness tienen un rendimiento bajo (R² 0,226 y 0,353 respectivamente) y el autor recomienda explícitamente no usarlos.
- Requiere ambos bloques de entrada (377 descriptores y 133 dimensiones vectoriales); no acepta audio crudo ni solo uno de los bloques.
- Depende de la disponibilidad y el formato de AcousticBrainz; cambios en la extracción de descriptores pueden degradar las predicciones.
- Licencia "other": no se concede licencia sobre los datos de Spotify subyacentes y el modelo se publica para uso en investigación. El uso comercial requiere revisión legal propia.
- No hay información sobre sesgos demográficos o culturales del modelo; al entrenarse sobre un catálogo de Spotify y MusicBrainz, puede estar sesgado hacia la música presente en esas bases de datos.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de predicciones erróneas en pistas atípicas o con descriptores fuera de distribución.
- El repositorio es de tamaño 0,0 GB y tiene muy pocas descargas (28) y ningún "like"; la validación comunitaria es mínima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rxavier/spica-tagger
- AcousticBrainz (descriptores de entrada): https://acousticbrainz.org/
- MusicBrainz (fuente de grabaciones e ISRC): https://musicbrainz.org/
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios de código o demos adicionales.

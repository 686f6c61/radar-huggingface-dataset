# twmht/tw-lid-cmn-nan-hak

## Resumen

`twmht/tw-lid-cmn-nan-hak` es un adaptador LoRA de identificación de idioma (language identification, LID) sobre el modelo base `FireRedTeam/FireRedLID`, publicado por el usuario twmht. Su tarea es clasificar audio de habla en tres variedades lingüísticas: chino mandarín (`zh`), min del sur o hokkien taiwanés (`nan`) y hakka (`hak`). El pipeline declarado en Hugging Face es `audio-classification` y la librería de carga es SpeechBrain.

El modelo se distribuye como un repositorio pequeño (0,1 GB) con pesos adaptadores LoRA, lo que permite reutilizar el backbone de FireRedLID y ajustarlo a la discriminación fina entre estas tres lenguas, que comparten espacio geográfico y cierta proximidad tipológica en Taiwán y el sureste de China. Es relevante para desarrolladores que construyen sistemas de enrutado de ASR multilingüe o pipelines de transcripción que deben decidir primero en qué variedad está hablando el usuario.

No se dispone de información pública sobre arquitectura interna del adaptador, datos de entrenamiento, hiperparámetros de entrenamiento ni resultados de evaluación en la información proporcionada. El acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre el modelo base FireRedTeam/FireRedLID (arquitectura del backbone no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zh (mandarín), nan (min del sur / hokkien), hak (hakka) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio de 0,1 GB, librería SpeechBrain) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) montado sobre `FireRedTeam/FireRedLID`, un sistema de identificación de idioma desarrollado por FireRedTeam. La técnica LoRA congela los pesos del modelo base e introduce matrices de bajo rango entrenables en determinadas capas, lo que reduce drásticamente el número de parámetros a entrenar y el tamaño del artefacto resultante (0,1 GB en el repositorio). La librería declarada es SpeechBrain, lo que indica que la carga y la inferencia se realizan mediante las utilidades de SpeechBrain para modelos de audio.

No se ha publicado en la información disponible el número de tokens o horas de audio empleadas en el entrenamiento, la composición del dataset, si hubo aumento de datos, ni los hiperparámetros del LoRA (rango, alpha, capas objetivo). Tampoco se especifica si el adaptador se entrenó solo con datos de las tres variedades o con datos adicionales de otras lenguas para evitar falsos positivos. No hay información sobre innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación de audio de habla en tres clases: `zh`, `nan` y `hak`.
- Identificación de idioma a nivel de utterance (etiqueta única por clip), según el pipeline `audio-classification`.
- Reutilización del backbone FireRedLID mediante LoRA, lo que permite cargar el adaptador sobre el modelo base sin duplicar los pesos completos.
- Integración con SpeechBrain para carga, preprocesado de audio y ejecución de inferencia.
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de pensamiento.
- Capacidades multilingües limitadas a las tres variedades declaradas (`zh`, `nan`, `hak`); no hay información sobre detección de otras lenguas.

## Casos de uso

- Enrutado previo a ASR multilingüe: el modelo clasifica un clip entrante en `zh`, `nan` o `hak` y el sistema despacha el audio al modelo de reconocimiento de habla específico de esa variedad, evitando que un ASR único degrade la transcripción en hokkien o hakka.
- Transcripción de archivos de archivo o radio en Taiwán: en pipelines de digitalización de contenido audiovisual donde conviven mandarín, hokkien taiwanés y hakka, el LID permite segmentar y etiquetar automáticamente cada intervención antes de transcribir.
- Moderación y análisis de contenido en plataformas: clasificar el idioma de clips subidos por usuarios para aplicar políticas de contenido o dirigir la moderación humana al equipo lingüístico correspondiente.
- Segmentación de corpus para investigación lingüística: filtrar grabaciones de campo y separar automáticamente las muestras de `nan` y `hak` de las de mandarín antes de construir datasets anotados.
- Sistemas de atención al ciudadano con detección de variedad: en servicios públicos de Taiwán, detectar si el usuario habla hokkien o hakka para activar mensajes o agentes en la variedad correcta.
- Control de calidad de datasets de ASR: verificar que las etiquetas de idioma de un corpus coinciden con el audio real, detectando muestras mal etiquetadas antes de entrenar modelos posteriores.
- Filtrado en pipelines de minería de datos de audio: descartar clips que no pertenecen a las tres variedades objetivo en procesos de recolección masiva de habla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,1 GB, pero la inferencia requiere cargar el backbone `FireRedTeam/FireRedLID` completo, cuyo tamaño no se especifica en la información proporcionada.
- GPU recomendadas: no disponible. Al tratarse de un modelo de clasificación de audio de tamaño reducido, es previsible que funcione en GPU consumer, pero no hay datos confirmados.
- Cabe en GPU consumer: no confirmado; no hay información sobre requisitos mínimos.
- Opciones de despliegue: SpeechBrain (librería declarada). No hay información sobre soporte en vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo de audio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de este adaptador, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa de la categoría:

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| twmht/tw-lid-cmn-nan-hak | LoRA sobre FireRedLID | zh, nan, hak | no disponible | Gated en Hugging Face |
| FireRedTeam/FireRedLID | Modelo base LID | no disponible en la información | no disponible | Público en Hugging Face |
| Otros sistemas LID (p. ej. VoxLingua, SpeechBrain LID) | Modelos LID generales | decenas de idiomas | variable | Públicos |

La comparativa con modelos concretos de la misma categoría (LID para variedades siníticas) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del modelo base `FireRedTeam/FireRedLID` y del adaptador antes de desplegar en producción.
- Sin métricas publicadas: no hay datos de precisión, F1 ni matriz de confusión, por lo que no se puede evaluar la fiabilidad de la clasificación entre `zh`, `nan` y `hak`, variedades con solapamiento léxico y fonético.
- Riesgo de confusión entre variedades: el hokkien taiwanés y el hakka comparten préstamos del mandarín y fenómenos de code-switching frecuentes en hablantes reales; sin datos de evaluación no se puede estimar la tasa de error en audio espontáneo.
- Dominio de entrenamiento desconocido: no se especifica si el adaptador se entrenó con audio limpio de laboratorio o con audio real, lo que afecta a su robustez ante ruido, música o canales telefónicos.
- Sin información sobre detección de fuera de dominio: no se sabe cómo se comporta el modelo ante lenguas distintas de las tres declaradas.
- Artefacto de 0,1 GB: es un adaptador LoRA, no un modelo autónomo; requiere descargar y cargar el backbone FireRedLID, con los requisitos de hardware y licencia asociados.
- Sin soporte documentado de cuantización ni de despliegue en servidores de inferencia estándar de texto.

## Enlaces

- Hugging Face: https://huggingface.co/twmht/tw-lid-cmn-nan-hak
- Modelo base: https://huggingface.co/FireRedTeam/FireRedLID
- Librería SpeechBrain: https://speechbrain.github.io/

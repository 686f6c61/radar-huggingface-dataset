# RandomArx/antielite-matched_mmbert-base

## Resumen

RandomArx/antielite-matched_mmbert-base es un clasificador de texto especializado en la deteccion de anti-elitismo, una dimension concreta del discurso populista. Lo desarrolla el usuario RandomArx y se distribuye como un repositorio de transformers que contiene multiples modelos fine-tuneados a partir de jhu-clsp/mmBERT-base, un encoder multilingue de la familia ModernBERT desarrollado por el JHU CLSP. El modelo resuelve una tarea de clasificacion binaria: etiqueta 1 indica anti-elitismo y etiqueta 0 su ausencia.

La particularidad metodologica del modelo es el entrenamiento con presupuesto equilibrado (matched-budget): cada conjunto de entrenamiento, tanto el multilingue con 25 idiomas como cada uno de los conjuntos por idioma, contiene exactamente el mismo numero de publicaciones positivas y negativas, tomando el mayor presupuesto que cada idioma puede aportar. El entrenamiento y la parada temprana usan solo las muestras equilibradas, mientras que la evaluacion se realiza sobre el conjunto de test completo, lo que permite comparar el rendimiento entre idiomas bajo condiciones controladas.

El repositorio no es un unico modelo, sino una coleccion de ejecuciones: cada subcarpeta sigue el patron `<conjunto_de_entrenamiento>_s<semilla>/`, donde el conjunto puede ser `all` (los 25 idiomas) o un idioma concreto (por ejemplo `english`), y la semilla va de 42 a 46. Cada subcarpeta incluye su propio README con la tasa de aprendizaje y los detalles de la ejecucion. Es un recurso orientado a investigacion en ciencias sociales computacionales y analisis de discurso politico, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mmBERT-base, familia ModernBERT) con cabeza de clasificacion de secuencias |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 25 idiomas en el conjunto multilingue `all`; lista concreta no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato estandar de transformers; no confirmado explicitamente) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base, un encoder transformer de la familia ModernBERT orientado a tareas multilingues. Sobre esa base se anade una cabeza de clasificacion de secuencias (`AutoModelForSequenceClassification`) para una tarea binaria de deteccion de anti-elitismo. El entrenamiento se documenta en el cuaderno `07_matched_budget_antielite.ipynb`, que no se incluye en la informacion disponible.

La innovacion metodologica principal es el muestreo con presupuesto equilibrado. Para cada conjunto de entrenamiento (cada uno de los 25 idiomas y el conjunto agregado `all`) se selecciona exactamente el mismo numero de ejemplos positivos y negativos, limitado por el mayor presupuesto que ese idioma puede aportar. El entrenamiento y la parada temprana se realizan solo sobre esas muestras equilibradas, mientras que el test se evalua sobre el conjunto de test completo sin submuestrear. Se generan cinco semillas (42 a 46) por conjunto de entrenamiento para permitir estimar la variabilidad entre ejecuciones. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del corpus, el uso de RLHF/DPO ni hiperparametros concretos mas alla de lo indicado.

## Capacidades

- Clasificacion binaria de texto para la dimension de anti-elitismo del discurso populista (etiqueta 1 = antielite).
- Procesamiento multilingue: el conjunto `all` cubre 25 idiomas, y existen ejecuciones especificas por idioma.
- Clasificacion de publicaciones cortas o mensajes (el nombre "posts" en la model card sugiere contenido de redes sociales o foros).
- Inferencia por subcarpeta: cada ejecucion (conjunto + semilla) se carga de forma independiente mediante el parametro `subfolder`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni modo thinking; es exclusivamente un clasificador.
- No se documenta soporte de agentes ni razonamiento multi-paso.

## Casos de uso

- Monitorizacion de discurso politico en redes sociales: clasificar publicaciones en 25 idiomas para cuantificar la presencia de retorica anti-elite en campanas electorales, usando la ejecucion `all_s42` como clasificador multilingue.
- Analisis comparado entre paises: emplear las ejecuciones por idioma para medir la prevalencia de anti-elitismo en cada comunidad linguistica con un modelo entrenado especificamente en ese idioma.
- Estudios de robustez metodologica: comparar las cinco semillas (42 a 46) de una misma configuracion para estimar la varianza del clasificador y reportar intervalos de confianza en publicaciones academicas.
- Filtrado y anotacion asistida de corpus: preetiquetar grandes volumenes de texto para revision humana posterior en proyectos de ciencias sociales computacionales, reduciendo el coste de anotacion manual.
- Analisis de discurso en foros y plataformas: detectar mensajes con carga anti-elite para moderacion o para estudios de polarizacion, dado que el modelo se entrena sobre publicaciones.
- Investigacion sobre populismo multidimensional: combinar este clasificador de anti-elitismo con otros clasificadores de dimensiones populistas (por ejemplo, anti-inmigracion o pueblo soberano) para construir un perfil completo del discurso.
- Docencia y replicacion: usar el repositorio como ejemplo reproducible de entrenamiento con presupuesto equilibrado y multiples semillas en cursos de NLP aplicado a ciencias sociales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; al tratarse de un encoder base (familia mmBERT-base) es previsible que quepa en GPU de consumo, pero no se confirma el tamano exacto.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por la categoria del modelo base, una GPU de consumo media o alta seria suficiente en la practica, pero esto no esta verificado en la documentacion.
- Cabe en GPU de consumo: probablemente si, sin datos confirmados.
- Opciones de despliegue: transformers (`AutoModelForSequenceClassification` y `AutoTokenizer` con `subfolder`); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RandomArx/antielite-matched_mmbert-base | no disponible | no disponible | Clasificacion de anti-elitismo (25 idiomas) | no disponible | Hugging Face |
| jhu-clsp/mmBERT-base (modelo base) | no disponible | no disponible | Encoder multilingue de proposito general | no disponible | Hugging Face |
| Clasificadores de populismo especializados | no disponible | no disponible | Clasificacion de discurso populista | no disponible | no disponible |

No se dispone de informacion suficiente para comparar rendimiento numerico con alternativas de la misma categoria.

## Limitaciones y advertencias

- El modelo detecta una unica dimension del populismo (anti-elitismo); no cubre otras dimensiones como anti-inmigracion, pueblo soberano o desintermediacion.
- El entrenamiento con presupuesto equilibrado altera la distribucion natural de las clases; el rendimiento en produccion sobre datos sin equilibrar puede diferir del reportado en test.
- No se documentan sesgos conocidos, pero al entrenarse sobre publicaciones politicas multilingues es esperable que herede sesgos de dominio, plataforma e idioma del corpus original.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos positivos y negativos en la clasificacion, especialmente en textos ironicos, sarcasticos o con retorica ambigua.
- La licencia no esta disponible, por lo que no puede confirmarse el uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- La lista concreta de los 25 idiomas no esta disponible, lo que limita la planificacion de coberturas linguisticas.
- El repositorio contiene multiples subcarpetas; es necesario seleccionar explicitamente la ejecucion (`subfolder`) y no existe un modelo por defecto documentado.
- El modelo se creo y actualizo en diciembre de 2026 segun los metadatos, con cero descargas y cero likes, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RandomArx/antielite-matched_mmbert-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Cuaderno de entrenamiento `07_matched_budget_antielite.ipynb`: no disponible como enlace en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles

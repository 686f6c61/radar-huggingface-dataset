# rishanthrajendhran/ideadet-logreg-1m-outline

## Resumen

IdeaLens-LogisticClassifier (identificador en Hugging Face: `rishanthrajendhran/ideadet-logreg-1m-outline`) es un detector de procedencia de ideas, no de autoría textual. En lugar de determinar si las palabras de un documento las escribió una persona o una IA, evalúa de quién son las ideas que contiene: un documento cuyas ideas provienen de una persona se clasifica como humano aunque gran parte de su prosa haya sido redactada por un modelo generativo. Lo desarrolla Rishanth Rajendhran y un equipo de la Universidad de Massachusetts Amherst, y se publica junto al detector principal IdeaLens (arXiv:2610.06778).

El modelo no es una red neuronal generativa, sino una regresión logística entrenada sobre embeddings de OpenAI `text-embedding-3-large`. Lee el esquema completo del documento (outline) etiquetado por roles y lo embebe como un único texto, devolviendo una probabilidad P(human) que se compara con un umbral de corte. El umbral global por defecto es 0,05954, calibrado para una tasa de falsos positivos del 1 %.

Su relevancia radica en el enfoque: aborda la detección de contenido generado por IA a nivel de ideas, un problema que los detectores de prosa convencionales no capturan. El repositorio tiene 0 GB de tamaño (solo contiene los artefactos del clasificador y los umbrales), 0 descargas y 0 likes en el momento de la consulta, y la licencia es CC BY-NC-SA 4.0, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión logística sobre embeddings de OpenAI `text-embedding-3-large` |
| Parametros totales | no disponible (clasificador lineal, no se publica el número de coeficientes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la ventana del modelo de embeddings y del extractor Gemini 3.7 Flash) |
| Tipos de cuantizacion | no disponible (no aplica a un clasificador lineal) |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | no disponible (artefactos del clasificador y `thresholds.json`; el repo ocupa 0.0 GB) |

## Arquitectura y entrenamiento

El detector es un clasificador lineal (regresión logística) que opera sobre representaciones densas: cada outline role-labelled se embebe con `text-embedding-3-large` de OpenAI y se clasifica con una frontera lineal. El pipeline completo, orquestado por el paquete `idealens`, asigna primero a cada documento uno de ocho formatos, extrae el outline con un prompt, un vocabulario de roles y ejemplos resueltos, y finalmente lo puntúa con este modelo y los umbrales del repositorio. La extracción y la clasificación de formato usan Gemini 3.7 Flash por defecto, aunque se puede cambiar de proveedor (Vertex, OpenAI, Anthropic, OpenRouter o servidor local).

El entrenamiento se realizó sobre el split `train` del corpus WildOutlines, con outlines extraídos y parafraseados según el procedimiento de entrenamiento. Los umbrales se ajustaron sobre los 80 000 documentos humanos del split `calibration` de WildOutlines, produciendo cortes globales por tasa de falsos positivos (0,1 %, 0,5 %, 1 %, 2 %, 5 %, 10 % y 20 %) y cortes adicionales por formato y por tema. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO, algo esperable en un clasificador supervisado.

## Capacidades

- Detección de procedencia de ideas a nivel de documento: distingue si las ideas de un texto son de una persona aunque la prosa esté generada por IA.
- Clasificación de formato: asigna cada documento a uno de ocho formatos antes de la extracción del outline.
- Extracción de outlines role-labelled mediante LLM (Gemini 3.7 Flash por defecto, con proveedores alternativos).
- Puntuación de outlines ya extraídos mediante el subcomando `idealens score`, sin repetir la extracción.
- Salida calibrada: devuelve P(human) y un veredicto binario según el umbral configurado.
- Umbrales ajustables por tasa de falsos positivos, por formato y por tema.
- Calibración en dominio propio mediante `idealens calibrate` para documentos distintos del texto web en inglés.
- Integración como paquete Python (`idealens`) y como CLI.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es un clasificador, no un modelo generativo.

## Casos de uso

- Auditoría de autoría intelectual en publicaciones académicas: el detector permite verificar si las ideas de un manuscrito proceden de un autor humano aunque la redacción haya sido asistida por IA, usando el outline extraído y el umbral del 1 % de falsos positivos.
- Verificación de originalidad en medios y editoriales: un editor puede pasar los borradores por el pipeline para distinguir entre prosa generada y contribución intelectual humana, con cortes por formato adaptados a artículos, ensayos o informes.
- Moderación de plataformas de contenido generado: clasificar documentos largos por procedencia de ideas para aplicar políticas de atribución o etiquetado, aprovechando que el clasificador corre solo en CPU y el coste se concentra en las llamadas de embedding.
- Investigación sobre procedencia de contenido: el paquete permite reproducir el pipeline completo (clasificación de formato, extracción de outline y puntuación) sobre corpus propios para estudios de detección de IA a nivel de ideas.
- Evaluación de pipelines de generación aumentada: comprobar si un sistema que redacta a partir de notas humanas preserva la procedencia de las ideas, comparando P(human) antes y después del proceso generativo.
- Filtrado de datasets de entrenamiento: descartar documentos cuyas ideas no proceden de fuentes humanas antes de incluirlos en corpus de entrenamiento, con umbrales ajustados por tema para reducir falsos positivos.
- Calibración en dominios específicos: equipos con documentos legales, médicos o técnicos pueden reajustar los cortes con `idealens calibrate` sobre muestras humanas de su propio dominio, ya que los umbrales por defecto se ajustaron sobre texto web en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia del clasificador en CPU únicamente; no requiere GPU.
- El coste computacional principal proviene de las llamadas a la API de embeddings de OpenAI (`text-embedding-3-large`), que requieren `OPENAI_API_KEY`.
- La extracción de outlines y la clasificación de formato usan Gemini 3.7 Flash por defecto (`GEMINI_API_KEY`), con posibilidad de usar Vertex, OpenAI, Anthropic, OpenRouter o un servidor local.
- No cabe plantear despliegue en vLLM, llama.cpp, Ollama o TGI: no es un modelo generativo con pesos transformer.
- Despliegue mediante el paquete `idealens` (`pip install "idealens[openai]"`) y su CLI.
- Latencia y throughput no disponibles; dependen de la latencia de las APIs de embeddings y del extractor.

## Comparativa con modelos similares

| Modelo | Enfoque | Nivel de análisis | Licencia | Disponibilidad |
|---|---|---|---|---|
| IdeaLens-LogisticClassifier | Regresión logística sobre embeddings | Ideas (outline role-labelled) | CC BY-NC-SA 4.0 | Hugging Face, paquete `idealens` |
| IdeaLens | Detector principal del mismo equipo | Ideas | no disponible en la informacion | Hugging Face |
| ProseLens | Detector de prosa del mismo equipo | Prosa (palabras) | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial; cualquier adaptación debe compartirse bajo la misma licencia y con atribución.
- Dependencia de OpenAI `text-embedding-3-large`, sujeto a los términos de OpenAI; el uso del detector queda condicionado también por dichos términos.
- Solo inglés: no se declaran otros idiomas soportados.
- Los umbrales por defecto se ajustaron sobre texto web en inglés; para documentos de otros dominios es necesario recalibrar con `idealens calibrate` sobre muestras humanas del dominio.
- Un umbral ajustado para un modelo no es transferible a las puntuaciones de otro modelo.
- Riesgo de falsos positivos y negativos inherente a cualquier detector: el corte por defecto asume un 1 % de falsos positivos a nivel global, con variaciones por formato y tema.
- Dependencia de un pipeline de extracción con LLM (Gemini 3.7 Flash por defecto): errores en la extracción del outline degradan la puntuación.
- No es un modelo generativo: no produce texto, no razona de forma multi-paso y no soporta tool calling ni agentes.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validación externa aún muy limitados.
- No se han publicado benchmarks en la información disponible, por lo que no es posible verificar su rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishanthrajendhran/ideadet-logreg-1m-outline
- Detector principal IdeaLens: https://huggingface.co/rishanthrajendhran/IdeaLens
- Detector de prosa ProseLens: https://huggingface.co/rishanthrajendhran/ProseLens
- Repositorio del paquete: https://github.com/RishanthRajendhran/IdeaLens
- Paquete en PyPI: https://pypi.org/project/idealens/
- Dataset WildOutlines: https://huggingface.co/datasets/rishanthrajendhran/WildOutlines
- Colección IdeaLens: https://huggingface.co/collections/rishanthrajendhran/idealens-6abee785ce6196fc0be9200f
- Paper: https://arxiv.org/abs/2610.06778
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/

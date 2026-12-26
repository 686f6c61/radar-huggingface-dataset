# rishanthrajendhran/ideadet-logreg-1m-items

## Resumen

IdeaLens-LogisticClassifier-PerItem es un clasificador de deteccion de texto generado por IA que opera a nivel de idea, no de prosa. En lugar de preguntarse quien escribio las palabras de un documento, evalua cuyo son las ideas que contiene: si las ideas proceden de una persona, el documento se cuenta como humano aunque parte del texto lo haya redactado una IA. Forma parte de la familia de detectores IdeaLens publicada por Rishanth Rajendhran (MIT) junto con el corpus WildOutlines.

Tecnicamente no es una red neuronal entrenada de cero, sino una regresion logistica entrenada sobre embeddings de OpenAI `text-embedding-3-large`: cada item del esquema (outline) se embebe por separado y las puntuaciones por item se agregan a nivel de documento mediante la media de sus log-odds. El modelo se emplea dentro del paquete `idealens`, que clasifica el documento en uno de ocho formatos, extrae el esquema etiquetado por roles y aplica los umbrales calibrados.

Su relevancia radica en una reformulacion del problema de la deteccion de IA: separa la procedencia de las ideas de la autoria textual, lo que permite evaluar casos habituales como un autor humano que usa un asistente para pulir la redaccion. El uso practico requiere llamadas de embedding a OpenAI (`OPENAI_API_KEY`) y, para la extraccion, a Gemini 3.7 Flash (`GEMINI_API_KEY`), aunque la inferencia del clasificador se ejecuta en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica sobre embeddings de OpenAI `text-embedding-3-large`; agregacion por media de log-odds a nivel de documento |
| Parametros totales | No disponible (regresion logistica sobre vectores de embedding) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Ingles (segun el campo `language: en` de la model card); deteccion de texto; requiere calibracion para dominios distintos del texto web en ingles |
| Licencia | MIT (los embeddings de OpenAI estan sujetos a sus propios terminos) |
| Formato de pesos | No disponible (el repositorio ocupa 0,0 GB; el modelo se distribuye a traves del paquete `idealens` junto con `thresholds.json`) |

Otros datos operativos: salida P(human) por item y por documento; umbral global por defecto 0.20413 (tasa de falsos positivos del 1 %); umbrales disponibles al 0,1 %, 0,5 %, 1 %, 2 % y 5 % de FPR, globales y por formato y tema, ajustados sobre las 80.000 muestras humanas del split `calibration` de WildOutlines.

## Arquitectura y entrenamiento

El clasificador es una regresion logistica sobre embeddings de OpenAI `text-embedding-3-large`. El pipeline procesa cada item de un esquema (outline) de forma independiente: cada item se embebe por separado, se puntua y las puntuaciones por item se combinan mediante la media de sus log-odds para obtener la probabilidad a nivel de documento. El documento se marca como IA cuando P(human) cae por debajo del umbral configurado.

El entrenamiento se realizo sobre el split `train` del corpus WildOutlines, un dataset de esquemas etiquetados por roles, extraidos con un prompt concreto (vocabulario de roles y ejemplos) y con un paso de parafraseo aplicado solo a los datos de entrenamiento. El pipeline completo, implementado en el paquete `idealens`, asigna a cada documento uno de los ocho formatos, extrae el esquema con Gemini 3.7 Flash (el extractor con el que se ajustaron los umbrales) y puntua con este clasificador. Los umbrales no son transferibles entre modelos: cada modelo requiere sus propios umbrales calibrados. La innovacion principal es el propio planteamiento de deteccion a nivel de idea, orientado a reconocer la procedencia de las ideas y no su redaccion literal.

## Capacidades

- Deteccion de procedencia de ideas de IA a nivel de item de esquema y a nivel de documento, con salida P(human).
- Clasificacion de documentos en uno de ocho formatos (componente del paquete `idealens`).
- Extraccion de esquemas etiquetados por roles mediante un extractor LLM (Gemini 3.7 Flash por defecto; se puede sustituir por Vertex, OpenAI, Anthropic, OpenRouter o un servidor local).
- Puntuacion por item (`item_p_human`) y veredicto final (`verdict.ai`) segun el umbral de 1 % global o los umbrales alternativos.
- Calibracion de umbrales sobre documentos humanos de un dominio propio con `idealens calibrate`.
- Soporte de ingestion por JSONL y por Python API; el pipeline completo se ejecuta con `il.run(texts, det)` o por pasos (`classify`, `extract`, `score_outlines`).
- No es un modelo generativo: no genera texto, codigo ni razonamiento; no hay tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Evaluacion en plataformas academicas y editoriales: comprobar si un manuscrito o articulo contiene ideas atribuibles a un LLM o si las ideas son del autor aunque se haya usado un asistente para pulir la prosa. El modelo devuelve P(human) por item y por documento, lo que permite distinguir secciones generadas de otras propias.
- Auditoria de trabajos academicos y estudiantes: detectar parrafos o items del esquema con ideas generadas por IA sin penalizar automaticamente documentos cuya redaccion se haya editado con herramientas IA.
- Moderation de contenido en comunidades y foros: clasificar entre el 0,1 % y el 5 % de FPR segun la agresividad tolerable, aplicando los umbrales por formato y tema incluidos en `thresholds.json`.
- Deteccion en pipelines de editorial con estilo homogeneo: al puntuar por items de esquema, el detector preserva la estructura editorial y marca solo los items con procedencia de IA.
- Investigacion sobre deteccion de IA: usar el clasificador como linea base reproducible junto con WildOutlines, con umbrales ajustados sobre 80.000 documentos humanos y splits documentados (train y calibration).
- Aplicaciones de analisis forense de documentos:dado un documento y su outline extraido, inspeccionar los log-odds agregados y la distribucion de P(human) por item para localizar las secciones sospechosas.
- Calibracion para dominios especificos: en textos legales, tecnicos o medicos, recolibrar con `idealens calibrate` sobre documentos humanos propios para evitar falsos positivos en texto web generico.
- Evaluacion de terceros en integracion via Python: incorporar el detector a un backend con `OPENAI_API_KEY` y CPU, sin necesidad de GPU, con la opcion de cambiar proveedor de embeddings.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el propio modelo es una regresion logistica; no necesita GPU ni VRAM.
- Embeddings: el cálculo de embeddings de `text-embedding-3-large` se delega en la API de OpenAI (`OPENAI_API_KEY`), por lo que no consume VRAM local.
- Extraccion de esquemas: el extractor por defecto es Gemini 3.7 Flash (`GEMINI_API_KEY`), servicio remoto; se puede sustituir por Vertex, OpenAI, Anthropic, OpenRouter o un servidor local, con los requisitos de hardware de ese modelo auxiliar.
- Despliegue: paquete de Python (`pip install "idealens[openai]"`), CLI `idealens run` / `idealens score` / `idealens calibrate`; sin soporte de vLLM, llama.cpp, Ollama o TGI, al no ser un modelo de generacion con pesos en esos formatos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Proposito | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IdeaLens-LogisticClassifier-PerItem | Deteccion de ideas IA por item de esquema | Regresion logistica sobre embeddings `text-embedding-3-large` | No disponible | MIT | Hugging Face (repositorio de 0,0 GB) |
| IdeaLens | Detector principal de ideas IA (familia IdeaLens) | No disponible | No disponible | MIT | Hugging Face (`rishanthrajendhran/IdeaLens`) |
| ProseLens | Detector de IA a nivel de prosa (contraparte) | No disponible | No disponible | MIT | Hugging Face (`rishanthrajendhran/ProseLens`) |

Los tres modelos comparten autor, corpus WildOutlines y licencia MIT; ProseLens evalua la prosa, mientras que IdeaLens e IdeaLens-LogisticClassifier-PerItem evalúan ideas. No se han encontrado en la informacion disponible modelos externos comparables con detalle de parametros o benchmark.

## Limitaciones y advertencias

- Dependencia de la API de OpenAI para calcular embeddings (`text-embedding-3-large`), con sus terminos de uso: no es completamente autoalojado aunque la licencia del clasificador sea MIT.
- Dependencia de un extractor LLM (Gemini 3.7 Flash por defecto) que define los esquemas puntuados; los umbrales fueron ajustados con ese extractor concreto y pueden no transferirse si se cambia.
- Los umbrales no son transferibles entre modelos: aplicar los de otro modelo IdeaLens produce decisiones incorrectas.
- Calibracion orientada a ingles y a texto web: para documentos en otros idiomas o dominios especificos es necesario recolibrar con `idealens calibrate` sobre documentos humanos propios.
- Riesgo de falsos positivos/negativos inherente a cualquier detector: el umbral por defecto asume un 1 % de FPR sobre la calibracion, y el FPR real depende del dominio de aplicacion.
- Entrenamiento limitado al split `train` de WildOutlines; no hay datos de benchmarks ni de evaluacion en dominios distintos al ingles web.
- No es un modelo generativo ni soporta tool calling, agentes o multimodalidad; su uso como unica senal de autoria puede ser insuficiente y conviene combinarlo con otros detectores.
- El repositorio no incluye pesos en safetensors ni GGUF: el uso requiere el paquete `idealens` junto con `thresholds.json`.
- Posibles sesgos heredados del corpus WildOutlines y de los embeddings de OpenAI: no se han documentado análisis de subgrupos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishanthrajendhran/ideadet-logreg-1m-items
- IdeaLens (detector principal): https://huggingface.co/rishanthrajendhran/IdeaLens
- ProseLens: https://huggingface.co/rishanthrajendhran/ProseLens
- Repositorio `idealens`: https://github.com/RishanthRajendhran/IdeaLens
- Paquete en PyPI: https://pypi.org/project/idealens/
- Dataset WildOutlines: https://huggingface.co/datasets/rishanthrajendhran/WildOutlines
- Coleccion IdeaLens: https://huggingface.co/collections/rishanthrajendhran/idealens-6abee785ce6196fc0be9200f
- Paper (arXiv): https://arxiv.org/abs/2610.06778
- Licencia MIT: https://opensource.org/license/mit

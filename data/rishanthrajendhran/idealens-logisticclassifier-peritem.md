# rishanthrajendhran/IdeaLens-LogisticClassifier-PerItem

## Resumen

IdeaLens-LogisticClassifier-PerItem es un detector de procedencia de ideas: evalua de quien son las ideas que contiene un documento, no quien escribio sus palabras. Lo desarrolla rishanthrajendhran como parte del conjunto de detectores publicados junto con IdeaLens, y se entrena sobre el mismo corpus, WildOutlines. El modelo se presenta como relevante porque traslada la deteccion de texto generado por IA del plano de la prosa al plano de las ideas: un documento cuyas ideas pertenecen a una persona se considera humano aunque gran parte de su redaccion la haya escrito una IA.

Tecnicamente no es una red neuronal entrenada de extremo a extremo, sino una regresion logistica sobre embeddings de OpenAI `text-embedding-3-large`. Cada elemento del esquema (outline) del documento se embebe por separado y las puntuaciones de los elementos se agregan al documento mediante la media de sus log-odds. La salida es P(human) y el documento se marca como IA cuando esa probabilidad queda por debajo de un umbral calibrado.

El modelo esta pensado para ejecutarse solo en CPU: la inferencia sobre las caracteristicas es trivial y el coste real proviene de las llamadas a la API de embeddings, que requieren `OPENAI_API_KEY`. El repositorio tiene un tamano de 0.0 GB y no registra descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica sobre embeddings de OpenAI `text-embedding-3-large` |
| Parametros totales | No disponible (clasificador lineal; numero de coeficientes no publicado) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (depende de la ventana del modelo de embeddings y del extractor de esquemas) |
| Tipos de cuantizacion | No aplica; no se publican pesos cuantizados |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio ocupa 0.0 GB y no se detalla el formato de los artefactos) |

## Arquitectura y entrenamiento

El clasificador es una regresion logistica que opera sobre embeddings de `text-embedding-3-large` de OpenAI. El pipeline no puntua el documento completo de una vez: primero se asigna al documento uno de ocho formatos, se extrae su esquema con un prompt, un vocabulario de roles y ejemplos resueltos concretos, y cada elemento del esquema se embebe de forma independiente. Las puntuaciones por elemento se combinan al nivel de documento mediante la media de sus log-odds, y el resultado se traduce en una probabilidad P(human).

El entrenamiento utiliza el split de entrenamiento del corpus WildOutlines. Los umbrales de decision se ajustan sobre los 80.000 documentos humanos del split `calibration` de WildOutlines: se publica un corte global por tasa de falsos positivos, ademas de cortes por formato y por tema, en `thresholds.json`. Los cortes disponibles corresponden a tasas de falsos positivos del 0,1 %, 0,5 %, 1 %, 2 % y 5 %; el corte global por defecto es 0,20413, fijado para una tasa de falsos positivos del 1 %. La extraccion de esquemas del pipeline de referencia emplea Gemini 3.7 Flash, el extractor con el que se ajustaron los umbrales, y el paso de parafraseo se reserva para los datos de entrenamiento, no para la puntuacion.

## Capacidades

- Deteccion de procedencia de ideas a nivel de documento: emite P(human) y un veredicto binario de IA segun el umbral configurado.
- Puntuacion granular por elemento: devuelve `item_p_human`, la probabilidad de cada elemento del esquema, ademas de la puntuacion agregada del documento.
- Clasificacion de formato: el pipeline asigna a cada documento uno de ocho formatos antes de la extraccion.
- Umbrales calibrados por tasa de falsos positivos: cortes globales, por formato y por tema en `thresholds.json`.
- Flujo de trabajo reproducible en linea de comandos (`idealens run`, `idealens score`) y en Python (`il.classify`, `il.extract`, `Detector.score_outlines`, `il.run`).
- Proveedores intercambiables para clasificacion y extraccion: Gemini 3.7 Flash por defecto, con opcion de Vertex, OpenAI, Anthropic, OpenRouter o un servidor local.
- Calibracion en dominio: `idealens calibrate` permite ajustar umbrales con documentos humanos propios para dominios distintos del texto web en ingles.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni modo de pensamiento: es exclusivamente un clasificador.

## Casos de uso

- Revision editorial de articulos largos: el pipeline extrae el esquema del documento y puntua cada idea por separado, de modo que un editor puede distinguir entre un texto con ideas originales y prosa asistida por IA frente a un texto cuyas ideas proceden de un modelo.
- Auditoria academica de trabajos escritos: con los umbrales por formato y por tema calibrados sobre 80.000 documentos humanos, se puede aplicar un corte conservador (0,1 % o 0,5 % de falsos positivos) para reducir acusaciones erroneas antes de una revision manual.
- Moderacion de plataformas de contenido: el modelo se ejecuta en CPU y el coste dominante son las llamadas a embeddings, lo que permite procesar lotes de documentos en JSONL mediante `idealens run` y marcar casos candidatos para revision humana.
- Analisis de procedencia en periodismo y fact-checking: al evaluar las ideas y no la redaccion, resulta adecuado para detectar documentos que reciclan tesis generadas por IA aunque hayan sido reescritos por una persona.
- Investigacion sobre deteccion de IA: el codigo, los umbrales y el corpus WildOutlines permiten reproducir experimentos y comparar la deteccion a nivel de ideas con la deteccion a nivel de prosa (ProseLens).
- Clasificacion de grandes volumenes de texto web en ingles: la agregacion por media de log-odds produce una unica probabilidad por documento, facil de integrar en un pipeline batch que escriba `scores.jsonl`.
- Calibracion para dominios propios: con `idealens calibrate` se pueden ajustar cortes sobre documentos humanos de un dominio concreto (por ejemplo, informes internos) cuando el texto se aleja del texto web en ingles usado en la calibracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: la model card indica explicitamente que el clasificador funciona solo con CPU; la carga computacional del modelo lineal es despreciable frente a las llamadas de embeddings.
- GPU: no se requiere ninguna GPU para el modelo; no se documentan recomendaciones de GPU.
- Coste externo: las llamadas a embeddings de `text-embedding-3-large` requieren `OPENAI_API_KEY` y estan sujetas a los terminos de OpenAI; la extraccion de esquemas por defecto usa Gemini 3.7 Flash y requiere `GEMINI_API_KEY`.
- Despliegue: paquete Python `idealens` (PyPI), instalable con `pip install "idealens[openai]"`; soporta proveedores Vertex, OpenAI, Anthropic, OpenRouter o un servidor local para clasificacion y extraccion.
- Opciones tipo vLLM, llama.cpp, Ollama o TGI: no disponibles, al no tratarse de un modelo de pesos con inferencia local de lenguaje.
- Latencia y throughput: no disponibles; dependen del numero de elementos del esquema por documento y de la latencia de las llamadas a las APIs de embeddings y extraccion.

## Comparativa con modelos similares

| Modelo | Enfoque | Nivel de analisis | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| IdeaLens-LogisticClassifier-PerItem | Regresion logistica sobre embeddings `text-embedding-3-large` | Ideas, por elemento del esquema | No disponible | No disponible | MIT | Hugging Face |
| IdeaLens | Detector principal del mismo proyecto | Ideas | No disponible | No disponible | MIT | Hugging Face |
| ProseLens | Detector del mismo proyecto | Prosa | No disponible | No disponible | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Ambito linguistico restringido al ingles: el modelo esta entrenado y calibrado sobre texto web en ingles y no declara soporte para otros idiomas.
- Dependencia de servicios externos: la puntuacion requiere embeddings de `text-embedding-3-large` (API de OpenAI) y la extraccion de esquemas usa Gemini 3.7 Flash por defecto; ambos implican claves de API, coste y disponibilidad de terceros, ademas de los terminos de uso de OpenAI.
- Los umbrales no son transferibles: un corte ajustado para un modelo no vale para las puntuaciones de otro, y los umbrales por defecto estan calibrados sobre documentos humanos de WildOutlines; para dominios distintos del texto web en ingles se recomienda recalibrar con `idealens calibrate`.
- Dependencia del extractor: la calidad del esquema extraido condiciona la puntuacion; la model card indica que los esquemas deben puntuarse tal como se extraen y que el parafraseo es solo para datos de entrenamiento.
- Riesgo de falsos positivos y negativos inherente a cualquier detector: los cortes se expresan en tasas de falsos positivos del 0,1 % al 5 %, lo que implica un compromiso explicito entre sensibilidad y errores; no se publican tasas de verdaderos positivos.
- Interpretacion: el veredicto se refiere a la procedencia de las ideas, no a la autoria de la redaccion, por lo que no debe presentarse como prueba de que un texto haya sido escrito por una IA.
- Numero de descargas y likes nulo en el momento de la consulta, sin senales de adopcion ni validacion independiente.
- Restricciones de licencia: el codigo y los artefactos se publican bajo MIT, pero el uso de los embeddings de OpenAI queda sujeto a los terminos de OpenAI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishanthrajendhran/IdeaLens-LogisticClassifier-PerItem
- IdeaLens (detector principal): https://huggingface.co/rishanthrajendhran/IdeaLens
- ProseLens (detector a nivel de prosa): https://huggingface.co/rishanthrajendhran/ProseLens
- Repositorio del paquete: https://github.com/RishanthRajendhran/IdeaLens
- Paquete en PyPI: https://pypi.org/project/idealens/
- Corpus WildOutlines: https://huggingface.co/datasets/rishanthrajendhran/WildOutlines
- Coleccion IdeaLens: https://huggingface.co/collections/rishanthrajendhran/idealens-6abee785ce6196fc0be9200f
- Articulo: https://arxiv.org/abs/2610.06778
- Licencia MIT: https://opensource.org/license/mit

# rishanthrajendhran/ideadet-logreg-1m-items

## Resumen

IdeaLens-LogisticClassifier-PerItem es un detector de procedencia de ideas: no juzga quien escribio las palabras de un documento, sino de quien son las ideas que contiene. Un documento cuyas ideas pertenecen a una persona se clasifica como humano, independientemente de cuanto de su prosa haya sido generada por una IA. Forma parte de la familia de detectores publicada junto a IdeaLens y se entrena sobre el mismo corpus.

Tecnicamente no es un modelo neuronal generativo, sino un clasificador de regresion logistica entrenado sobre embeddings de OpenAI `text-embedding-3-large`. Cada elemento del esquema (outline) del documento se embebe por separado y las puntuaciones por elemento se agregan al documento mediante la media de sus log-odds. El resultado es P(human), con un umbral por defecto de 0,20413 calibrado para una tasa global de falsos positivos del 1%.

Su relevancia actual radica en que aborda un problema que los detectores de prosa no resuelven: distinguir si las ideas de un texto son originales de una persona o generadas por un modelo, incluso cuando el texto final ha sido reescrito o parafraseado. La licencia CC BY-NC-SA 4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica sobre embeddings de OpenAI `text-embedding-3-large` |
| Parametros totales | no disponible (clasificador lineal; el numero de coeficientes depende de la dimensionalidad del embedding) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo de embeddings y del extractor de outlines) |
| Tipos de cuantizacion | no disponible (no aplica a un clasificador lineal) |
| Idiomas soportados | ingles (en) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | no disponible (repo de 0.0 GB; pesos gestionados por el paquete `idealens`) |

## Arquitectura y entrenamiento

El detector es un clasificador de regresion logistica que opera sobre embeddings de `text-embedding-3-large` de OpenAI. El pipeline procesa cada elemento del outline de forma independiente: cada item se embebe por separado y se puntua, y las puntuaciones se agregan al nivel de documento mediante la media de sus log-odds. El modelo consume outlines extraidos con un prompt, vocabulario de roles y ejemplos resueltos concretos, y clasifica cada documento en uno de ocho formatos antes de la extraccion.

El entrenamiento utiliza el split de entrenamiento del corpus WildOutlines. Los umbrales se ajustan sobre las 80.000 documentos humanos del split `calibration` de WildOutlines, con cortes globales, por formato y por tematica a tasas de falsos positivos del 0,1%, 0,5%, 1%, 2% y 5%. La extraccion de outlines en produccion usa Gemini 3.7 Flash, el mismo extractor con el que se ajustaron los umbrales, aunque el paquete permite otros proveedores (Vertex, OpenAI, Anthropic, OpenRouter o servidores locales).

## Capacidades

- Deteccion de procedencia de ideas a nivel de documento: determina si las ideas contenidas en un texto pertenecen a una persona o a una IA.
- Puntuacion por elemento: devuelve `item_p_human` para cada item del outline, ademas de la probabilidad agregada del documento.
- Clasificacion de formato: asigna cada documento a uno de ocho formatos antes de la extraccion del outline.
- Extraccion de outlines con roles: genera esquemas etiquetados por rol mediante el extractor configurado.
- Umbrales calibrados: aplica cortes globales, por formato y por tematica a cinco tasas de falsos positivos.
- Ejecucion en CPU: la inferencia del clasificador no requiere GPU; las llamadas de embedding requieren `OPENAI_API_KEY`.
- Integracion via paquete: CLI y API de Python a traves de `idealens`.
- Recalibracion: permite ajustar umbrales sobre documentos humanos de un dominio propio con `idealens calibrate`.

## Casos de uso

- Deteccion de ensayos generados por IA en entornos academicos: el modelo evalua si las ideas de un trabajo son del estudiante aunque la redaccion haya sido asistida, usando los umbrales calibrados al 1% de falsos positivos para reducir acusaciones erroneas.
- Auditoria editorial de articulos de larga extension: un medio puede puntuar los outlines de los manuscritos recibidos y marcar aquellos cuyas ideas provienen de un modelo, con puntuaciones por item para revisar secciones concretas.
- Moderacion de plataformas de publicacion: integrado en un pipeline de ingestion, el detector clasifica documentos por formato y aplica el corte correspondiente a cada tematica.
- Investigacion sobre procedencia de contenido: el paquete permite reproducir el pipeline completo (clasificacion de formato, extraccion de outline y puntuacion) para estudios sobre generacion de texto.
- Verificacion de originalidad en procesos de contratacion o becas: se puntuan los documentos de los candidatos y se revisan los items con menor P(human) antes de tomar decisiones.
- Calibracion en dominios especializados: equipos con corpus propios (texto juridico, medico o tecnico) pueden ajustar cortes sobre sus propios documentos humanos con `idealens calibrate` antes de desplegar el detector.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplica al clasificador, que se ejecuta en CPU; el coste computacional principal son las llamadas de embedding a la API de OpenAI.
- GPU recomendadas: no aplica para el clasificador lineal; el extractor de outlines puede ejecutarse contra Gemini 3.7 Flash via API o contra un servidor local, en cuyo caso los requisitos dependen del modelo elegido.
- GPU de consumo: no aplica; el detector no necesita GPU.
- Opciones de despliegue: paquete `idealens` (PyPI) con CLI (`idealens run`, `idealens score`) y API de Python; proveedores de extraccion soportados: Gemini, Vertex, OpenAI, Anthropic, OpenRouter y servidores locales.
- Latencia y throughput: no disponibles; dependen de la latencia de las llamadas de embedding y de extraccion de outlines.

## Comparativa con modelos similares

| Modelo | Enfoque | Nivel de analisis | Licencia | Disponibilidad |
|---|---|---|---|---|
| IdeaLens-LogisticClassifier-PerItem | Regresion logistica sobre embeddings | Ideas, por item | CC BY-NC-SA 4.0 | Hugging Face + PyPI |
| IdeaLens | Detector principal de la familia | Ideas | no disponible en la informacion | Hugging Face |
| ProseLens | Detector de prosa | Palabras y prosa | no disponible en la informacion | Hugging Face |

Los tres modelos comparten el corpus WildOutlines y el paquete `idealens`. No se dispone de datos de rendimiento comparativo entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial sin autorizacion; cualquier adaptacion debe distribuirse bajo la misma licencia con atribucion.
- Dependencia de OpenAI: el modelo usa embeddings de `text-embedding-3-large`, sujetos a los terminos de OpenAI, y requiere `OPENAI_API_KEY`.
- Solo ingles: el modelo y los umbrales estan calibrados sobre texto web en ingles; para otros idiomas o dominios hay que recalibrar con `idealens calibrate`.
- Los umbrales no son transferibles: un corte ajustado para este modelo no vale para las puntuaciones de otro modelo.
- Dependencia del extractor: la calidad de la deteccion depende de la extraccion de outlines; se recomienda usar Gemini 3.7 Flash, el extractor con el que se ajustaron los umbrales.
- Riesgo de falsos positivos y negativos: el umbral por defecto asume un 1% de falsos positivos a nivel global; en documentos atipicos la tasa puede diferir.
- No evalua la autoria de las palabras: un texto reescrito por una IA a partir de ideas humanas se clasifica como humano por diseno, lo que puede no ser adecuado para todos los contextos.
- Sin datos publicos de rendimiento: no hay benchmarks disponibles en la informacion proporcionada para estimar su precision en dominios concretos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishanthrajendhran/ideadet-logreg-1m-items
- IdeaLens (detector principal): https://huggingface.co/rishanthrajendhran/IdeaLens
- ProseLens: https://huggingface.co/rishanthrajendhran/ProseLens
- Dataset WildOutlines: https://huggingface.co/datasets/rishanthrajendhran/WildOutlines
- Repositorio GitHub del paquete idealens: https://github.com/RishanthRajendhran/IdeaLens
- Paquete en PyPI: https://pypi.org/project/idealens/
- Paper (arXiv 2610.06778): https://arxiv.org/abs/2610.06778
- Coleccion IdeaLens: https://huggingface.co/collections/rishanthrajendhran/idealens-6abee785ce6196fc0be9200f
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/

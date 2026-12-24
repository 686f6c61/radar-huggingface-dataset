# rishanthrajendhran/IdeaLens-LogisticClassifier

## Resumen

IdeaLens-LogisticClassifier es un clasificador binario de regresión logística entrenado sobre embeddings de OpenAI `text-embedding-3-large` que detecta si las ideas de un documento provienen de un ser humano o de una IA. A diferencia de los detectores habituales de texto generado, que analizan el estilo de la prosa, este modelo evalúa el contenido ideacional: un documento cuyas ideas son de una persona se clasifica como humano aunque la redacción haya sido generada por IA. Lo desarrolla Rishanth Rajendhran y colaboradores (Universidad de Massachusetts Amherst y otros) como parte de la familia de detectores IdeaLens.

El modelo se entrena con el corpus WildOutlines y forma parte del paquete Python `idealens`, que se encarga de extraer los esquemas de roles y puntuarlos. Su relevancia radica en que plantea un cambio de paradigma en la detección de contenido generado: la procedencia de las ideas en lugar de la autoría de las palabras, un problema con aplicaciones en evaluación académica, editorial y de integridad documental. El modelo es extremadamente ligero (regresión logística sobre embeddings externos) y se ejecuta en CPU, aunque la generación de embeddings depende de la API de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica sobre embeddings de `text-embedding-3-large` (OpenAI) |
| Parametros totales | No disponible (clasificador lineal; el modelo de embeddings es externo) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible; depende de la ventana del modelo de embeddings y del esquema extraido |
| Tipos de cuantizacion | No aplica (regresion logistica; los embeddings se obtienen via API) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT (los embeddings usados estan sujetos a los terminos de OpenAI) |
| Formato de pesos | No disponible; se distribuye como modelo dentro del paquete `idealens` (PyPI) y artefactos del repositorio (tamano 0.0 GB) |

## Arquitectura y entrenamiento

La arquitectura es una regresión logística binaria que opera sobre el embedding agregado de un esquema de roles (outline) extraído del documento. El pipeline completo, implementado en el paquete `idealens`, asigna primero uno de ocho formatos documentales, extrae un esquema con roles etiquetados mediante un LLM (por defecto Gemini 3.7 Flash en el flujo de extracción), y embebe todo el esquema como un único texto con `text-embedding-3-large`. El clasificador devuelve P(human), la probabilidad de que las ideas del documento sean humanas; un documento se marca como IA cuando P(human) cae por debajo de un umbral.

El modelo se entrena con el split de entrenamiento del dataset WildOutlines. Los umbrales se ajustan sobre los 80 000 documentos humanos del split de calibración, con cortes globales, por formato y por tema para tasas de falsos positivos del 0,1 %, 0,5 %, 1 %, 2 %, 5 %, 10 % y 20 %. El corte global por defecto es 0,05954 (tasa de falsos positivos del 1 %). No se documentan detalles adicionales sobre número de tokens de entrenamiento, composición exacta del dataset ni uso de RLHF/DPO en la información disponible; al tratarse de un clasificador lineal supervisado, estos métodos no aplican directamente.

## Capacidades

- Detección de procedencia de ideas a nivel de documento: distingue ideas humanas de ideas generadas por IA independientemente de la redacción.
- Clasificación binaria con salida probabilística P(human) y veredicto binario según umbral ajustable.
- Umbrales calibrados por tasa de falsos positivos (0,1 % a 20 %), con cortes globales, por formato (ocho formatos documentales) y por tema.
- Extracción de esquemas de roles etiquetados mediante LLM como paso previo.
- Soporte para calibración en dominios propios con `idealens calibrate`.
- Ejecución en CPU para la etapa de clasificación; la generación de embeddings requiere `OPENAI_API_KEY`.
- No soporta tool calling, agentes, visión ni audio; es un clasificador especializado.

## Casos de uso

- Evaluación de integridad académica: detectar trabajos cuyas ideas proceden de un LLM aunque el estudiante haya reescrito la prosa, usando el umbral calibrado a una tasa de falsos positivos baja (por ejemplo, 1 %).
- Auditoría editorial de manuscritos: comprobar si un artículo enviado a una revista contiene ideas generadas por IA en lugar de originales del autor, integrándolo en el flujo de revisión previa.
- Sistemas de gestión de contenidos (CMS): marcar automáticamente artículos con ideas sospechosas de origen IA antes de su publicación, con umbral ajustable según la tolerancia de la plataforma.
- Investigación en humanidades digitales: analizar grandes corpus históricos o literarios para cuantificar la proporción de contenido con ideas de origen sintético en repositorios mixtos.
- Moderación de foros y redes: filtrar publicaciones long-form generadas por IA en comunidades que exigen contenido humano, usando el corte global o cortes por formato y tema.
- Validación de datasets: filtrar datos de entrenamiento que contienen ideas generadas artificialmente antes de incorporarlos a pipelines de aprendizaje automático.
- Verificación de autoría en reclamaciones de propiedad intelectual: aportar evidencia sobre la procedencia ideacional de un documento en disputas editoriales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el clasificador se ejecuta en CPU.
- GPU recomendadas: ninguna requerida; la obtención de embeddings de `text-embedding-3-large` se realiza mediante llamadas a la API de OpenAI y no consume hardware local.
- Cabe en cualquier consumer GPU y CPU: el modelo es una regresión logística de dimensión igual a la de los embeddings de `text-embedding-3-large` (3072 dimensiones).
- Opciones de despliegue: paquete Python `idealens` (PyPI), con integración directa con proveedores LLM (Gemini, Vertex, OpenAI, Anthropic, OpenRouter o servidor local) para la extracción de esquemas.
- Latencia y throughput estimados: no disponibles; dependen fundamentalmente de la latencia de las llamadas a la API de embeddings y del LLM extractor, no del clasificador.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| IdeaLens-LogisticClassifier | Regresion logistica sobre embeddings, ideas | No disponible (lineal) | No disponible | No disponible | MIT | Hugging Face y PyPI |
| IdeaLens | Detector principal de ideas (familia) | No disponible | No disponible | No disponible | MIT | Hugging Face y PyPI |
| ProseLens | Deteccion a nivel de prosa | No disponible | No disponible | No disponible | MIT | Hugging Face |
| Detectores clasicos de texto IA (GPTZero, RoBERTa de OpenAI, etc.) | Clasificadores de estilo de prosa | Diversos | Diversos | No disponible en esta ficha | Diversas | Diversas |

La principal diferencia respecto a los detectores de prosa es el nivel de análisis (ideas frente a redacción), que hace a IdeaLens-LogisticClassifier más resistente a la paráfrasis, pero le impide detectar documentos generados por IA cuyas ideas sean originales de una persona.

## Limitaciones y advertencias

- Sesgos de dominio: los umbrales se calibraron sobre 80 000 documentos humanos de WildOutlines, de texto web en inglés; para otros dominios o idiomas el autor recomienda recalibrar con `idealens calibrate`.
- Alto riesgo de falsos positivos en dominios no ingleses o especializados si se usan los umbrales por defecto.
- Dependencia de terceros: los embeddings se generan con `text-embedding-3-large` de OpenAI y la extracción con Gemini 3.7 Flash por defecto; ambos implican enviar los documentos a servicios externos y están sujetos a los términos de OpenAI/Google.
- El modelo evalúa si las ideas son humanas, no si el texto es humano; un documento con ideas humanas pero redactado íntegramente por IA no será marcado.
- Los umbrales calibrados para este modelo no son transferibles a otros detectores de la familia.
- No apto para tomar decisiones de alto riesgo (evaluación de estudiantes, selección laboral) sin revisión humana adicional.
- Los datos de cuantización, benchmarks y rendimiento no están publicados en la información disponible.
- La licencia MIT del código y pesos no exime del cumplimiento de los términos de OpenAI por el uso de sus embeddings.

## Enlaces

- Hugging Face: https://huggingface.co/rishanthrajendhran/IdeaLens-LogisticClassifier
- Modelo principal IdeaLens: https://huggingface.co/rishanthrajendhran/IdeaLens
- ProseLens: https://huggingface.co/rishanthrajendhran/ProseLens
- Dataset WildOutlines: https://huggingface.co/datasets/rishanthrajendhran/WildOutlines
- Repositorio GitHub: https://github.com/RishanthRajendhran/IdeaLens
- Paquete PyPI: https://pypi.org/project/idealens/
- Colección IdeaLens: https://huggingface.co/collections/rishanthrajendhran/idealens-6abee785ce6196fc0be9200f
- Paper (arXiv): https://arxiv.org/abs/2610.06778
- Licencia MIT: https://opensource.org/license/mit

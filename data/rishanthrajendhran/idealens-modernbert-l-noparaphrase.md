# rishanthrajendhran/IdeaLens-ModernBERT-L-NoParaphrase

## Resumen

IdeaLens-ModernBERT-L-NoParaphrase es un clasificador de texto en inglés desarrollado por Rishanth Rajendhran que aborda la detección de contenido generado por IA desde un ángulo distinto al habitual: en lugar de evaluar si las palabras de un documento las escribió un modelo, juzga si las ideas que contiene pertenecen a una persona. Un documento cuyas ideas son de un autor humano se clasifica como humano aunque parte de su prosa la haya redactado una IA.

El modelo se construye sobre answerdotai/ModernBERT-large (395,8 M de parámetros) con una cabeza de clasificación de secuencia y se entrena con el split de entrenamiento del corpus WildOutlines. Forma parte de la familia IdeaLens, junto al detector principal IdeaLens y su contraparte a nivel de prosa ProseLens, y se distribuye con la librería Python `idealens`, que ejecuta el pipeline completo: clasificación de formato, extracción de un esquema etiquetado por roles y puntuación.

Su relevancia actual radica en que propone una definición operativa de "provenance de ideas" para escritura larga, con umbrales calibrados a tasas de falsos positivos del 0,1 % al 5 % sobre 80 000 documentos humanos, lo que permite ajustar la agresividad de la detección según el coste de un falso positivo en cada aplicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (encoder transformer) con cabeza de clasificación de secuencia |
| Parametros totales | 395.833.346 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ModernBERT-large al que se ha añadido una cabeza de clasificación de secuencia. La entrada no es el texto en bruto, sino un esquema (outline) etiquetado por roles extraído previamente del documento; esta variante "NoParaphrase" se entrena sin el paso de parafraseo, de modo que en inferencia debe puntuar esquemas tal como se extraen. La salida es una probabilidad P(human), y un documento se marca como generado por IA cuando P(human) queda por debajo de un umbral.

El entrenamiento utiliza el split de entrenamiento de WildOutlines (dataset de rishanthrajendhran). Los umbrales se ajustan sobre el split `calibration`, formado por 80 000 documentos humanos, y se publican en `thresholds.json` para tasas de falsos positivos del 0,1 %, 0,5 %, 1 %, 2 % y 5 %, con un corte global por tasa además de cortes por formato y por tema. El corte global por defecto es 0,06067, correspondiente a una tasa de falsos positivos del 1 %. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificación binaria de documentos en P(human) frente a P(IA) a nivel de ideas, no de superficie léxica.
- Evaluación de esquemas etiquetados por roles extraídos de documentos de formato largo.
- Aplicación de umbrales calibrados por tasa de falsos positivos, globales, por formato y por tema.
- Integración con la librería `idealens`, que cubre la clasificación en uno de ocho formatos, la extracción del esquema y la puntuación.
- Compatibilidad con text-embeddings-inference y endpoints compatibles según los metadatos del Hub.
- Soporte de ejecución en GPU o CPU para trabajos pequeños.
- No dispone de capacidades generativas, de razonamiento multi-paso, de tool calling ni de visión; es exclusivamente un clasificador.

## Casos de uso

- Revisión editorial de manuscritos: el modelo permite distinguir entre un texto cuyo autor humano aportó las ideas y aquel cuyas ideas provienen de un modelo, aplicando el umbral de 1 % de falsos positivos para minimizar acusaciones erróneas en un flujo de revisión por pares.
- Filtrado de contenido en plataformas de escritura larga: integrado en `idealens` sobre documentos JSONL, permite puntuar lotes de artículos y marcar aquellos cuyo esquema de ideas no es humano antes de la publicación.
- Auditoría de trabajos académicos: al operar sobre el esquema y no sobre la prosa, detecta trabajos en los que la redacción pudo ser asistida pero la estructura de ideas reproduce la de un generador, útil en comités de integridad académica.
- Cumplimiento normativo en medios: con umbrales ajustables del 0,1 % al 5 % de falsos positivos, un medio puede elegir el corte que mejor equilibre la protección de su marca con el riesgo de señalar a autores legítimos.
- Calibración en dominios propios: mediante `idealens calibrate`, las organizaciones pueden reajustar los cortes sobre documentos humanos de su propio dominio cuando el texto se aleja del inglés web.
- Análisis de corpus de investigación: investigadores que estudian la prevalencia de ideas generadas por IA en un corpus pueden ejecutar `idealens score` sobre esquemas ya extraídos y obtener una probabilidad por documento comparable entre muestras.
- Detección combinada con ProseLens: usar IdeaLens para la procedencia de las ideas y ProseLens para la de la prosa permite separar documentos íntegramente humanos de aquellos donde solo la redacción fue asistida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Con 395,8 M de parámetros en precisión completa, el peso ronda los 1,6 GB (tamaño del repositorio), además del coste de activaciones y del extractor de esquemas.
- GPU recomendadas: cualquier GPU según el autor; no se especifican modelos concretos como A100, H100 o RTX 4090.
- GPU de consumo: cabe en GPU de consumo de gama media por tamaño de pesos, aunque el fabricante no publica requisitos concretos.
- CPU: el autor indica explícitamente que una CPU sirve para trabajos pequeños.
- Opciones de despliegue: librería `idealens` (PyPI, extra `[hf]`), `transformers`, y compatibilidad declarada con text-embeddings-inference y endpoints compatibles.
- Nota de pipeline: la extracción de esquemas en `idealens` utiliza Gemini 3.7 Flash por defecto (requiere `GEMINI_API_KEY`), aunque se puede sustituir por Vertex, OpenAI, Anthropic, OpenRouter o un servidor local mediante `provider=idealens.providers.make(...)`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IdeaLens-ModernBERT-L-NoParaphrase | 395,8 M | no disponible | Detección a nivel de ideas, sin parafraseo | MIT | Hugging Face, paquete `idealens` |
| IdeaLens | no disponible | no disponible | Detección a nivel de ideas principal | no disponible | Hugging Face (rishanthrajendhran/IdeaLens) |
| ProseLens | no disponible | no disponible | Detección a nivel de prosa (quién escribió las palabras) | no disponible | Hugging Face (rishanthrajendhran/ProseLens) |

Los dos modelos de la misma familia son los comparables directos; el modelo base answerdotai/ModernBERT-large (Apache 2.0) es el punto de partida arquitectónico, no un detector. No se dispone de datos comparativos de rendimiento entre ellos.

## Limitaciones y advertencias

- Idioma: solo inglés, y el propio autor advierte de que los cortes están ajustados para texto web en inglés; para documentos de otros dominios recomienda recalibrar con `idealens calibrate`.
- Uso incorrecto de la entrada: el modelo debe puntuar esquemas tal como se extraen; aplicar el paso de parafraseo (que solo es para datos de entrenamiento) degrada la validez de la puntuación.
- Dependencia del extractor: los umbrales se ajustaron con Gemini 3.7 Flash como extractor, por lo que cambiar de proveedor de extracción puede desviar la distribución de esquemas respecto a la calibración.
- Transferencia de umbrales: los cortes ajustados para un modelo no son transferibles a las puntuaciones de otro modelo.
- Riesgo de falsos positivos: incluso en el corte más conservador (0,1 %) existe una tasa declarada de falsos positivos; en aplicaciones con consecuencias reputacionales o legales debe documentarse el uso de umbrales.
- Sesgos: el corpus de calibración es texto web humano; no hay información sobre sesgos por demografía, tema o registro.
- Alucinación: no aplica como riesgo generativo, pero la probabilidad de salida puede ser poco fiable fuera de la distribución de calibración.
- Licencia: MIT permite uso comercial, pero el código y los pesos descansan en ModernBERT-large, distribuido bajo Apache 2.0.
- Producción: la métrica de calidad es P(human), no una etiqueta determinista; el sistema consume umbrales externos que deben versionarse junto al modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishanthrajendhran/IdeaLens-ModernBERT-L-NoParaphrase
- Detector principal IdeaLens: https://huggingface.co/rishanthrajendhran/IdeaLens
- Contraparte ProseLens: https://huggingface.co/rishanthrajendhran/ProseLens
- Dataset WildOutlines: https://huggingface.co/datasets/rishanthrajendhran/WildOutlines
- Colección IdeaLens: https://huggingface.co/collections/rishanthrajendhran/idealens-6abee785ce6196fc0be9200f
- Repositorio del paquete idealens: https://github.com/RishanthRajendhran/IdeaLens
- Paquete en PyPI: https://pypi.org/project/idealens/
- Modelo base ModernBERT-large: https://huggingface.co/answerdotai/ModernBERT-large
- Paper: https://arxiv.org/abs/2610.06778
- Licencia MIT: https://opensource.org/license/mit

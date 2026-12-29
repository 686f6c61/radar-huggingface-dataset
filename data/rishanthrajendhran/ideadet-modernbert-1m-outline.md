# rishanthrajendhran/ideadet-modernbert-1m-outline

## Resumen

IdeaLens-ModernBERT-L es un detector de clasificacion de texto derivado de `answerdotai/ModernBERT-large` (395.833.346 parametros) y afinado por rishanthrajendhran para una tarea poco habitual: determinar la procedencia de las ideas de un documento, no la de sus palabras. El modelo recibe un esquema de contenido etiquetado por roles (una linea `[Role] contenido` por elemento) y devuelve P(human), la probabilidad de que las ideas del documento pertenezcan a una persona, con independencia de que parte de la prosa se haya generado con IA.

Forma parte de la familia IdeaLens, publicada junto al articulo arXiv 2610.06778, y se entrena sobre el corpus WildOutlines. Su relevancia practica esta en los flujos de integridad academica y editorial: permite distinguir un texto asistido por IA cuya tesis, estructura y argumentos son del autor de una pieza donde la aportacion intelectual es de la maquina, algo que los detectores clasicos de estilo no resuelven.

El uso en produccion presupone un pipeline de dos etapas: un clasificador de formato asigna uno de ocho formatos, un extractor con LLM convierte el documento en un esquema etiquetado por roles, y este modelo puntua el esquema. Un umbral global por defecto de 0,05541 (1 % de falsos positivos) marca un documento como IA cuando P(human) cae por debajo de ese corte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (encoder transformer) con cabeza de clasificacion de secuencia |
| Parametros totales | 395.833.346 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (ModernBERT admite longitudes extendidas; el dato concreto de este checkpoint no se publica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles |
| Licencia | MIT (modelo base: Apache 2.0) |
| Formato de pesos | safetensors (repositorio de 1,6 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune supervisado de `answerdotai/ModernBERT-large`, un encoder tipo transformer moderno con atencion bidireccional al que se anade una cabeza de clasificacion de secuencia para producir un unico logit convertido en P(human). La entrada no es el texto original, sino un esquema de rol y contenido extraido previamente: cada elemento del documento se serializa como `[Role] contenido`, de modo que la tarea de clasificacion opera sobre la estructura de ideas y su reparto de autoridad, no sobre el estilo de superficie.

El entrenamiento usa la particion `train` del dataset WildOutlines (`rishanthrajendhran/WildOutlines`). Los umbrales se ajustaron sobre las 80.000 muestras humanas de la particion `calibration`, produciendo cortes globales y por formato y tema para tasas de falsos positivos de 0,1 %, 0,5 %, 1 %, 2 %, 5 %, 10 % y 20 %. No se detalla en la informacion proporcionada el numero de tokens, la composicion del dataset, ni si hubo RLHF o DPO; al ser un clasificador de secuencia, la optimizacion relevante es supervisada con perdida de clasificacion. La extraccion de esquemas del pipeline se realizo con Gemini 3.7 Flash, el extractor con el que se ajustaron los umbrales.

## Capacidades

- Clasificacion binaria de procedencia de ideas sobre un esquema etiquetado por roles: salida P(human) y veredicto de IA segun umbral.
- Deteccion de ideas de IA en textos largos, independientemente del estilo de la prosa.
- Soporte de umbrales calibrados por tasa de falsos positivos (globales, por formato y por tema).
- Integracion con la libreria `idealens`, que automatiza clasificacion de formato, extraccion de esquema y puntuacion.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio: es una cabeza de clasificacion.

## Casos de uso

- Revision de integridad academica: el modelo permite separar trabajos de estudiantes cuyo aparato argumentativo es propio pero cuya redaccion fue asistida por IA de entregas donde la tesis y la estructura provienen de un LLM.
- Revisiones editoriales de manuscritos: en una editorial o revista, puntuar el esquema de un articulo largo antes de enviarlo a revisiones detecta contenido generado integramente por maquina sin penalizar el pulido linguistico.
- Auditoria de informes corporativos: en entornos donde se exige declarar el uso de IA, el detector clasifica en que grado las conclusiones y recomendaciones de un informe proceden de la persona responsable.
- Deteccion en plataformas de contenido: para moderacion y etiquetado de articulos largos, combinado con un clasificador de formato previo, permite marcar piezas sospechosas en un pipeline en lote.
- Investigacion sobre escribucion asistida: util para medir cuanta idea generada por IA aparece en foros, blogs y narrativa de no ficcion a escala, gracias a umbrales calibrados a tasas de falsos positivos controladas.
- Verificacion de autorias en litigios o peritajes documentales: aporta una senal cuantificable (P(human)) sobre la aportacion intelectual de un autor en un documento disputado, siempre como evidencia complementaria.
- Calibracion por dominio: con `idealens calibrate`, un equipo puede reajustar los cortes sobre documentos humanos de su propio corpus (por ejemplo, informes tecnicos en sectores regulados) antes de desplegar el detector.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint en precision completa ocupa aproximadamente 1,6 GB en disco (395,8 M de parametros). Con precision de 16 bits, la inferencia requiere del orden de 1 a 2 GB de memoria si se procesa una muestra a la vez.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; la model card indica que sirve cualquier GPU. En configuraciones de mayor rendimiento resultan adecuadas A100, H100, L40S o RTX 4090, aunque el modelo no las necesita.
- Cabe en GPU de consumo: si, en cualquier RTX con 4 GB o mas; tambien funciona en CPU para trabajos pequenos, segun la documentacion del autor.
- Opciones de despliegue: `transformers`, `text-embeddings-inference` (etiqueta presente en el repositorio) y endpoints compatibles; la via recomendada es la libreria `idealens`, que orquesta formato, extraccion y puntuacion.
- Latencia y throughput: no disponible. El cuello de botella real del pipeline no es este modelo, sino la llamada al LLM que extrae el esquema.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| IdeaLens-ModernBERT-L | 395,8 M | no disponible | Procedencia de ideas (esquema etiquetado) | MIT |
| IdeaLens (detector principal) | no disponible | no disponible | Procedencia de ideas, documentacion completa | no disponible en la informacion proporcionada |
| ProseLens | no disponible | no disponible | Deteccion a nivel de prosa (contraparte de IdeaLens) | no disponible en la informacion proporcionada |

La comparativa con detectores de texto generado por IA de uso comun (por ejemplo, clasificadores de perplexity o detectores de estilo de superficie) no se incluye porque no hay datos de benchmarks en la informacion disponible para contrastarlos.

## Limitaciones y advertencias

- Depende de un esquema previo: necesita que el texto se haya clasificado en uno de los ocho formatos y convertido en esquema etiquetado por roles con un extractor; errores o sesgos en esa etapa degradan la puntuacion.
- Los umbrales no son transferibles: los cortes de `thresholds.json` se ajustaron para este modelo y con el extractor Gemini 3.7 Flash; usar otro modelo o extractor exige recalibrar.
- Dominio: los cortes estan calibrados sobre texto web en ingles de WildOutlines; para documentos de otro dominio o idioma el autor recomienda ajustar con `idealens calibrate` sobre muestras humanas propias.
- Idiomas: solo ingles; el rendimiento fuera de ese idioma no esta caracterizado.
- Riesgo de clasificacion erronea: como cualquier detector estadistico, puede etiquetar contenido humano como IA (falsos positivos) o viceversa; la precision depende de la tasa de falsos positivos elegida y no debe usarse como prueba concluyente de autoria.
- Uso comercial: la licencia MIT del checkpoint permite uso comercial, pero el pipeline recomienda Gemini 3.7 Flash por defecto para la extraccion; este ultimo es un servicio externo con sus propias condiciones y costes, y existe la opcion de usar proveedores alternativos o un servidor local.
- El modelo es un clasificador, no un generador: no debe esperarse de el ninguna capacidad de razonamiento, generacion ni cumplimiento de instrucciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishanthrajendhran/ideadet-modernbert-1m-outline
- IdeaLens (detector principal): https://huggingface.co/rishanthrajendhran/IdeaLens
- ProseLens: https://huggingface.co/rishanthrajendhran/ProseLens
- Dataset WildOutlines: https://huggingface.co/datasets/rishanthrajendhran/WildOutlines
- Paquete en GitHub: https://github.com/RishanthRajendhran/IdeaLens
- Paquete en PyPI: https://pypi.org/project/idealens/
- Coleccion IdeaLens: https://huggingface.co/collections/rishanthrajendhran/idealens-6abee785ce6196fc0be9200f
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Articulo: https://arxiv.org/abs/2610.06778
- Licencia MIT: https://opensource.org/license/mit

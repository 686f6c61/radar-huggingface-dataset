# rishanthrajendhran/ideadet-modernbert-1m-items

## Resumen

IdeaLens-ModernBERT-L-PerItem es un clasificador de texto entrenado para detectar procedencia de ideas: determina si las ideas contenidas en un documento provienen de una persona o de una IA, con independencia de quien haya redactado la prosa. Lo desarrolla Rishanth Rajendhran y forma parte de la familia IdeaLens, publicada junto al articulo arXiv:2610.06778. El modelo se apoya en answerdotai/ModernBERT-large (395,8 millones de parametros) con una cabeza de clasificacion de secuencia, y se distribuye en formato safetensors para la libreria transformers.

El modelo resuelve un problema que los detectores de texto al uso no cubren: un documento puede estar escrito integramente por una IA y, aun asi, contener exclusivamente ideas originales de una persona. En lugar de puntuar el texto completo, este detector lee cada elemento del esquema (outline) del documento por separado y agrega las puntuaciones mediante la media de los log-odds. La salida es P(human), con un umbral global por defecto de 0,19062 fijado para una tasa de falsos positivos del 1 %.

Es relevante ahora porque la deteccion de texto generado por IA afronta un problema de validez cuando la escritura asistida se generaliza: atribuir autoria a nivel de idea ofrece una senal mas robusta para entornos academicos y editoriales. El modelo se entrena sobre el corpus WildOutlines y se calibra sobre sus 80.000 documentos humanos del split de calibracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large con cabeza de clasificacion de secuencia (transformer encoder) |
| Parametros totales | 395.833.346 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de ModernBERT-large, un encoder transformer con atencion de longitud variable y soporte para secuencias largas, al que se anade una cabeza de clasificacion de secuencia. La innovacion funcional no esta en el backbone sino en la unidad de inferencia: el detector no procesa el documento completo, sino cada elemento del outline extraido por el pipeline de IdeaLens. Cada elemento recibe su propia probabilidad P(human) y el documento se puntua mediante la media de los log-odds de los elementos, lo que permite que un texto con prosa generada por IA pero con ideas propias de una persona se clasifique como humano.

El entrenamiento utiliza el split de entrenamiento del dataset WildOutlines, con esquemas etiquetados por rol y extraidos con el mismo prompt, vocabulario de roles y ejemplos resueltos con los que se entreno el detector; la model card advierte que el paso de parafraseo solo se aplica a datos de entrenamiento y que los outlines deben puntuarse tal como se extraen. Los umbrales se ajustan sobre los 80.000 documentos humanos del split de calibracion, con cortes globales y por formato a tasas de falsos positivos del 0,1 %, 0,5 %, 1 %, 2 %, 5 %, 10 % y 20 %. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion binaria de procedencia de ideas a nivel de documento y a nivel de elemento del outline.
- Salida de probabilidad calibrada P(human) con umbrales ajustados por tasa de falsos positivos.
- Puntuacion por formato: el pipeline asigna a cada documento uno de ocho formatos y aplica cortes especificos por formato ademas del global.
- Extraccion de outlines con etiquetas de rol mediante el paquete idealens, con soporte para Gemini 3.7 Flash, Vertex, OpenAI, Anthropic, OpenRouter o un servidor local.
- Agregacion de puntuaciones por elemento mediante media de log-odds.
- Integracion con transformers y text-embeddings-inference; endpoints compatibles.
- Capacidades multilingues: solo ingles.
- No dispone de tool calling, razonamiento multi-paso ni modos de pensamiento: es un clasificador, no un modelo generativo.

## Casos de uso

- Verificacion de originalidad en entornos academicos: puntuar trabajos o propuestas para determinar si las ideas son del autor aunque la redaccion haya sido asistida por IA, usando los umbrales por tasa de falsos positivos del repositorio.
- Revision editorial de articulos: clasificar manuscritos por formato y aplicar el corte por formato correspondiente para separar prosa asistida de ideas ajenas.
- Auditoria de documentacion tecnica: procesar lotes de documentos en JSONL con `idealens run` para detectar documentos cuyas ideas procedan de una IA.
- Investigacion sobre procedencia: generar senales etiquetadas a nivel de idea para estudios sobre autoria y uso de IA en escritura larga.
- Moderacion de contenido en plataformas: filtrar envios con umbral conservador (por ejemplo, 0,1 % de falsos positivos) para minimizar sanciones erroneas.
- Calibracion en dominios propios: reajustar los cortes con `idealens calibrate` sobre documentos humanos del dominio del cliente cuando el texto se aleje del ingles web generico.
- Puntuacion de outlines ya existentes: usar `idealens score outlines.jsonl` para evaluar esquemas producidos por otros sistemas sin repetir la extraccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en precision completa (pesos de 395,8 M de parametros en safetensors, tamano del repo 1,6 GB); menos de 1 GB con cuantizacion a 8 bits, aunque no se documentan tipos de cuantizacion.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe en GPUs de consumo como GTX 1650, RTX 3050 o superiores.
- CPU: la model card indica que una CPU es suficiente para trabajos pequenos.
- Opciones de despliegue: transformers, text-embeddings-inference y endpoints compatibles; el paquete idealens envuelve el pipeline completo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IdeaLens-ModernBERT-L-PerItem | 395,8 M | no disponible | Deteccion de ideas de IA por elemento de outline | CC BY-NC-SA 4.0 | Hugging Face, PyPI (idealens) |
| IdeaLens | no disponible | no disponible | Deteccion de ideas de IA a nivel de documento | no disponible | Hugging Face |
| ProseLens | no disponible | no disponible | Deteccion de prosa generada por IA | no disponible | Hugging Face |
| answerdotai/ModernBERT-large | no disponible | no disponible | Encoder base para clasificacion y retrieval | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos de la propia familia IdeaLens y al backbone base, ya que la informacion disponible no incluye datos de rendimiento frente a detectores de texto de terceros.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohibido el uso comercial sin autorizacion; cualquier adaptacion debe compartirse bajo la misma licencia y con atribucion.
- Los umbrales estan calibrados sobre ingles web y no se transfieren entre modelos: un corte ajustado para este detector no es valido para las puntuaciones de otro.
- Para documentos alejados del ingles web generico es necesario recalibrar con documentos humanos del dominio propio mediante `idealens calibrate`.
- El pipeline depende de un extractor de outlines basado en Gemini 3.7 Flash por defecto, lo que introduce dependencia de un servicio externo y de una clave de API, salvo que se configure otro proveedor.
- La calidad de la deteccion depende de la extraccion del outline: errores en la clasificacion de formato o en la extraccion degradan la puntuacion.
- Solo soporta ingles; no se documenta comportamiento en otros idiomas.
- Riesgo de falsos positivos en generos no representados en WildOutlines; se recomienda usar tasas de falsos positivos bajas en contextos con consecuencias.
- No se documentan sesgos especificos, numero de tokens de entrenamiento ni evaluacion independiente; el modelo tiene 14 descargas y ningun like en el momento de la consulta, por lo que la validacion externa es practicamente inexistente.
- Es un clasificador: no genera texto ni admite tool calling, por lo que no debe emplearse fuera de su tarea de puntuacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishanthrajendhran/ideadet-modernbert-1m-items
- Detector principal IdeaLens: https://huggingface.co/rishanthrajendhran/IdeaLens
- Contraparte de prosa ProseLens: https://huggingface.co/rishanthrajendhran/ProseLens
- Dataset WildOutlines: https://huggingface.co/datasets/rishanthrajendhran/WildOutlines
- Repositorio del paquete idealens: https://github.com/RishanthRajendhran/IdeaLens
- Paquete en PyPI: https://pypi.org/project/idealens/
- Articulo arXiv: https://arxiv.org/abs/2610.06778
- Coleccion IdeaLens: https://huggingface.co/collections/rishanthrajendhran/idealens-6abee785ce6196fc0be9200f
- Modelo base ModernBERT-large: https://huggingface.co/answerdotai/ModernBERT-large
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/

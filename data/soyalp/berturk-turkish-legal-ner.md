# soyalp/berturk-turkish-legal-ner

## Resumen

berturk-turkish-legal-ner es un modelo de clasificación de tokens (NER) especializado en la detección de datos personales identificables (PII) en texto legal y judicial en turco. Lo desarrolla el usuario soyalp y se publica bajo licencia Apache-2.0. Se trata de un fine-tuning del modelo base dbmdz/bert-base-turkish-cased, un BERT en versión cased entrenado específicamente para turco.

El problema que resuelve es concreto: antes de enviar documentos legales turcos a asistentes de IA en la nube (ChatGPT, Claude, Gemini y similares), es necesario enmascarar los datos personales para cumplir con la normativa de protección de datos turca (KVKK). La anonimización manual es lenta, y este modelo actúa como capa asistencial que localiza spans probables de PII (persona, organización, dirección, identificador) para que puedan enmascararse antes del envío.

Arquitectónicamente es un transformer encoder BERT base con 110 millones de parámetros, ventana de contexto de 512 tokens y etiquetado BIO sobre cuatro entidades más la clase fuera. Es un modelo pequeño, desplegable en CPU y GPU de consumo, pensado para integrarse en pipelines de preprocesado documental más que para generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, cased) |
| Parametros totales | 110.033.673 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantizacion int8 via herramientas externas) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un BERT base en variante cased, heredado de dbmdz/bert-base-turkish-cased, con cabeza de clasificación de tokens para etiquetado NER. Emplea esquema BIO con cinco etiquetas: PER (nombre de persona), ORG (organización o empresa), LOC (dirección a nivel de calle o residencia), ID (número de identidad nacional TCKN y similares, excluyendo números de expediente o sentencia) y O (fuera de entidad).

El entrenamiento se realizó sobre un conjunto sintético y anonimizado de texto de estilo legal, cuya fuente no se publica. La clase LOC se enriqueció con ejemplos de direcciones de disponibilidad pública. Solo se publican los pesos y la model card; no se detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en un modelo discriminativo de este tipo). No se documentan innovaciones técnicas adicionales más allá del fine-tuning estándar sobre el encoder preentrenado.

## Capacidades

- Reconocimiento de entidades nombradas (NER) en texto legal y judicial turco.
- Detección de cuatro tipos de PII: personas (PER), organizaciones (ORG), direcciones (LOC) e identificadores de identidad (ID).
- Etiquetado a nivel de token con esquema BIO y agregación de spans mediante `aggregation_strategy="simple"` en el pipeline de transformers.
- Integración directa con la librería transformers mediante `AutoModelForTokenClassification` y `pipeline`.
- Compatible con endpoints de Hugging Face (tag `endpoints_compatible`).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo discriminativo de clasificación.
- Capacidad monolingüe: únicamente turco.

## Casos de uso

- Anonimización previa al envío a asistentes en la nube: el modelo detecta spans de PII en un documento legal turco para enmascararlos antes de enviarlo a ChatGPT, Claude o Gemini, reduciendo el riesgo de fuga de datos personales y facilitando el cumplimiento de KVKK.
- Cumplimiento normativo en despachos de abogados: integración en el flujo de gestión documental para marcar automáticamente nombres, identificadores y direcciones en expedientes antes de su archivo o compartición interna.
- Preprocesado de datasets legales para investigación: etiquetado asistido de corpus judiciales turcos para construir versiones anonimizadas utilizables en estudios o entrenamiento de otros modelos.
- Enmascarado en pipelines de OCR documental: tras extraer texto de PDFs o escaneos, el modelo localiza entidades personales para su sustitución por marcadores antes de almacenar o procesar el texto en sistemas externos.
- Filtro de privacidad en herramientas de traducción o resumen: capa previa que elimina PII antes de pasar documentos legales turcos a servicios de traducción automática o resumen en la nube.
- Auditoría de documentos ya publicados: detección de PII residual en sentencias o resoluciones que se van a hacer públicas, como paso de control de calidad antes de la publicación.
- Complemento de validación con expresiones regulares: el modelo localiza candidatos a TCKN y un chequeo de checksum posterior confirma la validez del identificador, combinando ambas capas para mayor precisión.

## Benchmarks y rendimiento

Evaluación interna sobre conjunto held-out, a nivel de entidad (seqeval):

| Entidad | Precision | Recall | F1 |
|---|---|---|---|
| ID | 0.90 | 0.90 | 0.90 |
| PER | 0.86 | 0.93 | 0.89 |
| ORG | 0.67 | 0.82 | 0.74 |
| LOC | 0.60 | 0.72 | 0.66 |
| micro | 0.79 | 0.88 | 0.83 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5 GB en fp32 para los 110 millones de parámetros, más overhead del runtime; holgado en cualquier GPU con 2 GB o más.
- GPU recomendadas: funciona en cualquier GPU moderna; para lotes grandes se recomienda T4, L4, A10G, RTX 3090 o superiores. En CPU es viable para volúmenes moderados.
- Cabe en cualquier GPU de consumo (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU para procesamiento por lotes.
- Opciones de despliegue: transformers con pipeline, Text Generation Inference no aplica (modelo discriminativo), vLLM no soporta clasificación de tokens de forma nativa; alternativas habituales son FastAPI con transformers, ONNX Runtime, o exportación a GGUF/llama.cpp para CPU si se requiere.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un BERT base de 512 tokens, se espera un throughput alto en GPU y aceptable en CPU para documentos individuales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| soyalp/berturk-turkish-legal-ner | 110 M | 512 tokens | NER PII legal turco | Apache-2.0 | Hugging Face |
| dbmdz/bert-base-turkish-cased | 110 M | 512 tokens | Modelo base (sin NER específico) | MIT | Hugging Face |
| dbmdz/bert-base-turkish-uncased | 110 M | 512 tokens | Modelo base (sin NER específico) | MIT | Hugging Face |

No se dispone de información sobre otros modelos NER especializados en PII legal turco en la información proporcionada. Las alternativas más cercanas son los modelos base de BERTurk, que requieren fine-tuning adicional para esta tarea.

## Limitaciones y advertencias

- Herramienta asistencial: requiere revisión humana antes de la anonimización final; no sustituye a un revisor.
- Rendimiento degradado en texto todo en mayúsculas, ruido de OCR, nombres abreviados (por ejemplo, F.S.) y documentos que superan la ventana de 512 tokens.
- Puede sobreeetiquetar fragmentos que parecen direcciones; se recomienda ajustar un umbral de score en producción.
- El recall en LOC (0,72) y ORG (0,82) es inferior al de ID y PER; en tareas de anonimización, los falsos negativos en PII son costosos.
- Para identificadores estructurados como TCKN se recomienda añadir una capa de expresiones regulares y validación de checksum sobre la salida del modelo.
- Entrenado sobre datos sintéticos y anonimizados; el rendimiento en dominios legales reales no verificados puede diferir del reportado.
- Monolingüe (solo turco); no aplicable a otros idiomas.
- Licencia Apache-2.0 permite uso comercial, pero debe acreditarse también el modelo base BERTurk según la cita indicada por el autor.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y falsos negativos en la detección de entidades.

## Enlaces

- Hugging Face: https://huggingface.co/soyalp/berturk-turkish-legal-ner
- Modelo base: https://huggingface.co/dbmdz/bert-base-turkish-cased
- Cita BERTurk (Zenodo): https://doi.org/10.5281/zenodo.3779844

# phuong-tk-nguyen/vipubmed-deberta-base-en-vimedner-ner-vi

## Resumen

ViPubMedDeBERTa-base-En-ViMedNER-Vi es un modelo de reconocimiento de entidades nombradas (NER) biomédico para vietnamita, obtenido por fine-tuning de `manhtt-079/vipubmed-deberta-base` sobre el split vietnamita del dataset En-ViMedNER. Lo desarrolla el usuario de Hugging Face phuong-tk-nguyen y su tarea es etiquetar texto biomédico con tipos semánticos UMLS (21 clases) usando esquema BIO. El modelo resuelve un problema concreto: la escasez de extractores de entidades clínicas para vietnamita, un idioma con poca cobertura en herramientas NER biomédicas.

Arquitectura DeBERTa-v2 en configuración base, con 183,7 millones de parámetros y un repositorio de 0,7 GB en safetensors. Es un modelo exclusivamente de token-classification: no genera texto ni razona, solo asigna etiquetas a nivel de token. Su relevancia actual reside en que aplica la taxonomía UMLS (tipos como T033 o T058, visibles en los ejemplos de la model card) a texto clínico vietnamita, lo que facilita la normalización posterior hacia ontologías médicas estándar.

El rendimiento declarado es moderado: F1 de 52,70 en el split vietnamita de En-ViMedNER, con precisión de 52,86 y recall de 52,54 (métricas no verificadas). Requiere preprocesamiento obligatorio con segmentación de palabras (VnCoreNLP, RDRSegmenter), ya que fue entrenado sobre texto segmentado. La licencia CC-BY-4.0 permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (transformer encoder, configuración base) |
| Parametros totales | 183.787.819 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | vietnamita (campo `language: vi` de la model card) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `manhtt-079/vipubmed-deberta-base`, un checkpoint DeBERTa-v2 base adaptado al dominio biomédico (el nombre sugiere preentrenamiento sobre PubMed, aunque la model card no detalla la composición del corpus original). Sobre esa base se aplica un fine-tuning supervisado de token classification con cabeza de 21 etiquetas correspondientes a tipos semánticos UMLS, usando el esquema BIO. El dataset de ajuste es el split vietnamita de En-ViMedNER (`nhuvo/En-ViMedNER`).

No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo técnicas de alineación como RLHF o DPO (poco habituales en tareas NER). Tampoco se especifican hiperparámetros, epochs ni estrategia de validación. La innovación práctica del modelo es la combinación de una base biomédica con etiquetas UMLS y segmentación de palabras vietnamita, lo que permite mapear menciones clínicas a categorías semánticas estandarizadas. El artículo asociado está referenciado con arXiv:2608.29890 y en ACL Anthology (findings-EMNLP 2026).

## Capacidades

- Reconocimiento de entidades nombradas biomédicas en vietnamita con 21 tipos semánticos UMLS.
- Etiquetado a nivel de token con esquema BIO y agregación de entidades mediante `aggregation_strategy="simple"` en el pipeline de transformers.
- Procesamiento de texto clínico segmentado por palabras (requiere VnCoreNLP/RDRSegmenter antes de la inferencia).
- Extracción de menciones de diagnóstico, procedimiento, enfermedad y otras categorías UMLS (por ejemplo, T033 para hallazgo, T058 para atención sanitaria, T038 en los ejemplos de la model card).
- Integración directa con `AutoModelForTokenClassification` y `pipeline("token-classification")`.
- No soporta generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento: es un encoder discriminativo de etiquetado.

## Casos de uso

- Extracción de entidades clínicas en historiales electrónicos vietnamitas: el modelo identifica diagnósticos y procedimientos en notas médicas segmentadas, sirviendo como primer paso para poblar bases de datos estructuradas.
- Normalización hacia ontologías UMLS: las etiquetas de tipo semántico (T033, T058, etc.) permiten enlazar menciones con conceptos UMLS y facilitar interoperabilidad entre sistemas hospitalarios.
- Anonimización asistida de textos clínicos: la detección de menciones biomédicas ayuda a separar contenido sensible de terminología clínica antes de compartir datasets.
- Indexación y búsqueda semántica de literatura médica en vietnamita: las entidades extraídas alimentan índices que permiten búsquedas por enfermedad o procedimiento en corpus como PubMed vietnamita.
- Construcción de datasets de entrenamiento: el modelo puede preetiquetar grandes volúmenes de texto para revisión humana, reduciendo el coste de anotación en proyectos de NER biomédico.
- Vigilancia epidemiológica y farmacovigilancia: extracción de menciones de enfermedades y eventos adversos en informes clínicos para su agregación y análisis estadístico.
- Investigación en PLN clínico de bajo recurso: sirve como baseline reproducible para comparar estrategias de segmentación y arquitecturas en vietnamita.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Dataset | Tarea | Precision | Recall | F1 |
|---|---|---|---|---|
| En-ViMedNER (Vietnamese) | NER (token-classification) | 52,86 | 52,54 | 52,70 |

No se han publicado en la información disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni otros benchmarks generales (no aplicables a un modelo NER).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,75 GB solo para pesos (183,8 M de parámetros); en fp16 alrededor de 0,4 GB. Con overhead de activaciones y tokenizer, un entorno de 1-2 GB de VRAM es suficiente.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para lotes pequeños.
- GPU recomendadas para alto throughput: A100, H100 o L4 para procesamiento por lotes de grandes corpus; para uso interactivo basta una GPU de gama media.
- Opciones de despliegue: transformers con `pipeline`, TorchServe, FastAPI con ONNX Runtime, o exportación a ONNX para inferencia optimizada. vLLM y TGI no son adecuados para token-classification de este tamaño.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un encoder base, se espera latencia de milisegundos por frase en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 En-ViMedNER (vi) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vipubmed-deberta-base-en-vimedner-ner-vi | 183,8 M | no disponible | 52,70 | cc-by-4.0 | Hugging Face |
| vipubmed-deberta-xsmall-en-vimedner-ner-vi | no disponible | no disponible | no disponible | no disponible | Hugging Face (misma autora) |
| manhtt-079/vipubmed-deberta-base (modelo base) | no disponible | no disponible | no aplica (sin fine-tuning NER) | no disponible | Hugging Face |

La variante xsmall del mismo autor es la alternativa natural por coste computacional, aunque no se han publicado sus métricas en la información disponible. No se dispone de datos de otros modelos NER biomédicos en vietnamita para una comparación cuantitativa fiable.

## Limitaciones y advertencias

- F1 de 52,70 sobre En-ViMedNER: el rendimiento es moderado y probablemente insuficiente para producción sin revisión humana o postprocesado.
- Requiere segmentación de palabras con VnCoreNLP (RDRSegmenter); usar texto sin segmentar degrada el rendimiento de forma significativa.
- Solo cubre vietnamita; no es multilingüe.
- No hay información sobre sesgos del dataset En-ViMedNER ni sobre su dominio clínico exacto (puede no generalizar a todas las especialidades médicas).
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos y negativos en la extracción de entidades.
- Longitud máxima de contexto no documentada; DeBERTa-v2 base suele limitarse a 512 tokens, pero el autor no lo confirma.
- Licencia CC-BY-4.0: permite uso comercial con atribución; conviene revisar las condiciones del dataset subyacente y del modelo base.
- Métricas no verificadas (`verified: false` en el model-index); no han sido reproducidas de forma independiente.
- El repositorio tiene solo 30 descargas y 0 likes, lo que indica escasa validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/phuong-tk-nguyen/vipubmed-deberta-base-en-vimedner-ner-vi
- Modelo base: https://huggingface.co/manhtt-079/vipubmed-deberta-base
- Variante xsmall: https://huggingface.co/phuong-tk-nguyen/vipubmed-deberta-xsmall-en-vimedner-ner-vi
- Dataset En-ViMedNER: https://huggingface.co/datasets/nhuvo/En-ViMedNER
- Paper en arXiv: https://arxiv.org/abs/2608.29890
- Paper en ACL Anthology: https://aclanthology.org/2026.findings-emnlp.2392/
- VnCoreNLP (segmentación): https://github.com/vncorenlp/VnCoreNLP

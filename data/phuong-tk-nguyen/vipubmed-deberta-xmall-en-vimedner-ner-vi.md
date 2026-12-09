# phuong-tk-nguyen/vipubmed-deberta-xmall-en-vimedner-ner-vi

## Resumen

ViPubMedDeBERTa-xsmall-En-ViMedNER-Vi es un modelo de reconocimiento de entidades nombradas (NER) especializado en texto biomédico en vietnamita, desarrollado por phuong-tk-nguyen. Se trata de un fine-tuning del checkpoint `manhtt-079/vipubmed-deberta-xsmall`, un DeBERTa-v2 de tamano xsmall adaptado al dominio PubMed, sobre la particion vietnamita del corpus En-ViMedNER. El modelo resuelve la tarea de etiquetado de entidades biomedicas con 21 tipos semanticos UMLS (por ejemplo T033 para hallazgos, T058 para actividades sanitarias, T038 para grupos de organismos), emitiendo etiquetas BIO sobre texto segmentado en palabras.

La relevancia de este modelo radica en su especializacion: no es un NER generico multilingue, sino un extractor disenado para el pipeline de procesamiento de informes clinicos y literatura biomedica en vietnamita, un idioma con escasa cobertura en herramientas clinicas. Con 70,66 millones de parametros y un repositorio de 0,3 GB, es lo bastante ligero para desplegarse en CPU o en GPUs de consumo, lo que facilita su integracion en sistemas de historia clinica electronica.

El modelo se publica bajo licencia CC-BY-4.0 y requiere un paso de preprocesado obligatorio: la segmentacion de palabras con VnCoreNLP (RDRSegmenter), ya que fue entrenado sobre texto segmentado y su rendimiento se degrada si se alimenta con texto crudo. Los resultados declarados por el autor en el split vietnamita de En-ViMedNER son modestos (F1 de 52,54), lo que conviene tener en cuenta antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (transformer encoder, variante xsmall) |
| Parametros totales | 70.660.267 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar de transformers/GGUF mediante conversion, no documentada por el autor) |
| Idiomas soportados | vietnamita (campo `language: vi` en la model card) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder DeBERTa-v2 en configuracion xsmall (aproximadamente 70,7 M de parametros) con una cabeza de clasificacion de tokens (`AutoModelForTokenClassification`). El backbone parte de `manhtt-079/vipubmed-deberta-xsmall`, un checkpoint ya adaptado al dominio PubMed, sobre el que se realiza un fine-tuning supervisado para la tarea de NER biomedico con etiquetas de tipo semantico UMLS. La salida es un esquema BIO sobre 21 tipos semanticos UMLS, no sobre categorias genericas como persona o lugar.

El entrenamiento se llevo a cabo sobre la particion vietnamita del dataset `nhuvo/En-ViMedNER`. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del corpus, ni si se aplicaron tecnicas de regularizacion, aumento de datos o ajuste de hiperparametros mas alla del fine-tuning estandar. Tampoco se documenta el uso de RLHF, DPO ni decodificacion especulativa, algo esperable en un modelo encoder discriminativo de este tamano. La innovacion tecnica destacable es la combinacion de un backbone preentrenado en dominio biomedico con una taxonomia UMLS de grano fino, lo que permite mapear menciones a tipos semanticos normalizados en lugar de a clases arbitrarias.

## Capacidades

- Reconocimiento de entidades nombradas biomedicas en vietnamita con etiquetas UMLS de tipo semantico (21 clases).
- Extraccion de menciones de hallazgos clinicos, procedimientos, grupos de organismos y otras categorias UMLS sobre texto segmentado.
- Clasificacion a nivel de token con agregacion de subpalabras mediante `aggregation_strategy="simple"` en el pipeline de transformers.
- Procesamiento de texto clinico y literatura biomedica, gracias al preentrenamiento del backbone en dominio PubMed.
- No soporta generacion de texto, razonamiento, codigo ni matematicas: es un modelo discriminativo de token-classification.
- No dispone de tool calling, function calling, capacidades de agente ni modo de razonamiento extendido.
- No soporta vision ni audio.
- Capacidad multilingue limitada al vietnamita; no se declaran otros idiomas.

## Casos de uso

- Extraccion de entidades en informes clinicos electronicos: el modelo etiqueta menciones de diagnosticos, procedimientos y hallazgos en vietnamita, permitiendo poblar bases de datos estructuradas a partir de texto libre. Su tamano reducido (70 M de parametros) permite procesar lotes grandes en CPU.
- Anonimizacion y desidentificacion asistida: combinado con un NER de datos personales, el etiquetado UMLS ayuda a distinguir terminos clinicos de identificadores antes de compartir documentos.
- Indexacion semantica de literatura biomedica vietnamita: las etiquetas UMLS generadas pueden usarse como metadatos para busqueda facetada en repositorios de articulos o guias clinicas.
- Construccion de grafos de conocimiento medico: las menciones tipadas se enlazan posteriormente a ontologias UMLS o SNOMED-CT, facilitando la creacion de grafos de sintomas, enfermedades y tratamientos.
- Preprocesado para pipelines de codificacion clinica: el NER actua como primer paso antes de un modelo de normalizacion a codigos CIE-10 o SNOMED, reduciendo el espacio de busqueda a las menciones detectadas.
- Investigacion en PLN clinico vietnamita: sirve como baseline reproducible para experimentos de NER biomedico, con un checkpoint publico y metricas declaradas sobre En-ViMedNER.
- Monitorizacion de farmacovigilancia: extraccion de menciones de eventos adversos y farmacos en textos de reportes para su posterior revision por expertos.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split vietnamita de En-ViMedNER (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Precision | 52,35 |
| Recall | 52,74 |
| F1 | 52,54 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en MMLU, HumanEval, GSM8K ni en tareas generativas, ya que el modelo no cubre esas capacidades.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,3 GB de pesos mas activaciones, en torno a 1 GB en total con batches pequenos.
- VRAM estimada en fp16: aproximadamente 0,15 GB de pesos; cabe holgadamente en cualquier GPU con 4 GB o mas.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU para throughput moderado. Para lotes grandes, una T4, L4, RTX 3060 o superior es mas que suficiente. A100/H100 solo tendrian sentido para procesamiento masivo por lotes.
- Cabe en cualquier GPU de consumo, incluidas GTX 1650, RTX 3050 o iGPU con suficiente memoria compartida.
- Opciones de despliegue: pipeline de transformers, TorchServe, ONNX Runtime, Triton Inference Server, FastAPI con transformers, o conversion a GGUF para llama.cpp/Ollama si se necesita un runtime ligero (conversion no documentada por el autor).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera un throughput alto en CPU y muy alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 en En-ViMedNER (vi) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vipubmed-deberta-xsmall-en-vimedner-ner-vi (este modelo) | 70,7 M | no disponible | 52,54 | CC-BY-4.0 | Hugging Face |
| vipubmed-deberta-base-en-vimedner-ner-vi | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |
| Backbone vipubmed-deberta-xsmall (sin fine-tuning NER) | ~70 M | no disponible | no aplica (no es NER) | no disponible | Hugging Face |

La unica alternativa directamente comparable documentada es la variante base del mismo autor, de mayor tamano, para la que no se han publicado metricas en la informacion disponible. No se dispone de datos de otros modelos NER biomedicos en vietnamita para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Rendimiento modesto: un F1 de 52,54 sobre En-ViMedNER indica que aproximadamente la mitad de las menciones se pierden o se etiquetan de forma incorrecta; no es adecuado para uso clinico sin revision humana.
- Dependencia critica del preprocesado: el texto debe segmentarse con VnCoreNLP (RDRSegmenter) antes de la inferencia. Alimentar el modelo con texto crudo degrada el rendimiento de forma significativa.
- Sesgos desconocidos: la model card no documenta analisis de sesgos por subdominio, genero, origen geografico ni tipo de institucion sanitaria.
- Riesgo de alucinacion estructural: al ser un modelo discriminativo no genera texto libre, pero puede producir etiquetas espurias en menciones ambiguas o fuera de dominio, especialmente en textos no biomedicos.
- Cobertura limitada a vietnamita y al dominio biomedico; no se declaran otros idiomas ni dominios.
- Contexto maximo no documentado: se desconoce la longitud maxima de secuencia soportada, lo que obliga a validar empiricamente el truncamiento en documentos largos.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero conviene revisar las condiciones de los datos de entrenamiento (En-ViMedNER) y del backbone original antes de un despliegue en produccion.
- Ausencia de verificacion independiente: las metricas son declaradas por el autor y no han sido replicadas por terceros.
- Sin garantias de robustez ante errores ortograficos, abreviaturas clinicas no vistas o variantes dialectales del vietnamita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/phuong-tk-nguyen/vipubmed-deberta-xsmall-en-vimedner-ner-vi
- Modelo base: https://huggingface.co/manhtt-079/vipubmed-deberta-xsmall
- Variante base del mismo autor: https://huggingface.co/phuong-tk-nguyen/vipubmed-deberta-base-en-vimedner-ner-vi
- Dataset En-ViMedNER: https://huggingface.co/datasets/nhuvo/En-ViMedNER
- Paper en ACL Anthology: https://aclanthology.org/2026.findings-emnlp.2392/
- Paper en arXiv: https://arxiv.org/abs/2608.29890
- VnCoreNLP (segmentador requerido): https://github.com/vncorenlp/VnCoreNLP

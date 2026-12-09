# OTAR3088/CeLLaTe-ner-2class-pubmedbert-final-model1

## Resumen

CeLLaTe-ner-2class-pubmedbert-final-model1 es un modelo de reconocimiento de entidades nombradas (NER) especializado en dominio biomédico, desarrollado por el usuario OTAR3088 y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un ajuste fino (fine-tuning) del checkpoint Mardiyyah/CeLLaTe-tapt-pubmedbert-tokenizer-adapted-wwmask-combinedData, que a su vez parte de una base PubMedBERT con tokenizador adaptado y entrenamiento continuo sobre datos combinados. El modelo resuelve la tarea de token classification con un esquema de dos clases (2class) en formato IOB, orientado a la extracción de entidades en textos científicos del ámbito de la salud.

Con 110.409.221 parámetros, es un modelo BERT de tamano base (encoder transformer bidireccional) que se mantiene en un rango de recursos muy contenido: el repositorio completo ocupa 0,4 GB en safetensors. Su relevancia actual radica en que ofrece una alternativa ligera y desplegable en infraestructura modesta para pipelines de extracción de información biomédica, con métricas de evaluación reportadas por el autor (micro F1 de 0,7774 y accuracy de 0,9841 sobre el conjunto de evaluación).

El modelo se ha entrenado sobre el dataset OTAR3088/CeLLaTe-ner-2class-iob_final durante 20 épocas, aunque la model card solo documenta los resultados de validación hasta la época 9. La información sobre composición del dataset, idiomas soportados e intención de uso es muy limitada: la propia model card indica "More information needed" en las secciones de descripción, usos previstos y datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer bidireccional), ajuste fino de PubMedBERT con tokenizador adaptado |
| Parametros totales | 110.409.221 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers/ONNX, no documentada por el autor) |
| Idiomas soportados | en (ingles, segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder de tipo BERT con 110,4 millones de parametros, derivado de PubMedBERT mediante un proceso de adaptacion de tokenizador y entrenamiento continuo con mascara de palabras completas (whole word masking) sobre datos combinados (checkpoint Mardiyyah/CeLLaTe-tapt-pubmedbert-tokenizer-adapted-wwmask-combinedData). Sobre esa base se aplica un ajuste fino supervisado para token classification con etiquetas en formato IOB y dos clases de entidad, segun el dataset OTAR3088/CeLLaTe-ner-2class-iob_final.

Los hiperparametros de entrenamiento documentados son: learning rate 3,88548620843886e-05, batch de entrenamiento 16 con acumulacion de gradiente de 2 pasos (batch efectivo 32), optimizador AdamW con betas (0,9, 0,999) y epsilon 1e-08, scheduler lineal con warmup ratio 0,03, 20 epocas, seed 3407 y precision mixta nativa (AMP). El entrenamiento se realizo con Transformers 4.48.2, PyTorch 2.4.1+cu121, Datasets 3.0.2 y Tokenizers 0.21.0. No se documenta el numero total de tokens de entrenamiento ni la composicion detallada del dataset, ni si hubo etapas de RLHF o DPO (no aplicables en un modelo discriminativo de este tipo).

## Capacidades

- Reconocimiento de entidades nombradas (NER) en textos biomedicos y cientificos, con esquema IOB de dos clases.
- Clasificacion a nivel de token (token classification), no generacion de texto.
- Extraccion de entidades para pipelines de informacion estructurada en literatura medica.
- Procesamiento de texto en ingles exclusivamente (segun la model card).
- No soporta tool calling ni function calling (no es un modelo generativo).
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue: no disponible; solo se declara ingles.

## Casos de uso

- Extraccion de entidades en articulos de PubMed: el modelo puede procesar abstracts y textos completos para identificar las dos clases de entidad definidas en el dataset de entrenamiento, alimentando bases de datos estructuradas de investigacion biomedica.
- Anonimizacion y desidentificacion de informes clinicos: en combinacion con un esquema de etiquetas adecuado, puede detectar menciones que requieran enmascaramiento en textos medicos en ingles, gracias a su base PubMedBERT adaptada al dominio.
- Construccion de grafos de conocimiento biomedicos: las entidades extraidas por el modelo pueden servir como nodos en pipelines de relation extraction y construccion de ontologias, con un coste computacional muy bajo (110 M de parametros).
- Preprocesamiento en sistemas de revision sistematica: el modelo puede etiquetar automaticamente entidades en grandes volumenes de literatura para priorizar cribado, al ser desplegable en CPU o GPU modesta.
- Enriquecimiento de historiales electronicos de salud (EHR): integrado como componente de un pipeline NLP, permite estructurar notas clinicas en ingles antes de su analisis posterior.
- Servicio de inferencia de bajo coste en produccion: al ocupar 0,4 GB en safetensors, puede desplegarse en contenedores pequenos o funciones serverless para tareas de etiquetado por lotes.
- Baseline para experimentos academicos de NER biomedico: sirve como punto de partida reproducible (hiperparametros y seed documentados) para comparaciones en investigacion.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de evaluacion (epoca 6, mejor micro F1):

| Metrica | Valor |
|---|---|
| Loss | 0,1149 |
| Precision | 0,7696 |
| Recall | 0,7853 |
| Micro F1 | 0,7774 |
| Weighted F1 | 0,7778 |
| Macro F1 | 0,7857 |
| Accuracy | 0,9841 |

Evolucion por epoca (seleccion):

| Epoca | Validation loss | Precision | Recall | Micro F1 | Accuracy |
|---|---|---|---|---|---|
| 1 | 0,0622 | 0,7545 | 0,7372 | 0,7457 | 0,9827 |
| 4 | 0,1046 | 0,7710 | 0,7673 | 0,7691 | 0,9836 |
| 6 | 0,1153 | 0,7696 | 0,7853 | 0,7774 | 0,9841 |
| 7 | 0,1118 | 0,7570 | 0,7980 | 0,7769 | 0,9842 |
| 9 | 0,1344 | 0,7805 | 0,7571 | 0,7686 | 0,9835 |

No se han publicado resultados comparativos con otros modelos (el model-index esta vacio) ni benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo discriminativo de NER.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,45 GB de pesos mas overhead de activaciones; en fp16 alrededor de 0,22 GB.
- Cabe holgadamente en cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU para lotes pequenos.
- GPU recomendadas para alto throughput: A100, H100 o L4 para procesamiento por lotes a gran escala; para uso individual basta una GPU de gama media.
- Opciones de despliegue: transformers (pipeline de token-classification), ONNX Runtime, Text Embeddings Inference no aplica; vLLM y llama.cpp no estan orientados a este tipo de modelo. Es compatible con endpoints de Hugging Face (tag endpoints_compatible).
- Latencia y throughput: no disponibles en la informacion proporcionada; por tamano, se espera latencia de milisegundos por secuencia corta en GPU moderna, pero no hay medicion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CeLLaTe-ner-2class-pubmedbert-final-model1 | 110,4 M | no disponible | NER biomedico (2 clases, IOB) | Apache 2.0 | Hugging Face |
| PubMedBERT (base) | ~110 M | 512 tokens (tipico en BERT) | Modelo de lenguaje de dominio biomedico, requiere fine-tuning | MIT (Microsoft) | Hugging Face |
| BioBERT | ~110 M | 512 tokens (tipico en BERT) | Modelo de dominio biomedico, requiere fine-tuning | Apache 2.0 | GitHub / Hugging Face |
| SciBERT | ~110 M | 512 tokens (tipico en BERT) | Modelo de dominio cientifico, requiere fine-tuning | Apache 2.0 | Hugging Face |

La comparacion directa de rendimiento con estos modelos no esta disponible, ya que el autor no publica resultados frente a alternativas y los conjuntos de evaluacion pueden diferir.

## Limitaciones y advertencias

- La model card no documenta los usos previstos ni las limitaciones ("More information needed"), por lo que el alcance real del modelo debe inferirse del dataset de entrenamiento.
- El esquema de dos clases no se especifica en la informacion disponible; no se conocen que entidades concretas detecta.
- Solo se declara soporte de ingles; el rendimiento en otros idiomas no esta evaluado.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de falsos positivos y falsos negativos en la extraccion de entidades (precision 0,7696 y recall 0,7853 en evaluacion).
- El modelo se entreno durante 20 epocas pero solo se documentan resultados hasta la epoca 9; el checkpoint final puede no corresponder al mejor punto de validacion.
- Posibles sesgos heredados de los datos de PubMed y del corpus de entrenamiento continuo, no analizados por el autor.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre el dataset subyacente impide verificar restricciones adicionales de los datos de entrenamiento.
- No apto para generacion de texto, dialogo ni tareas agenticas.
- El numero de descargas (40) y likes (0) indica adopcion muy baja; no hay validacion independiente del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OTAR3088/CeLLaTe-ner-2class-pubmedbert-final-model1
- Modelo base: https://huggingface.co/Mardiyyah/CeLLaTe-tapt-pubmedbert-tokenizer-adapted-wwmask-combinedData
- Dataset de entrenamiento: OTAR3088/CeLLaTe-ner-2class-iob_final (referenciado en la model card; no se proporciona URL directa en la informacion disponible)
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.

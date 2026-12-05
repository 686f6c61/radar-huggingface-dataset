# OTAR3088/CeLLaTe-ner-3class-PubMedBERT-with-vague-baseline

## Resumen

CeLLaTe-ner-3class-PubMedBERT-with-vague-baseline es un modelo de reconocimiento de entidades nombradas (NER) especializado en el dominio biomedico, desarrollado por el usuario OTAR3088. Se trata de un ajuste fino (fine-tuning) del modelo base microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext, un BERT entrenado sobre literatura biomedica, sobre el conjunto de datos OTAR3088/CeLLaTe_with_vague1.0_IOB. El modelo realiza clasificacion de tokens (token-classification) en tres clases de entidades, con la particularidad de incluir una etiqueta "vague" (imprecisa) segun indica el nombre del checkpoint.

El modelo resuelve la tarea de extraer y clasificar entidades en textos biomedicos en ingles, un caso de uso habitual en procesamiento de lenguaje natural clinico y de investigacion. Con 108.897.031 parametros, es un modelo compacto tipo BERT-base que puede desplegarse en hardware modesto. Su relevancia radica en la especializacion de dominio y en la inclusion de la etiqueta "vague", que permite manejar menciones ambiguas o imprecisas de entidades, un fenomeno frecuente en textos clinicos.

La informacion disponible sobre el modelo es limitada: la model card esta generada automaticamente y contiene secciones sin completar ("More information needed"). Los datos de rendimiento se limitan al conjunto de evaluacion declarado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), base model BiomedBERT |
| Parametros totales | 108.897.031 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (tipica de BERT-base: 512 tokens, no confirmado en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura BERT (Bidirectional Encoder Representations from Transformers), concretamente en la variante BiomedBERT-base-uncased-abstract-fulltext de Microsoft, que fue preentrenada sobre resumenes y textos completos de literatura biomedica. Sobre esta base se realizo un ajuste fino para token-classification con tres clases de entidades mas la etiqueta "vague".

El entrenamiento se llevo a cabo sobre el dataset OTAR3088/CeLLaTe_with_vague1.0_IOB con los siguientes hiperparametros: learning rate de 2e-05, batch size de entrenamiento de 16 (32 con acumulacion de gradientes de 2), optimizador AdamW con betas (0.9, 0.999) y epsilon 1e-08, scheduler lineal con warmup ratio de 0.01, 20 epocas y precision mixta nativa (AMP). Se utilizo la semilla 3407. Las versiones de framework fueron Transformers 4.48.2, PyTorch 2.4.1+cu121, Datasets 3.0.2 y Tokenizers 0.21.0. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre la composicion detallada del dataset.

## Capacidades

- Reconocimiento de entidades nombradas (NER) en textos biomedicos en ingles, con clasificacion en tres clases de entidades.
- Manejo de una etiqueta adicional "vague" para menciones imprecisas o ambiguas de entidades.
- Clasificacion a nivel de token (token-classification) sobre secuencias de texto.
- Especializacion en vocabulario y estilo de literatura biomedica gracias al preentrenamiento de BiomedBERT.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales.
- Modelo unicamente de texto y en ingles; sin capacidades multilingues documentadas.

## Casos de uso

- Extraccion de entidades biomedicas en articulos cientificos: el modelo puede procesar resumenes y textos completos de PubMed para identificar y clasificar menciones de entidades, aprovechando el preentrenamiento de BiomedBERT sobre este mismo dominio.
- Anotacion asistida de corpus clinicos: util como preanotador en flujos de etiquetado humano, reduciendo el esfuerzo manual al clasificar tokens con tres clases de entidades y la etiqueta "vague".
- Normalizacion de terminos en bases de datos biomedicales: identificar menciones de entidades en registros textuales para enlazarlas con ontologias o vocabularios controlados.
- Procesamiento de informes clinicos en ingles: extraer entidades relevantes de notas o informes, con la ventaja de que la etiqueta "vague" permite marcar menciones ambiguas para revision posterior.
- Investigacion en NLP biomedico: servir como baseline o punto de comparacion en experimentos de NER sobre el dataset CeLLaTe, dado que el checkpoint se genero explicitamente como variante "with vague baseline".
- Filtrado y enriquecimiento de literatura cientifica: clasificar entidades en grandes volumenes de texto biomedico para tareas de mineria de conocimiento o busqueda semantica.
- Integracion en pipelines de extraccion de informacion: al ser un modelo BERT-base compacto (0.4 GB de repositorio), puede desplegarse en infraestructura modesta para el preprocesado de textos antes de etapas posteriores.

## Benchmarks y rendimiento

Los unicos datos disponibles son los declarados por el autor en la model card sobre el conjunto de evaluacion. El model-index no contiene resultados adicionales (lista vacia).

| Metrica | Valor (epoca 5, mejor checkpoint declarado) |
|---|---|
| Loss | 0.0983 |
| Precision | 0.6577 |
| Recall | 0.6520 |
| Micro F1 | 0.6548 |
| Weighted F1 | 0.6551 |
| Macro F1 | 0.6531 |
| Accuracy | 0.9777 |

Evolucion durante el entrenamiento (extracto):

| Epoca | Validation loss | Precision | Recall | Micro F1 | Macro F1 | Accuracy |
|---|---|---|---|---|---|---|
| 1.0 | 0.0894 | 0.5972 | 0.5962 | 0.5967 | 0.6007 | 0.9745 |
| 3.0 | 0.0832 | 0.6312 | 0.6520 | 0.6414 | 0.6424 | 0.9768 |
| 5.0 | 0.0975 | 0.6577 | 0.6520 | 0.6548 | 0.6531 | 0.9777 |
| 7.0 | 0.1136 | 0.6616 | 0.6512 | 0.6564 | 0.6514 | 0.9770 |
| 8.0 | 0.1337 | 0.6857 | 0.6135 | 0.6476 | 0.6454 | 0.9764 |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de los anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, aproximadamente 0.44 GB para los pesos (108.9 M de parametros); en FP16, alrededor de 0.22 GB. El consumo real en inferencia depende del tamano del lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; una NVIDIA RTX 4090 o A100 esta sobredimensionada para este modelo, aunque puede usarse para procesar lotes grandes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1060 6 GB, RTX 3060, RTX 4060, etc.), e incluso en CPU para volumenes moderados.
- Opciones de despliegue: transformers (pipeline de token-classification), TGI (Text Generation Inference no aplica a clasificacion; usar soluciones de inferencia de transformers), ONNX Runtime, y potencialmente llama.cpp no es aplicable por ser un modelo BERT de clasificacion. El tag endpoints_compatible sugiere compatibilidad con los endpoints de Hugging Face.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas. Como referencia cualitativa, el modelo se puede situar frente a:

| Modelo | Parametros | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|
| CeLLaTe-ner-3class-PubMedBERT-with-vague-baseline | 108.9 M | Biomedico (en) | apache-2.0 | Hugging Face |
| microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext | ~110 M | Biomedico (en) | no disponible en la informacion | Hugging Face (modelo base) |
| BERT-base-uncased (Google) | ~110 M | General (en) | apache-2.0 | Hugging Face |

No se dispone de resultados de rendimiento de los modelos alternativos en la informacion proporcionada para comparar metricas.

## Limitaciones y advertencias

- La model card esta generada automaticamente y las secciones de descripcion, usos previstos y datos de entrenamiento estan sin completar ("More information needed"), lo que dificulta evaluar su idoneidad en produccion.
- El modelo solo soporta ingles; no se ha documentado soporte multilingue.
- El rendimiento declarado es moderado: Micro F1 de 0.6548 y Macro F1 de 0.6531 en el conjunto de evaluacion, lo que indica margen de mejora y riesgo de errores en la extraccion de entidades.
- La precision y el recall estan equilibrados (~0.65), pero un F1 en torno a 0.65 implica una tasa notable de falsos positivos y falsos negativos en la tarea de NER.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento ni sobre la composicion del corpus CeLLaTe.
- Riesgo de alucinacion no aplica en sentido estricto (es un modelo de clasificacion, no generativo), pero si existe riesgo de clasificaciones erroneas o de etiquetar tokens de forma inconsistente.
- La licencia apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones de los datos de entrenamiento (dataset CeLLaTe) antes de un despliegue comercial.
- No se ha documentado la longitud maxima de contexto soportada; asumir la de BERT-base (512 tokens) es una suposicion no confirmada.
- El checkpoint se creo como variante "with vague baseline", por lo que su comportamiento esta ligado a la definicion concreta de la etiqueta "vague" del dataset, que no se detalla en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OTAR3088/CeLLaTe-ner-3class-PubMedBERT-with-vague-baseline
- Modelo base: https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract-fulltext
- Dataset de entrenamiento: https://huggingface.co/datasets/OTAR3088/CeLLaTe_with_vague1.0_IOB
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la busqueda web proporcionada.

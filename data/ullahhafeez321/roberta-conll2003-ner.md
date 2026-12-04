# ullahhafeez321/roberta-conll2003-ner

## Resumen

RoBERTa CoNLL-2003 NER es un modelo encoder-only basado en `FacebookAI/roberta-base` y ajustado finamente para reconocimiento de entidades nombradas (NER) en ingles. Lo publica el usuario ullahhafeez321 en Hugging Face y resuelve la tarea de token classification sobre el esquema clasico de cuatro tipos de entidad: persona (PER), organizacion (ORG), localizacion (LOC) y miscelanea (MISC), con etiquetado BIO.

El modelo parte de los pesos preentrenados de RoBERTa base (124 millones de parametros, arquitectura transformer encoder) y se afina sobre el dataset `lhoestq/conll2003`, la version de referencia de CoNLL-2003 en el ecosistema Hugging Face. La longitud maxima de secuencia configurada es de 256 tokens, suficiente para frases y parrafos cortos, pero no para documentos largos.

Su relevancia es practica: ofrece un extractor de entidades ligero, con licencia MIT y pesos en safetensors, que se puede desplegar en CPU o en GPU de consumo con latencia baja. Reporta un F1 de 0,946 en validacion y 0,899 en test, cifras competitivas para un modelo de este tamano en la tarea NER estandar en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (RoBERTa base) |
| Parametros totales | 124.061.961 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (maxima secuencia configurada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posible via herramientas externas, no documentada por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-only con la arquitectura de RoBERTa base: 12 capas, atencion multi-cabeza completa y embeddings de 768 dimensiones, inicializado desde `FacebookAI/roberta-base`. Sobre esa base se anade una cabeza de clasificacion token a token con 9 etiquetas (O, B-PER, I-PER, B-ORG, I-ORG, B-LOC, I-LOC, B-MISC, I-MISC).

El ajuste fino se realizo con el `Trainer` de Hugging Face Transformers sobre `lhoestq/conll2003`. El alineamiento de etiquetas a nivel de palabra se hace asignando la etiqueta al primer subtoken de cada palabra y enmascarando los subtokens de continuacion y los tokens especiales con el ID `-100`, de modo que no contribuyen a la perdida. La model card no detalla hiperparametros de entrenamiento (learning rate, epochs, batch size), composicion exacta del dataset ni si hubo etapas de RLHF o DPO; al ser una tarea discriminativa de token classification, no se espera alineamiento por preferencias.

## Capacidades

- Reconocimiento de entidades nombradas en ingles con esquema BIO de cuatro tipos: PER, ORG, LOC y MISC.
- Clasificacion token a token con agregacion de subtokens (compatible con `aggregation_strategy` del pipeline de Transformers).
- Extraccion de entidades en frases y parrafos de hasta 256 tokens.
- Integracion directa con el pipeline `token-classification` de Hugging Face.
- Compatible con `endpoints_compatible`, lo que permite desplegarlo en Inference Endpoints de Hugging Face.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni comportamiento agentico: es un modelo puramente extractivo.

## Casos de uso

- Extraccion de entidades en articulos periodisticos: dado un parrafo de hasta 256 tokens, el modelo devuelve las personas, organizaciones y localizaciones mencionadas, utiles para indexacion y busqueda semantica.
- Anonimizacion y enmascarado de datos personales (PII): se detectan nombres de persona y organizaciones para sustituirlos por marcadores antes de almacenar o compartir textos, como paso previo a cumplimiento de normativa de proteccion de datos.
- Enriquecimiento de bases de datos de clientes: procesar correos o notas de soporte para poblar campos estructurados (empresa, ciudad) de un CRM de forma automatica.
- Preprocesado para pipelines de RAG: extraer entidades de documentos para construir indices por entidad y mejorar la recuperacion de fragmentos relevantes.
- Analisis de noticias financieras: identificar organizaciones y localizaciones en titulares y sumarios para alimentar paneles de seguimiento de empresas.
- Etiquetado asistido en anotacion de corpus: usar las predicciones como preanotacion en herramientas de anotacion humana, reduciendo el esfuerzo de etiquetado manual en proyectos NER en ingles.
- Moderacion y monitorizacion de contenido: detectar menciones a organizaciones o personas en flujos de texto para clasificacion y alerta temprana.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card sobre el dataset CoNLL-2003:

| Conjunto | Loss | Precision | Recall | F1 | Accuracy |
|---|---|---|---|---|---|
| Validacion | 0,0459 | 0,9424 | 0,9498 | 0,9461 | 0,9907 |
| Test | 0,1531 | 0,8865 | 0,9115 | 0,8988 | 0,9791 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,5 GB (124 M de parametros), mas overhead de activaciones para secuencias de 256 tokens.
- En fp16 o bf16: aproximadamente 0,25 GB de pesos, holgadamente dentro de cualquier GPU de consumo.
- Cabe en CPU: es viable para inferencia en servidor sin GPU con throughput moderado para lotes pequenos.
- GPU recomendadas: cualquier GPU moderna sirve; para alto throughput, A100, H100 o L4; para desarrollo y pruebas, RTX 4090, RTX 3090 o incluso GPUs de gama media.
- Opciones de despliegue: pipeline de Transformers, Text Generation Inference no aplica (no es generativo), vLLM no aplica, pero si es compatible con Hugging Face Inference Endpoints, ONNX Runtime y TorchScript tras exportacion; tambien se puede servir con FastAPI envolviendo el pipeline.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos por frase en GPU y de decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 CoNLL-2003 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ullahhafeez321/roberta-conll2003-ner | 124 M | 256 | 0,899 (reportado) | MIT | Hugging Face |
| dslim/bert-base-NER | 108 M | 512 | no disponible en esta ficha | MIT | Hugging Face |
| Jean-Baptiste/roberta-large-ner-english | 355 M | 512 | no disponible en esta ficha | MIT | Hugging Face |

Las cifras de los modelos alternativos no se han verificado en la informacion proporcionada; se indican como referencia de categoria y deben contrastarse en sus respectivas model cards.

## Limitaciones y advertencias

- Solo ingles: no se ha entrenado ni evaluado en otros idiomas, por lo que su uso en castellano producira resultados degradados.
- Ventana de 256 tokens: textos mas largos deben dividirse en fragmentos, con riesgo de perder entidades que crucen la frontera entre fragmentos.
- Esquema de etiquetas limitado a cuatro tipos (PER, ORG, LOC, MISC); no cubre entidades como fechas, cantidades, productos o eventos.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y falsos negativos en la deteccion de entidades, especialmente en dominios alejados de CoNLL-2003 (texto periodistico de finales de los 90).
- Sesgos potenciales heredados del corpus CoNLL-2003 y de los datos de preentrenamiento de RoBERTa; no se documenta ninguna evaluacion de sesgo en la model card.
- Licencia MIT: permite uso comercial y modificacion, pero conviene revisar las condiciones del dataset CoNLL-2003 y de los pesos base de RoBERTa para usos derivados.
- Sin datos de hiperparametros ni de composicion del dataset de entrenamiento, lo que dificulta reproducir el ajuste fino.
- Modelo con muy pocas descargas y sin likes en el momento de la ficha; no hay evidencia de validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ullahhafeez321/roberta-conll2003-ner
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Dataset de entrenamiento: https://huggingface.co/datasets/lhoestq/conll2003
- Paper de RoBERTa: https://arxiv.org/abs/1907.11692
- Paper de CoNLL-2003: https://arxiv.org/abs/cond-mat/0305212 (referencia original de la tarea NER en CoNLL-2003)

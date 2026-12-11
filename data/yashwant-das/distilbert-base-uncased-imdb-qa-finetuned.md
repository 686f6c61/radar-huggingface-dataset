# yashwant-das/distilbert-base-uncased-imdb-qa-finetuned

## Resumen

distilbert-base-uncased-imdb-qa-finetuned es un modelo de question answering extractivo (extractive QA) desarrollado por el usuario yashwant-das, obtenido mediante fine-tuning de distilbert/distilbert-base-uncased sobre el IMDB Movies Dataset de Kaggle. El modelo responde preguntas de tipo factual (presupuesto, recaudacion, genero, fecha de estreno y descripcion) extrayendo el fragmento de respuesta directamente de un contexto estructurado de metadatos de peliculas. Resuelve un problema acotado: la extraccion de campos concretos de fichas de peliculas en ingles, sin generacion libre de texto.

Arquitectonicamente es un transformer encoder-only de tipo DistilBERT (destilacion de BERT base) con una cabeza de question answering que predice logits de inicio y fin sobre el contexto. Cuenta con unos 66 millones de parametros y una longitud maxima de secuencia de 512 tokens, aunque fue entrenado con max_length=384 y doc_stride=128. Su relevancia es practica: demuestra como un modelo pequeno y ligero puede especializarse en extraccion de entidades estructuradas con un coste computacional minimo, ejecutable en CPU o GPU de consumo.

El modelo se publico en diciembre de 2026 bajo licencia Apache 2.0 y esta pensado exclusivamente para contextos en ingles con el formato de plantilla del dataset de entrenamiento. No es un modelo conversacional ni generativo: es un extractor de spans entrenado sobre 50.890 ejemplos SQuAD-style generados a partir de registros de peliculas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder-only) con cabeza de question answering (DistilBertForQuestionAnswering) |
| Parametros totales | Aproximadamente 66 millones (no confirmado en la model card; valor estandar de DistilBERT base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens maximos; entrenado con max_length=384 y doc_stride=128 |
| Tipos de cuantizacion | No disponible (pesos safetensors en fp32; admite cuantizacion dinamica via PyTorch y conversion a ONNX, no documentada por el autor) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de DistilBERT, una version destilada de BERT base que conserva el 97 por ciento del rendimiento de BERT con un 40 por ciento menos de parametros y un 60 por ciento mas rapida segun el paper original de destilacion. Sobre esa base se anade una cabeza de question answering que produce dos vectores de logits (inicio y fin) sobre los tokens del contexto, permitiendo la extraccion de un span continuo como respuesta. El tokenizador es WordPiece en minusculas (uncased).

El entrenamiento se realizo con el Trainer de Hugging Face (transformers 4.57.6) sobre Apple MPS durante 2 epocas y 8.906 pasos globales, con learning rate 3e-5, batch size 8, weight decay 0.01 y evaluacion por epoca. El dataset se construyo convirtiendo cada registro del IMDB Movies Dataset en una cadena de contexto con titulo, genero, fecha de estreno, presupuesto, recaudacion y sinopsis, y emparejandola con cinco tipos de pregunta (budget, revenue, genre, release date, description). El total es de 50.890 ejemplos SQuAD-style divididos en 35.623 de entrenamiento (70 por ciento), 5.089 de validacion (10 por ciento) y 10.178 de test (20 por ciento). No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Question answering extractivo: devuelve el span exacto del contexto que responde a la pregunta, con logits de inicio y fin.
- Extraccion de campos estructurados de peliculas: presupuesto, recaudacion, genero, fecha de estreno y descripcion.
- Procesamiento de contextos de hasta 512 tokens con ventana deslizante (doc_stride=128) para contextos mas largos que 384 tokens.
- Inferencia en ingles unicamente, con tokenizacion uncased.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo generativo: no produce texto libre, solo extrae fragmentos del contexto proporcionado.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Extraccion automatizada de metadatos de peliculas: dado un catalogo con fichas en el formato de plantilla del dataset, el modelo recupera presupuesto, recaudacion o fecha de estreno de forma directa, sin necesidad de expresiones regulares ni parsers ad hoc.
- Enriquecimiento de bases de datos cinematograficas: se puede integrar en un pipeline que reciba descripciones textuales de peliculas y rellene campos estructurados de forma automatica, aprovechando que el modelo fue entrenado exactamente para ese formato.
- Construccion de motores de busqueda de fichas: combinado con un retriever que seleccione el contexto relevante, el modelo responde preguntas factuales sobre una pelicula concreta con bajo coste computacional.
- Prototipado rapido de asistentes de catalogo: al ser un modelo de 66 millones de parametros, se puede desplegar en CPU para demos y pruebas de concepto de sistemas de consulta sobre datos estructurados.
- Validacion de datos en pipelines ETL: el modelo puede usarse para verificar que un campo extraido de una ficha coincide con el texto de origen, actuando como comprobador de consistencia.
- Educacion y experimentacion: sirve como ejemplo didactico de fine-tuning de DistilBERT para QA extractivo, con hiperparametros y procedimiento documentados, util para cursos y talleres de NLP.
- Extraccion de entidades en dominios con plantilla similar: si se reformatean otros datos estructurados (por ejemplo, fichas de productos o eventos) al mismo esquema de contexto, el modelo puede adaptarse con un fine-tuning adicional minimo.

## Benchmarks y rendimiento

La model card solo publica perdidas de entrenamiento y validacion, no metricas estandar de QA como Exact Match o F1:

| Metrica | Valor |
|---|---|
| Training loss (epoca 1) | 0.0031 |
| Validation loss (epoca 1) | 0.001772 |
| Training loss (epoca 2) | 0.0000 |
| Validation loss (epoca 2) | 0.001774 |
| Training loss final | 0.0257 |
| Tiempo de entrenamiento | 1095.32 s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, SQuAD F1/EM) en la informacion disponible. Las perdidas de validacion casi identicas entre epocas sugieren un ajuste rapido al formato de plantilla, pero no permiten estimar el rendimiento en contextos fuera de distribucion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.3 GB en fp32 (tamano del repo), menos de 0.2 GB en fp16 o cuantizacion de 8 bits.
- GPU recomendadas: cualquier GPU moderna sirve; el modelo cabe holgadamente en GTX 1650, RTX 3060, RTX 4090, A100 o H100. La carga es despreciable en todas ellas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (pipeline question-answering), ONNX Runtime, TorchScript, y servidores de inferencia como TGI o vLLM (aunque vLLM esta optimizado para modelos generativos y no es la opcion natural para QA extractivo). Tambien es viable en CPU con latencias de decenas de milisegundos por consulta.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia inferior a 50 ms por consulta en GPU y de orden de 100-300 ms en CPU, aunque son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yashwant-das/distilbert-base-uncased-imdb-qa-finetuned | ~66 M | 512 tokens | QA extractivo sobre metadatos IMDB | Apache 2.0 | Hugging Face |
| distilbert/distilbert-base-uncased | ~66 M | 512 tokens | Modelo base preentrenado, sin cabeza de QA | Apache 2.0 | Hugging Face |
| distilbert-base-uncased-finetuned-imdb (huggingface-course) | ~66 M | 512 tokens | Modelo de lenguaje causal (MLM adaptado), no QA | Apache 2.0 | Hugging Face |
| bert-base-uncased | ~110 M | 512 tokens | Modelo base preentrenado, sin cabeza de QA | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo (F1/EM) entre estos modelos en la informacion proporcionada. La diferencia principal frente a las alternativas es la especializacion en QA extractivo sobre un esquema concreto de metadatos de peliculas, mientras que los demas son modelos base o de lenguaje general.

## Limitaciones y advertencias

- Dominio y formato restringidos: el modelo fue entrenado sobre pares QA sinteticos generados a partir de plantillas de metadatos; su precision puede caer drasticamente en preguntas de dominio abierto o en contextos con estructura distinta a la plantilla de entrenamiento.
- Solo ingles y texto uncased: no soporta otros idiomas ni distinciones de mayusculas.
- Longitud limitada: contextos superiores a 384 tokens dependen de truncamiento con ventana deslizante hasta el limite de 512 tokens de DistilBERT; informacion mas alla de ese limite se pierde.
- Sesgos heredados: las predicciones pueden reflejar sesgos del modelo base distilbert-base-uncased y del IMDB Movies Dataset de Kaggle.
- Riesgo de alucinacion bajo: al ser extractivo, no inventa texto, pero puede devolver spans incorrectos o sin sentido cuando la respuesta no esta en el contexto o el formato no coincide.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene validar el modelo en el dominio concreto antes de produccion.
- Sin metricas de calidad publicadas (F1/EM): no es posible evaluar su rendimiento real en test a partir de la model card.
- Sin mantenimiento ni comunidad: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yashwant-das/distilbert-base-uncased-imdb-qa-finetuned
- Modelo base distilbert-base-uncased: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset IMDB Movies Dataset (Kaggle): https://www.kaggle.com/datasets/ashpalsingh1525/imdb-movies-dataset
- Modelo relacionado distilbert-base-uncased-finetuned-imdb (huggingface-course): https://huggingface.co/huggingface-course/distilbert-base-uncased-finetuned-imdb
- Ficha de distilbert-base-uncased en Microsoft Foundry: https://ai.azure.com/catalog/models/distilbert-base-uncased

# UMCU/MedRoBERTa.nl_MeSH_biencoder_OnlineContrastive

## Resumen
MedRoBERTa.nl_MeSH_biencoder_OnlineContrastive es un modelo de embeddings de frases (sentence-transformers) especializado en texto biomedico en neerlandes. Lo desarrolla el UMCU (University Medical Center Utrecht) a partir del modelo base CLTL/MedRoBERTa.nl, un RoBERTa adaptado al dominio medico neerlandes. El modelo se ha afinado con la perdida OnlineContrastiveLoss sobre un conjunto de 445.355 ejemplos derivado del dataset UMCU/PubmedAbstracts_Dutch_v1_with_MeSH, lo que lo orienta a tareas de similitud semantica y recuperacion de informacion en el ambito clinico.

Con 125.978.112 parametros, es un modelo compacto de tipo encoder que produce embeddings densos de una sola pasada, adecuado para indexacion y busqueda semantica a gran escala. Su relevancia actual radica en la escasez de modelos de embeddings especializados en biomedicina en neerlandes, un idioma con menos recursos que el ingles dentro del dominio clinico.

El modelo se distribuye bajo licencia Apache 2.0 en formato safetensors, es compatible con Text Embeddings Inference y con endpoints de Hugging Face, y esta pensado para pipelines de sentence-similarity y feature-extraction.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo RoBERTa (base CLTL/MedRoBERTa.nl) |
| Parametros totales | 125.978.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | neerlandes (nl) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura RoBERTa, un transformer encoder con atencion bidireccional, heredada del modelo base CLTL/MedRoBERTa.nl, que a su vez parte de un RoBERTa preentrenado y continua el preentrenamiento con corpus biomedico en neerlandes. Sobre esa base se ha realizado un ajuste fino con la libreria sentence-transformers para producir embeddings de frases comparables mediante similitud coseno.

El entrenamiento utiliza OnlineContrastiveLoss, una funcion de perdida contrastiva que genera pares positivos y negativos en linea durante el entrenamiento, sobre un conjunto de 445.355 ejemplos construido a partir de resumenes de PubMed en neerlandes anotados con terminos MeSH (dataset UMCU/PubmedAbstracts_Dutch_v1_with_MeSH). No se dispone de informacion sobre el numero exacto de pasos, el tamano de lote ni la composicion detallada del dataset mas alla de su origen. El modelo se ha generado con el framework de entrenamiento de sentence-transformers (tag generated_from_trainer).

## Capacidades
- Generacion de embeddings densos de frases y parrafos en neerlandes biomedico.
- Similitud semantica entre textos clinicos y cientificos (pipeline sentence-similarity).
- Extraccion de caracteristicas (feature-extraction) para pipelines de recuperacion.
- Busqueda semantica y recuperacion de informacion sobre literatura biomedica y resumenes de PubMed.
- Vinculacion de textos con terminos MeSH, dado el dataset de entrenamiento anotado con MeSH.
- No soporta tool calling ni function calling (es un encoder, no un modelo generativo).
- No soporta razonamiento multi-paso ni agentes; su uso es como componente de recuperacion.
- Capacidades multilingues limitadas al neerlandes; no se ha entrenado para otros idiomas.
- No dispone de modo de razonamiento (thinking) ni de capacidades de vision o audio.

## Casos de uso
- Busqueda semantica en repositorios de literatura biomedica en neerlandes: indexar resumenes y recuperar los mas similares a una consulta clinica mediante embeddings y similitud coseno.
- Deduplicacion y agrupacion de articulos cientificos: comparar embeddings de resumenes para detectar publicaciones duplicadas o tematicamente equivalentes en una base de datos hospitalaria.
- Sistemas de recomendacion de articulos: sugerir publicaciones relacionadas a un investigador a partir del embedding de su ultimo trabajo.
- Clasificacion y enrutamiento de documentacion clinica: usar los embeddings como entrada de un clasificador ligero para asignar especialidades o categorias a informes en neerlandes.
- Enriquecimiento con terminologia MeSH: emparejar fragmentos de texto con descriptores MeSH mediante similitud entre el embedding del texto y el de la etiqueta, apoyandose en el dataset de entrenamiento anotado.
- Recuperacion aumentada (RAG) en asistentes clinicos en neerlandes: actuar como retriever sobre una base de guias y protocolos medicos antes de pasar el contexto a un modelo generativo.
- Analisis de similitud entre historiales o notas clinicas para estudios retrospectivos, agrupando pacientes o casos con descripciones semanticamente cercanas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB de pesos, con overhead adicional de activaciones segun el tamano de lote.
- En fp16 o bf16, los pesos ocupan aproximadamente 0,25 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para lotes pequenos; RTX 3060, RTX 4090, A100 o H100 para indexacion masiva en paralelo.
- Cabe en GPU consumer (por ejemplo, GTX 1650, RTX 2060 en adelante) e incluso puede ejecutarse en CPU para volumenes moderados.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (TEI), Hugging Face Inference Endpoints (endpoints_compatible) y servidores compatibles con la API de sentence-transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al tratarse de un encoder de 126 M de parametros, se espera un throughput alto en GPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UMCU/MedRoBERTa.nl_MeSH_biencoder_OnlineContrastive | 125.978.112 | no disponible | neerlandes | Apache 2.0 | Hugging Face, TEI |
| CLTL/MedRoBERTa.nl (modelo base) | no disponible | no disponible | neerlandes | no disponible | Hugging Face |
| Modelos de embeddings biomedicos en ingles (por ejemplo, familia PubMedBERT) | no disponible | no disponible | ingles | no disponible | Hugging Face |

La comparacion con alternativas de la misma categoria en neerlandes biomedico no esta disponible en la informacion proporcionada; el unico pariente directo documentado es el modelo base CLTL/MedRoBERTa.nl, del que este deriva por ajuste fino con sentence-transformers.

## Limitaciones y advertencias
- Entrenado exclusivamente en neerlandes; su rendimiento en otros idiomas, incluido el castellano, no esta garantizado.
- Es un encoder de embeddings, no un modelo generativo: no produce texto, no razona y no soporta tool calling.
- Riesgo de sesgo heredado del corpus de PubMed y de las anotaciones MeSH, que pueden infrarepresentar ciertas especialidades o poblaciones.
- Posible degradacion en textos clinicos muy especializados o con jerga local no presente en el corpus de entrenamiento.
- No se han publicado evaluaciones de benchmarks, por lo que el rendimiento real en tareas downstream debe validarse antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base CLTL/MedRoBERTa.nl y del dataset de origen.
- El modelo tiene pocas descargas y ningun like en el momento de la consulta, lo que sugiere una adopcion limitada y poca validacion externa.
- No se dispone de informacion sobre la longitud maxima de contexto soportada, lo que puede afectar a la fragmentacion de documentos largos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/UMCU/MedRoBERTa.nl_MeSH_biencoder_OnlineContrastive
- Modelo base: https://huggingface.co/CLTL/MedRoBERTa.nl
- Dataset de entrenamiento: https://huggingface.co/datasets/UMCU/PubmedAbstracts_Dutch_v1_with_MeSH
- Paper de Sentence-BERT (arxiv:1908.10084): https://arxiv.org/abs/1908.10084
- Paper referenciado en la model card (arxiv:2604.25374): https://arxiv.org/abs/2604.25374

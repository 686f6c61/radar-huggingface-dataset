# sergeyzh/BERTA

## Resumen

BERTA es un modelo de embeddings de frases para ruso e ingles desarrollado por el usuario de Hugging Face sergeyzh. Se obtiene mediante destilacion de embeddings del modelo ai-forever/FRIDA (1536 dimensiones, 24 capas) en sergeyzh/LaBSE-ru-turbo (768 dimensiones, 12 capas), lo que da como resultado un encoder BERT de 128 millones de parametros con embeddings de 768 dimensiones. El objetivo es ofrecer una alternativa ligera y rapida a FRIDA manteniendo buena parte de su calidad en tareas de similitud semantica, recuperacion y clasificacion en ruso.

El modelo resuelve el problema de desplegar embeddings de alta calidad en ruso con un coste computacional reducido: al reducir a la mitad las dimensiones y las capas respecto a FRIDA, el almacenamiento de vectores y la latencia de inferencia bajan de forma sustancial, lo que es relevante para sistemas de busqueda semantica, RAG y deduplicacion a gran escala. Mantiene el esquema de prefijos heredado de FRIDA y cambia el pooling de CLS a mean pooling, sin otras modificaciones de comportamiento.

Es relevante ahora porque los pipelines de recuperacion aumentada por generacion en ruso necesitan encoders eficientes y multilingues (ruso e ingles) con licencia permisiva (MIT). BERTA se posiciona como un encoder de 512 tokens de contexto, 768 dimensiones y 12 capas, con un rendimiento en ruMTEB cercano a FRIDA y claramente superior a alternativas multilingues genericas como multilingual-e5-large en tareas especificas de ruso, a una fraccion del coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (base_model: sergeyzh/LaBSE-ru-turbo), destilado de FRIDA |
| Parametros totales | 128.345.088 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | ruso (ru), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0.5 GB) |
| Dimension de embeddings | 768 |
| Capas | 12 |
| Pooling | mean pooling |
| Prefijos | heredados de FRIDA (categorize_entailment recomendado por defecto) |
| Libreria | sentence-transformers |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

BERTA es un encoder transformer de tipo BERT de 12 capas y 768 dimensiones de embedding, con 128.345.088 parametros. Se construye por destilacion de embeddings: el modelo profesor es ai-forever/FRIDA (1536 dimensiones, 24 capas) y el alumno es sergeyzh/LaBSE-ru-turbo, que actua como inicializacion y arquitectura de destino. La destilacion se realiza "en el maximo volumen posible", cubriendo embeddings de frases en ruso e ingles y el funcionamiento de los prefijos. El unico cambio de comportamiento respecto a FRIDA es el paso de CLS pooling a mean pooling.

Los datos de entrenamiento citados en la model card son IlyaGusev/gazeta, zloelias/lenta-ru, HuggingFaceFW/fineweb-2 y HuggingFaceFW/fineweb, es decir, corpus periodisticos en ruso y datos web multilingues. No se detalla el numero exacto de tokens ni la composicion porcentual del dataset, ni si hubo etapas de RLHF o DPO (no aplica a un encoder de similitud). La innovacion tecnica principal es la destilacion de embeddings con preservacion del esquema de prefijos de FRIDA, lo que permite reutilizar los mismos prefijos (search_query, search_document, paraphrase, categorize, categorize_entailment, entre otros) en un modelo la mitad de grande.

## Capacidades

- Generacion de embeddings de frases para similitud semantica (STS), con correlacion Pearson de 0,822 en RuSTSBenchmarkSTS.
- Identificacion de parafrasis (PI) y inferencia de lenguaje natural (NLI), con V-measure y MAP competitivos en ruMTEB.
- Clasificacion de textos: sentimiento, toxicidad, inapropiado, temas sensibles, titulares y resenas.
- Recuperacion de documentos (retrieval) y reranking, con NDCG@10 de 0,816 en RiaNewsRetrieval y MAP@10 de 0,752 en RuBQReranking.
- Clustering de pares de frases (P2P) en dominios de resenas, ciencia y noticias.
- Soporte de prefijos de tarea heredados de FRIDA para adaptar el embedding al caso de uso.
- Capacidad bilingue ruso-ingles, aunque el foco y los benchmarks son en ruso.
- No soporta tool calling, agentes, vision ni audio: es un encoder de embeddings, no un modelo generativo.

## Casos de uso

- Busqueda semantica en ruso: indexar documentos con prefijo search_document y consultas con search_query; los 768 dimensiones reducen el tamano del indice vectorial a la mitad respecto a FRIDA y mantienen NDCG@10 de 0,816 en RiaNewsRetrieval.
- RAG sobre corpus rusos: usar BERTA como retriever en pipelines de recuperacion aumentada por generacion con contexto de 512 tokens, adecuado para fragmentos de parrafo y pasajes de noticias.
- Deduplicacion y near-duplicate detection: comparar embeddings de articulos de gazeta o lenta-ru para eliminar contenido repetido en un corpus, con umbrales calibrados sobre la tarea STS.
- Moderacion de contenido: clasificar toxicidad e inapropiado con embeddings y un clasificador ligero encima, aprovechando la tarea TI (0,985-0,988) y la clasificacion de temas sensibles.
- Clasificacion de resenas y opiniones: usar el embedding como feature para sentimiento en resenas (RuReviewsClassification, 0,723 de accuracy) y resenas geograficas.
- Reranking de resultados de busqueda: reordenar los top-k de un retriever BM25 con similitud coseno de BERTA, con MAP@10 de 0,752 en RuBQReranking.
- Clustering de noticias y temas: agrupar titulares y articulos por similitud con V-measure de 0,738 en GeoreviewClusteringP2P.
- Sistemas bilingues ruso-ingles: alinear pares de frases entre ambos idiomas para traduccion o busqueda cross-lingual, aunque sin benchmarks publicados de cross-lingual.

## Benchmarks y rendimiento

Resultados en ruMTEB comparados con FRIDA, rubert-mini-frida, multilingual-e5-large-instruct y multilingual-e5-large (datos de la model card):

| Tarea | Metrica | FRIDA | BERTA | rubert-mini-frida | m-e5-large-instruct | m-e5-large |
|---|---|---|---|---|---|---|
| CEDRClassification | Accuracy | 0,646 | 0,622 | 0,552 | 0,500 | 0,448 |
| GeoreviewClassification | Accuracy | 0,577 | 0,548 | 0,464 | 0,559 | 0,497 |
| GeoreviewClusteringP2P | V-measure | 0,783 | 0,738 | 0,698 | 0,743 | 0,605 |
| HeadlineClassification | Accuracy | 0,890 | 0,891 | 0,880 | 0,862 | 0,758 |
| InappropriatenessClassification | Accuracy | 0,783 | 0,748 | 0,698 | 0,655 | 0,616 |
| KinopoiskClassification | Accuracy | 0,705 | 0,678 | 0,595 | 0,661 | 0,566 |
| RiaNewsRetrieval | NDCG@10 | 0,868 | 0,816 | 0,721 | 0,824 | 0,807 |
| RuBQReranking | MAP@10 | 0,771 | 0,752 | 0,711 | 0,717 | 0,756 |
| RuBQRetrieval | NDCG@10 | 0,724 | 0,710 | 0,654 | 0,692 | 0,741 |
| RuReviewsClassification | Accuracy | 0,751 | 0,723 | 0,658 | 0,686 | 0,653 |
| RuSTSBenchmarkSTS | Pearson | 0,814 | 0,822 | 0,803 | 0,840 | 0,831 |
| RuSciBenchGRNTIClassification | Accuracy | 0,699 | 0,690 | 0,625 | 0,651 | 0,582 |
| RuSciBenchGRNTIClusteringP2P | V-measure | 0,670 | 0,650 | 0,586 | 0,622 | 0,520 |
| RuSciBenchOECDClassification | Accuracy | 0,546 | 0,555 | 0,493 | 0,502 | 0,445 |
| RuSciBenchOECDClusteringP2P | V-measure | 0,566 | 0,556 | 0,507 | 0,528 | 0,450 |
| SensitiveTopicsClassification | Accuracy | 0,398 | 0,399 | 0,373 | 0,323 | 0,257 |
| TERRaClassification | Average Precision | 0,665 | 0,657 | 0,606 | 0,639 | 0,584 |

Agregados en ruMTEB:

| Tarea | Metrica | FRIDA | BERTA | rubert-mini-frida | m-e5-large-instruct | m-e5-large |
|---|---|---|---|---|---|---|
| Classification | Accuracy | 0,707 | 0,698 | 0,631 | 0,654 | 0,588 |
| Clustering | V-measure | 0,673 | 0,648 | no disponible | no disponible | no disponible |

Resultados en encodechka segun prefijo (de la model card):

| Prefijo | STS | PI | NLI | SA | TI |
|---|---|---|---|---|---|
| (ninguno) | 0,842 | 0,757 | 0,463 | 0,830 | 0,985 |
| search_query: | 0,853 | 0,767 | 0,479 | 0,825 | 0,987 |
| search_document: | 0,831 | 0,749 | 0,463 | 0,817 | 0,986 |
| paraphrase: | 0,847 | 0,778 | 0,446 | 0,825 | 0,986 |
| categorize: | 0,857 | 0,765 | 0,501 | 0,829 | 0,988 |
| categorize_sentiment: | 0,589 | 0,535 | 0,417 | 0,805 | 0,982 |
| categorize_topic: | 0,740 | 0,521 | 0,396 | 0,770 | 0,982 |
| categorize_entailment: | 0,841 | 0,762 | 0,571 | 0,827 | 0,986 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB de pesos (128 M de parametros); en fp16 unos 0,26 GB; en int8 unos 0,13 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100. Para lotes grandes, A100/H100 permiten mayor throughput.
- Cabe en GPU consumer y en CPU: el modelo es lo bastante pequeno para ejecutarse en CPU con latencias aceptables en lotes moderados, aunque no se publican cifras de latencia.
- Opciones de despliegue: sentence-transformers (nativo), transformers con pooling manual, text-embeddings-inference (el modelo tiene tag text-embeddings-inference y endpoints_compatible), y exportacion a ONNX para servir en CPU.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dimensiones | Capas | Contexto | Licencia | ruMTEB Classification | ruMTEB Clustering |
|---|---|---|---|---|---|---|---|
| BERTA | 128 M | 768 | 12 | 512 | MIT | 0,698 | 0,648 |
| FRIDA (ai-forever) | no disponible (24 capas, 1536 dim) | 1536 | 24 | 512 | no disponible en la informacion | 0,707 | 0,673 |
| rubert-mini-frida | no disponible | no disponible | no disponible | no disponible | no disponible | 0,631 | no disponible |
| multilingual-e5-large-instruct | no disponible | no disponible | no disponible | no disponible | no disponible | 0,654 | no disponible |
| multilingual-e5-large | no disponible | no disponible | no disponible | no disponible | no disponible | 0,588 | no disponible |

BERTA se situa entre FRIDA (mayor calidad, mayor coste) y rubert-mini-frida (menor coste, menor calidad), con ventaja clara sobre los modelos e5 multilingues en clasificacion y clustering en ruso, aunque estos ultimos son competitivos en recuperacion (RuBQRetrieval, 0,741 frente a 0,710 de BERTA).

## Limitaciones y advertencias

- Solo cubre ruso e ingles; no hay evidencia de calidad en otros idiomas.
- Contexto limitado a 512 tokens: documentos largos deben fragmentarse.
- Riesgo de sesgos heredados de los corpus de entrenamiento (gazeta, lenta-ru, fineweb-2, fineweb) y del modelo profesor FRIDA; no se documentan evaluaciones de sesgo.
- Riesgo de alucinacion no aplica directamente (no es generativo), pero la similitud coseno puede producir falsos positivos en pares semanticamente proximos pero logicamente distintos.
- El rendimiento depende del prefijo elegido: prefijos inadecuados como categorize_sentiment degradan STS a 0,589; el autor recomienda categorize_entailment como opcion por defecto equilibrada.
- Licencia MIT permite uso comercial, pero el modelo deriva de FRIDA y LaBSE-ru-turbo; conviene verificar las condiciones de los modelos base antes de produccion.
- No se documentan cuantizaciones oficiales ni resultados de benchmarks en otros formatos (GGUF, ONNX), por lo que el rendimiento tras cuantizacion es no disponible.
- El modelo se actualizo por ultima vez en diciembre de 2026 segun metadatos; no hay garantia de mantenimiento futuro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sergeyzh/BERTA
- Modelo base: https://huggingface.co/sergeyzh/LaBSE-ru-turbo
- Modelo profesor FRIDA: https://huggingface.co/ai-forever/FRIDA
- Modelo comparable rubert-mini-frida: https://huggingface.co/sergeyzh/rubert-mini-frida
- Benchmark encodechka: https://github.com/avidale/encodechka
- Articulo sobre ruMTEB en Habr: https://habr.com/ru/companies/sberdevices/articles/831150/
- Dataset IlyaGusev/gazeta: https://huggingface.co/datasets/IlyaGusev/gazeta
- Dataset zloelias/lenta-ru: https://huggingface.co/datasets/zloelias/lenta-ru
- Dataset HuggingFaceFW/fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset HuggingFaceFW/fineweb: https://huggingface.co/datasets/HuggingFaceFW/fineweb

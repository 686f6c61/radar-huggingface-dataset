# samuli/naapuri-hplt-127M

## Resumen

naapuri-hplt-127M es un modelo de embeddings en finlandes para busqueda semantica (recuperacion densa), publicado por el usuario samuli en Hugging Face. Se construye sobre HPLT BERT 2.0 Finnish (HPLT/hplt_bert_base_2_0_fin-Latn) y convierte consultas y documentos en vectores de 768 dimensiones, de modo que textos con significado similar quedan proximos en el espacio vectorial. Su nombre viene del finlandes "naapuri" (vecino), en referencia a la busqueda del vecino mas cercano.

El modelo tiene 127,5 millones de parametros y una arquitectura BERT de 12 capas, con una ventana de lectura de 512 tokens (aproximadamente 280 palabras en finlandes). Es relevante porque ofrece un equilibrio poco comun entre tamano reducido y calidad de recuperacion en finlandes: con la cuarta parte de los parametros de modelos multilingues como multilingual-e5-base (278M) o gte-multilingual-base (305M), obtiene mejores resultados en la mayoria de los conjuntos de evaluacion finlandeses declarados por el autor. Ademas, cubre de forma nativa el escenario bilingue ingles-finlandes, con resultados de recuperacion cruzada de 0,764 y 0,829 de nDCG@10 en Belebele.

El modelo se distribuye bajo licencia Apache 2.0, en formato sentence-transformers y ONNX, con pesos safetensors, y esta etiquetado como compatible con endpoints. Fue creado el 17 de diciembre de 2026 y actualizado el 26 de diciembre de 2026, con 128 descargas y 0 "likes" en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (12 capas, codigo propio del modelo base HPLT BERT 2.0) |
| Parametros totales | 127.507.200 (127,5M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (unos 280 palabras en finlandes) |
| Tipos de cuantizacion | no disponible (el repo incluye exportacion ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | finlandes (fi) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (tambien compatible con sentence-transformers) |

Datos adicionales del repositorio: tamano del repo de 1,1 GB; dimension del embedding de 768; pipeline sentence-similarity; requiere `trust_remote_code=True` en sentence-transformers porque la arquitectura HPLT BERT incluye su propio codigo.

## Arquitectura y entrenamiento

El modelo es un transformer BERT de 12 capas con 127,5 millones de parametros, derivado de HPLT BERT 2.0 Finnish (HPLT/hplt_bert_base_2_0_fin-Latn). La model card no detalla el proceso de entrenamiento especifico de naapuri (datos, numero de tokens, uso de contrastive learning, RLHF o DPO); solo indica que se construye sobre el modelo base HPLT y que produce embeddings de 768 dimensiones para recuperacion densa.

Un detalle operativo destacable es que consultas y documentos se codifican de la misma forma, sin prefijos, a diferencia de modelos como multilingual-e5 que requieren prefijos de tarea. Segun la model card, para documentos que superan los 512 tokens se recomienda trocearlos en ventanas solapadas de hasta 512 tokens y puntuar el documento por su mejor ventana; en el conjunto FSLDR (paginas web largas) esto eleva el nDCG@10 de 0,393 (primeros 512 tokens) a 0,776.

## Capacidades

- Generacion de embeddings de frases y parrafos de 768 dimensiones para recuperacion densa, similitud semantica y feature extraction.
- Recuperacion bilingue finlandes-ingles: consultas en un idioma contra pasajes en el otro (Belebele en->fi y fi->en).
- Busqueda semantica sobre documentos largos mediante ventanas solapadas de hasta 512 tokens.
- Similitud de frases y deteccion de parafrasis (Turku paraphrase corpus: nDCG@10 de 0,855).
- Recuperacion de preguntas naturales, por palabras clave y parafraseadas (sukkela-questions: 0,868, 0,870 y 0,739 respectivamente).
- No es un modelo generativo: no realiza tool calling, razonamiento multi-paso, agentes ni generacion de texto, codigo o vision.
- Exportacion ONNX disponible para despliegue en entornos sin PyTorch o con aceleracion por CPU/ONNX Runtime.
- No se menciona modo "thinking", audio ni capacidades multimodales.

## Casos de uso

- Busqueda interna en organizaciones finlandesas: indexar documentos, actas y manuales en finlandes y recuperar pasajes relevantes con vectores de 768 dimensiones; el modelo es adecuado por sus resultados en WebFAQ (0,770) y en preguntas naturales (0,868).
- Atencion al ciudadano en portales publicos finlandeses: responder consultas como "Milloin kirjasto on auki?" recuperando el pasaje pertinente; el ejemplo de la model card muestra el flujo basico con `SentenceTransformer`.
- Recuperacion aumentada (RAG) para un LLM: usar el modelo como retriever sobre corpus finlandeses y pasar los pasajes recuperados a un generador; su tamano de 127M reduce el coste del indice vectorial frente a alternativas de 278M-568M.
- Busqueda bilingue en entornos corporativos con documentacion en ingles y finlandes: una consulta en ingles puede recuperar pasajes en finlandes (nDCG@10 de 0,764 en Belebele en->fi) sin traducir previamente.
- Busqueda legal y normativa en finlandes: la model card reporta resultados de 0,722 en el subconjunto "Finlex lay", relevante para sistemas de consulta sobre legislacion.
- Busqueda de titulos de catalogo en bibliotecas o sistemas de registros (Finna titles: 0,796): util para normalizar y emparejar titulos con variaciones.
- Deteccion de duplicados y parafrasis en corpus finlandeses: emparejar articulos o preguntas reformuladas con la similitud coseno entre embeddings.
- Busqueda sobre paginas web largas: trocear en ventanas de 512 tokens y puntuar por mejor ventana, con resultados publicados de 0,776 en FSLDR.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados). Todos los modelos se ejecutaron con el mismo script y cada uno con sus propios prompts de consulta y documento. Metrica: nDCG@10 (mayor es mejor), recuperacion densa con documentos leidos hasta 512 tokens.

| Conjunto de evaluacion | nDCG@10 de naapuri-hplt-127M |
|---|---|
| Belebele fi (question -> passage) | 0,908 |
| Belebele en (question -> passage) | 0,831 |
| Belebele en->fi (English question -> Finnish passage) | 0,764 |
| Belebele fi->en (Finnish question -> English passage) | 0,829 |
| MIRACL fi (corpus reducido) | 0,592 |
| WebFAQ fi | 0,770 |
| FSLDR fi (dev, 10k distractors) | 0,393 |
| Turku paraphrase corpus (sentence -> paraphrase) | 0,855 |
| sukkela-questions (natural) | 0,868 |
| sukkela-questions (keywords) | 0,870 |
| sukkela-questions (paraphrased) | 0,739 |
| Media del autor en la tabla comparativa | 0,764 |

Tabla comparativa publicada por el autor (nDCG@10, mismo script):

| Modelo | Parametros | Media | Belebele | Belebele en | Belebele en->fi | Belebele fi->en | MIRACL* | WebFAQ | FSLDR* | Paraphrase | Finlex lay | Finna titles | SQ natural | SQ keywords | SQ paraphrased |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| naapuri-bge-m3-568M | 568M | 0,825 | 0,943 | 0,960 | 0,932 | 0,921 | 0,765 | 0,800 | 0,361 | 0,913 | 0,708 | 0,792 | 0,933 | 0,903 | 0,795 |
| bge-m3 | 568M | 0,801 | 0,933 | 0,956 | 0,915 | 0,905 | 0,774 | 0,799 | 0,338 | 0,901 | 0,690 | 0,749 | 0,888 | 0,835 | 0,726 |
| naapuri-hplt-127M | 127M | 0,764 | 0,908 | 0,831 | 0,764 | 0,829 | 0,592 | 0,770 | 0,393 | 0,855 | 0,722 | 0,796 | 0,868 | 0,870 | 0,739 |
| multilingual-e5-base | 278M | 0,741 | 0,917 | 0,958 | 0,878 | 0,795 | 0,734 | 0,761 | 0,310 | 0,833 | 0,495 | 0,679 | 0,848 | 0,789 | 0,631 |
| gte-multilingual-base | 305M | 0,738 | 0,897 | 0,946 | 0,892 | 0,854 | 0,736 | 0,702 | 0,293 | 0,812 | 0,626 | 0,685 | 0,814 | 0,741 | 0,596 |
| multilingual-e5-small | 118M | 0,694 | 0,883 | 0,949 | 0,777 | 0,691 | 0,730 | 0,713 | 0,284 | 0,754 | 0,460 | 0,656 | 0,842 | 0,758 | 0,519 |
| sukkela-33M (estatico) | 33M | 0,685 | 0,885 | 0,890 | 0,809 | 0,810 | 0,489 | 0,647 | 0,423 | 0,779 | 0,430 | 0,682 | 0,811 | 0,710 | no disponible |

Nota: los asteriscos de MIRACL* y FSLDR* aparecen en la tabla del autor sin leyenda recogida en la informacion disponible; en el texto se indica que MIRACL usa corpus reducido y FSLDR 10k distractores. La fila de sukkela-33M aparece truncada en el material disponible para las columnas finales.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: unos 510 MB solo de pesos (127,5M x 4 bytes); con fp16/bf16, unos 255 MB. En ONNX el consumo puede ser inferior segun la variante, aunque no se detallan cuantizaciones.
- Cabe con holgura en cualquier GPU de consumo actual (RTX 3060, RTX 4090, etc.), en Apple Silicon y en CPU; con lotes pequenos de chunks de 512 tokens, una GPU de 4-6 GB es suficiente.
- GPU recomendadas para indexacion masiva: cualquier GPU con tensor cores (A10, L4, A100, H100) acelera el proceso, pero el cuello de botella principal sera el almacenamiento del indice vectorial (768 dimensiones por chunk) mas que la VRAM.
- Opciones de despliegue: sentence-transformers (con `trust_remote_code=True`), ONNX Runtime, integracion en pipelines tipo Tei/TEI o servicios de embeddings; vLLM, llama.cpp y Ollama no aplican porque no es un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada. A modo orientativo estructural, un BERT de 12 capas y 127M suele procesar cientos de chunks de 512 tokens por segundo en una GPU moderna, pero el dato no esta publicado por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Media nDCG@10 (autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| naapuri-hplt-127M | 127M | 512 tokens | fi, en | 0,764 | Apache 2.0 | Hugging Face (sentence-transformers, ONNX) |
| multilingual-e5-small | 118M | no disponible en la info | multilingue | 0,694 | no disponible en la info | Hugging Face |
| multilingual-e5-base | 278M | no disponible en la info | multilingue | 0,741 | no disponible en la info | Hugging Face |
| gte-multilingual-base | 305M | no disponible en la info | multilingue | 0,738 | no disponible en la info | Hugging Face |
| sukkela-33M | 33M | no disponible en la info | finlandes (estatico) | 0,685 | no disponible en la info | Hugging Face |
| naapuri-bge-m3-568M | 568M | no disponible en la info | fi, en | 0,825 | no disponible en la info | Hugging Face |

Lectura de la comparativa segun los datos del autor: naapuri-hplt-127M supera a multilingual-e5-small con un 7,5% mas de parametros y una media 0,070 puntos superior; supera a multilingual-e5-base y gte-multilingual-base, de mas del doble de tamano, en la media global; y queda por debajo de naapuri-bge-m3-568M (0,825) y de bge-m3 (0,801), que usan 568M de parametros. Frente a multilingual-e5-base y gte-multilingual-base pierde en Belebele sin cruce (0,831 frente a 0,958 y 0,946), donde los modelos multilingues son fuertes en el lado ingles, pero gana en FSLDR, Finlex lay, Finna titles y las tres variantes de sukkela-questions.

## Limitaciones y advertencias

- Solo esta entrenado y evaluado para finlandes e ingles; su uso en otros idiomas (incluido el castellano) no esta respaldado por resultados.
- Ventana de 512 tokens (unos 280 palabras en finlandes): los documentos mas largos requieren troceado en ventanas solapadas y puntuacion por mejor ventana; el rendimiento en FSLDR con los primeros 512 tokens es bajo (0,393).
- El resultado en MIRACL fi es el mas debil de la tabla (0,592), por debajo de multilingual-e5-base (0,734), gte-multilingual-base (0,736) y bge-m3 (0,774); conviene no asumir superioridad en todas las tareas de recuperacion.
- Los benchmarks estan declarados por el autor y marcados como no verificados ("verified": false); la tabla comparativa fue generada con su propio script y prompts, lo que limita la comparabilidad directa con cifras publicadas por terceros.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; debe revisarse en entornos con politicas de seguridad estrictas.
- La model card no documenta sesgos, tasas de alucinacion (no aplica al no ser generativo), datos de entrenamiento ni cuantizaciones oficiales.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft; no obstante, las licencias de los modelos base y de los conjuntos de evaluacion citados no se detallan en la informacion disponible.
- Creado recientemente (17 de diciembre de 2026) y con 128 descargas: la madurez y estabilidad en produccion no estan contrastadas por una comunidad amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samuli/naapuri-hplt-127M
- Modelo base HPLT BERT 2.0 Finnish: https://huggingface.co/HPLT/hplt_bert_base_2_0_fin-Latn
- naapuri-bge-m3-568M: https://huggingface.co/samuli/naapuri-bge-m3-568M
- bge-m3: https://huggingface.co/BAAI/bge-m3
- multilingual-e5-base: https://huggingface.co/intfloat/multilingual-e5-base
- multilingual-e5-small: https://huggingface.co/intfloat/multilingual-e5-small
- gte-multilingual-base: https://huggingface.co/Alibaba-NLP/gte-multilingual-base
- sukkela-33M: https://huggingface.co/samuli/sukkela-33M
- Conjunto sukkela-questions: https://huggingface.co/datasets/samuli/sukkela-questions
- Conjunto WebFAQ retrieval: https://huggingface.co/datasets/PaDaS-Lab/webfaq-retrieval
- Conjunto Belebele: https://huggingface.co/datasets/facebook/belebele
- Conjunto MIRACL: https://huggingface.co/datasets/miracl/miracl
- Conjunto FSLDR: https://huggingface.co/datasets/TurkuNLP/FSLDR
- Conjunto Turku paraphrase corpus: https://huggingface.co/datasets/TurkuNLP/turku_paraphrase_corpus

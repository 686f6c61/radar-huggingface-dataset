# tulioranjos/mdbr-leaf-mt-GGUF

## Resumen

mdbr-leaf-mt-GGUF es la distribucion en formato GGUF del modelo de embeddings `MongoDB/mdbr-leaf-mt`, desarrollado por MongoDB Research. Se trata de un encoder BERT de tipo LEAF (Lightweight Embedding And Fusion) orientado a similitud semantica y recuperacion de informacion, con una salida de 1.024 dimensiones. El autor de esta build cuantizada es el usuario de Hugging Face `tulioranjos`, que publica seis variantes de cuantizacion con evaluaciones detalladas de divergencia KL y metricas de tarea frente a la referencia FP32.

El modelo resuelve el problema de generar embeddings de frases y pasajes para busqueda semantica, recuperacion aumentada por generacion (RAG) y clasificacion por vecino mas cercano. Su principal atractivo es el tamano: con 22.958.592 parametros (unos 23 millones), cabe en cualquier GPU de consumo e incluso en CPU, lo que lo hace adecuado para despliegues de bajo coste y alta concurrencia.

La relevancia de esta ficha radica en que las builds GGUF permiten ejecutar el modelo con llama.cpp y herramientas compatibles sin necesidad de un stack de PyTorch, manteniendo una degradacion de calidad medible y documentada. El contexto de entrada esta limitado a 512 tokens, incluyendo el prefijo de recuperacion y los tokens especiales, lo que condiciona los casos de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, base_model MongoDB/mdbr-leaf-mt) |
| Parametros totales | 22.958.592 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (incluye prefijo de recuperacion y tokens especiales) |
| Tipos de cuantizacion | F16, Q8_0, Q5_0, Q4_1, Q4_0, IQ4_NL |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Dimension de embedding | 1.024 |
| Tamano del repo | 0,1 GB |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo base es un encoder BERT de tipo LEAF, una familia de embeddings ligeros desarrollada por MongoDB Research. La arquitectura incluye una proyeccion de 384 a 1.024 dimensiones que transforma las representaciones internas del encoder en el vector final de embedding. En las builds GGUF, todas las variantes almacenan las position embeddings y la proyeccion 384-to-1.024 en F16, mientras que los token-type embeddings, los pesos de LayerNorm y los sesgos se guardan en F32. Las word embeddings, matrices de atencion y matrices feed-forward usan el formato de cuantizacion especifico de cada fichero.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La model card referencia el paper LEAF (Vujanic y Rückstieß, ACL 2026) como fuente de la metodologia, pero no se detallan los hiperparametros de entrenamiento. La evaluacion publicada se centra en el impacto de la cuantizacion, no en el proceso de entrenamiento.

## Capacidades

- Generacion de embeddings de frases y pasajes con salida de 1.024 dimensiones, tras mean pooling y proyeccion.
- Similitud semantica entre pares de textos mediante coseno sobre los embeddings.
- Recuperacion de informacion (information retrieval) con prefijo de consulta especifico.
- Busqueda semantica sobre corpus documentales.
- Clasificacion de texto por vecino mas cercano (1-NN) usando los embeddings.
- Extraccion de caracteristicas (feature extraction) para pipelines downstream.
- Soporte de prefijo de recuperacion: `"Represent this sentence for searching relevant passages: "` (con espacio final) para consultas; texto sin prefijo para documentos y pares de frases.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de embeddings, no generativo.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar pasajes de documentacion como embeddings de 1.024 dimensiones y recuperar los mas relevantes para una consulta en ingles, usando el prefijo de recuperacion en las queries y texto sin prefijo en los documentos.
- RAG sobre bases de conocimiento de hasta 512 tokens por fragmento: generar embeddings de chunks de documentacion y recuperar contexto para un LLM generativo, con la ventaja de que el encoder cabe en CPU y permite indexacion masiva a bajo coste.
- Deduplicacion y clustering de textos: calcular similitud coseno entre embeddings de articulos, tickets o resenas para agrupar contenido semanticamente equivalente, aprovechando la precision mantenida incluso en Q4_0 (Spearman 0,8675 en STSBenchmark).
- Clasificacion de resenas y noticias por 1-NN: usar los embeddings como representacion para clasificar sentimiento (Amazon Polarity, 0,8910 de accuracy en FP32) o categoria de noticia (AG News, 0,8560), sin entrenar un clasificador dedicado.
- Filtrado de candidatos en pipelines de moderacion o compliance: precalcular embeddings de un corpus de referencia y comparar consultas nuevas por similitud para detectar contenido proximo a casos conocidos.
- Sistemas de recomendacion basados en contenido: representar items (titulos, descripciones) como vectores y recomendar por proximidad semantica, con latencia baja gracias al reducido tamano del modelo.
- Evaluacion de similitud de frases en control de calidad de traducciones o parafrasis: comparar pares de frases con la metrica Spearman documentada (0,8721 en STSBenchmark, 0,8007 en SICK-R) para validar consistencia semantica.

## Benchmarks y rendimiento

La model card publica evaluaciones de las builds GGUF frente a la referencia FP32. La tabla siguiente resume las metricas principales por build.

| Build | Tamano (MB) | BPW | KL media T=0,05 (nats) | nDCG@10 media | SQNR de pesos (dB) |
|---|---:|---:|---:|---:|---:|
| FP32 referencia | 92,47 | 32,00 | 0 | 0,6326 | infinito |
| F16 | 46,62 | 16,02 | 2,326e-6 | 0,6327 | 73,80 |
| Q8_0 | 25,68 | 8,72 | 2,500e-4 | 0,6353 | 45,38 |
| Q5_0 | 17,30 | 5,81 | 0,005132 | 0,6342 | 27,35 |
| Q4_1 | 15,90 | 5,32 | 0,01712 | 0,6284 | 22,21 |
| Q4_0 | 14,51 | 4,83 | 0,02347 | 0,6244 | 21,29 |
| IQ4_NL | 14,51 | 4,83 | 0,01530 | 0,6256 | 22,43 |

Metricas de tarea por dataset (FP32 frente a builds seleccionadas):

| Dataset | Metrica | FP32 | F16 | Q8_0 | Q4_0 | IQ4_NL |
|---|---|---:|---:|---:|---:|---:|
| MS MARCO v1.1 QA validation | nDCG@10 | 0,6595 | 0,6599 | 0,6613 | 0,6627 | 0,6598 |
| FiQA2018 test | nDCG@10 | 0,5271 | 0,5272 | 0,5273 | 0,5129 | 0,5185 |
| SciFact test | nDCG@10 | 0,7111 | 0,7111 | 0,7172 | 0,6978 | 0,6986 |
| STSBenchmark test | Spearman | 0,8721 | 0,8721 | 0,8718 | 0,8675 | 0,8667 |
| SICK-R test | Spearman | 0,8007 | 0,8007 | 0,8004 | 0,7997 | 0,7963 |
| AG News test | 1-NN accuracy | 0,8560 | 0,8565 | 0,8550 | 0,8500 | 0,8615 |
| Amazon Polarity test | 1-NN accuracy | 0,8910 | 0,8910 | 0,8880 | 0,8850 | 0,8815 |

A igual tamano de fichero, IQ4_NL presenta un 35 % menos de KL media que Q4_0. La evaluacion cubre 1.000 queries y 10.000 pasajes en MS MARCO, 648 queries y 5.000 documentos en FiQA2018, y el corpus completo de 5.183 documentos en SciFact.

## Requisitos de hardware

- VRAM estimada: entre 15 MB (Q4_0) y 47 MB (F16) para los pesos, mas overhead de contexto y activaciones; en la practica, menos de 1 GB en cualquier configuracion.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo es viable en GTX 1050, RTX 3060, RTX 4090, A100 y H100 sin problemas de capacidad.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas e integradas.
- Ejecucion en CPU: viable y recomendable para indexacion masiva; el modelo de 23 millones de parametros procesa lotes grandes en CPU con latencia aceptable.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, servidores compatibles con GGUF; el modelo base en safetensors puede servirse con sentence-transformers, vLLM (soporte de embeddings) o TGI.
- Latencia y throughput: no se han publicado cifras concretas en la informacion disponible; por el tamano del modelo, se espera throughput alto en lotes y latencia de milisegundos por frase en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Formato |
|---|---:|---:|---:|---|---|
| mdbr-leaf-mt-GGUF | 22,96 M | 512 | 1.024 | Apache 2.0 | GGUF |
| all-MiniLM-L6-v2 | 22,7 M | 256 | 384 | Apache 2.0 | safetensors, GGUF |
| bge-small-en-v1.5 | 33,4 M | 512 | 384 | MIT | safetensors, GGUF |
| e5-small-v2 | 33,4 M | 512 | 384 | MIT | safetensors, GGUF |

La comparativa se basa en caracteristicas publicas de modelos de embeddings ligeros en ingles; no se dispone de una evaluacion cruzada directa en la informacion proporcionada. Frente a all-MiniLM-L6-v2, mdbr-leaf-mt ofrece mayor dimension de embedding (1.024 frente a 384) y contexto de 512 tokens frente a 256. Frente a bge-small-en-v1.5 y e5-small-v2, el tamano es menor (23 M frente a 33 M) manteniendo contexto de 512 y una dimension de salida superior. La licencia Apache 2.0 es permisiva para uso comercial.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado su rendimiento en otros idiomas.
- Contexto limitado a 512 tokens, incluyendo el prefijo de recuperacion y los tokens especiales; los documentos mas largos deben fragmentarse.
- El prefijo de recuperacion debe aplicarse exactamente, con espacio final incluido, a las consultas; omitirlo o aplicarlo a documentos degrada la recuperacion.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de alucinacion no aplicable en sentido estricto, pero la similitud semantica puede producir falsos positivos en corpus con vocabulario ambiguo.
- Las builds de baja precision (Q4_0, IQ4_NL) muestran degradacion medible: KL media de 0,02347 y 0,01530 nats respectivamente frente a 0 en FP32; para retrieval sensible a ranking se recomienda Q8_0 o superior.
- No se uso importance matrix en la cuantizacion, segun la model card.
- Sesgos conocidos: no documentados en la informacion proporcionada; al entrenarse sobre datos en ingles, puede heredar sesgos de ese corpus.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base MongoDB/mdbr-leaf-mt y citar el paper LEAF.

## Enlaces

- Repositorio GGUF: https://huggingface.co/tulioranjos/mdbr-leaf-mt-GGUF
- Modelo base: https://huggingface.co/MongoDB/mdbr-leaf-mt
- Checkpoint fijado para evaluacion: https://huggingface.co/MongoDB/mdbr-leaf-mt/tree/1ed41b22ce166d66c24f88ebfc340e1f03adb20f
- Configuracion del prompt de recuperacion: https://huggingface.co/MongoDB/mdbr-leaf-mt/blob/1ed41b22ce166d66c24f88ebfc340e1f03adb20f/config_sentence_transformers.json
- Paper LEAF (ACL 2026): https://aclanthology.org/2026.acl-long.2008/

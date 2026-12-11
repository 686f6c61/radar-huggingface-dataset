# Sam1989Fox/all-MiniLM-L6-v2

## Resumen

all-MiniLM-L6-v2 es un modelo de embeddings de frases (sentence embeddings) publicado originalmente por el equipo de sentence-transformers de Hugging Face. Este repositorio concreto, Sam1989Fox/all-MiniLM-L6-v2, es una copia del modelo original bajo la autoría de Sam1989Fox, con el mismo contenido y licencia Apache 2.0. El modelo transforma frases y parrafos cortos en vectores densos de 384 dimensiones que capturan su significado semantico, y esta pensado para tareas de similitud semantica, busqueda semantica y clustering.

Se trata de un transformer BERT de tipo MiniLM con 6 capas, 384 dimensiones ocultas y 22,7 millones de parametros totales, afinado sobre el modelo base nreimers/MiniLM-L6-H384-uncased. Su gran ventaja es el equilibrio entre calidad y eficiencia: al ser muy pequeno, se puede ejecutar en CPU y en GPUs de consumo con latencia baja, lo que lo ha convertido en uno de los modelos de embeddings mas usados en sistemas de recuperacion de informacion y RAG.

La relevancia actual radica en que sigue siendo una linea base solida y barata para pipelines de busqueda vectorial, deduplicacion de texto y recomendacion semantica, incluso frente a modelos de embeddings mas grandes. Su ventana de entrada es de 256 tokens (con truncado por defecto), y su salida es un vector de 384 dimensiones normalizable con similitud coseno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT MiniLM (encoder), 6 capas, 384 dimensiones ocultas |
| Parametros totales | 22.713.728 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (truncado por defecto) |
| Tipos de cuantizacion | no disponible de forma explicita; compatible con cuantizacion int8/ONNX/OpenVINO |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, pytorch, tf, rust, onnx, openvino |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo BERT MiniLM con 6 capas y 384 dimensiones ocultas, derivado de nreimers/MiniLM-L6-H384-uncased. Sobre esa base se aplica un objetivo de aprendizaje contrastivo: dado un par de frases, el modelo debe predecir cual de un conjunto de frases muestreadas aleatoriamente era la pareja real en el dataset. La similitud se calcula con coseno y la perdida con entropia cruzada sobre los pares verdaderos.

El afinado se realizo sobre mas de 1.000 millones de pares de frases, agregando multiples datasets (Reddit, StackExchange, MS MARCO, GooAQ, Yahoo Answers, CodeSearchNet, SearchQA, ELI5, SNLI, MultiNLI, WikiHow, Natural Questions, TriviaQA, QQP, SPECTER, PAQ, WikiAnswers, entre otros). El entrenamiento se ejecuto en una TPU v3-8 durante 100.000 pasos, con batch size de 1024 (128 por nucleo), learning rate 2e-5, warmup de 500 pasos, AdamW y longitud de secuencia limitada a 128 tokens. El proyecto se desarrollo en el marco de la Community Week de Hugging Face con JAX/Flax.

No se documenta en la informacion disponible el uso de RLHF ni DPO; el entrenamiento es puramente contrastivo y auto-supervisado a partir de pares.

## Capacidades

- Generacion de embeddings de frases y parrafos cortos en un espacio vectorial denso de 384 dimensiones.
- Similitud semantica entre textos mediante similitud coseno.
- Busqueda semantica y recuperacion de informacion (retrieval) por vecindad vectorial.
- Clustering y agrupamiento de textos por significado.
- Feature extraction: representaciones contextuales por token y pooling medio sobre la mascara de atencion.
- Deduplicacion y near-duplicate detection de documentos.
- Soporte de inferencia en multiples runtimes: PyTorch, TensorFlow, Rust, ONNX y OpenVINO.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Busqueda semantica en bases documentales: el modelo indexa fragmentos de hasta 256 tokens en un vector de 384 dimensiones, y las consultas se comparan por similitud coseno para recuperar los pasajes mas relevantes. Es adecuado por su bajo coste de indexacion y su buen rendimiento en retrieval.
- Pipeline RAG (retrieval-augmented generation): se usa como encoder del indice vectorial para recuperar contexto relevante antes de pasarlo a un LLM generativo. Su tamano reducido permite indexar millones de fragmentos en CPU sin GPU dedicada.
- Deduplicacion de datasets y crawls web: al proyectar cada documento a un vector, se detectan near-duplicates comparando distancias coseno por encima de un umbral, lo que reduce costes de almacenamiento y sesgo en corpus de entrenamiento.
- Clustering y topic modeling de resenas o tickets de soporte: agrupar textos por significado para descubrir temas recurrentes, priorizar incidencias o enrutar tickets al equipo adecuado.
- Recomendacion semantica de contenido: calcular similitud entre descripciones de articulos, productos o publicaciones para sugerir elementos relacionados sin depender de etiquetas manuales.
- Moderacion y clasificacion de textos cortos: comparar mensajes entrantes contra una lista de patrones o ejemplos etiquetados para detectar contenido similar a casos conocidos.
- Sistemas de preguntas frecuentes (FAQ): emparejar la pregunta del usuario con la entrada de FAQ mas cercana semanticamente, con latencia de milisegundos en CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 (22,7 M de parametros, aproximadamente 91 MB de pesos); en FP16 alrededor de 45 MB.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo esta pensado para ejecutarse incluso en CPU. Se beneficia de GPUs como T4, L4, RTX 3060/4090 o A100 para alto throughput por lotes.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU con soporte ONNX/OpenVINO.
- Opciones de despliegue: sentence-transformers, Hugging Face Transformers, text-embeddings-inference (TEI), ONNX Runtime, OpenVINO, llama.cpp no aplica (no es un modelo generativo), vLLM no aplica para embeddings en su configuracion estandar.
- Latencia y throughput estimados: no disponibles de forma oficial; por su tamano, se espera latencia de milisegundos por frase en CPU y throughput alto por lotes en GPU, aunque no se aportan cifras concretas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Dimensiones | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sam1989Fox/all-MiniLM-L6-v2 (copia) | 22,7 M | 384 | 256 tokens | apache-2.0 | Hugging Face |
| sentence-transformers/all-MiniLM-L6-v2 (original) | 22,7 M | 384 | 256 tokens | apache-2.0 | Hugging Face |
| sentence-transformers/all-MiniLM-L12-v2 | no disponible en la informacion | 384 | 256 tokens | apache-2.0 | Hugging Face |
| sentence-transformers/all-mpnet-base-v2 | no disponible en la informacion | 768 | 384 tokens | apache-2.0 | Hugging Face |

La comparativa se limita a modelos de la misma familia y categoria (embeddings de frases en ingles); no se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado y probablemente sea deficiente.
- La entrada se trunca a 256 tokens, por lo que textos largos pierden informacion y pueden generar embeddings poco representativos.
- Riesgo de sesgo heredado de los datasets de entrenamiento (Reddit, StackExchange, Yahoo Answers, etc.), que pueden contener sesgos sociales, de genero o culturales.
- No es un modelo generativo: no produce texto, no razona de forma explicita y no soporta tool calling ni agentes.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede producir similitudes enganosas en textos ambiguos o de dominio muy especializado.
- Es una copia no oficial del modelo original de sentence-transformers; se recomienda usar el repositorio original para garantizar integridad y soporte.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribucion correspondiente.
- Para produccion a gran escala conviene evaluar modelos mas recientes de embeddings con mayor contexto y soporte multilingue si el caso lo requiere.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sam1989Fox/all-MiniLM-L6-v2
- Modelo original: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Modelo base: https://huggingface.co/nreimers/MiniLM-L6-H384-uncased
- Documentacion de Sentence-Transformers: https://www.SBERT.net
- Paper MiniLM (arXiv:2002.10957, referenciado en tags como 1904.06472 y otros): no disponible enlace directo en la informacion
- Hilo de la Community Week de Hugging Face: https://discuss.huggingface.co/t/open-to-the-community-community-week-using-jax-flax-for-nlp-cv/7104
- Proyecto "Train the Best Sentence Embedding Model Ever with 1B Training Pairs": https://discuss.huggingface.co/t/train-the-best-sentence-embedding-model-ever-with-1b-training-pairs/7354

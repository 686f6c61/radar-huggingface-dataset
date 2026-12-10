# zeromodels/multi-qa-mpnet-base-dot-v1

## Resumen

zeromodels/multi-qa-mpnet-base-dot-v1 es una conversion pura a Keras 3 del checkpoint sentence-transformers/multi-qa-mpnet-base-dot-v1, publicada por el proyecto ZeroModels (IMvision12). No se trata de un modelo nuevo ni de un reentrenamiento: es una reimplementacion de los pesos originales en el formato de ZeroModels para poder ejecutar sentence embeddings sobre Keras 3 con backend Torch, TensorFlow o JAX. El modelo codifica texto en vectores densos de 768 dimensiones mediante un backbone MPNet.

La relevancia de esta ficha es acotada: el modelo es un encoder de recuperacion de informacion, no un modelo generativo. Su proposito es producir embeddings para busqueda semantica y question answering, y esta pensado para quienes ya trabajan en el ecosistema Keras 3 y quieren evitar la dependencia de PyTorch o de la libreria sentence-transformers en produccion. La receta de embedding es CLS pooling sin normalizacion L2 y similitud por producto escalar, heredada del checkpoint original.

El checkpoint upstream procede de sentence-transformers y fue entrenado especificamente para multi-qa, es decir, para emparejar preguntas con pasajes relevantes. La conversion preserva esa receta y declara una paridad numerica muy alta con el original (diferencia absoluta maxima de embeddings de 5,07e-07). El repositorio ocupa 0,4 GB y contiene model.weights.h5, zm_config.json y tokenizer.json.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder MPNet (Keras 3) |
| Parametros totales | no disponible (backbone MPNet base, ~109M en el checkpoint original) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el checkpoint original esta orientado a ingles) |
| Licencia | no disponible (la model card advierte que el upstream no declara licencia) |
| Formato de pesos | model.weights.h5, zm_config.json, tokenizer.json |
| Dimension del embedding | 768 |
| Pooling | CLS |
| Normalizacion L2 | no |
| Funcion de similitud | producto escalar (dot product) |
| Proyeccion densa | ninguna |
| Libreria | zeromodels (Keras 3) |
| Backend verificado | Torch |
| Tamano del repositorio | 0,4 GB |

## Arquitectura y entrenamiento

La arquitectura es un encoder MPNet, un transformer con attention de tipo masked y permuted language modeling, del que se extrae el token CLS como representacion de la secuencia. Sobre esa salida no hay capa densa de proyeccion: el vector de 768 dimensiones se usa directamente. La similitud se calcula por producto escalar, sin normalizar, lo que implica que la magnitud de los vectores afecta a las puntuaciones y que no conviene mezclar este checkpoint con indices construidos con modelos normalizados.

No se ha realizado ningun entrenamiento nuevo en esta conversion. Los pesos provienen del checkpoint sentence-transformers/multi-qa-mpnet-base-dot-v1 en la revision fijada 17997f24dca0df1a4fed68894fb0e1e133e60482, y la model card indica que la conversion preserva la receta de embedding del origen. La verificacion reportada compara la salida con Sentence Transformers: diferencia absoluta maxima de embeddings de 5,06639e-07, coseno minimo de 1,00000000 y diferencia absoluta maxima en puntuaciones de similitud de 3,8147e-06. La paridad se comprobo en el backend Torch; no se reclama paridad completa en TensorFlow ni en JAX. No se detallan en la informacion disponible los datos de entrenamiento originales (numero de tokens, composicion del corpus, uso de RLHF o DPO).

## Capacidades

- Generacion de embeddings de frases y pasajes: produce vectores de 768 dimensiones con pooling CLS a partir de entradas de hasta 512 tokens.
- Busqueda semantica y recuperacion de pasajes: la funcion de similitud por producto escalar esta pensada para puntuar pares pregunta-pasaje.
- Question answering extractivo asistido por recuperacion: el checkpoint original se entreno para multi-qa, por lo que sirve para seleccionar pasajes candidatos antes de un lector.
- Similitud semantica entre textos: comparacion de pares de frases mediante producto escalar de sus embeddings.
- Deduplicacion y clustering de documentos por cercania en el espacio de embeddings.
- Ejecucion sobre Keras 3 con backend Torch, TensorFlow o JAX, lo que permite integrarlo en stacks que ya usan Keras.
- Tokenizer propio incluido en el repositorio, con truncacion a 512 tokens.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento extendido: es exclusivamente un encoder.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar fragmentos de hasta 512 tokens con el encoder y recuperar los mas cercanos a una consulta mediante producto escalar, usando una base vectorial que soporte similitud por dot product.
- Motor de preguntas y respuestas sobre base documental: usar el modelo como retriever para seleccionar los k pasajes mas relevantes y pasarlos a un modelo generativo o extractivo posterior; el entrenamiento multi-qa del checkpoint original encaja con este patron.
- Deduplicacion de tickets de soporte: generar embeddings de cada ticket y agrupar por similitud para detectar incidencias repetidas antes de asignarlas a agentes.
- Clasificacion zero-shot por prototipos: construir embeddings de las descripciones de cada categoria y asignar cada texto nuevo a la clase con mayor producto escalar, sin entrenar un clasificador adicional.
- Filtrado de contenidos en pipelines de datos: comparar cada documento entrante contra un conjunto de ejemplos de referencia y descartar los que superen un umbral de similitud.
- Migracion de stacks PyTorch a Keras 3: sustituir sentence-transformers por esta conversion cuando el entorno de produccion ya esta construido sobre Keras, manteniendo la receta CLS sin normalizacion y verificando la paridad con el checkpoint original en el backend elegido.
- Recomendacion de articulos relacionados: precalcular embeddings del catalogo y, en cada peticion, recuperar los vecinos mas cercanos al articulo consultado con una busqueda ANN sobre producto escalar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de paridad numerica frente al checkpoint original: diferencia absoluta maxima de embeddings de 5,06639e-07, coseno minimo de 1,00000000 y diferencia absoluta maxima de similitud de 3,8147e-06.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 0,4 GB; con pesos en fp32 el modelo ocupa aproximadamente 0,4-0,5 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU para lotes pequenos y se beneficia de cualquier GPU consumer (GTX 1060 en adelante, RTX 3060, RTX 4090) para indexacion masiva.
- Cabe en GPU consumer: si, sin restricciones practicas de memoria.
- Opciones de despliegue: la libreria zeromodels sobre Keras 3 con backend Torch, TensorFlow o JAX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que estan orientadas a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un encoder de ~109M de parametros con contexto de 512 tokens, el coste por lote es bajo, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pooling / similitud | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zeromodels/multi-qa-mpnet-base-dot-v1 | ~109M (MPNet base) | 512 tokens | CLS / dot product | no disponible | Hugging Face, Keras 3 |
| sentence-transformers/multi-qa-mpnet-base-dot-v1 | ~109M (MPNet base) | 512 tokens | CLS / dot product | no disponible | Hugging Face, sentence-transformers |
| zeromodels/all-mpnet-base-v2 | ~109M (MPNet base) | 512 tokens | mean + normalizacion L2 | no disponible | Hugging Face, Keras 3 |
| zeromodels/multi-qa-MiniLM-L6-cos-v1 | ~22M (BERT MiniLM) | 512 tokens | mean + normalizacion L2 | no disponible | Hugging Face, Keras 3 |

La diferencia principal frente a all-mpnet-base-v2 esta en la receta: all-mpnet-base-v2 usa mean pooling y normalizacion, mientras que este checkpoint usa CLS y producto escalar, lo que lo hace mas adecuado para recuperacion de pasajes en configuracion multi-qa. Frente a multi-qa-MiniLM-L6-cos-v1, este modelo es aproximadamente cinco veces mas grande y esta pensado para mayor calidad de recuperacion a costa de mas computo. No se dispone de cifras de rendimiento comparadas en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: la model card advierte explicitamente que el checkpoint upstream no declara licencia, por lo que hay que verificar los derechos de redistribucion antes de usar o redistribuir los pesos en produccion.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso; cualquier caso de uso que requiera generacion necesita otro modelo.
- Idioma no declarado: el checkpoint original esta orientado a ingles y no se documenta soporte multilingue; para otros idiomas conviene evaluar antes de desplegar.
- Contexto limitado a 512 tokens: los documentos mas largos deben trocearse, lo que puede perder coherencia entre fragmentos.
- Embeddings sin normalizar: mezclar este indice con embeddings normalizados de otros modelos invalida las puntuaciones por producto escalar; si se activa normalize=True en encode, la receta cambia y los scores de recuperacion pueden variar.
- Paridad verificada solo en backend Torch: la model card no reclama paridad completa en TensorFlow ni en JAX, por lo que conviene validar la salida si se cambia de backend.
- Riesgo de sesgos y alucinacion: no se documentan evaluaciones de sesgo en la informacion disponible; al ser un encoder, el riesgo de alucinacion se traslada al modelo que consuma los pasajes recuperados.
- Dependencia de la version de Keras y del backend: hay que fijar KERAS_BACKEND antes de importar Keras o ZeroModels, y usar el tokenizer del mismo repositorio para respetar la truncacion a 512 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zeromodels/multi-qa-mpnet-base-dot-v1
- Checkpoint original: https://huggingface.co/sentence-transformers/multi-qa-mpnet-base-dot-v1
- Revision fijada del checkpoint original: https://huggingface.co/sentence-transformers/multi-qa-mpnet-base-dot-v1/tree/17997f24dca0df1a4fed68894fb0e1e133e60482
- Repositorio ZeroModels: https://github.com/IMvision12/ZeroModels
- Documentacion de Sentence Transformers en ZeroModels: https://imvision12.github.io/ZeroModels/sentence_transformer/
- Variante all-mpnet-base-v2: https://huggingface.co/zeromodels/all-mpnet-base-v2
- Variante multi-qa-MiniLM-L6-cos-v1: https://huggingface.co/zeromodels/multi-qa-MiniLM-L6-cos-v1

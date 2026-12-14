# yifanouyang/smolbge-image-embedding

## Resumen

SmolBGE es un adaptador de embedding de imagen que proyecta directamente una imagen a un vector de 384 dimensiones en el espacio textual de BGE, sin necesidad de generar un pie de foto intermedio. Lo desarrolla el usuario yifanouyang y se construye sobre dos modelos base congelados: el codificador visual de HuggingFaceTB/SmolVLM2-500M-Video-Instruct y el codificador de texto BAAI/bge-small-en-v1.5. El problema que resuelve es el de la recuperación multimodal texto-imagen: permite indexar colecciones de imágenes y buscarlas con consultas en lenguaje natural, o usarlas como componente de recuperación visual en un sistema RAG multimodal.

La relevancia del modelo está en su enfoque: en lugar de generar una descripción textual y embeberla con BGE (pipeline caption→BGE), entrena una MLP que alinea directamente la salida visual con el espacio de BGE. Según la model card, esto mejora la precisión de recuperación respecto al adaptador SmolVLM+BGE y es un 1,86× más rápido que el pipeline de caption, aunque un 5,03× más lento que el adaptador SmolVLM+BGE en procesamiento de imagen por lote 1.

El repositorio ocupa 4,4 GB y contiene pesos en safetensors. La licencia es mixta (Apache-2.0 para código y pesos del adaptador, con términos separados para los modelos base y los datos). El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que es un trabajo de investigación reciente y poco difundido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador visual congelado (SmolVLM2-500M-Video-Instruct) + MLP entrenada + codificador de texto congelado (BGE-small-en-v1.5); proyeccion a espacio BGE de 384 dimensiones |
| Parametros totales | no disponible (el adaptador MLP es de tamano reducido; los modelos base suman ~500M + ~33M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el codificador de texto base es BGE-small-en-v1.5, orientado a ingles; las consultas multilingues no se han probado) |
| Licencia | mixta: Apache-2.0 para codigo y pesos del adaptador; terminos separados para modelos base y datos (mixed-apache-mit) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SmolBGE sigue un diseno de dos torres asimetricas con encoders congelados. Por un lado, la imagen pasa por el codificador visual de SmolVLM2-500M-Video-Instruct y su salida se proyecta mediante una MLP entrenada a un vector de 384 dimensiones. Por otro, el texto se codifica con BGE-small-en-v1.5, que ya produce vectores de 384 dimensiones en su espacio nativo. La recuperacion se hace por similitud coseno entre ambos vectores. No se genera ningun texto intermedio, lo que elimina la dependencia de la calidad de un caption.

El entrenamiento del adaptador utilizo 4.000 imagenes de COCO y 6.000 de Flickr8k, con un total de 49.994 descripciones asociadas. DOCCI se reservo exclusivamente para evaluacion, con un conjunto de confirmacion separado de 500 imagenes. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO; el entrenamiento se centra en la alineacion del espacio visual con el textual mediante la MLP. El codigo de entrenamiento esta disponible en `research_code/train_adapter.py`.

## Capacidades

- Generacion de embeddings de imagen de 384 dimensiones directamente en el espacio textual de BGE, sin caption intermedio.
- Recuperacion texto-imagen mediante similitud coseno entre el vector de consulta y los vectores de imagen.
- Recuperacion imagen-texto implícita al compartir espacio vectorial con BGE.
- Integracion como componente de recuperacion visual en pipelines RAG multimodales.
- Procesamiento por lotes de imagenes (`encode_images` acepta listas).
- Codificacion de consultas textuales (`encode_text`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision generativa, audio ni modo thinking; el modelo es exclusivamente un extractor de features.
- Capacidades multilingues no probadas; el encoder de texto base es de orientacion inglesa.

## Casos de uso

- Busqueda de imagenes por descripcion en lenguaje natural: se indexan las imagenes de una coleccion con `encode_images` y se consulta con `encode_text`, ordenando por similitud coseno. Es adecuado porque evita generar captions y reduce la latencia frente al pipeline caption→BGE (307,9 ms/imagen frente a 572,0 ms/imagen en la prueba local).
- Componente de recuperacion visual en RAG multimodal: dado un corpus de imagenes y una pregunta del usuario, SmolBGE recupera las imagenes relevantes que luego se pasan a un modelo generativo multimodal para responder. Encaja por su vector de 384 dimensiones compatible con BGE, lo que permite mezclar indices de texto e imagen en el mismo espacio.
- Catalogacion y busqueda en bibliotecas de imagenes: archivos fotograficos, bancos de recursos o colecciones de productos donde el usuario busca por concepto ("una persona montando en bicicleta") sin etiquetas manuales.
- Moderacion y deduplicacion visual: comparar embeddings de imagenes para detectar duplicados o contenido similar en grandes volumenes, usando la similitud coseno como metrica.
- Sistemas de recomendacion visual: indexar un catalogo de imagenes y recuperar las mas cercanas a una consulta o a una imagen de referencia, integrando el vector en un motor de busqueda vectorial existente.
- Prototipado rapido de recuperacion multimodal: al usar encoders congelados y un adaptador pequeno, el coste de despliegue es bajo y permite validar pipelines de retrieval antes de invertir en modelos mayores.
- Investigacion en alineacion de espacios vectoriales: el codigo de entrenamiento y los splits publicados permiten reproducir y extender el metodo a otros dominios o idiomas.

## Benchmarks y rendimiento

Recall@1 texto→imagen en conjuntos de candidatos personalizados:

| Dataset | Imagenes buscadas | SmolVLM + adaptador BGE | SmolBGE | Cambio |
|---|---:|---:|---:|---:|
| COCO | 500 | 60,76% | 67,00% | +6,24 pp |
| Flickr8k | 1.089 | 44,67% | 68,13% | +23,46 pp |
| DOCCI | 500 | 43,40% | 57,00% | +13,60 pp |

Conjunto de confirmacion DOCCI separado (500 imagenes): 63,2% Recall@1 texto→imagen.

Latencia de procesamiento de imagen por lote 1, sobre las mismas 96 imagenes y tres repeticiones:

| Comparacion | Baseline | SmolBGE | Diferencia |
|---|---:|---:|---:|
| SmolVLM + adaptador BGE | 61,2 ms/imagen | 307,9 ms/imagen | 5,03× mas lento |
| Pipeline caption→BGE | 572,0 ms/imagen | 307,9 ms/imagen | 1,86× mas rapido |

Los tiempos corresponden a una ejecucion local y no constituyen una garantia portable de velocidad. No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un modelo de embedding.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 4,4 GB y combina un encoder visual de ~500M parametros con un encoder de texto de ~33M, por lo que se recomienda una GPU con memoria suficiente para ambos encoders y el adaptador. La model card indica "suficiente memoria de acelerador".
- GPU recomendadas: no se especifican modelos concretos; por el tamano de los encoders, una GPU consumer con 8-16 GB de VRAM deberia ser suficiente, aunque no se confirma en la informacion disponible.
- Cabe en GPU consumer: probablemente si, dado el tamano de los modelos base, pero no se documenta una prueba concreta.
- Opciones de despliegue: el repositorio proporciona `model.py` con la clase `ImageEmbeddingModel` y un `example.py` para inferencia; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 307,9 ms/imagen en lote 1 sobre 96 imagenes en una ejecucion local, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolBGE | Encoders congelados ~500M + ~33M + MLP | no disponible | Imagen→vector BGE 384-d directo | Mixta Apache-2.0/MIT con terminos de modelos base | Hugging Face |
| SmolVLM + adaptador BGE | SmolVLM2-500M + BGE-small | no disponible | Imagen→caption→BGE o adaptador | Segun modelos base | Referencia interna de la model card |
| Pipeline caption→BGE | Modelo de caption + BGE-small | no disponible | Caption textual intermedio | Segun componentes | Referencia interna de la model card |

No se dispone de datos de otros modelos de embedding de imagen comparables en la informacion proporcionada; la comparativa se limita a las alternativas evaluadas por el propio autor.

## Limitaciones y advertencias

- OCR no probado: el modelo no ha sido evaluado en recuperacion de texto dentro de imagenes.
- Indices mixtos no probados: no se ha validado la combinacion de indices de texto e imagen en el mismo espacio vectorial.
- Consultas multilingues no probadas: el encoder de texto base es BGE-small-en-v1.5, orientado al ingles, por lo que el rendimiento en castellano u otros idiomas es incierto.
- Calidad de respuesta RAG no evaluada: solo se mide la recuperacion, no la calidad final de las respuestas generadas en un pipeline RAG.
- Riesgo de alucinacion: al ser un extractor de features, no genera texto, pero la recuperacion puede devolver imagenes irrelevantes si la consulta queda fuera de la distribucion de entrenamiento (COCO y Flickr8k).
- Sesgos: no se documentan analisis de sesgos; el entrenamiento se limita a COCO y Flickr8k, lo que puede introducir sesgos de dominio y de composicion del dataset.
- Licencia: el adaptador y el codigo son Apache-2.0, pero los modelos base y los datos tienen terminos separados que deben revisarse antes de uso comercial.
- Latencia: es 5,03× mas lento que el adaptador SmolVLM+BGE en procesamiento de imagen, aunque 1,86× mas rapido que el pipeline caption→BGE.
- Madurez: 0 descargas y 1 like, creado en septiembre de 2026; es un trabajo de investigacion reciente sin validacion externa.
- Los tiempos de latencia son de una ejecucion local y no garantizan rendimiento portable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yifanouyang/smolbge-image-embedding
- Metodo (STUDY.md): https://huggingface.co/yifanouyang/smolbge-image-embedding/blob/main/STUDY.md
- Reproduccion (REPRODUCE.md): https://huggingface.co/yifanouyang/smolbge-image-embedding/blob/main/REPRODUCE.md
- Licencia de pesos (WEIGHTS_LICENSE.md): https://huggingface.co/yifanouyang/smolbge-image-embedding/blob/main/WEIGHTS_LICENSE.md
- Atribucion de datos (ATTRIBUTION.md): https://huggingface.co/yifanouyang/smolbge-image-embedding/blob/main/ATTRIBUTION.md
- Detalles de evaluacion (results/evaluation.json): https://huggingface.co/yifanouyang/smolbge-image-embedding/blob/main/results/evaluation.json
- Huellas de splits (splits/index.json): https://huggingface.co/yifanouyang/smolbge-image-embedding/blob/main/splits/index.json
- Protocolo de latencia (results/latency.json): https://huggingface.co/yifanouyang/smolbge-image-embedding/blob/main/results/latency.json
- Codigo de entrenamiento (research_code/train_adapter.py): https://huggingface.co/yifanouyang/smolbge-image-embedding/blob/main/research_code/train_adapter.py
- Modelo base visual: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- Modelo base textual: https://huggingface.co/BAAI/bge-small-en-v1.5

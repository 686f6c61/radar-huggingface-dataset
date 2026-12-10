# tencent/WeMM-Embedding-Omni-0.9B

## Resumen

WeMM-Embedding-Omni-0.9B es un modelo de embeddings omniomodales desarrollado por el WeChat Vision Team de Tencent. Su funcion es proyectar texto, imagenes, documentos visuales, audio y video a un espacio vectorial compartido, de modo que una consulta en una modalidad pueda recuperar contenido en otra (por ejemplo, una pregunta en texto que recupera un video o una grabacion de audio). Forma parte de la familia WeMM-Embedding-Omni, que se distribuye en varios tamanos y variantes de cuantizacion.

El checkpoint de 0.9B emplea un backbone de lenguaje denso de tipo Qwen3.5 (tag `qwen3_5` en Hugging Face) y genera cada embedding a partir del estado oculto de la ultima capa, normalizado en L2, asociado a un token dedicado `` que se coloca al final de la secuencia de entrada. El vector completo tiene 1024 dimensiones y admite dimensiones Matryoshka (MRL) de 64, 128, 256, 512 y 1024, lo que permite reducir el coste de almacenamiento e indexacion en busquedas vectoriales a gran escala.

Es relevante porque unifica en un unico modelo la recuperacion multimodal (texto, imagen, video, documento visual y audio) con licencia Apache 2.0 y pesos en safetensors, ademas de versiones FP8 y GGUF. El modelo esta orientado a tareas de retrieval y clasificacion de embeddings, no a generacion de texto, y su evaluacion principal es el benchmark MMEB-v3, donde el checkpoint de 0.9B obtiene una puntuacion global de 58.1 sobre 190 tareas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con backbone de lenguaje Qwen3.5 y adaptador multimodal (procesa texto, imagen, video, documento visual y audio); token dedicado `` |
| Parametros totales | 960.586.048 (aprox. 0.9B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint de referencia), FP8 y GGUF (repositorios separados) |
| Idiomas soportados | no disponible (la model card no detalla la lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); variantes FP8 y GGUF |
| Dimension de embedding | 1024 completa; dimensiones MRL: 64, 128, 256, 512, 1024 |
| Libreria | sentence-transformers (adaptador 5.7.0), transformers 5.11.0 |
| Pipeline | feature-extraction |
| Tamano del repo | 1.9 GB |

## Arquitectura y entrenamiento

El modelo se construye sobre un backbone de lenguaje denso Qwen3.5 y anade capacidades multimodales para codificar imagenes, video, documentos visuales y audio en el mismo espacio vectorial que el texto. El embedding se extrae del estado oculto de la ultima capa correspondiente a un token `` situado por defecto al final de la secuencia, y se normaliza en L2. La similitud entre consulta y documento se calcula por producto escalar (coseno) sobre esos vectores. El modelo soporta entradas que intercalan varias modalidades, como un video con su pista de audio original (mediante `use_audio_in_video=True`) o una imagen con su pie de texto.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion se remite al informe tecnico (arXiv 2612.15097). La innovacion destacable es la incorporacion de representaciones Matryoshka (MRL) nativas con pooling y normalizacion propios, que permiten truncar el embedding a 64, 128, 256 o 512 dimensiones sin recalcular el vector completo, y la cobertura omniomodal en un unico modelo de menos de mil millones de parametros. El modelo se sirve mediante vLLM y SGLang, ademas de sentence-transformers y transformers.

## Capacidades

- Generacion de embeddings multimodales para texto, imagen, video, documento visual y audio en un espacio vectorial compartido.
- Recuperacion cruzada entre modalidades: consulta en texto contra documentos en imagen, video o audio, y viceversa.
- Procesamiento de video con su banda sonora original o con una pista de audio externa.
- Procesamiento de imagenes con pie de texto asociado (entrada intercalada texto + imagen).
- Embeddings con dimensiones Matryoshka (64, 128, 256, 512, 1024) para indexacion escalable.
- Separacion de roles mediante `encode_query` y `encode_document` en el adaptador de sentence-transformers.
- Soporte de serving nativo con vLLM y SGLang (contenedores Docker documentados en el repositorio GitHub).
- No es un modelo generativo: no produce texto, tool calling ni razonamiento multi-paso.

## Casos de uso

- Busqueda multimodal en plataformas de contenido: una consulta en texto puede recuperar imagenes, videos o audios indexados en el mismo espacio vectorial, lo que simplifica la arquitectura de un buscador unico frente a pipelines separados por modalidad.
- Recuperacion de video con audio: el modelo codifica un video junto con su banda sonora (`use_audio_in_video=True`), lo que permite buscar escenas por lo que se dice en ellas ademas de por lo que se ve.
- Busqueda en archivos de audio y transcripciones: indexar grabaciones de conversaciones, podcasts o reuniones y recuperarlas mediante consultas textuales, util para sistemas de gestion documental con contenido hablado.
- Deduplicacion y clustering de contenido multimedia: comparar embeddings de imagenes, videos y audios para agrupar contenido similar o detectar duplicados en catalogos grandes.
- Recuperacion aumentada (RAG) sobre documentos visuales: indexar PDFs escaneados, presentaciones y capturas como documentos visuales; la puntuacion de 78.5 en la categoria de documentos visuales de MMEB-v3 lo hace adecuado para este escenario.
- Clasificacion y filtrado zero-shot de medios: usar la similitud coseno entre un embedding de consulta y embeddings de candidatos para etiquetar o filtrar contenido sin entrenamiento especifico.
- Sistemas de recomendacion basados en contenido: representar items de distinta naturaleza (texto, imagen, video, audio) en un unico espacio para calcular afinidades con el perfil del usuario.
- Indexacion a gran escala con dimensiones reducidas: usar los embeddings MRL de 64 o 128 dimensiones para reducir memoria y latencia en indices vectoriales, a costa de cierta perdida de precision.

## Benchmarks y rendimiento

Resultados publicados en la model card para el checkpoint BF16 en MMEB-v3 (media sobre 190 tareas; entre parentesis, numero de tareas por categoria):

| Checkpoint BF16 | Global | Imagen (37) | Video (18) | Documento visual (24) | Audio (11) | Texto (53) | Agente (47) |
|---|---:|---:|---:|---:|---:|---:|---:|
| WeMM-Embedding-Omni-0.9B | 58.1 | 73.0 | 66.5 | 78.5 | 49.9 | 45.6 | 48.8 |

No se han publicado en la informacion disponible resultados de benchmarks comparativos frente a otros modelos de embeddings omniomodales, ni datos de MMLU, HumanEval o GSM8K (no aplicables a un modelo de embeddings). El informe tecnico (arXiv 2612.15097) contiene resultados adicionales y detalles del protocolo de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint BF16 ocupa aproximadamente 1.9 GB en disco; en memoria, con overhead de activaciones y procesadores multimodales, se estima un consumo del orden de 3-5 GB en BF16 (estimacion orientativa, no publicada por el autor).
- La variante FP8 reduce el peso de los parametros a la mitad aproximada; la variante GGUF permite cuantizaciones adicionales para CPU y GPU de gama baja.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM deberia poder ejecutar el modelo en BF16 o FP8; A100, H100, L40S y RTX 4090 son opciones holgadas.
- Cabe en GPU de consumo: si, incluidas RTX 3060/4060 de 8 GB y superiores, especialmente con cuantizacion GGUF o FP8.
- Opciones de despliegue: sentence-transformers, transformers (con `trust_remote_code=True`), vLLM, SGLang (serving nativo con Docker documentado en el repositorio GitHub) y llama.cpp/Ollama a traves de la variante GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. El coste depende fuertemente del numero de frames de video y de la duracion del audio procesado.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros modelos de embeddings omniomodales comparables (parametros, contexto, rendimiento o licencia) que permitan una comparativa rigurosa. La model card menciona que la familia WeMM-Embedding-Omni incluye varios tamanos, pero solo se detalla el de 0.9B. Comparativa con alternativas externas: no disponible.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso; su unico uso es la extraccion de embeddings.
- La puntuacion en la categoria de texto de MMEB-v3 (45.6) es la mas baja de todas las categorias, por debajo de imagen (73.0) y documento visual (78.5); para retrieval puramente textual puede haber alternativas especializadas mas precisas.
- La puntuacion en audio (49.9) es tambien moderada; conviene validar el rendimiento en el dominio concreto antes de desplegar en produccion.
- La lista de idiomas soportados no esta publicada; no se puede garantizar un rendimiento uniforme fuera del ingles o del chino sin evaluacion previa.
- La longitud de contexto no esta disponible; el procesamiento de videos largos o audios extensos puede requerir troceado previo.
- Riesgo de sesgo y alucinacion: al ser un modelo de recuperacion, el riesgo se traslada a falsos positivos en la busqueda (recuperar contenido semanticamente proximo pero incorrecto); no se documentan sesgos conocidos en la model card.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Requiere `trust_remote_code=True` y versiones concretas de transformers (5.11.0) y sentence-transformers (5.7.0), lo que puede complicar la integracion en entornos con dependencias fijas.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una adopcion muy temprana y poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B
- Variante FP8: https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B-FP8
- Variante GGUF: https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B-GGUF
- Coleccion WeMM-Embedding: https://huggingface.co/collections/tencent/wemm-embedding
- Repositorio GitHub: https://github.com/Tencent/WeMM-Embedding
- Informe tecnico (arXiv 2612.15097): https://arxiv.org/abs/2612.15097
- Referencia adicional citada en tags (arXiv 2608.24053): https://arxiv.org/abs/2608.24053
- Dataset de ejemplo de Sentence Transformers: https://huggingface.co/datasets/sentence-transformers/example-documents

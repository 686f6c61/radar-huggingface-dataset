# pirola/WeMM-Embedding-Omni-35B-A3B-exl3-5.0bpw

## Resumen

WeMM-Embedding-Omni-35B-A3B es un modelo de embeddings omnimodales desarrollado por el WeChat Vision Team de Tencent. Su funcion es proyectar texto, imagenes, documentos visuales, audio y video a un espacio vectorial compartido, de modo que se puedan comparar y recuperar elementos de cualquier modalidad mediante similitud coseno. El modelo admite entradas que intercalan varias modalidades e incluso codificar un video junto con su pista de sonido.

La arquitectura se basa en un backbone de lenguaje con mezcla de expertos (MoE) de aproximadamente 35B parametros totales y unos 3B parametros activos por token, con una dimension de embedding completa de 2048 y soporte de dimensiones Matryoshka (MRL) de 64, 128, 256, 512, 1024 y 2048. El embedding se obtiene del estado oculto normalizado L2 de la capa final de un token especial ``, colocado por defecto al final de la secuencia.

Esta ficha corresponde a la version cuantizada en EXL3 a 5.0 bits por peso publicada por el usuario pirola. Es relevante porque permite ejecutar un modelo de embeddings multimodales de gran tamano en hardware con menos VRAM que la version BF16 original, manteniendo el pipeline de feature-extraction y la compatibilidad con Sentence Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre backbone de lenguaje, con capas de atencion lineal (GDN) |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 5.0 bpw (5 bits); el modelo original ofrece BF16, FP8 y GGUF |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 25.0 GB) |

## Arquitectura y entrenamiento

El modelo emplea un backbone de mezcla de expertos con unos 3B parametros activos por token y un total de 35B. La inferencia requiere `flash-linear-attention==0.5.2` y `causal-conv1d==1.7.0` para la implementacion fusionada de GDN (gated delta network), lo que indica el uso de capas de atencion lineal hibridas. El modelo se integra con Transformers 5.11.0 y con un adaptador de Sentence Transformers 5.7.0, y expone la generacion de embeddings mediante el token especial `` cuyo estado oculto final se normaliza L2.

La version publicada en este repositorio es una cuantizacion EXL3 a 5.0 bits por peso del checkpoint BF16 original. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo soporta dimensiones Matryoshka (MRL) nativas, lo que permite truncar el embedding a 64, 128, 256, 512, 1024 o 2048 dimensiones con pooling y normalizacion propios del modelo.

## Capacidades

- Generacion de embeddings multimodales en un espacio vectorial compartido para texto, imagenes, documentos visuales, audio y video.
- Codificacion de video con su pista de audio mediante `use_audio_in_video=True`.
- Procesamiento de entradas que intercalan multiples modalidades (por ejemplo, imagen con texto de caption).
- Embeddings de audio independientes a partir de ficheros de audio.
- Dimensiones de embedding configurables mediante MRL: 64, 128, 256, 512, 1024 y 2048.
- Recuperacion y ranking de candidatos mediante similitud coseno.
- Integracion con Sentence Transformers (`encode_query`, `encode_document`, `similarity`) y con Transformers (`AutoModel`, `AutoProcessor`).
- Compatibilidad con despliegue en vLLM y SGLang.
- No se documenta soporte de tool calling ni de agentes, al ser un modelo de feature-extraction.

## Casos de uso

- Busqueda multimodal unificada: indexar un corpus heterogeneo de texto, imagenes, audio y video en un mismo espacio vectorial y recuperar resultados relevantes para una consulta en cualquier modalidad mediante similitud coseno.
- Recuperacion de video con audio: localizar fragmentos de video a partir de consultas textuales aprovechando `use_audio_in_video=True` para incluir la banda sonora en el embedding.
- Busqueda por voz o audio: indexar grabaciones de audio (por ejemplo, conversaciones o notas de voz) y recuperarlas mediante consultas de texto usando los embeddings de audio del modelo.
- Sistemas de recomendacion de contenido multimedia: generar embeddings de catalogo de imagenes, videos y audios para calcular afinidad con el perfil o la consulta del usuario.
- Deduplicacion y agrupacion de activos multimedia: comparar embeddings de imagenes, videos y audios para detectar contenido duplicado o casi duplicado en repositorios grandes.
- Recuperacion aumentada (RAG) multimodal: construir un indice vectorial que incluya documentos visuales, imagenes y audio junto a texto para alimentar pipelines de generacion aumentada.
- Clasificacion zero-shot de medios: usar la similitud entre el embedding de un elemento multimedia y embeddings de etiquetas textuales para clasificar sin entrenamiento adicional.
- Reduccion de costes de almacenamiento: aplicar dimensiones MRL (por ejemplo, 256) para reducir el tamano del indice vectorial manteniendo la calidad de recuperacion.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card referencia una evaluacion en MMEB-v3 con una grafica de puntuaciones por numero de parametros activos, pero los valores concretos no aparecen en el texto proporcionado.

## Requisitos de hardware

- El repo de la cuantizacion EXL3 5.0 bpw ocupa 25.0 GB, por lo que se necesita al menos esa cantidad de VRAM o de memoria combinada para cargar los pesos completos.
- Con 35B parametros totales y cuantizacion de 5 bits, la carga completa requiere del orden de 22-25 GB de VRAM, mas el overhead de activaciones y del procesador multimodal.
- GPU recomendadas: A100 40GB o 80GB, H100, o configuraciones multi-GPU mediante `device_map="auto"`.
- No cabe en GPU de consumo de 24 GB (por ejemplo, RTX 4090) con la carga completa; seria necesario repartir entre varias GPU o usar una cuantizacion de menor precision (el modelo original ofrece GGUF).
- Opciones de despliegue: Sentence Transformers con `device_map="auto"`, Transformers con `attn_implementation="sdpa"`, y servidores vLLM y SGLang (con configuracion Docker documentada en el repositorio de GitHub).
- Requiere `flash-linear-attention==0.5.2` y `causal-conv1d==1.7.0` compilados para CUDA para la implementacion fusionada de GDN.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-35B-A3B (EXL3 5.0 bpw) | 35B totales, ~3B activos | No disponible | Texto, imagen, audio, video | apache-2.0 | Hugging Face (repo de pirola) |
| WeMM-Embedding-Omni-35B-A3B (BF16) | 35B totales, ~3B activos | No disponible | Texto, imagen, audio, video | apache-2.0 | Hugging Face (tencent) |
| WeMM-Embedding-Omni-35B-A3B (FP8) | 35B totales, ~3B activos | No disponible | Texto, imagen, audio, video | apache-2.0 | Hugging Face (tencent) |
| WeMM-Embedding-Omni-35B-A3B (GGUF) | 35B totales, ~3B activos | No disponible | Texto, imagen, audio, video | apache-2.0 | Hugging Face (tencent) |

La comparativa se limita a las variantes de cuantizacion del mismo modelo, ya que no se dispone de datos de modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros de 35B procede del nombre del modelo y no esta verificado.
- El modelo es de feature-extraction: no genera texto ni responde a instrucciones, solo produce embeddings.
- La cuantizacion EXL3 a 5.0 bpw puede introducir perdida de calidad respecto al checkpoint BF16 original; no se documentan metricas de degradacion.
- El adaptador de Sentence Transformers procesa los ejemplos multimedia de uno en uno, aunque puede agrupar entradas de texto de igual longitud.
- La recuperacion requiere elegir una unica dimension (por ejemplo, 256) tanto para la consulta como para el indice; mezclar dimensiones no es valido.
- La licencia apache-2.0 permite uso comercial, pero el modelo depende de codigo personalizado (`trust_remote_code=True`) y de paquetes CUDA especificos (`flash-linear-attention`, `causal-conv1d`) cuya compatibilidad hay que verificar en produccion.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion, al no ser un modelo generativo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pirola/WeMM-Embedding-Omni-35B-A3B-exl3-5.0bpw
- Modelo original BF16: https://huggingface.co/tencent/WeMM-Embedding-Omni-35B-A3B
- Version FP8: https://huggingface.co/tencent/WeMM-Embedding-Omni-35B-A3B-FP8
- Version GGUF: https://huggingface.co/tencent/WeMM-Embedding-Omni-35B-A3B-GGUF
- Coleccion Hugging Face: https://huggingface.co/collections/tencent/wemm-embedding
- Coleccion ModelScope: https://www.modelscope.cn/collections/WeChat-Vision/WeMM-Embedding
- Repositorio GitHub: https://github.com/Tencent/WeMM-Embedding
- Informe tecnico (arXiv 2612.15097): https://arxiv.org/abs/2612.15097
- Referencia arXiv adicional (2608.24053): https://arxiv.org/abs/2608.24053
- Dataset de ejemplo de Sentence Transformers: https://huggingface.co/datasets/sentence-transformers/example-documents

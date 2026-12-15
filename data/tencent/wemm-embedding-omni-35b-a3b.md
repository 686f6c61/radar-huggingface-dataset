# tencent/WeMM-Embedding-Omni-35B-A3B

## Resumen

WeMM-Embedding-Omni-35B-A3B es un modelo de embeddings omnímodo desarrollado por el WeChat Vision Team de Tencent. Su función no es generar texto, sino proyectar texto, imágenes, documentos visuales, audio y vídeo en un espacio vectorial compartido, lo que permite búsqueda y recuperación multimodal mediante similitud coseno. Es relevante porque unifica en un único codificador modalidades que habitualmente requieren modelos separados y pipelines de fusión ad hoc.

El modelo emplea una arquitectura de mezcla de expertos (MoE) con aproximadamente 35 668 509 560 parámetros totales y unos 3B parámetros activos por token, y produce embeddings de 2048 dimensiones con soporte de Matryoshka Representation Learning (dimensiones 64, 128, 256, 512, 1024 y 2048). Cada embedding se deriva del estado oculto de la última capa, normalizado en L2, de un token dedicado `` que por defecto se sitúa al final de la secuencia. Se distribuye bajo licencia Apache 2.0 en formato BF16, con variantes cuantizadas FP8 y GGUF publicadas por el propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con backbone tipo Qwen (`qwen3_5_moe`), codificador multimodal con atención lineal (GDN) |
| Parametros totales | 35 668 509 560 (~35,7B) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal), FP8 y GGUF (variantes publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 71,4 GB) |
| Dimension de embedding | 2048 (Matryoshka: 64, 128, 256, 512, 1024, 2048) |
| Modalidades de entrada | texto, imagen, documento visual, audio, vídeo (con o sin pista de audio) |
| Libreria | sentence-transformers (adaptador 5.7.0), transformers 5.11.0 |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo se construye sobre un backbone de mezcla de expertos de tipo Qwen (`qwen3_5_moe`) con unos 3B parámetros activos por token sobre un total de ~35,7B. Incorpora atención lineal mediante Gated DeltaNet (GDN), con dependencias declaradas `flash-linear-attention==0.5.2` y `causal-conv1d==1.7.0` para kernels fusionados. El proceso de embedding extrae el estado oculto de la última capa asociado a un token especial ``, lo normaliza en L2 y aplica pooling Matryoshka para permitir truncar la dimensión a 64, 128, 256, 512, 1024 o 2048 sin reentrenar. El adaptador de Sentence Transformers expone `encode_query` y `encode_document`, y permite concatenar texto con imagen (imagen con pie) o audio con vídeo (banda sonora original mediante `use_audio_in_video=True`).

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. El autor referencia dos informes técnicos (arXiv 2612.15097 y arXiv 2608.24053) donde presumiblemente se documentan estos extremos, pero su contenido no está incluido en los datos disponibles.

## Capacidades

- Generación de embeddings multimodales en un espacio vectorial compartido para texto, imagen, documento visual, audio y vídeo.
- Codificación conjunta de vídeo y su banda sonora, así como de entradas que intercalan varias modalidades.
- Recuperación y ranking por similitud coseno entre consultas y documentos de distinta modalidad.
- Soporte de Matryoshka Representation Learning: pooling nativo a 64, 128, 256, 512, 1024 y 2048 dimensiones.
- Procesamiento de imágenes con pie de foto (pasando `text=` junto a `image=`) y de vídeo con pista de audio externa (`audio=` junto a `video=`).
- Integración con Sentence Transformers (`encode_query`, `encode_document`, `similarity`) y con Transformers (`AutoModel`, `AutoProcessor`).
- Compatibilidad con despliegue en vLLM y SGLang mediante configuración nativa con Docker.
- No es un modelo generativo: no produce texto ni razonamiento, solo representaciones vectoriales.

## Casos de uso

- Búsqueda multimodal en catálogos de producto: indexar fichas con imagen, vídeo de demostración y audio descriptivo en un mismo espacio vectorial y recuperar por consulta textual o por imagen de referencia, usando la dimensión Matryoshka adecuada al coste de almacenamiento.
- Recuperación aumentada (RAG) sobre documentación visual: indexar PDF con gráficos, capturas y tablas como documentos visuales y recuperar fragmentos relevantes para una consulta en lenguaje natural.
- Búsqueda en archivos de audio y vídeo: localizar grabaciones que contengan una temática concreta (por ejemplo, conversaciones o música) aprovechando la codificación de audio y de la banda sonora del vídeo.
- Moderación y deduplicación de contenido multimedia: comparar imágenes, vídeos y audios por similitud coseno para detectar duplicados o contenido casi idéntico a gran escala.
- Sistemas de recomendación multimodal: representar ítems con texto, imagen y vídeo en un vector común y calcular vecinos más cercanos para sugerencias.
- Búsqueda por ejemplo visual (image-to-image, video-to-video): usar la embedding de una imagen o fotograma como consulta para recuperar elementos similares en la base indexada.
- Clasificación zero-shot por prototipos: construir embeddings de descripciones textuales de categorías y asignar cada imagen, audio o vídeo a la categoría más próxima por similitud coseno.

## Benchmarks y rendimiento

La model card menciona una evaluación en MMEB-v3 con una figura comparativa por número de parámetros activos, pero los valores numéricos no están incluidos en la información proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el checkpoint completo ocupa ~71,4 GB en disco, por lo que la carga en BF16 requiere del orden de 70-80 GB de VRAM; con `device_map="auto"` se reparte entre varias GPU.
- Variante FP8: reduce aproximadamente a la mitad el peso, en torno a 35-40 GB de VRAM.
- Variante GGUF: permite cuantizaciones de menor precisión (el nivel concreto no está detallado en la información disponible) para ajustar el consumo a GPUs de menor capacidad.
- GPU recomendadas: para BF16, H100 80 GB o A100 80 GB en una sola tarjeta, o reparto multi-GPU con `device_map="auto"`; para FP8, GPUs con soporte FP8 como H100 o L40S.
- GPU de consumo: no cabe en tarjetas de 24 GB en BF16; sería necesario recurrir a las variantes cuantizadas GGUF y verificar el tamaño final del archivo, dato no disponible.
- Opciones de despliegue: Sentence Transformers con `device_map="auto"`, Transformers con `attn_implementation="sdpa"`, y servidores vLLM y SGLang mediante configuración nativa con Docker documentada en el repositorio de GitHub.
- Dependencias específicas: `flash-linear-attention==0.5.2` y `causal-conv1d==1.7.0` para los kernels fusionados de GDN; PyTorch con CUDA, TorchVision y TorchAudio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables de embeddings omnímodos con arquitectura MoE de este tamaño. Como referencia estructural, el propio autor publica variantes cuantizadas del mismo modelo:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WeMM-Embedding-Omni-35B-A3B | ~35,7B totales, ~3B activos | no disponible | apache-2.0 | Hugging Face, ModelScope |
| WeMM-Embedding-Omni-35B-A3B-FP8 | ~35,7B totales, ~3B activos | no disponible | apache-2.0 | Hugging Face |
| WeMM-Embedding-Omni-35B-A3B-GGUF | ~35,7B totales, ~3B activos | no disponible | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo generativo: no responde preguntas ni produce texto; solo genera embeddings. No debe usarse como LLM.
- El adaptador de Sentence Transformers procesa los ejemplos multimedia individualmente; solo agrupa en lote entradas de texto de igual longitud, lo que limita el throughput en cargas multimodales.
- El ejemplo de vídeo usa los fotogramas por defecto; para incluir la banda sonora hay que pasar `use_audio_in_video=True` explícitamente, de lo contrario se pierde el audio.
- La dimensión de embedding debe elegirse de forma coherente entre consulta e índice; mezclar dimensiones distintas invalida la comparación por similitud coseno.
- Requiere `trust_remote_code=True` y versiones muy específicas de Transformers (5.11.0) y Sentence Transformers (5.7.0), lo que puede generar fricción en entornos con versiones distintas.
- El tamaño del repo (71,4 GB) y la necesidad de kernels CUDA específicos (GDN) complican el despliegue en entornos sin GPU NVIDIA.
- Sesgos conocidos, riesgo de alucinación en recuperación y cobertura idiomática: no disponibles en la información proporcionada; la lista de idiomas soportados no se detalla.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), conviene revisar los términos de los modelos base y de los datasets de entrenamiento, no detallados aquí.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Embedding-Omni-35B-A3B
- Variante FP8: https://huggingface.co/tencent/WeMM-Embedding-Omni-35B-A3B-FP8
- Variante GGUF: https://huggingface.co/tencent/WeMM-Embedding-Omni-35B-A3B-GGUF
- Colección WeMM-Embedding en Hugging Face: https://huggingface.co/collections/tencent/wemm-embedding
- Colección en ModelScope: https://www.modelscope.cn/collections/WeChat-Vision/WeMM-Embedding
- Repositorio en GitHub: https://github.com/Tencent/WeMM-Embedding
- Informe técnico (arXiv 2612.15097): https://arxiv.org/abs/2612.15097
- Referencia arXiv 2608.24053: https://arxiv.org/abs/2608.24053
- Dataset de ejemplo de Sentence Transformers: https://huggingface.co/datasets/sentence-transformers/example-documents

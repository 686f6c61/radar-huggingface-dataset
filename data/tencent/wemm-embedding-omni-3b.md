# tencent/WeMM-Embedding-Omni-3B

## Resumen

WeMM-Embedding-Omni-3B es un modelo de embeddings omniomodales desarrollado por el WeChat Vision Team de Tencent. Su funcion es proyectar texto, imagenes, documentos visuales, audio y video a un espacio vectorial compartido, de modo que puedan compararse directamente mediante similitud coseno. Esto resuelve el problema de la busqueda y recuperacion cross-modal: consultar con texto un corpus de imagenes, audio o video, o combinar varias modalidades en una misma entrada (por ejemplo, un video con su banda sonora o una imagen con su pie de foto).

El modelo emplea un backbone de lenguaje denso (etiquetado como qwen3_5) con 3.283.128.648 parametros totales y genera embeddings de 2048 dimensiones mediante Matryoshka Representation Learning (MRL), lo que permite truncar a 64, 128, 256, 512 o 1024 dimensiones sin reentrenar. La representacion se obtiene del estado oculto de la ultima capa, normalizado en L2, asociado a un token dedicado de embedding.

Es relevante porque unifica en un unico checkpoint tareas que habitualmente requieren modelos separados (CLIP para vision-texto, CLAP para audio-texto, etc.), con soporte nativo de interleaving multimodal y una licencia Apache 2.0 permisiva para uso comercial. El checkpoint publicado es BF16, con variantes FP8 y GGUF disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con backbone de lenguaje qwen3_5 y token dedicado de embedding |
| Parametros totales | 3.283.128.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint principal), FP8, GGUF |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF |
| Dimension del embedding | 2048 (MRL: 64, 128, 256, 512, 1024, 2048) |
| Modalidades | texto, imagen, documento visual, audio, video (con audio opcional) |
| Libreria | sentence-transformers, transformers |
| Version de transformers | 5.11.0 |
| Version de sentence-transformers | 5.7.0 |
| Tamano del repo | 6,6 GB |

## Arquitectura y entrenamiento

El modelo se basa en un transformer denso que actua como backbone de lenguaje (qwen3_5) y produce un embedding a partir del estado oculto de la ultima capa asociado a un token especial de embedding, colocado por defecto al final de la secuencia de entrada. La representacion se normaliza en L2 y se aplica pooling MRL para obtener dimensiones reducidas (64 a 2048). El modelo acepta entradas intercaladas de multiples modalidades y puede codificar un video junto con su pista de audio mediante el flag `use_audio_in_video`, o combinar texto e imagen en una misma entrada.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card remite al informe tecnico (arXiv:2612.15097) para los protocolos de evaluacion y resultados adicionales. La innovacion principal es la unificacion de cinco modalidades en un unico espacio vectorial con soporte de dimensiones adaptativas via MRL, lo que permite equilibrar coste de almacenamiento y precision en la indexacion.

## Capacidades

- Generacion de embeddings de texto con dimension configurable (64 a 2048).
- Embeddings de imagen y de documentos visuales (capturas, paginas escaneadas, graficos).
- Embeddings de audio, incluyendo voz y grabaciones independientes.
- Embeddings de video a partir de fotogramas, con opcion de incorporar la banda sonora.
- Entradas multimodales intercaladas: imagen con pie de texto, video con audio externo o integrado.
- Recuperacion cross-modal: consulta de texto contra corpus de imagen, audio o video y viceversa.
- Soporte de MRL para indexacion escalable con truncado de dimension.
- No se documentan capacidades de tool calling, agentes ni modo thinking: el modelo es exclusivamente de extraccion de caracteristicas (feature-extraction).

## Casos de uso

- Busqueda semantica multimodal en repositorios corporativos: indexar imagenes, PDFs escaneados, audios y videos en un unico espacio vectorial de 256 o 512 dimensiones y permitir consultas en lenguaje natural, reduciendo el coste de almacenamiento gracias al truncado MRL.
- Moderacion de contenido audiovisual: comparar fotogramas y pistas de audio de un video contra un catalogo de referencia de contenido prohibido usando similitud coseno en un espacio comun.
- Recomendacion de contenido en plataformas de streaming: generar embeddings de trailers (video+audio) y de descripciones textuales para emparejar preferencias del usuario con catalogo sin necesidad de metadatos manuales.
- Deduplicacion de archivos multimedia: detectar imagenes, audios o videos duplicados o casi duplicados comparando embeddings normalizados, robusto ante recodificaciones o cambios de formato.
- Asistencia a personas con discapacidad visual: dado un audio o una consulta hablada, recuperar imagenes o documentos visuales relevantes del entorno indexado mediante similitud cross-modal.
- Analisis de reuniones y clases grabadas: indexar el audio y los fotogramas de la pizarra o presentacion en un mismo espacio para recuperar el momento exacto de una grabacion a partir de una pregunta textual.
- Enriquecimiento de bases de datos de e-commerce: generar embeddings conjuntos de imagen de producto, ficha de texto y video demostrativo para busqueda visual y recuperacion por similitud.

## Benchmarks y rendimiento

Resultados en MMEB-v3 con checkpoints BF16 (media sobre 190 tareas). La informacion proporcionada solo incluye la fila completa del modelo de 3B para Overall, Image, Video, Visual document; las columnas Audio, Text y Agent del 3B aparecen truncadas en la model card.

| Checkpoint BF16 | Overall | Image (37) | Video (18) | Visual document (24) | Audio (11) | Text (53) | Agent (47) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0.9B | 58,1 | 73,0 | 66,5 | 78,5 | 49,9 | 45,6 | 48,8 |
| 3B | 61,8 | 78,2 | 70,8 | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 6,6 GB de pesos mas overhead de activaciones y procesadores de vision/audio; se recomienda un minimo de 12-16 GB para inferencia comoda con batch pequeno.
- GPU recomendadas: A100, H100 o L40S para indexacion a gran escala; RTX 4090 (24 GB) para desarrollo y serving de batch moderado.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y previsiblemente en GPUs de 16 GB usando la variante FP8 o GGUF.
- Opciones de despliegue: sentence-transformers, transformers con `trust_remote_code`, vLLM y SGLang (con configuracion Docker descrita en el repositorio de GitHub), y llama.cpp/Ollama a traves del checkpoint GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables (parametros, contexto, rendimiento y licencia) para construir una tabla fiable. La model card unicamente compara el propio modelo de 3B con el de 0.9B de la misma familia en MMEB-v3.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de equidad en la informacion disponible.
- Riesgo de alucinacion no aplica en sentido generativo (el modelo no genera texto), pero si existe riesgo de recuperaciones erroneas por falsos positivos en similitud coseno, especialmente con embeddings truncados a 64 o 128 dimensiones.
- Longitud de contexto no especificada: entradas de video o audio muy largas pueden requerir troceado previo.
- Idiomas soportados no declarados; el rendimiento multilingue no esta verificado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el informe tecnico y los terminos de los datasets de entrenamiento (no detallados) antes de desplegar en produccion.
- Requiere `trust_remote_code=True` y versiones concretas de transformers (5.11.0) y sentence-transformers (5.7.0), lo que puede generar friccion en entornos con dependencias fijadas.
- El checkpoint principal es BF16; para produccion con memoria limitada debe usarse la variante FP8 o GGUF, cuyas perdidas de precision no estan cuantificadas en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Embedding-Omni-3B
- Coleccion WeMM-Embedding: https://huggingface.co/collections/tencent/wemm-embedding
- Checkpoint FP8: https://huggingface.co/tencent/WeMM-Embedding-Omni-3B-FP8
- Checkpoint GGUF: https://huggingface.co/tencent/WeMM-Embedding-Omni-3B-GGUF
- Repositorio GitHub: https://github.com/Tencent/WeMM-Embedding
- Informe tecnico: https://arxiv.org/abs/2612.15097
- Paper adicional referenciado: https://arxiv.org/abs/2608.24053
- Dataset de ejemplo de Sentence Transformers: https://huggingface.co/datasets/sentence-transformers/example-documents

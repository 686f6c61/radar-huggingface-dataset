# suryatmodulus/WeMM-Embedding-Omni-0.9B

## Resumen

WeMM-Embedding-Omni-0.9B es un modelo de embeddings omniomodales desarrollado por el WeChat Vision Team de Tencent. Su funcion es proyectar texto, imagenes, documentos visuales, audio y video a un espacio vectorial compartido, lo que permite busqueda y recuperacion cruzada entre modalidades (por ejemplo, recuperar un video a partir de una consulta textual o emparejar una pista de audio con su transcripcion). El checkpoint publicado en este repositorio es la version BF16 del modelo de 0,9B parametros, con backbone de lenguaje denso y una unica dimension de embedding completa de 1024.

El modelo emplea un token dedicado de embedding cuyo estado oculto final, normalizado en L2, se usa como representacion del input. Incorpora soporte de Matryoshka Representation Learning (MRL), lo que permite truncar el vector a 64, 128, 256 o 512 dimensiones sin reentrenar. Esto resulta relevante para sistemas de recuperacion a gran escala donde el coste de almacenamiento e indexado es critico.

La relevancia actual reside en la consolidacion de los embeddings omniomodales como infraestructura para RAG multimodal y busqueda semantica unificada. Con 960 millones de parametros y licencia Apache 2.0, el modelo es desplegable en hardware modesto y ofrece una alternativa abierta a soluciones propietarias de embedding multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia qwen3_5) con token de embedding dedicado |
| Parametros totales | 960.586.048 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este repo), FP8 y GGUF (repos separados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension de embedding | 1024 (MRL: 64, 128, 256, 512, 1024) |
| Modalidades | texto, imagen, documento visual, audio, video |
| Libreria | sentence-transformers 5.7.0, transformers 5.11.0 |

## Arquitectura y entrenamiento

El modelo se basa en un backbone de lenguaje denso de la familia qwen3_5 con un procesador multimodal que acepta texto, imagen, audio y video de forma intercalada. La representacion de cada input se extrae del estado oculto de la ultima capa correspondiente a un token especial de embedding, colocado por defecto al final de la secuencia, y se normaliza en L2. El modelo soporta entradas que combinan modalidades, como un video con su banda sonora original (mediante el flag `use_audio_in_video=True`) o una imagen con su pie de foto.

El entrenamiento se orienta a la recuperacion multimodal y se evalua sobre MMEB-v3, un benchmark de 190 tareas que cubre imagen, video, documento visual, audio, texto y agentes. La model card referencia un informe tecnico (arXiv:2612.15097) para detalles de composicion del dataset, numero de tokens y si hubo etapas de RLHF o DPO; esa informacion no esta disponible en los datos proporcionados. La innovacion destacable es la integracion de MRL nativo con pooling y normalizacion propios, accesible mediante el parametro `dimension` en la API.

## Capacidades

- Generacion de embeddings para texto, imagen, documento visual, audio y video en un espacio vectorial unico.
- Recuperacion cruzada entre modalidades: consulta textual contra indice de imagenes, videos o audios, y viceversa.
- Procesamiento de entradas intercaladas (imagen con texto, video con audio).
- Embeddings de dimension variable mediante MRL (64, 128, 256, 512, 1024).
- Interfaz compatible con sentence-transformers (`encode_query`, `encode_document`, `similarity`).
- Uso directo con transformers (`AutoModel`, `AutoProcessor`) con `trust_remote_code`.
- Despliegue en servidores de inferencia mediante vLLM y SGLang (segun la model card).
- No es un modelo generativo: no produce texto, solo representaciones vectoriales.

## Casos de uso

- Busqueda semantica multimodal en plataformas de contenido: indexar imagenes, videos y audios junto a sus metadatos y permitir consultas en lenguaje natural sobre el catalogo completo, aprovechando el espacio vectorial compartido.
- RAG multimodal: recuperar fragmentos de documentos visuales (PDFs escaneados, presentaciones) y transcripciones de audio para alimentar a un LLM generativo, usando embeddings de 256 dimensiones para reducir el coste del indice.
- Moderacion y clasificacion de contenido audiovisual: comparar nuevas subidas contra un banco de contenido etiquetado para detectar duplicados o material similar, gracias a la capacidad de embeber video con su audio.
- Sistemas de recomendacion cross-modal: emparejar descripciones textuales de productos con sus imagenes o videos demostrativos, con similitud coseno como senal de relevancia.
- Busqueda en archivos de audio y video: localizar grabaciones por contenido hablado o escenas visuales sin depender de transcripcion previa, usando el embedding de audio directo.
- Deduplicacion de datasets multimodales: detectar pares imagen-texto o video-audio casi identicos en corpus de entrenamiento mediante similitud de embeddings truncados a 128 dimensiones.
- Agentes con memoria multimodal: indexar observaciones (capturas, clips, audios) en un almacen vectorial para recuperacion en tareas de razonamiento de varios pasos.
- Filtrado previo en pipelines de vision: recuperar candidatos relevantes antes de aplicar modelos mas costosos de captioning o deteccion.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre MMEB-v3 (checkpoint BF16, media de 190 tareas):

| Checkpoint | Overall | Imagen (37) | Video (18) | Documento visual (24) | Audio (11) | Texto (53) | Agente (47) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0.9B | 58.1 | 73.0 | 66.5 | 78.5 | 49.9 | 45.6 | 48.8 |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) ni comparativas numericas con modelos de embedding alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 2 GB solo para pesos; con activaciones y procesadores multimodales, prever 4-6 GB.
- VRAM estimada en FP8: aproximadamente 1 GB para pesos, 2-3 GB en total con overhead.
- VRAM estimada en GGUF (Q4): por debajo de 1 GB para pesos; viable en GPUs integradas o CPU.
- GPUs recomendadas: A100, H100 o L40S para alto throughput; RTX 4090, RTX 3090 y RTX 4080 sobradas para inferencia individual.
- Cabe en GPUs de consumo: si, incluidas RTX 3060 (12 GB), RTX 4060 Ti y superiores; en GGUF tambien en equipos sin GPU dedicada.
- Opciones de despliegue: sentence-transformers, transformers con `trust_remote_code`, vLLM y SGLang (soporte documentado en el repositorio de GitHub), llama.cpp mediante el checkpoint GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos numericos de modelos comparables de embedding omnimodal (parametros, contexto, rendimiento y licencia) que permitan una comparativa rigurosa. Se indica "no disponible". Como referencia cualitativa, la model card menciona la familia WeMM-Embedding-Omni de Tencent en distintos tamanos, pero no se aportan sus especificaciones.

## Limitaciones y advertencias

- Modelo de embeddings, no generativo: no responde preguntas ni produce texto; requiere un LLM u otro componente para tareas de generacion.
- El rendimiento en audio (49.9) y texto (45.6) es notablemente inferior al de imagen (73.0) y documento visual (78.5); conviene validar por modalidad antes de produccion.
- La longitud de contexto no esta documentada en la informacion disponible; inputs largos (videos extensos, audios prolongados) pueden requerir troceado.
- Idiomas soportados no especificados; el rendimiento multilingue no esta garantizado ni evaluado en los datos aportados.
- Riesgo de sesgo en los embeddings heredado de los datos de entrenamiento, no cuantificado en la model card.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del autor; auditar antes de desplegar en entornos sensibles.
- Dependencias estrictas de version (transformers 5.11.0, sentence-transformers 5.7.0); incompatibilidades con versiones anteriores pueden romper la carga.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantias; verificar los terminos de los datasets de ejemplo referenciados.
- El repositorio indica 0 descargas y 0 likes en el momento de la consulta; madurez de la comunidad no verificable.

## Enlaces

- Hugging Face: https://huggingface.co/suryatmodulus/WeMM-Embedding-Omni-0.9B
- Checkpoint original BF16: https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B
- Version FP8: https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B-FP8
- Version GGUF: https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B-GGUF
- Coleccion Hugging Face: https://huggingface.co/collections/tencent/wemm-embedding
- Informe tecnico: https://arxiv.org/abs/2612.15097
- Paper adicional referenciado: https://arxiv.org/abs/2608.24053
- Repositorio GitHub: https://github.com/Tencent/WeMM-Embedding
- Dataset de ejemplo: https://huggingface.co/datasets/sentence-transformers/example-documents

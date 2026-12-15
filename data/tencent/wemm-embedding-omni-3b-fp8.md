# tencent/WeMM-Embedding-Omni-3B-FP8

## Resumen

WeMM-Embedding-Omni-3B-FP8 es la versión cuantizada en FP8 del modelo de embeddings omnímodales WeMM-Embedding-Omni-3B, desarrollado por el equipo WeChat Vision de Tencent. Su propósito es proyectar texto, imágenes, documentos visuales, audio y vídeo a un espacio vectorial compartido, permitiendo búsqueda y recuperación entre modalidades (por ejemplo, consultar con texto y recuperar un vídeo o un audio). Es relevante porque unifica en un único codificador de 3.283.128.720 parámetros lo que habitualmente requiere varios modelos especializados, y porque la variante FP8 reduce el peso del repositorio a 5,7 GB para despliegue en producción.

El modelo se distribuye con el adaptador de Sentence Transformers 5.7.0 y requiere Transformers 5.11.0, además de una GPU con soporte de multiplicación matricial FP8 en CUDA. La arquitectura declarada en los metadatos es `qwen3_5`, con backbone de lenguaje denso y una dimensión de embedding completa de 2048, compatible con Matryoshka Representation Learning (dimensiones 64, 128, 256, 512, 1024 y 2048).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con backbone de lenguaje `qwen3_5` y frontend multimodal (visión, audio, vídeo) |
| Parámetros totales | 3.283.128.720 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | FP8 (E4M3FN weight-only con escalas FP32 estáticas por tensor); también existen versiones BF16 y GGUF del modelo base |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 5,7 GB) |

Dimensión de embedding completa: 2048. Dimensiones Matryoshka soportadas: 64, 128, 256, 512, 1024 y 2048. El embedding se obtiene del estado oculto de la última capa, normalizado en L2, correspondiente a un token dedicado `` colocado por defecto al final de la secuencia.

## Arquitectura y entrenamiento

El modelo combina un backbone de lenguaje denso basado en `qwen3_5` con un frontend multimodal que procesa imágenes, vídeos (incluyendo su pista de audio mediante `use_audio_in_video=True`) y audio independiente. La representación final se extrae de un token especial `` situado al final de la entrada, y se normaliza en L2. El pooling Matryoshka permite truncar la dimensión del vector sin reentrenar, lo que facilita índices vectoriales de distinto coste.

La cuantización FP8 afecta únicamente a las proyecciones gate, up y down de la FFN del modelo de lenguaje, almacenadas en E4M3FN con escalas estáticas FP32 por tensor; en tiempo de ejecución en CUDA se calculan escalas dinámicas de activación y se ejecuta la multiplicación matricial en FP8. El frontend de medios y los pesos protegidos mantienen la precisión original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de embeddings multimodales en un espacio vectorial compartido para texto, imagen, documento visual, audio y vídeo.
- Codificación conjunta de vídeo y su banda sonora, y de entradas que intercalan varias modalidades.
- Recuperación cross-modal: consultas de texto contra documentos de imagen, vídeo o audio, y viceversa.
- Pooling Matryoshka con dimensiones seleccionables (64 a 2048) para equilibrar precisión y coste de almacenamiento.
- Separación explícita entre `encode_query` y `encode_document` en el adaptador de Sentence Transformers.
- Soporte de entrada con imagen acompañada de texto (caption) y de vídeo con pista de audio externa.
- No es un modelo generativo: no realiza tool calling, razonamiento multi-paso ni generación de texto libre.

## Casos de uso

- Búsqueda multimodal en catálogos de producto: indexar imágenes y fichas de texto en el mismo espacio vectorial y permitir consultas en lenguaje natural que recuperen el producto por su imagen o su descripción, usando la dimensión Matryoshka de 256 para reducir el tamaño del índice.
- Recuperación de vídeo por contenido: codificar vídeos con sus fotogramas y banda sonora (`use_audio_in_video=True`) y responder consultas textuales del tipo "qué vídeo muestra una conversación", adecuado porque el modelo unifica vídeo y audio en un único vector.
- Búsqueda en archivos de audio y transcripciones: indexar grabaciones de voz junto a documentos de texto para localizar la grabación que contiene una conversación concreta, aprovechando la codificación de audio independiente.
- Deduplicación y clustering de contenido multimedia: generar embeddings de imágenes, vídeos y audios para agrupar contenido duplicado o similar en pipelines de moderación y curación de datasets.
- Sistemas RAG multimodales: usar el modelo como codificador de recuperación en un pipeline RAG que indexe documentos visuales (PDF con figuras, capturas) y texto, y recupere los fragmentos relevantes antes de pasarlos a un LLM generador.
- Búsqueda visual en documentación técnica: indexar diagramas, capturas de pantalla y texto de manuales para que los usuarios encuentren el gráfico o la sección relevante mediante una consulta textual.
- Enrutado y clasificación de medios: calcular similitud entre una entrada multimedia y un conjunto de prototipos textuales para clasificar tickets, incidencias o contenidos en categorías predefinidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enlaza una sección de evaluación MMEB-v3, pero los valores numéricos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 5,7 GB en FP8; con overhead de activaciones y frontend multimodal se estima un consumo en torno a 7-10 GB en FP8, aunque no se proporciona una cifra oficial.
- GPU recomendadas: se requiere una GPU CUDA con soporte de multiplicación matricial FP8 (arquitecturas Hopper o Ada, como H100, L40S o RTX 4090). No se garantiza funcionamiento en GPUs sin soporte FP8 nativo.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB) y GPUs Ada de gama alta; no se confirma soporte en GPUs consumer sin FP8.
- Opciones de despliegue: Sentence Transformers 5.7.0, Transformers 5.11.0 con `trust_remote_code=True`, y serving nativo con vLLM y SGLang según la model card. Existe versión GGUF del modelo base para despliegues con llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-3B-FP8 | 3.283.128.720 | No disponible | Texto, imagen, vídeo, audio | Apache 2.0 | Hugging Face, ModelScope |
| WeMM-Embedding-Omni-3B (BF16) | 3.283.128.720 | No disponible | Texto, imagen, vídeo, audio | Apache 2.0 | Hugging Face |
| WeMM-Embedding-Omni-3B-GGUF | No disponible | No disponible | Texto, imagen, vídeo, audio | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones de modelos competidores de otras familias en la información proporcionada, por lo que no se puede establecer una comparativa de rendimiento con alternativas.

## Limitaciones y advertencias

- La cuantización FP8 exige hardware CUDA con soporte de multiplicación matricial FP8; en GPUs sin esa capacidad el modelo no funcionará correctamente o requerirá la versión BF16.
- El adaptador de Sentence Transformers procesa las entradas de una lista de forma individual para aplicar una escala de activación dinámica por entrada, lo que puede afectar al throughput en lotes grandes.
- No hay información sobre idiomas soportados; no se puede asumir un rendimiento multilingüe más allá de lo que indique la evaluación del modelo base.
- No se han publicado resultados de benchmarks en la información disponible, por lo que no se puede verificar la calidad de recuperación frente a alternativas.
- Al ser un modelo de embeddings y no generativo, no debe usarse para tareas de generación, razonamiento o tool calling.
- La licencia Apache 2.0 permite uso comercial, pero el modelo requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; conviene auditar dicho código antes de desplegarlo en producción.
- El modelo base tiene una fecha de creación de diciembre de 2026 y solo 151 descargas y 1 like en el momento de la consulta, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/WeMM-Embedding-Omni-3B-FP8
- Modelo base BF16: https://huggingface.co/tencent/WeMM-Embedding-Omni-3B
- Versión GGUF: https://huggingface.co/tencent/WeMM-Embedding-Omni-3B-GGUF
- Colección en Hugging Face: https://huggingface.co/collections/tencent/wemm-embedding
- Colección en ModelScope: https://www.modelscope.cn/collections/WeChat-Vision/WeMM-Embedding
- Repositorio GitHub: https://github.com/Tencent/WeMM-Embedding
- Technical Report: https://arxiv.org/abs/2612.15097
- Paper adicional: https://arxiv.org/abs/2608.24053
- Dataset de ejemplo de Sentence Transformers: https://huggingface.co/datasets/sentence-transformers/example-documents

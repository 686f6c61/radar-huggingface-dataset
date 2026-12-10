# tencent/WeMM-Embedding-Omni-9B-FP8

## Resumen

WeMM-Embedding-Omni-9B-FP8 es la versión cuantizada en FP8 del modelo de embeddings omnicanal WeMM-Embedding-Omni-9B, desarrollado por el equipo de visión de WeChat en Tencent. El modelo proyecta texto, imágenes, documentos visuales, audio y vídeo a un espacio vectorial compartido, de modo que una consulta textual puede recuperarse contra documentos de cualquier modalidad mediante similitud coseno. Es relevante porque unifica la búsqueda multimodal en un único codificador de 9.470 millones de parámetros con backbone lingüístico denso de tipo Qwen, sin necesidad de desplegar un modelo separado por modalidad.

El checkpoint que nos ocupa aplica cuantización weight-only E4M3FN a las proyecciones del FFN del backbone lingüístico (gate, up y down), manteniendo el frontend multimedia y los pesos protegidos en la precisión original. El resultado es un repositorio de 14,1 GB que reduce la huella de memoria frente al BF16 y permite servir el modelo en GPUs con soporte de multiplicación matricial FP8. La generación de embeddings se basa en el estado oculto de la última capa, normalizado en L2, de un token dedicado de embedding situado al final de la secuencia.

Soporta Matryoshka Representation Learning (MRL) con dimensiones de 64, 128, 256, 512, 1024, 2048 y 4096, lo que permite ajustar el coste de indexación y almacenamiento según la tolerancia a la pérdida de precisión en la recuperación. La licencia Apache 2.0 facilita su adopción comercial, aunque la información pública disponible sobre el modelo es todavía muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con backbone lingüístico Qwen3.5 y frontend multimedia multimodal; token dedicado de embedding |
| Parametros totales | 9.470.493.528 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3FN weight-only con escalas FP32 estáticas por tensor); existen versiones BF16 y GGUF del modelo base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizado FP8), adaptador sentence-transformers, variante GGUF disponible en el modelo base |

## Arquitectura y entrenamiento

El modelo es un codificador denso de 9.470 millones de parámetros construido sobre un backbone lingüístico Qwen3.5 al que se añade un frontend multimedia capaz de procesar imágenes, vídeo (con o sin pista de audio) y audio. Cada entrada se codifica en un vector derivado del estado oculto de la última capa de un token `` dedicado, normalizado en L2. La dimensión completa del embedding es 4096, con pooling MRL nativo que permite truncar a 64, 128, 256, 512, 1024 o 2048 dimensiones. La cuantización FP8 se aplica únicamente a las proyecciones gate, up y down del FFN lingüístico, con escalas estáticas FP32 por tensor y escalas de activación dinámicas calculadas en tiempo de ejecución en CUDA.

No se dispone de información detallada sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card cita dos informes técnicos (arXiv:2612.15097 y arXiv:2608.24053) que presumiblemente contienen esos detalles, pero su contenido no está incluido en la información proporcionada.

## Capacidades

- Generación de embeddings multimodales unificados para texto, imágenes, documentos visuales, audio y vídeo en un espacio vectorial compartido.
- Codificación conjunta de vídeo con su banda sonora mediante el parámetro `use_audio_in_video=True`, o con una pista de audio externa pasada junto al vídeo.
- Procesamiento de entradas que intercalan varias modalidades, como una imagen acompañada de un pie de texto.
- Embeddings de audio independientes a partir de archivos de audio (por ejemplo MP3).
- Soporte de Matryoshka Representation Learning con dimensiones de 64 a 4096, con pooling y normalización nativos.
- Interfaz de recuperación mediante `encode_query` y `encode_document` en Sentence Transformers, con ranking por similitud coseno.
- Compatibilidad con Transformers 5.11.0 y Sentence Transformers 5.7.0, con `trust_remote_code=True`.
- Servido nativo mediante vLLM y SGLang según la documentación del repositorio de GitHub.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento, ya que se trata de un modelo de embeddings y no de generación.

## Casos de uso

- Búsqueda multimodal en catálogos de producto: indexar imágenes, vídeos demostrativos y descripciones textuales de un catálogo en un único espacio vectorial, de modo que una consulta en lenguaje natural recupere el artículo correcto independientemente de la modalidad del documento.
- Recuperación aumentada por generación (RAG) sobre archivos corporativos mixtos: indexar PDF con gráficos, presentaciones con imágenes y transcripciones de audio en la misma colección y recuperar los fragmentos relevantes para alimentar a un LLM.
- Moderación de contenido audiovisual: comparar fotogramas, clips de vídeo y pistas de audio contra una base de contenido prohibido previamente vectorizado, aprovechando la codificación conjunta de vídeo y sonido.
- Búsqueda en archivos de medios de comunicación: localizar una declaración concreta en un fondo de vídeos y audios a partir de una consulta textual, usando la dimensión MRL de 256 para reducir el coste de almacenamiento del índice.
- Recomendación cruzada de contenidos: calcular similitud entre un pódcast (audio), un artículo (texto) y un vídeo relacionado para construir recomendaciones que cruzan formatos.
- Detección de duplicados y near-duplicates multimedia: comparar embeddings de imágenes, vídeos y audios para identificar contenido repetido o reutilizado en una plataforma.
- Búsqueda visual en documentación técnica: indexar capturas de diagramas y figuras de manuales junto a su texto para que los desarrolladores encuentren la figura o el fragmento adecuado con una consulta descriptiva.

## Benchmarks y rendimiento

La model card menciona una evaluación sobre MMEB-v3 con una gráfica de puntuaciones por número de parámetros activos, pero los valores numéricos no están incluidos en la información proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP8 ocupa 14,1 GB en disco; en memoria se requiere además el frontend multimedia y los pesos protegidos sin cuantizar, por lo que conviene reservar un margen adicional sobre el tamaño del checkpoint.
- GPU recomendadas: cualquier GPU CUDA con soporte de multiplicación matricial FP8 (por ejemplo, H100, H200, L40S o A100 en configuraciones compatibles con FP8 según el runtime). La model card exige explícitamente que el dispositivo CUDA soporte FP8 matmul.
- GPU de consumo: no se confirma compatibilidad con GPUs de consumo; la dependencia de FP8 matmul en CUDA limita las opciones a arquitecturas recientes. Para GPUs sin soporte FP8, el modelo base en BF16 o la variante GGUF son alternativas más adecuadas.
- Opciones de despliegue: Sentence Transformers 5.7.0, Transformers 5.11.0, vLLM y SGLang con configuración Docker nativa documentada en el repositorio de GitHub.
- Latencia y throughput: no disponibles. El adaptador procesa cada entrada de forma individual para aplicar su propia escala de activación dinámica, lo que puede afectar al rendimiento en lotes grandes.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo ni de especificaciones detalladas de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parámetros | Contexto | Licencia | Modalidades |
|---|---|---|---|---|
| WeMM-Embedding-Omni-9B-FP8 | 9,47 B | no disponible | Apache 2.0 | texto, imagen, vídeo, audio |
| WeMM-Embedding-Omni-9B (BF16) | 9,47 B | no disponible | Apache 2.0 | texto, imagen, vídeo, audio |
| WeMM-Embedding-Omni-9B-GGUF | 9,47 B | no disponible | Apache 2.0 | texto, imagen, vídeo, audio |

Las alternativas de otros proveedores no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- La información pública del modelo es muy reciente y escasa: no hay datos de benchmarks numéricos, idiomas soportados ni longitud de contexto, lo que dificulta una evaluación previa a producción.
- La cuantización FP8 puede introducir una degradación de la calidad del embedding respecto al checkpoint BF16; conviene validar la recuperación con el conjunto de evaluación propio antes de desplegar.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; es necesario auditar ese código en entornos sensibles.
- La inferencia FP8 exige hardware CUDA con soporte de multiplicación matricial FP8; no es desplegable en GPUs antiguas o sin esa capacidad.
- El procesamiento entrada a entrada del adaptador para las escalas dinámicas puede penalizar el throughput en indexaciones masivas.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo de embeddings, el riesgo principal es la recuperación de documentos irrelevantes o la pérdida de matices semánticos en dimensiones MRL reducidas.
- Aunque la licencia es Apache 2.0, deben revisarse las licencias de los componentes del frontend multimedia y del backbone Qwen3.5 antes de un uso comercial.
- El modelo no genera texto ni soporta tool calling; no debe confundirse con un LLM generativo.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/tencent/WeMM-Embedding-Omni-9B-FP8)
- [Modelo base BF16](https://huggingface.co/tencent/WeMM-Embedding-Omni-9B)
- [Variante GGUF](https://huggingface.co/tencent/WeMM-Embedding-Omni-9B-GGUF)
- [Colección WeMM-Embedding en Hugging Face](https://huggingface.co/collections/tencent/wemm-embedding)
- [Informe técnico (arXiv:2612.15097)](https://arxiv.org/abs/2612.15097)
- [Segundo artículo referenciado (arXiv:2608.24053)](https://arxiv.org/abs/2608.24053)
- [Repositorio GitHub de WeMM-Embedding](https://github.com/Tencent/WeMM-Embedding)
- [Dataset de ejemplo de Sentence Transformers](https://huggingface.co/datasets/sentence-transformers/example-documents)
- [Sitio corporativo de Tencent](https://www.tencent.com/)

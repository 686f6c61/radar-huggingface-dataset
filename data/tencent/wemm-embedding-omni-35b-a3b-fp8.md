# tencent/WeMM-Embedding-Omni-35B-A3B-FP8

## Resumen

WeMM-Embedding-Omni-35B-A3B-FP8 es la version cuantizada en FP8 del modelo de embeddings omnimodal WeMM-Embedding-Omni-35B-A3B, desarrollado por el equipo WeChat Vision de Tencent. Su funcion es proyectar texto, imagenes, documentos visuales, audio y video a un unico espacio vectorial compartido, de modo que una consulta en texto pueda recuperar contenido de cualquier modalidad por similitud coseno. A diferencia de un modelo generativo, se usa como codificador de caracteristicas (pipeline `feature-extraction`) y se integra mediante la libreria `sentence-transformers`.

El modelo emplea un backbone de mezcla de expertos (MoE) con unos 3.000 millones de parametros activos por token y 35.668.509.560 parametros totales en los pesos. Produce embeddings de 2048 dimensiones y soporta dimensiones Matryoshka (MRL) de 64, 128, 256, 512, 1024 y 2048, lo que permite recortar el vector y ahorrar almacenamiento en indices vectoriales. Esta version FP8 reduce el tamano del repositorio a 37,8 GB frente al checkpoint BF16, manteniendo codificadores de medios y pesos protegidos en su precision original.

Es relevante ahora porque cubre la recuperacion multimodal completa (incluido audio y video con banda sonora) en un solo modelo, con licencia Apache 2.0 y compatibilidad con el ecosistema Transformers 5.11.0 y Sentence Transformers 5.7.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) sobre backbone de lenguaje Qwen3.5 (`qwen3_5_moe`), con codificadores de medios y atencion lineal GDN |
| Parametros totales | 35.668.509.560 |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 (E4M3FN, bloques 128x128 con escalas FP32); existe version BF16 y GGUF del modelo base |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (cuantizados FP8) |
| Dimension del embedding | 2048 (MRL: 64, 128, 256, 512, 1024, 2048) |
| Libreria | sentence-transformers / transformers |
| Tamano del repositorio | 37,8 GB |

## Arquitectura y entrenamiento

El backbone es un transformer de mezcla de expertos (`qwen3_5_moe`) con unos 3B de parametros activos por token sobre 35,7B totales. El modelo incorpora atencion lineal de tipo GDN (gated delta network), con kernels fusionados `flash-linear-attention` 0.5.2 y `causal-conv1d` 1.7.0. La cuantizacion FP8 aplica E4M3FN con bloques de 128x128 y escalas FP32 a los expertos enrutados y a determinadas proyecciones del modelo de lenguaje; los routers, los codificadores de medios y los pesos protegidos del lenguaje conservan la precision de origen. La normalizacion de prefijo se realiza en BF16.

Cada embedding se obtiene del estado oculto de la ultima capa, normalizado en L2, correspondiente a un token dedicado `` que por defecto se coloca al final de la secuencia. El modelo procesa entradas que intercalan varias modalidades y puede codificar un video junto con su pista de audio mediante `use_audio_in_video=True`. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de embeddings multimodales en un espacio vectorial compartido para texto, imagen, documento visual, audio y video.
- Recuperacion cross-modal: consulta en texto contra documentos en imagen, video o audio, y viceversa.
- Codificacion conjunta de video con su banda sonora.
- Procesamiento de entradas con multiples modalidades intercaladas.
- Dimensiones Matryoshka (MRL) nativas de 64 a 2048 para ajustar el coste de almacenamiento e indexacion.
- Puntuacion por similitud coseno entre consultas y documentos.
- No es un modelo generativo: no produce texto ni soporta tool calling, function calling ni razonamiento multi-paso.

## Casos de uso

- Busqueda multimodal en catalogo de producto: indexar imagenes, fichas de texto y videos de demostracion en un unico indice vectorial y recuperar por consulta textual con embeddings de 256 o 512 dimensiones para reducir memoria.
- Recuperacion de video con audio: indexar grabaciones completas usando `use_audio_in_video=True` para que la banda sonora forme parte del embedding y permitir busquedas por lo que se dice en el video.
- Archivado y busqueda de audio: transcribir no es necesario; el modelo codifica directamente el audio y permite localizar conversaciones o grabaciones por consulta en texto.
- RAG sobre documentos visuales: indexar PDFs con tablas y graficos como imagenes junto con texto para que un sistema de generacion aumentada recupere la pagina relevante.
- Moderacion y deduplicacion de contenido: comparar embeddings de imagenes, videos y audio para detectar duplicados o contenido casi identico en plataformas de contenido generado por usuarios.
- Sistemas de recomendacion multimodales: representar items con imagen, video y descripcion textual en el mismo espacio y calcular vecinos mas cercanos para sugerencias.
- Clasificacion zero-shot por prototipos: construir embeddings de etiquetas textuales y asignar la modalidad de entrada a la etiqueta mas cercana por similitud coseno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza una evaluacion en MMEB-v3, pero los valores numericos no aparecen en el material proporcionado.

## Requisitos de hardware

- VRAM estimada: el repositorio FP8 ocupa 37,8 GB, por lo que la inferencia requiere al menos una GPU con 40-48 GB de memoria para cargar el modelo completo en un solo dispositivo; el cargador FP8 coloca todo el modelo en un dispositivo (`device_map={"": "cuda:0"}`).
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB o A6000 48 GB. En GPUs de 24 GB no cabe el checkpoint completo en FP8.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en esta version FP8; seria necesario recurrir a la version GGUF del modelo base con cuantizacion inferior.
- Opciones de despliegue: Sentence Transformers 5.7.0 y Transformers 5.11.0 con `trust_remote_code=True`; se requieren `flash-linear-attention==0.5.2` y `causal-conv1d==1.7.0` con compilacion CUDA para los kernels GDN fusionados. Existe version GGUF del modelo base para llama.cpp.
- Latencia y throughput: no disponibles. El adaptador de Sentence Transformers procesa los ejemplos de medios de uno en uno y solo agrupa en lote entradas de texto de igual longitud.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-35B-A3B-FP8 | 35,7B totales, ~3B activos | No disponible | Texto, imagen, documento visual, audio, video | Apache 2.0 | Hugging Face y ModelScope |
| WeMM-Embedding-Omni-35B-A3B (BF16) | 35,7B totales, ~3B activos | No disponible | Texto, imagen, documento visual, audio, video | Apache 2.0 | Hugging Face |
| WeMM-Embedding-Omni-35B-A3B-GGUF | 35,7B totales, ~3B activos | No disponible | Texto, imagen, documento visual, audio, video | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica de forma directa al ser un modelo de embeddings, pero la calidad de la recuperacion depende de la similitud coseno y puede devolver resultados irrelevantes si el espacio vectorial no separa bien dominios.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados; el modelo base esta orientado a un backbone Qwen y no se garantiza cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin garantia; revisar las obligaciones de distribucion de la licencia.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo remoto del autor; conviene auditar el codigo antes de desplegarlo en produccion.
- Dependencias fragiles: versiones fijadas de Transformers 5.11.0, Sentence Transformers 5.7.0, `flash-linear-attention` 0.5.2 y `causal-conv1d` 1.7.0 con compilacion CUDA.
- El cargador FP8 exige colocar el modelo completo en un solo dispositivo, lo que limita el despliegue en configuraciones multi-GPU con reparto de capas.
- El procesamiento de medios es secuencial (batch_size=1 para ejemplos multimedia), lo que reduce el throughput en cargas con muchas imagenes o videos.
- La cuantizacion FP8 puede introducir perdida de precision frente al checkpoint BF16; no se han publicado metricas comparativas.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/WeMM-Embedding-Omni-35B-A3B-FP8
- Modelo base BF16: https://huggingface.co/tencent/WeMM-Embedding-Omni-35B-A3B
- Version GGUF: https://huggingface.co/tencent/WeMM-Embedding-Omni-35B-A3B-GGUF
- Coleccion en Hugging Face: https://huggingface.co/collections/tencent/wemm-embedding
- Coleccion en ModelScope: https://www.modelscope.cn/collections/WeChat-Vision/WeMM-Embedding
- Repositorio GitHub: https://github.com/Tencent/WeMM-Embedding
- Informe tecnico (arXiv 2612.15097): https://arxiv.org/abs/2612.15097
- Referencia adicional (arXiv 2608.24053): https://arxiv.org/abs/2608.24053
- Dataset de ejemplo de Sentence Transformers: https://huggingface.co/datasets/sentence-transformers/example-documents

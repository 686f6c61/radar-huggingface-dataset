# Shivansh-1127581/dino-text-rotations

## Resumen

dino-text-rotations es un repositorio de adaptadores de alineación texto-imagen que permite añadir búsqueda por texto a bases de datos vectoriales de imágenes ya indexadas con DINOv2 o DINOv3, sin necesidad de reindexar el corpus. Lo desarrolla Shivansh-1127581 y se distribuye bajo licencia MIT. El problema que resuelve es concreto: muchos equipos indexan imágenes con features auto-supervisadas de DINO porque superan a CLIP en similitud visual fina, deduplicación y geometría, pero carecen de una vía nativa para consultar ese índice con lenguaje natural. Este proyecto mapea embeddings de texto de un encoder congelado (`all-mpnet-base-v2`, 109M de parámetros) directamente al espacio vectorial DINO mediante mapas de alineación InfoNCE de pequeño tamaño (2–12 MB) en formato `.safetensors`.

La propuesta técnica se apoya en proyecciones puramente NumPy: los pesos ajustados se descargan del Hub y se aplican sobre vectores DINO L2-normalizados sin tocar la base de datos. Cubre los siete backbones principales de DINOv2 y DINOv3 (ViT-S/14, ViT-B/14, ViT-L/14, ViT-g/14, DINOv3-L/16, DINOv3-H+/16 y DINOv3-7B/16) y admite consultas de hasta 384 tokens, cinco veces el límite de 77 de CLIP. En Flickr30k 1k alcanza 66,2% R@1, 91,1% R@5 y 95,5% R@10 en el mejor caso (DINOv3 ViT-7B/16 con pooling cls+mean_patch).

Es relevante ahora porque ofrece una vía de migración nula hacia búsqueda multimodal sobre infraestructuras DINO existentes, un nicho que hasta la fecha obligaba a reindexar con CLIP o a mantener dos índices en paralelo. El repositorio tiene 1,0 GB, sin descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores de proyección (linear o MLP de 2 capas) sobre embeddings DINOv2/DINOv3 congelados; encoder de texto congelado all-mpnet-base-v2 (109M) |
| Parametros totales | No disponible (los adaptadores pesan entre 2 y 12 MB; el encoder de texto es fijo, 109M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens de consulta de texto |
| Tipos de cuantizacion | No disponible (pesos en float32 según el ejemplo de salida) |
| Idiomas soportados | No disponible (el encoder all-mpnet-base-v2 es predominantemente inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (mapas de alineación); salida en float32 L2-normalizado |

## Arquitectura y entrenamiento

El sistema no es un modelo generativo sino un conjunto de mapas de alineación entrenados con pérdida InfoNCE que proyectan embeddings de texto de `all-mpnet-base-v2` (congelado) al espacio de features de imagen de DINOv2/DINOv3 (también congelado). Se ofrecen dos variantes de mapa: `infonce_linear` (una única matriz) e `infonce_mlp` (dos capas). Existen además dos modos de aplicación: `centered`, que resta la media del espacio DINO antes de proyectar, y `raw_cosine`, que opera directamente sobre índices coseno L2-normalizados sin reindexar. La dimensión de entrada varía según el backbone y el pooling: desde 384 (ViT-S/14 con cls) hasta 8192 (DINOv3-7B/16 con cls+mean_patch), con salida siempre a 768 dimensiones.

El entrenamiento emplea 69.504 pares imagen-caption procedentes de Flickr30k train más COCO-Caption val, con evaluación sobre el split de test de 1.000 imágenes de Flickr30k (una caption por imagen). La innovación destacable es la separación entre pesos (alojados en el Hub) y código (paquete pip), junto con la función `fit_adapter(...)` que permite ajustar un adaptador propio sobre un catálogo concreto en segundos. El proyecto cubre los siete backbones citados y publica una tabla completa de 56 combinaciones de preset, mapa y modo.

## Capacidades

- Búsqueda texto-a-imagen sobre índices DINOv2/DINOv3 existentes sin reindexar el corpus.
- Proyección de consultas de hasta 384 tokens, cinco veces el límite de 77 de CLIP.
- Soporte de dos tipos de mapa (`infonce_linear` e `infonce_mlp`) y dos modos de aplicación (`centered` y `raw_cosine`).
- Cobertura de siete backbones: DINOv2 ViT-S/14, ViT-B/14, ViT-L/14 y ViT-g/14; DINOv3-L/16, H+/16 y 7B/16.
- Dos estrategias de pooling: solo `cls` o `cls+mean_patch`.
- Ajuste de adaptadores personalizados sobre dominios propios mediante `fit_adapter(...)`.
- Integración directa con FAISS, Qdrant, Pinecone y pgvector mediante vectores float32 L2-normalizados.
- Proyección puramente NumPy, sin dependencia de frameworks de deep learning en inferencia.

## Casos de uso

- Búsqueda semántica en catálogos de imágenes ya indexados con DINO: el adaptador transforma la consulta de texto en un vector compatible con el índice coseno existente, de modo que un equipo con millones de imágenes en FAISS puede habilitar búsqueda por lenguaje natural sin reencodear ni migrar la base de datos.
- Deduplicación y gestión de activos digitales: sobre un índice DINOv2 ViT-g/14 usado para detectar duplicados visuales, el adaptador añade consultas descriptivas ("foto de producto con fondo blanco") que filtran el catálogo antes de aplicar la comparación visual fina.
- Moderación y triaje de contenido visual: con DINOv3-L/16 (300M), que según los benchmarks iguala en precisión a DINOv3-7B/16 con mucho menos coste, se pueden lanzar consultas textuales sobre un repositorio de imágenes para localizar categorías concretas antes de la revisión humana.
- Recuperación aumentada en pipelines de visión: un sistema de anotación automática puede usar `raw_cosine` para recuperar imágenes similares a una descripción textual y pasarlas a un modelo generativo o a un clasificador posterior, manteniendo el índice DINO original intacto.
- Búsqueda en archivos fotográficos y medios: las consultas de 384 tokens permiten descripciones largas y matizadas ("un perro golden retriever corriendo por una playa al atardecer con olas al fondo"), algo inviable con el límite de 77 tokens de CLIP.
- Personalización por dominio: con `fit_adapter(...)` un equipo puede ajustar el mapa sobre su propio catálogo (por ejemplo, imágenes médicas o productos industriales) en segundos, manteniendo el mismo índice DINO y sustituyendo solo el adaptador.
- Prototipado rápido de buscadores visuales: al instalarse como paquete pip y descargar los pesos del Hub automáticamente, permite validar una prueba de concepto de búsqueda texto-imagen en tres líneas de Python.

## Benchmarks y rendimiento

Resultados sobre Flickr30k 1k test (texto → imagen), evaluados contra embeddings DINO intactos. Se muestran los mejores resultados por backbone:

| Backbone | Pooling | Modo | Mapa | Dim | R@1 | R@5 | R@10 |
|---|---|---|---|---|---|---|---|
| DINOv3 ViT-7B/16 | cls+mean_patch | centered | infonce_linear | 8192→768 | 0,662 | 0,906 | 0,952 |
| DINOv3 ViT-7B/16 | cls+mean_patch | centered | infonce_mlp | 8192→768 | 0,659 | 0,911 | 0,955 |
| DINOv3 ViT-L/16 | cls+mean_patch | centered | infonce_linear | 2048→768 | 0,658 | 0,903 | 0,952 |
| DINOv3 ViT-L/16 | cls | centered | infonce_mlp | 1024→768 | 0,633 | 0,876 | 0,942 |
| DINOv3 ViT-H+/16 | cls+mean_patch | centered | infonce_mlp | 2560→768 | 0,628 | 0,885 | 0,950 |
| DINOv2 ViT-L/14 | cls+mean_patch | centered | infonce_mlp | 2048→768 | 0,627 | 0,886 | 0,953 |
| DINOv2 ViT-g/14 | cls+mean_patch | centered | infonce_linear | 3072→768 | 0,625 | 0,889 | 0,945 |
| DINOv2 ViT-B/14 | cls+mean_patch | centered | infonce_linear | 1536→768 | 0,605 | 0,874 | 0,932 |
| DINOv2 ViT-S/14 | cls+mean_patch | centered | infonce_mlp | 768→768 | 0,525 | 0,817 | 0,911 |

Observaciones publicadas por el autor: una única matriz lineal (`infonce_linear`) iguala al MLP de dos capas en la mayoría de backbones; el modo `raw_cosine` (sin cambios en la base de datos) queda a entre 0,004 y 0,020 del modo `centered`, con 0,640 R@1 / 0,898 R@5 / 0,950 R@10 en `dinov3-vitl16-cls_mean_patch`; y DINOv3-L/16 (300M) ofrece una precisión de recuperación casi idéntica a DINOv3-7B/16 con una fracción del coste computacional y del tamaño vectorial. La tabla completa incluye 56 combinaciones de preset, mapa y modo.

## Requisitos de hardware

- Inferencia de los adaptadores: proyección puramente NumPy sobre vectores float32; el coste dominante es el encoder de texto `all-mpnet-base-v2` (109M de parámetros, aproximadamente 0,5 GB en fp32), ejecutable en CPU.
- GPU recomendadas: no se requiere GPU para la proyección; para el encoder de texto basta una GPU consumer modesta (RTX 3060 o superior) o incluso CPU con latencia aceptable.
- Cabe en cualquier GPU consumer: el adaptador en sí ocupa entre 2 y 12 MB; el encoder de texto completo ronda 0,5 GB.
- Opciones de despliegue: paquete pip `dino-text-search[hf]` instalable desde GitHub, con descarga automática de pesos desde el Hub; integrable con FAISS, Qdrant, Pinecone y pgvector para la búsqueda vectorial.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto de consulta | Licencia | Enfoque |
|---|---|---|---|---|---|
| dino-text-rotations | Adaptador de alineación texto→DINO | 2–12 MB por adaptador (encoder de texto fijo de 109M) | 384 tokens | MIT | Sin reindexar; proyección NumPy |
| CLIP (ViT-L/14) | Modelo contrastivo texto-imagen | No disponible | 77 tokens | MIT (variantes OpenAI) | Requiere índice CLIP propio |
| SigLIP | Modelo contrastivo texto-imagen | No disponible | No disponible | Apache 2.0 (variantes) | Requiere índice SigLIP propio |
| BLIP-2 | Modelo generativo multimodal | No disponible | No disponible | No disponible | Generación y captioning, no recuperación directa |

La ventaja diferencial frente a CLIP y SigLIP es la reutilización de índices DINO existentes sin reindexar y el mayor límite de tokens de consulta (384 frente a 77 en CLIP). Frente a BLIP-2, el enfoque es de recuperación pura, no generativo. Los datos de rendimiento de los modelos comparables no se detallan en la información proporcionada más allá de los resultados propios sobre Flickr30k.

## Limitaciones y advertencias

- El encoder de texto `all-mpnet-base-v2` es predominantemente inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea inferior.
- La evaluación se limita a Flickr30k 1k test con una caption por imagen; no hay datos sobre otros dominios (médico, industrial, satelital) salvo los que se obtengan con adaptadores personalizados.
- El modo `raw_cosine` implica una pérdida de entre 0,004 y 0,020 en R@1 respecto a `centered`; conviene medir el impacto en el catálogo propio antes de producción.
- El repositorio no registra descargas ni likes en el momento de la consulta, lo que limita la evidencia de uso en producción por terceros.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un sistema de recuperación y no generativo, el riesgo de alucinación se traslada al modelo que consuma los resultados.
- La licencia MIT permite uso comercial, pero el modelo base DINOv2/DINOv3 y el encoder de texto tienen sus propias licencias que deben verificarse por separado.
- El tamaño del repositorio (1,0 GB) sugiere que incluye adaptadores para múltiples backbones, pero no se detalla el desglose por preset.
- No hay información sobre latencia, throughput ni requisitos de memoria del encoder de texto en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Shivansh-1127581/dino-text-rotations
- Repositorio GitHub del paquete: https://github.com/Shivansh-Game/dino-text-search
- Modelo base DINOv2-large: https://huggingface.co/facebook/dinov2-large
- Modelo base DINOv3 ViT-L/16: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Encoder de texto all-mpnet-base-v2: https://huggingface.co/sentence-transformers/all-mpnet-base-v2

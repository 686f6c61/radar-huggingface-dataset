# square-zero-labs/video-search-onnx

## Resumen

`square-zero-labs/video-search-onnx` es un paquete de exportaciones ONNX sin modificar y tokenizadores asociados, publicado por Square Zero Labs, pensado para busqueda visual local (texto-imagen y texto-video) ejecutada en el propio dispositivo. No es un modelo entrenado por el autor: agrupa tres grafos ONNX procedentes de modelos de la comunidad de Hugging Face, fijados a commits concretos para garantizar reproducibilidad.

El paquete ofrece dos niveles de calidad: un modo "Quick" basado en TinyCLIP de 8M de parametros (ViT-8M con codificador de texto de 3M) y un modo "Detailed" basado en TinyCLIP de 39M (ViT-39M con texto de 19M). Ambos comparten un unico `shared/tokenizer.json`. Adicionalmente incluye un modo "Advanced" que utiliza EmbeddingGemma 2 bajo licencia Apache 2.0 para embeddings de mayor calidad semantica.

Su relevancia radica en que permite desplegar busqueda visual indexando y consultando video o imagenes sin salida a red ni dependencia de APIs externas, con un peso total del repositorio de aproximadamente 0,4 GB. El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de adopcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP dual-encoder (TinyCLIP ViT + codificador de texto) exportado a ONNX; EmbeddingGemma 2 (encoder de texto) para el modo Advanced |
| Parametros totales | 8M (Quick, TinyCLIP ViT-8M-16-Text-3M), 39M (Detailed, TinyCLIP ViT-39M-16-Text-19M); EmbeddingGemma 2: no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo distribuye grafos ONNX sin cuantizar segun la model card) |
| Idiomas soportados | no disponible |
| Licencia | `mit-and-apache-2.0` (TinyCLIP y CLIP bajo MIT; EmbeddingGemma 2 bajo Apache 2.0) |
| Formato de pesos | ONNX (`.onnx` y ficheros `.onnx_data` externos) + `tokenizer.json` |

## Arquitectura y entrenamiento

El paquete no entrena ningun modelo nuevo: reempaqueta exportaciones ONNX de tres repositorios de `onnx-community`, fijadas a commits especificos. Los dos primeros son TinyCLIP en sus variantes ViT-8M-16 con texto de 3M y ViT-39M-16 con texto de 19M, originalmente entrenados sobre el conjunto YFCC15M. TinyCLIP es una familia CLIP destilada con codificadores ViT de patch 16 y codificadores de texto de tamano reducido, lo que la hace adecuada para inferencia en CPU o GPU de gama baja.

El tercer componente es EmbeddingGemma 2 en formato ONNX, un encoder de texto orientado a generacion de embeddings, usado en el modo Advanced para representar consultas y descripciones. La model card advierte que los dos ficheros `.onnx_data` del modo Advanced deben colocarse junto a sus grafos `.onnx` correspondientes, ya que son pesos externos referenciados por el grafo. El repositorio incluye `licenses/` con los textos de licencia y un fichero `SHA256SUMS` para verificar la integridad de los ficheros.

No se proporciona informacion sobre datos de entrenamiento adicionales, proceso de RLHF/DPO ni innovaciones tecnicas mas alla de la exportacion ONNX y la fijacion de versiones upstream.

## Capacidades

- Generacion de embeddings de imagen y de texto para busqueda visual (texto-a-imagen y texto-a-video) mediante los encoders CLIP/TinyCLIP.
- Busqueda semantica de consultas en lenguaje natural sobre fotogramas o imagenes indexadas.
- Dos perfiles de calidad: "Quick" (8M) para baja latencia y "Detailed" (39M) para mayor precision.
- Modo "Advanced" con EmbeddingGemma 2 para embeddings de texto de mayor calidad semantica.
- Tokenizador compartido (`shared/tokenizer.json`) entre los modos Quick y Detailed.
- Ejecucion local en ONNX Runtime, sin dependencia de red ni de APIs externas.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision generativa, audio ni modo "thinking".

## Casos de uso

- Busqueda de fotogramas en archivos de video locales: se extraen fotogramas con ffmpeg, se calculan embeddings con el encoder de imagen TinyCLIP y se almacenan en un indice vectorial; las consultas en texto se codifican con el encoder de texto y se recuperan los fotogramas mas proximos por similitud coseno. El modo Quick permite indexar grandes volumenes con bajo coste.
- Clasificacion y etiquetado automatico de bibliotecas de imagenes: dado un conjunto de etiquetas o descripciones, se generan embeddings de texto y se asignan las imagenes a la etiqueta mas cercana, utiles para catalogos de archivo fotografico.
- Moderacion o filtrado de contenido visual: comparar imagenes contra un conjunto de descripciones textuales de contenido no permitido y marcar coincidencias por umbral de similitud, ejecutandose en el propio servidor sin enviar datos a terceros.
- Recuperacion aumentada para asistentes sobre video: indexar transcripciones y fotogramas de una biblioteca de video para que un asistente local pueda devolver el fragmento visual relevante ante una pregunta.
- Prototipado de funciones de busqueda en aplicaciones de escritorio o moviles: el formato ONNX permite integrar la inferencia en apps nativas o en Electron mediante ONNX Runtime, con un total de 0,4 GB de pesos.
- Duplicados y similitud visual en pipelines de gestion de activos digitales: calcular embeddings de imagenes para agrupar activos visualmente parecidos o detectar copias con ligeras modificaciones.
- Analisis de video en entornos sin conectividad: despliegue en equipos aislados o en el borde donde no se permite salida a internet, aprovechando que todos los grafos y tokenizadores estan incluidos en el repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con un repo de 0,4 GB, los modelos Quick (8M) y Detailed (39M) pueden ejecutarse en CPU y en GPUs de gama baja; el modo Advanced con EmbeddingGemma 2 requiere mas memoria, pero no se especifica la cifra.
- GPU recomendadas: no disponible. Por el tamano de los modelos TinyCLIP, cualquier GPU consumer reciente (por ejemplo RTX 3060 o superior) es suficiente para los modos Quick y Detailed; para Advanced no hay datos.
- Cabe en GPU consumer: previsiblemente si para los modos Quick y Detailed; sin datos confirmados para Advanced.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML, CoreML), integrable en aplicaciones nativas, Electron, Python y servicios web; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| square-zero-labs/video-search-onnx (Quick) | 8M (ViT-8M + texto-3M) | no disponible | no disponible | MIT (TinyCLIP/CLIP) | ONNX en HF |
| square-zero-labs/video-search-onnx (Detailed) | 39M (ViT-39M + texto-19M) | no disponible | no disponible | MIT (TinyCLIP/CLIP) | ONNX en HF |
| square-zero-labs/video-search-onnx (Advanced) | no disponible (EmbeddingGemma 2) | no disponible | no disponible | Apache 2.0 | ONNX en HF |
| onnx-community/TinyCLIP-ViT-39M-16-Text-19M-YFCC15M-ONNX | 39M | no disponible | no disponible | MIT | ONNX en HF |
| onnx-community/TinyCLIP-ViT-8M-16-Text-3M-YFCC15M-ONNX | 8M | no disponible | no disponible | MIT | ONNX en HF |
| onnx-community/embeddinggemma-2-ONNX | no disponible | no disponible | no disponible | Apache 2.0 | ONNX en HF |

Los dos modelos TinyCLIP de `onnx-community` son las fuentes upstream directas del paquete; la diferencia respecto a ellos es la agregacion de los tres componentes, el tokenizador compartido y los ficheros de licencia e integridad. No se dispone de comparativas de rendimiento con otros modelos de busqueda visual como CLIP estandar o SigLIP.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de TinyCLIP entrenado sobre YFCC15M, hereda los sesgos de ese conjunto, aunque no se detallan.
- Riesgo de alucinacion: no aplica en sentido generativo, pero la recuperacion por similitud puede devolver resultados irrelevantes si el umbral no se ajusta; no se documentan metricas de precision.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de contexto; el tokenizador compartido entre Quick y Detailed sugiere un vocabulario comun, pero su cobertura linguistica no esta documentada.
- Restricciones de licencia: la licencia es compuesta (`mit-and-apache-2.0`); TinyCLIP y CLIP usan MIT y EmbeddingGemma 2 usa Apache 2.0. Es necesario revisar `licenses/` y respetar las condiciones de cada componente por separado.
- Caveat de despliegue: los dos ficheros `.onnx_data` del modo Advanced deben colocarse junto a sus grafos `.onnx`; si se mueven o renombran, la carga fallara. Se recomienda verificar la integridad con `SHA256SUMS`.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia publica de uso en produccion ni de mantenimiento continuado.
- No se documenta el pipeline de Hugging Face (`pipeline: no disponible`), por lo que no se puede asumir compatibilidad con las abstracciones de alto nivel de `transformers`.
- No se especifican tipos de cuantizacion disponibles; si se necesita reducir memoria, habra que cuantizar los grafos ONNX por cuenta propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/square-zero-labs/video-search-onnx
- Ficheros de licencia: https://huggingface.co/square-zero-labs/video-search-onnx/tree/main/licenses
- Upstream TinyCLIP ViT-39M-16-Text-19M-YFCC15M-ONNX: https://huggingface.co/onnx-community/TinyCLIP-ViT-39M-16-Text-19M-YFCC15M-ONNX/tree/3db5c5bb7947742868eaa7aa12ea4649f9d4f082
- Upstream TinyCLIP ViT-8M-16-Text-3M-YFCC15M-ONNX: https://huggingface.co/onnx-community/TinyCLIP-ViT-8M-16-Text-3M-YFCC15M-ONNX/tree/9463a9c508a344c837ffefe9d724f3827bf2dc79
- Upstream EmbeddingGemma 2 ONNX: https://huggingface.co/onnx-community/embeddinggemma-2-ONNX/tree/daa72c51243991dfcaf9f9137d2c573d8f7790c0

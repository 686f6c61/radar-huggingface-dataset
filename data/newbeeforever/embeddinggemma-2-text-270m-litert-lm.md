# newbeeforever/embeddinggemma-2-text-270m-litert-lm

## Resumen

EmbeddingGemma 2 Text 270M es un modelo de embeddings de texto de la familia EmbeddingGemma 2 de Google, empaquetado en formato LiteRT-LM para despliegue de baja latencia en dispositivos de consumo y edge. El repositorio analizado corresponde a un espejo alojado por el usuario `newbeeforever` del artefacto `litert-community/embeddinggemma-2-text-270m-litert-lm`, derivado de `google/embeddinggemma-2` mediante un fine-tuning.

Su diseño descompone los 270M de parámetros en un transformer de 130M y un embedder de 140M. Frente a los otros dos miembros de la familia (440M con visión y 740M con visión y audio), esta es la variante exclusivamente textual. Incorpora Matryoshka Representation Learning (MRL), que permite truncar el vector de salida hasta 128 dimensiones para reducir el coste de almacenamiento en índices vectoriales.

Es relevante porque traslada un modelo de embeddings multilingüe (más de 100 idiomas y código fuente) a la inferencia local en Android, iOS, macOS y navegador vía LiteRT, sin depender de una API remota. La licencia Apache 2.0 permite uso comercial sin las restricciones adicionales habituales en la familia Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional de embeddings con Matryoshka Representation Learning (MRL) |
| Parametros totales | 270M (130M transformer + 140M embedder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int4 per-channel con QAT en transformer y embeddings |
| Idiomas soportados | Mas de 100 idiomas, incluye codigo de programacion |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (biblioteca `litert-lm`) |
| Dimension del vector | Reducible hasta 128d mediante MRL |
| Tamano del repositorio | 2,7 GB |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos bloques: un encoder transformer de 130M de parámetros que procesa el texto y un embedder de 140M que proyecta las representaciones al espacio vectorial final. La cuantización int4 por canal con Quantization-Aware Training (QAT) se aplica tanto al transformer como al embedder, lo que reduce el peso en memoria sin recurrir a cuantización post-entrenamiento.

La innovación principal es la aplicación de Matryoshka Representation Learning, que entrena el modelo para que los prefijos de dimensiones menores del vector mantengan calidad de recuperación. Esto permite elegir el compromiso entre precisión y coste de almacenamiento (hasta 128d) según la aplicación. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de representaciones vectoriales de texto para búsqueda semántica y recuperación.
- Soporte multilingüe en más de 100 idiomas.
- Representación de código fuente junto con texto natural para búsqueda en repositorios.
- Dimensiones de embedding ajustables mediante MRL (hasta 128d).
- Aplicaciones de clasificación de texto mediante embeddings.
- Clustering y agrupación temática de documentos.
- Preguntas y respuestas basadas en recuperación (RAG) sobre corpus de texto.
- Inferencia local en dispositivo mediante LiteRT-LM.
- No es un modelo generativo: no produce texto, no soporta tool calling ni agentes.

## Casos de uso

- Búsqueda de documentos en el dispositivo: indexar el corpus local del usuario (notas, correos, ficheros) y recuperar por similitud semántica sin salir del terminal gracias a la inferencia LiteRT.
- Búsqueda de código en IDE móvil: el modelo representa tanto lenguaje natural como código fuente, permitiendo búsquedas tipo "dónde se gestiona la autenticación" en repositorios locales con más de 100 idiomas de código.
- Deduplicación y clustering de noticias: agrupar artículos por temática en un lector RSS, reduciendo el vector a 128d para abaratar el índice en disco.
- Clasificación automática de tickets de soporte: calcular embeddings de los mensajes entrantes y asignar categoría por vecino más cercano en un conjunto etiquetado, ejecutándose en el propio servidor sin API externa.
- RAG offline en aplicaciones de escritorio: integrar el modelo como recuperador en una app de macOS o Windows que responda sobre documentación local, combinado con un LLM generativo separado.
- Filtrado de contenido en edge: comparar embeddings de textos entrantes contra un conjunto de referencia para detectar spam o contenidos similares en tiempo real en dispositivos móviles.
- Sistemas de recomendación de contenido textual: representar artículos, entradas de blog o publicaciones y recomendar por similitud coseno con almacenamiento compacto a 128d.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Al estar cuantizado en int4 per-channel con QAT, el modelo ocupa del orden de cientos de megabytes en memoria en tiempo de ejecución, siendo apto para dispositivos móviles de gama media.
- Diseñado específicamente para despliegue en Android, iOS, macOS (Google AI Edge Foresight) y navegador web vía LiteRT-LM, según los demos oficiales.
- Cabe en GPU de consumo y en smartphones; no requiere A100, H100 ni aceleradores dedicados.
- Opciones de despliegue documentadas: LiteRT-LM (biblioteca nativa y APIs), MediaPipe Universal Embedder y Semantic Retriever, y los demos web del proyecto.
- Latencia y throughput concretos: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Modalidades | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmbeddingGemma 2 Text 270M | 270M (130M trans. + 140M emb.) | Texto | No disponible | Apache 2.0 | LiteRT-LM, MediaPipe |
| EmbeddingGemma 2 Text Vision 440M | 440M (+170M vision) | Texto, imagenes | No disponible | Apache 2.0 (segun familia) | LiteRT-LM |
| EmbeddingGemma 2 740M | 740M (+170M vision, +300M audio) | Texto, imagen, video, audio | No disponible | Apache 2.0 (segun familia) | LiteRT-LM |

La variante de 270M es la más ligera de la familia y la única sin codificador multimodal. Las otras dos incorporan visión (440M) y audio/video (740M), con coste de memoria proporcionalmente mayor.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no debe usarse para generación de texto, razonamiento, tool calling ni agentes.
- Longitud máxima de contexto no documentada en la información disponible; no debe asumirse un contexto largo sin verificación.
- Riesgo de sesgos y de degradación de calidad en lenguas de bajos recursos dentro de los más de 100 idiomas declarados, aunque no se detallan evaluaciones por idioma.
- No se publican benchmarks ni datos de evaluación comparativa en este repositorio.
- La cuantización int4, aunque entrenada con QAT, puede introducir pérdida de precisión frente a variantes en mayor precisión; conviene validar el impacto en la tarea concreta.
- El repositorio analizado es un espejo de terceros (`newbeeforever`) con 0 descargas y 0 likes; se recomienda usar el artefacto oficial `litert-community/embeddinggemma-2-text-270m-litert-lm` para producción.
- La licencia Apache 2.0 no impone restricciones comerciales adicionales en este repositorio, pero debe verificarse la política de la familia Gemma original en caso de redistribución.
- Tamaño del repositorio (2,7 GB) notablemente superior al modelo nominal; pueden existir artefactos de compilación LiteRT o variantes adicionales no documentadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/newbeeforever/embeddinggemma-2-text-270m-litert-lm
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Google AI Edge Gallery (Android): https://play.google.com/store/apps/details?id=com.google.ai.edge.gallery&pli=1
- Google AI Edge Gallery (iOS): https://apps.apple.com/us/app/google-ai-edge-gallery/id6749645337
- Google AI Edge Foresight (macOS): https://developers.google.com/edge/foresight
- Demo web de búsqueda por embeddings: https://google-ai-edge.github.io/LiteRT-LM/web_demos/embedding_search/index.html
- Documentación LiteRT-LM: https://developers.google.com/edge/litert-lm/overview
- Demo MediaPipe Semantic Retriever: https://google-ai-edge.github.io/mediapipe-samples-web/#/retrieval/semantic_retriever
- Demo MediaPipe Decision Maker: https://google-ai-edge.github.io/mediapipe-samples-web/#/decision/decision_maker

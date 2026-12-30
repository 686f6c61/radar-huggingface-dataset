# newbeeforever/embeddinggemma-2-740m-litert-lm

## Resumen

EmbeddingGemma 2 740M es un modelo de embeddings multimodal de 740 millones de parametros publicado originalmente por Google (`google/embeddinggemma-2`) y redistribuido por `newbeeforever` en formato LiteRT-LM para inferencia en dispositivo. Combina un backbone de texto de 270M parametros (130M de transformer y 140M de embeddings) con un codificador de vision de 170M y un codificador de audio de 300M, de modo que texto, codigo, imagenes, video y audio se proyectan en un unico espacio vectorial compartido de 768 dimensiones.

La relevancia de esta variante radica en el empaquetado: el repositorio utiliza la libreria `litert-lm` (LiteRT-LM), el runtime de Google AI Edge orientado a ejecucion local de baja latencia en Android, iOS, macOS y navegador, en lugar de los formatos habituales de servidor (safetensors, GGUF). El modelo admite entradas multimodales intercaladas dentro de una ventana de contexto de 8.192 tokens, lo que permite construir pipelines de busqueda semantica multimodal y recuperacion de voz sin salir del dispositivo del usuario.

Se trata de una reproduccion de terceros con 0 descargas y 0 likes en el momento de la consulta, con fecha de creacion y actualizacion del 30 de diciembre de 2026. La model card incluida es, en esencia, la de `litert-community/embeddinggemma-2-740m-litert-lm` y remite a la model card principal de Google. No se dispone de informacion sobre datos de entrenamiento, benchmarks ni evaluaciones independientes en el material proporcionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer de texto con codificadores multimodales modulares (vision y audio) que proyectan a un espacio vectorial compartido de 768 dimensiones |
| Parametros totales | 740M (transformer 130M, embeddings 140M, encoder de vision 170M, encoder de audio 300M) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 8.192 tokens, con soporte de entradas multimodales intercaladas |
| Tipos de cuantizacion | La model card cita esquema int4 per-channel con QAT (quantization-aware training) para el transformer; el resto de detalles del esquema queda cortado en el material disponible. No disponible el listado completo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (libreria `litert-lm`); tamano del repositorio 9,1 GB |

## Arquitectura y entrenamiento

EmbeddingGemma 2 740M es la variante "completa" y nativamente multimodal de la familia EmbeddingGemma 2. Parte de un backbone de texto de 270M parametros (130M en capas transformer y 140M en la matriz de embeddings) al que se anaden dos codificadores modulares: uno de vision de 170M (variante de 440M) y uno de audio de 300M (variante de 740M). Todos los modulos convergen en un unico espacio de embeddings de 768 dimensiones, lo que habilita similitud semantica cruzada entre modalidades: texto contra imagen, texto contra audio, audio contra video, etc. El modelo acepta entradas multimodales intercaladas dentro de una ventana de 8.192 tokens.

La model card menciona que el transformer emplea cuantizacion int4 per-channel con QAT (quantization-aware training), un enfoque que entrena el modelo simulando la cuantizacion para reducir la perdida de calidad tras la compresion. No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal. El modelo base es `google/embeddinggemma-2` y este repositorio es un fine-tune/packaging para LiteRT-LM.

## Capacidades

- Generacion de embeddings multimodales: proyecta texto, codigo, imagenes, video y audio en un espacio vectorial comun de 768 dimensiones.
- Similitud semantica cruzada entre modalidades (texto-imagen, texto-audio, audio-video, etc.).
- Recuperacion de informacion y busqueda semantica sobre documentos heterogeneos.
- Entradas multimodales intercaladas dentro de una ventana de 8.192 tokens.
- Procesamiento de audio para recuperacion de voz y busqueda por contenido hablado.
- Procesamiento de video como modalidad de entrada (la model card lista video entre las modalidades soportadas).
- Ejecucion en dispositivo mediante LiteRT-LM en Android, iOS, macOS y web.
- Integracion con tareas de MediaPipe como Universal Embedder, Semantic Retriever y Decision Maker.
- Capacidades de tool calling / function calling: no disponible.
- Capacidades de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Busqueda semantica multimodal en aplicaciones moviles: el modelo indexa texto, imagenes y audio en un mismo espacio de 768 dimensiones y se ejecuta con LiteRT-LM en Android e iOS, permitiendo que una app busque fotos a partir de una descripcion textual o un audio a partir de una frase sin enviar datos a la nube.
- Recuperacion de contenido hablado (speech retrieval): gracias al codificador de audio de 300M y a la ventana de 8.192 tokens, se pueden indexar transcripciones o segmentos de voz y recuperarlos por similitud semantica con consultas de texto.
- Base de conocimiento local en apps Flutter: la model card enlaza una muestra oficial (`samples/litert/flutter`) que usa este modelo como motor de embeddings para la base de conocimiento de la aplicacion, un escenario de RAG en dispositivo sin backend.
- Busqueda de imagenes por lenguaje natural: usando la tarea MediaPipe Semantic Retriever con Universal Embedder, el modelo calcula embeddings de imagenes y consultas para recuperacion visual en el navegador (demo web disponible).
- Sistemas de recomendacion por similitud de contenido: comparar embeddings de video, audio y texto permite construir recomendadores por afinidad semantica cruzada sin infraestructura GPU en servidor.
- Clasificacion y deduplicacion de contenido multimedia: los vectores compartidos permiten agrupar por similitud audios, imagenes y textos, por ejemplo para deduplicar un corpus mixto o moderar contenido por cercania semantica.
- Toma de decisiones asistida en dispositivo: la tarea MediaPipe Decision Maker, que usa EmbeddingGemma 2, permite puntuar opciones o clasificar entradas multimodales directamente en el telefono.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card proporcionada no incluye tablas de MMLU, MTEB, recalls de recuperacion ni comparativas numericas con modelos equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial. El repositorio ocupa 9,1 GB, aunque el tamano del repo incluye todos los ficheros del empaquetado LiteRT-LM y no equivale necesariamente a la memoria en ejecucion; con 740M parametros, la huella real depende de la cuantizacion int4 per-channel del transformer y del formato de los encoders.
- GPU recomendadas: no disponible. El objetivo declarado del empaquetado es la ejecucion en dispositivo (moviles, macOS, web), no GPU de servidor como A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, en principio el modelo esta disenado para hardware de consumo y movil mediante LiteRT-LM; no se detallan requisitos minimos concretos de memoria.
- Opciones de despliegue: LiteRT-LM (runtime principal, con demos para Android, iOS, macOS y web), MediaPipe (tareas Universal Embedder, Semantic Retriever y Decision Maker) y la app Google AI Edge Gallery. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. Existe un notebook oficial de benchmark en dispositivos (`embedding_gemma_ddp_benchmark.ipynb`) enlitert-samples, pero no se incluyen resultados numericos en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Modalidades | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmbeddingGemma 2 740M (este repo, LiteRT-LM) | 740M (130M transformer, 140M embeddings, 170M vision, 300M audio) | Texto, imagenes, video, audio | 8.192 tokens | Apache 2.0 | Hugging Face, LiteRT-LM, MediaPipe |
| EmbeddingGemma 2 Text Vision 440M | 440M (130M transformer, 140M embeddings, 170M vision) | Texto, imagenes | No disponible | Apache 2.0 (segun familia) | Familia EmbeddingGemma 2 |
| EmbeddingGemma 2 Text 270M | 270M (130M transformer, 140M embeddings) | Texto | No disponible | Apache 2.0 (segun familia) | Familia EmbeddingGemma 2 |

La informacion disponible solo permite comparar dentro de la propia familia EmbeddingGemma 2; no se aportan datos de modelos de terceros comparables (por ejemplo, otros modelos de embeddings multimodales) ni resultados de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Repositorio de terceros: la cuenta `newbeeforever` no es la cuenta oficial de Google ni de `litert-community`; conviene verificar la integridad de los pesos frente al modelo original `google/embeddinggemma-2` antes de usarlo en produccion.
- Sin traccion demostrada: 0 descargas y 0 likes en el momento de la consulta; la model card parece copiada de `litert-community/embeddinggemma-2-740m-litert-lm` y contiene un fragmento cortado en la seccion de cuantizacion.
- Idiomas soportados no documentados: no se especifica cobertura multilingue ni calidad por idioma, un aspecto critico para modelos de embeddings.
- Sin benchmarks publicados en la informacion disponible: no hay evidencia numerica de calidad de recuperacion (recall, MTEB u otras metricas) para esta variante.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero los embeddings pueden producir falsos positivos en similitud semantica y recuperaciones irrelevantes si no se calibra el umbral.
- Licencia Apache 2.0: permite uso comercial con atribucion, pero debe conservarse el aviso de licencia y verificar las condiciones del modelo base de Google.
- Alcance de despliegue limitado: esta empaquetado solo para LiteRT-LM/MediaPipe; no hay pesos GGUF ni safetensors en este repositorio, lo que dificulta su uso en servidores con vLLM o llama.cpp.
- El tamano del repositorio (9,1 GB) es elevado para un modelo de 740M parametros, lo que puede indicar multiples variantes o formatos incluidos; revisar el contenido antes de descargar.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento; no debe asumirse que las tenga por ser de la familia Gemma.

## Enlaces

- Hugging Face: https://huggingface.co/newbeeforever/embeddinggemma-2-740m-litert-lm
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Documentacion LiteRT-LM: https://developers.google.com/edge/litert-lm/overview
- Google AI Edge Gallery (Android): https://play.google.com/store/apps/details?id=com.google.ai.edge.gallery
- Google AI Edge Gallery (iOS): https://apps.apple.com/us/app/google-ai-edge-gallery/id6749645337
- Foresight (macOS): https://developers.google.com/edge/foresight
- Demo web de embedding search: https://google-ai-edge.github.io/LiteRT-LM/web_demos/embedding_search/index.html
- Demo MediaPipe Semantic Retriever: https://google-ai-edge.github.io/mediapipe-samples-web/#/retrieval/semantic_retriever
- Demo MediaPipe Decision Maker: https://google-ai-edge.github.io/mediapipe-samples-web/#/decision/decision_maker
- Muestra Flutter: https://github.com/google-ai-edge/litert-samples/tree/main/samples/litert/flutter
- Notebook de benchmark en dispositivos: https://github.com/google-ai-edge/litert-samples/blob/main/benchmark/developer_device_platform/embedding_gemma_ddp_benchmark.ipynb

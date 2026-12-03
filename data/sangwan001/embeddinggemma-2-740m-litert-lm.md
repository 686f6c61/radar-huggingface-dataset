# sangwan001/embeddinggemma-2-740m-litert-lm

## Resumen

EmbeddingGemma 2 740M es la variante multimodal completa de la familia EmbeddingGemma 2 de Google, empaquetada en formato LiteRT-LM para inferencia en dispositivo con baja latencia. El modelo integra un backbone de texto de 270M parámetros (130M de transformer más 140M de embeddings) con un codificador de visión modular de 170M y un codificador de audio de 300M, sumando un total de 740M parámetros. Su función es proyectar texto, código, imágenes, vídeo y audio a un espacio vectorial compartido de 768 dimensiones, lo que permite búsqueda y similitud semántica entre modalidades.

La relevancia de esta ficha concreta radica en su empaquetado: el repositorio `sangwan001/embeddinggemma-2-740m-litert-lm` distribuye los pesos en formato LiteRT-LM, orientado a ejecución on-device en Android, iOS, macOS y web mediante LiteRT y MediaPipe. Esto lo sitúa en el nicho de pipelines de recuperación multimodal que deben ejecutarse en hardware de consumo sin depender de la nube.

El modelo base es `google/embeddinggemma-2` y la licencia declarada es Apache 2.0. El repositorio tiene un tamaño de 7,7 GB y registra 46 descargas en el momento de la consulta. No se dispone de información sobre el pipeline de Hugging Face ni sobre los idiomas soportados en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto con codificadores multimodales modulares (visión y audio); empaquetado LiteRT-LM |
| Parametros totales | 740M (transformer 130M, embeddings 140M, vision encoder 170M, audio encoder 300M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | Esquema de cuantización QAT descrito en la model card (int4 per-channel para el transformer); información completa no disponible en el extracto |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (repositorio de 7,7 GB) |
| Dimension del embedding | 768 |
| Modalidades | Texto, código, imágenes, vídeo y audio |
| Modelo base | google/embeddinggemma-2 |

## Arquitectura y entrenamiento

La arquitectura combina un backbone transformer de texto de 130M parámetros con una capa de embeddings de 140M, a la que se añaden de forma modular un codificador de visión de 170M y un codificador de audio de 300M. El resultado es un modelo de embedding que mapea todas las modalidades a un único espacio vectorial de 768 dimensiones, lo que habilita similitud semántica cross-modal y entradas multimodales intercaladas dentro de una ventana de contexto de 8.192 tokens.

La model card menciona el uso de cuantización QAT (quantization-aware training) con esquema int4 per-channel para el transformer, lo que indica que el entrenamiento incorporó la cuantización para preservar calidad en la inferencia de baja precisión. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificación especulativa o atención lineal en la información proporcionada.

## Capacidades

- Generación de embeddings de texto y código en un espacio vectorial de 768 dimensiones.
- Codificación de imágenes mediante el codificador de visión de 170M parámetros.
- Codificación de audio mediante el codificador de audio de 300M parámetros.
- Codificación de vídeo como modalidad soportada por la variante de 740M.
- Similitud semántica cross-modal entre texto, imagen, audio y vídeo.
- Soporte de entradas multimodales intercaladas dentro de un contexto de 8.192 tokens.
- Inferencia on-device de baja latencia mediante LiteRT-LM.
- Integración con MediaPipe Universal Embedder, Semantic Retriever y Decision Maker.
- No se menciona soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Búsqueda semántica de imágenes en dispositivo: el codificador de visión de 170M permite indexar y recuperar imágenes por consultas en lenguaje natural directamente en el teléfono, sin enviar datos a la nube, usando el espacio vectorial compartido de 768 dimensiones.
- Recuperación de voz (speech retrieval): el codificador de audio de 300M permite buscar fragmentos de audio o transcripciones por similitud semántica, útil en apps de notas de voz o archivos de reuniones.
- Base de conocimiento local en apps Flutter: el repositorio de muestras de LiteRT incluye una app Flutter que usa este modelo como base de conocimiento, aprovechando la inferencia on-device para responder consultas sobre documentación local.
- Búsqueda cross-media en bibliotecas personales: unificar fotos, vídeos, audios y texto en un mismo índice vectorial permite consultas como "encuentra el vídeo donde se habla de X" sin depender de metadatos manuales.
- Moderación y deduplicación de contenido multimodal: calcular similitud entre pares de imágenes, audios y textos para detectar duplicados o contenido relacionado en pipelines de ingestión.
- Recomendación semántica en el borde: generar embeddings de ítems y preferencias del usuario en el dispositivo para recomendar contenido sin exponer el historial a servidores externos.
- Búsqueda semántica web con LiteRT-LM: el demo web de embedding search permite desplegar recuperación semántica en el navegador usando los pesos LiteRT-LM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 7,7 GB, aunque el esquema int4 per-channel del transformer reduce la huella en ejecución.
- El empaquetado LiteRT-LM está orientado a ejecución on-device en Android, iOS, macOS y web, por lo que el objetivo principal son dispositivos de consumo y móviles, no GPUs de centro de datos.
- GPU recomendadas: no disponible. El diseño apunta a aceleradores móviles (GPU/NPU integradas) a través de LiteRT.
- Cabe en hardware de consumo por diseño, al estar pensado para teléfonos y equipos de escritorio; no se especifican modelos concretos de GPU.
- Opciones de despliegue: LiteRT-LM, MediaPipe (Universal Embedder, Semantic Retriever, Decision Maker), Google AI Edge Gallery (Android, iOS), Foresight (macOS) y demos web.
- Latencia y throughput estimados: no disponibles. La model card menciona "low-latency, on-device inference" sin cifras concretas. Existe un notebook de benchmark (`embedding_gemma_ddp_benchmark.ipynb`) para medir rendimiento en móviles en la nube.

## Comparativa con modelos similares

| Modelo | Parametros | Modalidades | Contexto | Dimension embedding | Licencia | Formato |
|---|---|---|---|---|---|---|
| EmbeddingGemma 2 740M (esta ficha) | 740M | Texto, imagen, vídeo, audio | 8.192 | 768 | Apache 2.0 | LiteRT-LM |
| EmbeddingGemma 2 Text 270M | 270M | Texto | No disponible | No disponible | Apache 2.0 | No disponible |
| EmbeddingGemma 2 Text Vision 440M | 440M | Texto, imagen | No disponible | No disponible | Apache 2.0 | No disponible |

Las tres variantes pertenecen a la misma familia y comparten el backbone de texto de 270M; la diferencia está en los codificadores multimodales añadidos. No se dispone de datos de rendimiento comparativo entre ellas ni frente a modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- No se dispone de información sobre sesgos conocidos del modelo en la documentación proporcionada.
- Riesgo de alucinación: al ser un modelo de embedding, el riesgo se traslada a la recuperación de vecinos semánticos irrelevantes o falsos positivos en búsqueda; no genera texto libre, pero una mala calidad del embedding puede producir resultados engañosos.
- Limitaciones de idioma: los idiomas soportados no están declarados en los metadatos del repositorio, por lo que no puede confirmarse la cobertura multilingüe.
- Contexto limitado a 8.192 tokens, lo que restringe la indexación de documentos largos en una sola pasada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `google/embeddinggemma-2` y de los componentes empaquetados.
- El repositorio es un empaquetado de terceros (`sangwan001`), no el oficial de Google; la procedencia y la integridad de los pesos LiteRT-LM deben validarse antes de usarlos en producción.
- El formato LiteRT-LM está atado al ecosistema LiteRT/MediaPipe, lo que limita su uso con otros runtimes de inferencia habituales (vLLM, llama.cpp, TGI).
- No se documentan capacidades de tool calling ni de agente, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sangwan001/embeddinggemma-2-740m-litert-lm
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Documentación LiteRT-LM: https://developers.google.com/edge/litert-lm/overview
- Google AI Edge Gallery (Android): https://play.google.com/store/apps/details?id=com.google.ai.edge.gallery
- Google AI Edge Gallery (iOS): https://apps.apple.com/us/app/google-ai-edge-gallery/id6749645337
- Foresight (macOS): https://developers.google.com/edge/foresight
- Demo web de embedding search: https://google-ai-edge.github.io/LiteRT-LM/web_demos/embedding_search/index.html
- Muestras LiteRT (Flutter): https://github.com/google-ai-edge/litert-samples/tree/main/samples/litert/flutter
- Notebook de benchmark: https://github.com/google-ai-edge/litert-samples/blob/main/benchmark/developer_device_platform/embedding_gemma_ddp_benchmark.ipynb
- Demo de búsqueda semántica de imágenes (MediaPipe): https://google-ai-edge.github.io/mediapipe-samples-web/#/retrieval/semantic_retriever
- Demo de Decision Maker (MediaPipe): https://google-ai-edge.github.io/mediapipe-samples-web/#/decision/decision_maker

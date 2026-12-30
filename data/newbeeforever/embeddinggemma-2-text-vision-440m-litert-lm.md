# newbeeforever/embeddinggemma-2-text-vision-440m-litert-lm

## Resumen

EmbeddingGemma 2 Text Vision 440M es una variante multimodal (texto e imagen) de la familia EmbeddingGemma 2 de Google, adaptada por el usuario `newbeeforever` para su ejecución en dispositivo mediante LiteRT-LM. Combina un backbone de texto de 270M de parámetros (130M en el transformer y 140M en la tabla de embeddings) con un codificador visual modular de 170M de parámetros, sumando 440M en total, y proyecta texto, código e imágenes en un único espacio de embeddings unificado de 768 dimensiones.

El modelo resuelve el problema de la búsqueda y recuperación multimodal en entornos con recursos limitados: permite alinear conceptos visuales con consultas textuales para aplicaciones como búsqueda de imágenes, recuperación de documentos visuales y clasificación de imágenes directamente en el dispositivo, sin depender de la nube. Su relevancia actual radica en que la cuantización se realizó con entrenamiento consciente de cuantización (QAT) a int4 por canal en el transformer y los embeddings, e int8 por canal en el codificador visual, lo que reduce el peso del repositorio a 6,1 GB y facilita el despliegue en móviles y equipos de escritorio.

El modelo se publica bajo licencia Apache 2.0 y se distribuye con el formato propio de LiteRT-LM, orientado a los ecosistemas Android, iOS, macOS y web de Google AI Edge.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de texto con codificador visual modular (espacio de embeddings unificado de 768 dimensiones) |
| Parámetros totales | 440M (transformer de texto: 130M; embeddings: 140M; codificador visual: 170M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | int4 por canal (QAT) en transformer y embeddings; int8 por canal (QAT) en codificador visual |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (repositorio de 6,1 GB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de texto de 130M de parámetros al que se suma una tabla de embeddings de 140M y un codificador visual independiente de 170M de parámetros. El modelo base es `google/embeddinggemma-2`, y esta variante se ha ajustado y empaquetado para LiteRT-LM, la librería de ejecución de Google AI Edge para modelos en dispositivo.

Todos los componentes principales se cuantizaron con entrenamiento consciente de cuantización (QAT): int4 por canal para el transformer y los embeddings, e int8 por canal para el codificador visual. Esta estrategia permite mantener la calidad de los embeddings tras la cuantización, algo crítico en modelos de recuperación donde pequeñas degradaciones afectan directamente al ranking de resultados. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de alineación como RLHF o DPO.

## Capacidades

- Generación de embeddings multimodales: proyecta texto, código e imágenes en un espacio vectorial común de 768 dimensiones.
- Búsqueda semántica de imágenes a partir de consultas en lenguaje natural.
- Recuperación de documentos visuales (por ejemplo, páginas escaneadas o capturas) mediante descripciones textuales.
- Clasificación de imágenes mediante comparación de embeddings con prototipos textuales.
- Alineación entre modalidades: conceptos visuales y consultas de texto se sitúan cerca en el espacio de embeddings.
- Ejecución en dispositivo mediante LiteRT-LM en Android, iOS, macOS y web.
- Integración con tareas de MediaPipe como Universal Embedder, Semantic Retriever y Decision Maker.
- No se ha documentado soporte de tool calling, agentes ni modo de razonamiento, al tratarse de un modelo de embeddings y no de generación de texto.

## Casos de uso

- Búsqueda de imágenes en galerías locales: el modelo indexa las imágenes del dispositivo y permite recuperarlas mediante consultas textuales, gracias a la alineación texto-imagen en el espacio de 768 dimensiones y a su ejecución on-device sin conexión.
- Recuperación de documentos visuales escaneados: en aplicaciones de gestión documental, se generan embeddings de cada página y se recuperan las relevantes para una consulta textual, manteniendo los datos en el dispositivo.
- Clasificación de imágenes sin etiquetado previo: se calculan embeddings de prototipos textuales por clase y se asigna a cada imagen la clase más cercana, útil en apps de organización de fotos o control de calidad visual.
- Búsqueda semántica en apps móviles de comercio: los usuarios describen un producto con texto y el modelo recupera imágenes del catálogo local, con latencia baja al ejecutarse con LiteRT-LM en el propio terminal.
- Moderación o filtrado visual asistido: comparación de embeddings de imágenes entrantes contra descripciones de contenido no permitido, como primera capa de filtrado en el dispositivo antes de enviar a servidores.
- Demos interactivas con MediaPipe: integración en las tareas Semantic Retriever y Decision Maker para prototipar búsqueda semántica y toma de decisiones basada en imágenes en navegador.
- Indexación de capturas de pantalla en apps de productividad: el modelo permite buscar entre capturas mediante descripciones como "recibo del restaurante" o "diagrama de arquitectura".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 6,1 GB, aunque el modelo está cuantizado con QAT (int4 en texto y embeddings, int8 en visión); la VRAM o memoria necesaria para inferencia no está documentada de forma explícita.
- Diseñado para ejecución en dispositivo con LiteRT-LM: móviles Android e iOS, macOS y navegador web.
- GPU recomendadas: no disponible. El enfoque principal es la ejecución en dispositivos de consumo (smartphones, portátiles) mediante aceleradores de Google AI Edge, no en GPU de centro de datos.
- Opciones de despliegue: LiteRT-LM (librería principal), MediaPipe (tareas Universal Embedder, Semantic Retriever y Decision Maker) y las apps de ejemplo de `google-ai-edge/litert-samples`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Modalidades | Parámetros | Cuantización | Licencia |
|---|---|---|---|---|
| EmbeddingGemma 2 Text 270M | Texto | 270M (transformer 130M, embeddings 140M) | int4 por canal (QAT) | Apache 2.0 (según la familia) |
| EmbeddingGemma 2 Text Vision 440M | Texto, imágenes | 440M (transformer 130M, embeddings 140M, visión 170M) | int4 texto/embeddings, int8 visión (QAT) | Apache 2.0 |
| EmbeddingGemma 2 740M | Texto, imágenes, vídeo, audio | 740M (transformer 130M, embeddings 140M, visión 170M, audio 300M) | int4 texto/embeddings (la cuantización del resto no se detalla en la información disponible) | Apache 2.0 (según la familia) |

La variante de 440M es el punto intermedio de la familia: añade visión frente a la versión de texto de 270M y prescinde del codificador de audio de 300M que incorpora la versión de 740M, lo que la sitúa como la opción más ligera con soporte multimodal de imagen.

## Limitaciones y advertencias

- Modelo de embeddings, no de generación: no produce texto, por lo que no sirve para tareas generativas ni de razonamiento conversacional.
- No hay información sobre sesgos, idiomas soportados ni composición del dataset de entrenamiento.
- La longitud de contexto no está documentada, lo que dificulta planificar el tamaño máximo de los fragmentos de texto a indexar.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí puede producir recuperaciones erróneas si el espacio de embeddings se degrada por entradas fuera de dominio.
- El repositorio pertenece a un autor externo (`newbeeforever`), no a la cuenta oficial de Google, aunque la licencia declarada es Apache 2.0 y el modelo base es `google/embeddinggemma-2`; conviene verificar la integridad antes de usarlo en producción.
- El formato LiteRT-LM limita la interoperabilidad: no es directamente utilizable con los frameworks de inferencia estándar (vLLM, llama.cpp, TGI).
- No hay benchmarks publicados que permitan validar la calidad de los embeddings frente a otras alternativas.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/newbeeforever/embeddinggemma-2-text-vision-440m-litert-lm)
- [Modelo base google/embeddinggemma-2](https://huggingface.co/google/embeddinggemma-2)
- [Google AI Edge Gallery (Android)](https://play.google.com/store/apps/details?id=com.google.ai.edge.gallery&pli=1)
- [Google AI Edge Gallery (iOS)](https://apps.apple.com/us/app/google-ai-edge-gallery/id6749645337)
- [Google AI Edge Foresight (macOS)](https://developers.google.com/edge/foresight)
- [Demo web de búsqueda de embeddings con LiteRT-LM](https://google-ai-edge.github.io/LiteRT-LM/web_demos/embedding_search/index.html)
- [Documentación de LiteRT-LM](https://developers.google.com/edge/litert-lm/overview)
- [Repositorio google-ai-edge/litert-samples](https://github.com/google-ai-edge/litert-samples)
- [Demo de búsqueda semántica de imágenes con MediaPipe](https://google-ai-edge.github.io/mediapipe-samples-web/#/retrieval/semantic_retriever)
- [Demo de Decision Maker con MediaPipe](https://google-ai-edge.github.io/mediapipe-samples-web/#/decision/decision_maker)

# software-mansion/LFM2.5-Embedding-350M-ExecuTorch

## Resumen

LFM2.5-Embedding-350M-ExecuTorch es la exportación a ExecuTorch del modelo de embeddings LFM2.5-Embedding-350M desarrollado por LiquidAI, publicada por Software Mansion (software-mansion) para su uso en la librería React Native ExecuTorch. Se trata de un modelo de similitud de frases (sentence-similarity) de 350 millones de parámetros orientado a generar embeddings de 1024 dimensiones, con normalización L2 incluida en el grafo exportado, pensado para ejecutarse en dispositivo (on-device) en aplicaciones móviles.

El modelo parte de un backbone bidireccional LFM2.5-350M de arquitectura híbrida convolución + atención con tamaño oculto de 1024, al que se añade pooling CLS y normalización L2. La exportación incluye dos variantes: una para el backend MLX en precisión int4 (180 MB) y otra para XNNPACK en formato 8da4w (548 MB), ambas en formato `.pte` para el runtime ExecuTorch v1.4.1. Su relevancia radica en que permite búsqueda semántica y recuperación de información completamente local en dispositivos móviles, sin depender de APIs en la nube.

La licencia es LFM1.0 (licencia propia de LiquidAI, etiquetada como "other" en Hugging Face), por lo que las condiciones de uso comercial deben consultarse en el enlace de licencia del repositorio upstream. El repositorio acumula 6714 descargas y un tamaño total de 3,5 GB, aunque los artefactos publicados ocupan bastante menos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2.5-350M bidireccional (híbrida conv + atención), hidden size 1024, con CLS pooling y normalización L2 integrados en el grafo |
| Parametros totales | 350M (según nombre del modelo; no se detalla desglose) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (backend MLX) y 8da4w (backend XNNPACK) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | ExecuTorch `.pte` (programas exportados), más `config.json` y `tokenizer.json` |
| Dimension de salida | 1024 (embeddings L2-normalizados) |
| Metrica de similitud | coseno (producto escalar equivalente tras normalización) |
| Backends exportados | mlx (int4), xnnpack (8da4w); coreml exportado pero no publicado |
| Runtime compatible | ExecuTorch v1.4.1 (sin garantía de compatibilidad hacia adelante) |

## Arquitectura y entrenamiento

El modelo se basa en el backbone LFM2.5-350M de LiquidAI, una arquitectura bidireccional híbrida que combina capas convolucionales y de atención con un tamaño oculto de 1024. Sobre ese backbone se aplica CLS pooling y normalización L2; ambos pasos están "horneados" en el grafo exportado, de modo que el runner recibe `(input_ids, attention_mask)` y devuelve directamente el embedding final con norma unitaria. El modelo está entrenado con prefijos asimétricos `query: ` y `document: `, una técnica habitual en modelos de recuperación para distinguir consultas de pasajes indexados.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de ajuste como RLHF o DPO en la información proporcionada. Tampoco se detallan innovaciones técnicas específicas más allá de la propia arquitectura híbrida y del proceso de exportación a ExecuTorch. La exportación a CoreML se realizó pero no se publicó; el repositorio incluye un `NOTES.md` en el directorio `coreml` que documenta el motivo.

## Capacidades

- Generación de embeddings de texto de 1024 dimensiones para similitud semántica y recuperación de información.
- Búsqueda semántica y recuperación densa (dense retrieval) mediante similitud coseno.
- Soporte de prefijos asimétricos `query: ` y `document: ` para mejorar la calidad en tareas de retrieval.
- Ejecución on-device en dispositivos móviles mediante React Native ExecuTorch y el runtime ExecuTorch.
- Dos backends de ejecución: MLX (int4, 180 MB) y XNNPACK (8da4w, 548 MB).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; es un modelo exclusivamente de embeddings.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Búsqueda semántica local en aplicaciones móviles: el modelo genera embeddings de 1024 dimensiones L2-normalizados que permiten indexar y consultar documentos en el propio dispositivo, sin enviar datos a servidores externos, usando el backend MLX (180 MB) para minimizar el espacio ocupado.
- Recuperación aumentada (RAG) on-device: se indexan pasajes con el prefijo `document: ` y se consultan con `query: `, aprovechando la similitud coseno para recuperar los fragmentos más relevantes antes de pasarlos a un modelo generativo local.
- Clasificación y agrupamiento de textos: los embeddings permiten clustering de notas, correos o mensajes por similitud semántica directamente en el dispositivo.
- Deduplicación y detección de contenido duplicado: comparando embeddings con similitud coseno se identifican documentos o mensajes casi idénticos en aplicaciones de notas o mensajería.
- Sistemas de recomendación de contenido: se calculan embeddings de ítems y del perfil del usuario para recomendar artículos, noticias o productos por afinidad semántica.
- Búsqueda dentro de aplicaciones de productividad: indexación de notas, contactos o archivos locales para búsqueda por significado en lugar de por coincidencia exacta de palabras clave.
- Filtrado y moderación semántica: comparación de mensajes contra un conjunto de embeddings de referencia para detectar contenido similar a patrones conocidos, ejecutándose localmente por privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/tamaño en disco: la variante MLX int4 ocupa 180 MB y la variante XNNPACK 8da4w ocupa 548 MB; el repositorio completo pesa 3,5 GB (incluye tokenizador y ficheros auxiliares).
- Al estar orientado a ejecución on-device, está pensado para dispositivos móviles (iOS/Android) mediante React Native ExecuTorch, no para GPUs de servidor.
- No se especifican GPU recomendadas (A100, H100, RTX 4090, etc.) en la información disponible.
- Compatibilidad con GPU de consumo: no disponible; el modelo está exportado para backends móviles (MLX, XNNPACK), no para CUDA.
- Opciones de despliegue: React Native ExecuTorch (vía registro de modelos de la librería) y runtime ExecuTorch v1.4.1 en general. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-Embedding-350M-ExecuTorch | 350M | no disponible | 1024 | lfm1.0 | Hugging Face (ExecuTorch `.pte`) |
| LFM2.5-Embedding-350M (upstream) | 350M | no disponible | 1024 | lfm1.0 | Hugging Face (pesos originales) |
| Alternativas de embeddings de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que la comparativa se limita al modelo upstream del que deriva esta exportación.

## Limitaciones y advertencias

- Es un modelo exclusivamente de embeddings: no genera texto ni responde preguntas; solo produce vectores de 1024 dimensiones.
- La licencia lfm1.0 ("other") puede imponer restricciones al uso comercial; es necesario revisar el enlace de licencia del repositorio upstream antes de usarlo en producción.
- Los ficheros `.pte` están publicados para ExecuTorch v1.4.1 y el propio autor advierte de que no hay garantía de compatibilidad hacia adelante: un runtime más antiguo puede fallar al cargarlos.
- El backend CoreML se exportó pero no se publicó; solo están disponibles MLX y XNNPACK.
- La calidad de recuperación depende de usar correctamente los prefijos `query: ` y `document: `; omitirlos puede degradar los resultados.
- No se dispone de información sobre idiomas soportados, sesgos conocidos, riesgo de alucinación (no aplica directamente al ser un modelo de embeddings) ni longitud de contexto máxima.
- Al ejecutarse on-device, el rendimiento depende del hardware del dispositivo y del backend elegido (MLX frente a XNNPACK).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/software-mansion/LFM2.5-Embedding-350M-ExecuTorch
- Modelo upstream: https://huggingface.co/LiquidAI/LFM2.5-Embedding-350M
- Licencia LFM1.0: https://huggingface.co/LiquidAI/LFM2.5-Embedding-350M/blob/main/LICENSE
- Librería React Native ExecuTorch (npm): https://www.npmjs.com/package/react-native-executorch
- Documentación de descarga de modelos: https://docs.swmansion.com/react-native-executorch/docs/fundamentals/downloading-models
- Nota de compatibilidad de ExecuTorch: https://github.com/pytorch/executorch/blob/main/runtime/COMPATIBILITY.md
- Nota sobre el backend CoreML no publicado: https://huggingface.co/software-mansion/react-native-executorch-lfm2.5-embedding-350m/blob/main/coreml/NOTES.md

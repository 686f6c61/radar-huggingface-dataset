# Xylolabs/Mistral-Multimodal-Embed-1B-Tenstorrent-Tensix

## Resumen

Mistral-Multimodal-Embed-1B-Tenstorrent-Tensix es una versión cuantizada del modelo de embeddings multimodales `mistralai/Mistral-Multimodal-Embed-1B`, publicada por Xylolabs para su ejecución sobre aceleradores Tenstorrent (arquitectura Tensix, mediante la pila `tt-metal`/`ttnn`). El modelo base es un encoder multimodal de aproximadamente 1.000 millones de parámetros orientado a `feature-extraction`: genera representaciones vectoriales de texto e imagen, no texto generativo.

La aportación de esta variante no es arquitectónica sino de formato: los pesos se han reempaquetado como safetensors en BF16 cuyas matrices lineales cuantizadas caen de forma exacta en la rejilla de bloque `ttnn.bfloat8_b` (block-floating-point, bloque de 16 elementos), de modo que el hardware Tensix puede cargarlos sin recuantización en tiempo de ejecución. El repositorio ocupa 2,5 GB y la carpeta `bfp8/` empaquetada pesa 1,557 GB.

Es relevante ahora porque amplía el ecosistema de inferencia más allá de GPU NVIDIA/AMD: permite desplegar búsqueda semántica y recuperación multimodal sobre silicio Tenstorrent con una pérdida de fidelidad mínima (similitud coseno de 0,999829 en texto y 0,999822 en imagen frente al modelo BF16 de referencia). La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder multimodal transformer (modelo base Mistral-Multimodal-Embed-1B); pesos cuantizados en block-floating-point BFP8 sobre rejilla `ttnn.bfloat8_b` |
| Parametros totales | ~1.000 millones (1B, segun nombre del modelo base); desglose exacto no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (`bfloat8_b`, bloques de 16) en capas lineales de texto, vision y temporales; BF16 en embeddings, convoluciones, normalizaciones y sesgos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 con matrices cuantizadas bit-exactas en la rejilla `bfloat8_b`) |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint `mistralai/Mistral-Multimodal-Embed-1B` (revisión `bfdaf7bd`), un encoder de embeddings multimodales de la familia Mistral con torre de texto y torre de visión, más capas lineales temporales (lo que sugiere soporte de entradas de vídeo o secuencias de frames). La model card no detalla el número de capas, dimensión oculta, cabezas de atención ni la composición del dataset de entrenamiento del modelo base.

El proceso de cuantización, implementado en el repositorio `tensix-bfp-gptq`, aplica GPTQ con búsqueda de exponente por bloque de 16 elementos para que cada matriz lineal cuantizada quede exactamente sobre la rejilla `ttnn.bfloat8_b`, y verifica el resultado comparando la similitud coseno de los embeddings contra el modelo BF16 original. La cuantización afecta a las capas lineales de texto, visión y temporales; los embeddings, convoluciones, normalizaciones y sesgos permanecen en BF16. No se indica si hubo fine-tuning posterior ni qué técnicas de alineación se aplicaron al modelo base.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica, clustering y recuperación.
- Generación de embeddings de imagen, lo que habilita búsqueda y recuperación cross-modal (texto a imagen e imagen a texto).
- Capas lineales temporales, lo que apunta a soporte de entradas secuenciales o de vídeo; el detalle de esta capacidad no está documentado.
- Extracción de características como tarea principal (`pipeline_tag: feature-extraction`); no es un modelo generativo.
- Ejecución nativa en hardware Tenstorrent Tensix (Blackhole/Wormhole) mediante `ttnn`, y carga también con `transformers`.
- No se documenta soporte de tool calling, agentes, modo de razonamiento ni capacidades multilingües.

## Casos de uso

- Búsqueda semántica en corpus documentales: indexar documentos con los embeddings de texto y recuperar los más relevantes por similitud coseno en una base vectorial; la ventana de contexto no está publicada, por lo que conviene trocear los documentos en pasajes.
- Búsqueda visual en catálogos de producto: generar embeddings de las imágenes de un catálogo y permitir consultas en lenguaje natural sobre ellas gracias a la torre de visión del modelo.
- Deduplicación y clustering de contenido multimodal: agrupar imágenes o textos casi idénticos por proximidad en el espacio de embeddings, útil en moderación o curación de datasets.
- Sistemas RAG sobre documentación técnica con figuras: combinar embeddings de texto y de imagen para recuperar tanto párrafos como diagramas relevantes en una misma consulta.
- Recomendación por similitud de contenido: calcular vecinos más cercanos entre ítems (artículos, vídeos, publicaciones) para alimentar un motor de recomendación basado en contenido.
- Clasificación zero-shot de imágenes y textos: comparar el embedding de una entrada contra embeddings de etiquetas descriptivas y asignar la clase más próxima sin entrenamiento adicional.
- Despliegue en infraestructura Tenstorrent: servir la extracción de características en aceleradores Tensix usando los pesos BFP8 sin recuantización, reduciendo el coste energético frente a GPU en cargas de indexación masiva.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de la cuantización frente al modelo BF16 de referencia:

| Metrica | Valor |
|---|---|
| Similitud coseno (texto) frente a BF16 | 0,999829 |
| Similitud coseno (imagen) frente a BF16 | 0,999822 |
| Tamano empaquetado de `bfp8/` | 1,557 GB |

No se han publicado resultados de benchmarks estándar (MTEB, MMLU, recuperación, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 2,5 GB y la carpeta `bfp8/` empaquetada 1,557 GB; en inferencia con pesos BFP8 el consumo de memoria ronda esos 1,5-2 GB más activaciones, aunque no se publica una cifra oficial.
- GPU recomendadas: no aplica de forma nativa; el formato está diseñado para aceleradores Tenstorrent Tensix (Blackhole, Wormhole). Puede cargarse con `transformers` en GPU convencionales, pero sin las ventajas del formato de bloque.
- Cabe en GPU de consumo: sí, por tamaño (1B de parámetros en BFP8/BF16) cabría en tarjetas con 8-16 GB, aunque el formato `bfloat8_b` está pensado para `ttnn` y no para kernels CUDA estándar.
- Opciones de despliegue: `ttnn` (TT-NN) sobre Tenstorrent mediante `tensix-bfp-gptq` y `tensix-runner`; carga con `transformers`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Multimodal-Embed-1B-Tenstorrent-Tensix | ~1B | no disponible | safetensors BFP8 para Tensix | Apache 2.0 | Hugging Face (0 descargas) |
| mistralai/Mistral-Multimodal-Embed-1B | ~1B | no disponible | safetensors BF16 | Apache 2.0 (segun modelo base) | Hugging Face |
| Otros modelos de embedding multimodales de ~1B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de extracción de características, no un generador: no produce texto ni responde preguntas directamente.
- La cuantización BFP8 introduce una pérdida mínima pero no nula (similitud coseno ~0,9998); en aplicaciones sensibles a la precisión del ranking conviene validar contra el modelo BF16.
- El formato `bfloat8_b` está acoplado a `ttnn`; fuera de hardware Tenstorrent la ventaja de rendimiento desaparece y la compatibilidad con herramientas estándar no está garantizada.
- No se documentan idiomas soportados, longitud de contexto ni sesgos conocidos; el modelo base puede heredar sesgos de sus datos de entrenamiento, no publicados.
- Riesgo de alucinación no aplica en sentido generativo, pero sí el riesgo de recuperaciones erróneas por embeddings poco discriminativos en dominios muy especializados.
- El repositorio tiene 0 descargas y 0 likes, y la model card no incluye guía de evaluación ni límites de uso; es un proyecto comunitario no afiliado a Tenstorrent Inc.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia y condiciones del modelo base Mistral.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-Multimodal-Embed-1B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Recursos gráficos del proyecto: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg

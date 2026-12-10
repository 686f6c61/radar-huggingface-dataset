# tencent/WeMM-Embedding-Omni-3B-GGUF

## Resumen

WeMM-Embedding-Omni-3B-GGUF es la versión cuantizada en formato GGUF del modelo de embeddings ómnimodal WeMM-Embedding-Omni-3B, desarrollado por el equipo de visión de WeChat en Tencent. Su función no es generar texto, sino proyectar texto, imágenes, documentos visuales, audio y vídeo (incluido vídeo con su pista de sonido) a un espacio vectorial compartido, lo que permite búsqueda semántica y recuperación multimodal cruzada mediante similitud coseno.

El modelo se apoya en un backbone de lenguaje denso de tipo Qwen3.5 con 1.070.382.088 parámetros reales en safetensors, y produce embeddings de 2048 dimensiones con soporte de dimensiones Matryoshka (64, 128, 256, 512, 1024 y 2048). Cada embedding se deriva del estado oculto de la última capa, normalizado en L2, de un token dedicado de tipo embedding situado por defecto al final de la secuencia.

La relevancia de esta variante GGUF es práctica: permite ejecutar el modelo con llama.cpp en CPU o GPU consumer, con ficheros de lenguaje de entre 2,34 y 2,72 GiB según la cuantización, manteniendo codificadores de visión y audio en F16 compartidos entre niveles. La licencia Apache 2.0 facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (backbone Qwen3.5) con codificador de visión, codificador de audio Whisper con Q-Former y frontend multimodal; token dedicado de embedding |
| Parametros totales | 1.070.382.088 (backbone de lenguaje en safetensors) |
| Parametros activos | No aplica (modelo denso; la variante 35B-A3B de la familia sí es MoE, pero no es este checkpoint) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K (por defecto), Q8_0 para los pesos de lenguaje; codificadores de visión y audio en F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (language-Q4_K_M.gguf, language-Q6_K.gguf, language-Q8_0.gguf, mmproj.gguf, audio.gguf) más frontend.safetensors (BF16) y ficheros Python de modelado |

## Arquitectura y entrenamiento

El modelo combina un backbone de lenguaje denso Qwen3.5 con un codificador de visión y un codificador de audio Whisper acompañado de un Q-Former, unificados por un frontend que procesa entradas intercaladas de varias modalidades. La representación final se obtiene de un token dedicado de tipo embedding: se toma el estado oculto de la última capa, se normaliza en L2 y se usa como vector. El modelo soporta dimensiones Matryoshka, de modo que se puede truncar el vector a 64, 128, 256, 512, 1024 o 2048 dimensiones eligiendo una sola dimensión para consulta e índice y ordenando candidatos por similitud coseno.

En esta variante GGUF solo se cuantizan los pesos feed-forward del modelo de lenguaje; el paquete conserva un frontend.safetensors compartido en BF16 y los ficheros de tokenizador y procesador necesarios. Los dos ficheros nativos de medios en F16, mmproj.gguf para visión y audio.gguf para audio, se comparten entre todos los niveles de cuantización, y los mismos ficheros de lenguaje sirven para las dos rutas de ejecución (runtime híbrido en Python y llama.cpp nativo). No se dispone de datos sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de embeddings multimodales en un espacio vectorial compartido para texto, imágenes, documentos visuales, audio y vídeo.
- Codificación conjunta de vídeo con su pista de audio (evaluado en MVEB), así como procesamiento de entradas que intercalan varias modalidades.
- Embeddings de texto con backbone denso y dimensión completa de 2048.
- Embeddings de documentos visuales, orientados a recuperación en documentos escaneados o maquetados.
- Embeddings de audio mediante codificador Whisper con Q-Former.
- Soporte de dimensiones Matryoshka para ajustar el coste de almacenamiento y búsqueda.
- Tareas de feature extraction y recuperación multimodal cruzada (texto a imagen, imagen a texto, vídeo a texto, etc.).
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso en el sentido de un LLM de chat.

## Casos de uso

- Búsqueda semántica multimodal en catálogos: indexar imágenes de producto y descripciones textuales en el mismo espacio vectorial para recuperación cruzada; la dimensión Matryoshka de 256 o 512 reduce el coste del índice sin reentrenar.
- Recuperación en archivos audiovisuales: indexar vídeos junto con su banda sonora mediante la ruta de audio en vídeo y responder consultas textuales sobre contenido hablado y visual, aprovechando la puntuación de 67,8 en MVEB del checkpoint 3B en BF16.
- Gestión documental: generar embeddings de documentos visuales (facturas, formularios, páginas maquetadas) para búsqueda por similitud dentro de sistemas de archivo corporativo.
- Moderación y deduplicación de contenido multimedia: comparar embeddings de imágenes, audio y vídeo para detectar duplicados o contenido casi idéntico en pipelines de ingestión.
- Asistentes de accesibilidad: transcripción semántica de audio y vídeo a vectores consultables, permitiendo búsquedas por lenguaje natural sobre material grabado.
- Despliegue en infraestructura limitada: al ejecutarse con llama.cpp y ficheros de lenguaje de 2,34 a 2,72 GiB, es viable en servidores sin GPU dedicada o en estaciones de trabajo con GPU consumer, manteniendo los codificadores de medios en F16.
- Sistemas de recomendación basados en contenido: representar ítems de distinta naturaleza (texto, imagen, audio) con un único modelo para calcular afinidades por similitud coseno.

## Benchmarks y rendimiento

Resultados publicados en la model card para los checkpoints BF16 (la puntuación global de MMEB-v3 es la media de 190 tareas):

| Checkpoint BF16 | Global | Imagen (37) | Vídeo (18) | Documento visual (24) | Audio (11) | Texto (53) | Agente (47) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0.9B | 58,1 | 73,0 | 66,5 | 78,5 | 49,9 | 45,6 | 48,8 |
| 3B | 61,8 | 78,2 | 70,8 | 80,8 | 54,3 | 49,2 | 51,7 |
| 5B | 63,8 | 79,4 | 72,8 | 82,2 | 56,6 | 52,5 | 52,9 |
| 9B | 64,7 | 81,1 | 74,5 | 82,9 | 57,0 | 52,9 | 54,1 |
| 35B-A3B | 65,4 | 80,8 | 75,1 | 82,7 | 54,1 | 54,8 | 55,2 |

En MVEB, que evalúa vídeo con su pista de audio, el modelo 3B en BF16 obtiene 67,8. No se han publicado en la información disponible resultados específicos para los ficheros GGUF cuantizados.

## Requisitos de hardware

- VRAM estimada para inferencia: los ficheros de lenguaje ocupan 2,34 GiB (Q4_K_M), 2,52 GiB (Q6_K) y 2,72 GiB (Q8_0); a ello se suman los codificadores de medios en F16 (mmproj.gguf y audio.gguf) y el frontend BF16, por lo que el consumo total supera el de un modelo de lenguaje puro del mismo tamaño.
- GPU recomendadas: no especificadas en la información disponible; el runtime híbrido en Python admite `--device cuda` y llama.cpp permite offload con `--gpu-layers` en compilaciones con CUDA.
- GPU consumer: viable en principio por el tamaño de los ficheros de lenguaje, aunque el coste real depende de los codificadores de medios y del frontend; no hay cifras oficiales de VRAM total.
- Opciones de despliegue: llama.cpp nativo (runner `wemm-native-embed`) y runtime híbrido en Python (`runtime.gguf.infer` con el worker `wemm-gguf-embed`), que requiere clonar el repositorio de Tencent, fijar una revisión concreta de llama.cpp y compilar con CMake. Se necesita FFmpeg para decodificar medios.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Formato |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-3B-GGUF | 1,07B (backbone) | No disponible | Texto, imagen, documento visual, audio, vídeo | Apache 2.0 | GGUF |
| WeMM-Embedding-Omni-5B (BF16) | No disponible | No disponible | Texto, imagen, documento visual, audio, vídeo | Apache 2.0 | Safetensors |
| WeMM-Embedding-Omni-9B (BF16) | No disponible | No disponible | Texto, imagen, documento visual, audio, vídeo | Apache 2.0 | Safetensors |
| WeMM-Embedding-Omni-35B-A3B (BF16) | 35B totales, A3B activos | No disponible | Texto, imagen, documento visual, audio, vídeo | Apache 2.0 | Safetensors |

Dentro de la propia familia, el 3B obtiene 61,8 en MMEB-v3 frente a 63,8 del 5B, 64,7 del 9B y 65,4 del 35B-A3B, con la ventaja de ser la única variante publicada en GGUF y, por tanto, la más ligera de desplegar. No se dispone de datos de modelos comparables de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no responde preguntas ni genera texto; solo produce vectores. Usarlo como si fuera un LLM de chat es un error de planteamiento.
- El rendimiento en tareas de texto es el más bajo de todas las modalidades evaluadas (49,2 en MMEB-v3 para el 3B), por lo que para recuperación puramente textual puede haber alternativas más eficientes.
- Los benchmarks publicados corresponden a checkpoints BF16; el impacto de la cuantización Q4_K_M, Q6_K y Q8_0 en la calidad de los embeddings no se documenta en la información disponible.
- La longitud de contexto no está especificada, lo que impide planificar la indexación de documentos o vídeos largos sin pruebas empíricas.
- No se detallan los idiomas soportados; el comportamiento multilingüe es incierto.
- La ejecución requiere compilar el runtime desde el repositorio de Tencent con una revisión fijada de llama.cpp, además de FFmpeg y builds compatibles de PyTorch, TorchVision y TorchAudio; la ruta nativa en C++ no cubre audio ni audio-vídeo conjunto.
- Riesgo de sesgo y alucinación en el espacio de embeddings: similitudes altas no garantizan relevancia semántica real, especialmente en modalidades con menor puntuación como audio.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las dependencias del runtime (llama.cpp, Whisper, FFmpeg) por sus propias licencias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Embedding-Omni-3B-GGUF
- Modelo base en BF16: https://huggingface.co/tencent/WeMM-Embedding-Omni-3B
- Versión FP8: https://huggingface.co/tencent/WeMM-Embedding-Omni-3B-FP8
- Colección de modelos: https://huggingface.co/collections/tencent/wemm-embedding
- Repositorio en GitHub: https://github.com/Tencent/WeMM-Embedding
- Informe técnico: https://arxiv.org/abs/2612.15097
- Referencia adicional citada en los tags: https://arxiv.org/abs/2608.24053

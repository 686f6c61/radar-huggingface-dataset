# tencent/WeMM-Embedding-Omni-5B-GGUF

## Resumen

WeMM-Embedding-Omni-5B-GGUF es la versión cuantizada en formato GGUF del modelo de embeddings omnicanal WeMM-Embedding-Omni-5B, desarrollado por el equipo de visión de WeChat en Tencent. El modelo proyecta texto, imágenes, documentos visuales, audio y vídeo a un espacio vectorial compartido, lo que permite tareas de recuperación y búsqueda cruzada entre modalidades, incluyendo la codificación conjunta de un vídeo con su pista de audio.

Esta variante GGUF está pensada para ejecución local mediante llama.cpp y el runtime propio de WeMM, con pesos del backbone de lenguaje cuantizados en tres niveles (Q4_K_M, Q6_K y Q8_0), mientras que el codificador visual y el codificador de audio Whisper se mantienen en ficheros separados (`mmproj.gguf` y `audio.gguf`). El modelo base declara 5B de parámetros, si bien el repositorio safetensors asociado contiene 1.072.483.848 parámetros, una discrepancia que conviene verificar antes de planificar el despliegue.

La relevancia actual del modelo reside en su carácter omnicanal: cubre las 190 tareas de MMEB-v3 (imagen, vídeo, documento visual, audio, texto y agente) con una puntuación global de 63,8 en su checkpoint BF16, y ofrece dimensiones Matryoshka (64, 128, 256, 512, 1024 y 2560) que permiten ajustar el coste del índice vectorial. La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con backbone de lenguaje Qwen3.5, codificador visual y codificador de audio Whisper con Q-Former |
| Parámetros totales | 5B según la model card; 1.072.483.848 según los safetensors del repo |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M, Q6_K (por defecto), Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (lenguaje, visión y audio) y safetensors (frontend) |

## Arquitectura y entrenamiento

El modelo combina un backbone de lenguaje denso (etiquetado internamente como `qwen3_5`) con un codificador visual y un codificador de audio Whisper acompañado de un Q-Former. Cada embedding se obtiene del estado oculto de la última capa, normalizado en L2, correspondiente a un token dedicado `` que por defecto se sitúa al final de la secuencia de entrada. El embedding completo tiene 2560 dimensiones y admite truncamiento Matryoshka a 64, 128, 256, 512 y 1024 dimensiones, lo que permite elegir un compromiso entre precisión y coste de almacenamiento en el índice.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. La información disponible se limita a la evaluación sobre MMEB-v3 y a la referencia al informe técnico (arXiv:2612.15097) para los protocolos completos. La variante GGUF mantiene el frontend en Python (`frontend.safetensors`) y delega la inferencia de medios al runtime nativo `wemm-native-embed`, que requiere FFmpeg para la decodificación de audio y vídeo.

## Capacidades

- Generación de embeddings multimodales para texto, imágenes, documentos visuales, audio y vídeo en un espacio vectorial compartido.
- Codificación conjunta de vídeo con su banda sonora mediante la opción `--use-audio-in-video`.
- Procesamiento de entradas que intercalan varias modalidades en una misma secuencia.
- Recuperación y ranking por similitud coseno entre consultas y candidatos de distinta modalidad.
- Dimensiones Matryoshka (64, 128, 256, 512, 1024, 2560) seleccionables por consulta e índice.
- Soporte de tareas de agente dentro del conjunto de evaluación MMEB-v3 (47 tareas).
- No es un modelo generativo: la pipeline declarada es `feature-extraction`, por lo que no produce texto libre ni soporta tool calling.

## Casos de uso

- Búsqueda multimodal en catálogos audiovisuales: indexar fotogramas, pistas de audio y transcripciones en un único espacio vectorial para recuperar clips por consulta textual o por fragmento de audio, aprovechando la codificación conjunta de vídeo y sonido.
- Recuperación de documentos visuales: digitalizar facturas, informes escaneados o diapositivas y permitir búsquedas semánticas sobre su contenido visual con la puntuación de 82,2 obtenida en la categoría de documento visual de MMEB-v3.
- Moderación de contenido audiovisual: comparar fragmentos de vídeo y audio contra un conjunto de referencia de contenido prohibido mediante similitud coseno, con umbrales calibrados sobre embeddings de 256 dimensiones para reducir el coste de almacenamiento.
- Sistemas de recomendación cross-modal: generar embeddings de ítems (imagen, vídeo, audio) y de perfiles de usuario en el mismo espacio para recuperación por vecinos más cercanos en motores como FAISS o Qdrant.
- Búsqueda por voz en archivos multimedia: usar el codificador Whisper para indexar audio y consultar posteriormente con texto o con otro clip de audio, útil en archivística y gestión documental.
- Deduplicación y clustering de material audiovisual: agrupar vídeos similares por embeddings truncados a 64 o 128 dimensiones, reduciendo el coste de comparación en grandes volúmenes.
- Evaluación de agentes y pipelines RAG: emplear las 47 tareas de agente de MMEB-v3 como referencia para medir la calidad de recuperación en flujos multi-paso.

## Benchmarks y rendimiento

Resultados sobre MMEB-v3 con checkpoints BF16 (la puntuación global promedia las 190 tareas). El número entre paréntesis indica tareas por categoría.

| Checkpoint | Global | Imagen (37) | Vídeo (18) | Doc. visual (24) | Audio (11) | Texto (53) | Agente (47) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0.9B | 58,1 | 73,0 | 66,5 | 78,5 | 49,9 | 45,6 | 48,8 |
| 3B | 61,8 | 78,2 | 70,8 | 80,8 | 54,3 | 49,2 | 51,7 |
| **5B** | **63,8** | **79,4** | **72,8** | **82,2** | **56,6** | **52,5** | **52,9** |
| 9B | 64,7 | 81,1 | 74,5 | 82,9 | 57,0 | 52,9 | 54,1 |
| 35B-A3B | 65,4 | 80,8 | 75,1 | 82,7 | 54,1 | 54,8 | 55,2 |

No se han publicado en la información disponible resultados de benchmarks para las versiones cuantizadas GGUF; las cifras corresponden a los checkpoints BF16.

## Requisitos de hardware

- Tamaño de los pesos de lenguaje: 4,90 GiB (Q4_K_M), 5,36 GiB (Q6_K) y 5,87 GiB (Q8_0), más `mmproj.gguf` y `audio.gguf` para visión y audio.
- El repositorio completo ocupa 23,0 GB, por lo que conviene descargar solo los ficheros necesarios con `--include`.
- VRAM estimada: no disponible de forma explícita; a los pesos de lenguaje hay que sumar la memoria del codificador visual y del codificador Whisper con su Q-Former.
- GPU recomendadas: no disponibles en la información proporcionada. La compilación documentada usa `-DGGML_CUDA=OFF`, lo que sugiere que el runtime oficial puede ejecutarse en CPU; para aceleración por GPU habría que recompilar con soporte CUDA.
- Despliegue: runtime propio de WeMM (`runtime.gguf.infer` con el worker `wemm-gguf-embed`, o el ejecutable nativo `wemm-native-embed`), construido sobre una revisión fijada de llama.cpp. Requiere FFmpeg, CMake, compilador C++17 y builds compatibles de PyTorch, TorchVision y TorchAudio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMEB-v3 global | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-5B | 5B | no disponible | 63,8 | Apache 2.0 | BF16, FP8, GGUF |
| WeMM-Embedding-Omni-9B | 9B | no disponible | 64,7 | Apache 2.0 | BF16 (según colección) |
| WeMM-Embedding-Omni-35B-A3B | 35B totales / A3B activos | no disponible | 65,4 | Apache 2.0 | BF16 (según colección) |
| WeMM-Embedding-Omni-0.9B | 0.9B | no disponible | 58,1 | Apache 2.0 | BF16 (según colección) |

La información disponible no incluye modelos de otros desarrolladores para comparar; las alternativas documentadas pertenecen a la misma familia WeMM-Embedding-Omni.

## Limitaciones y advertencias

- Discrepancia entre los 5B declarados en la model card y los 1.072.483.848 parámetros de los safetensors del repo; conviene verificar el tamaño real antes de dimensionar infraestructura.
- El modelo es exclusivamente de extracción de características: no genera texto, no soporta tool calling ni razonamiento multi-paso como tal.
- No se especifican los idiomas soportados, lo que impide garantizar calidad multilingüe sin evaluación propia.
- No se detalla la longitud de contexto máxima, un dato crítico para indexar documentos largos o vídeos extensos.
- Los benchmarks publicados corresponden a BF16; el impacto de la cuantización GGUF en la calidad de los embeddings no está documentado.
- El despliegue exige un runtime propio (WeMM) y una revisión fijada de llama.cpp, lo que añade complejidad frente a soluciones estándar de llama.cpp u Ollama.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos en recuperación por similitud coseno; se recomienda calibrar umbrales por dominio.
- Aunque la licencia es Apache 2.0, conviene revisar el informe técnico y el repositorio para condiciones adicionales sobre los codificadores de terceros (Whisper, backbone Qwen).
- Sesgos conocidos: no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Embedding-Omni-5B-GGUF
- Modelo base BF16: https://huggingface.co/tencent/WeMM-Embedding-Omni-5B
- Versión FP8: https://huggingface.co/tencent/WeMM-Embedding-Omni-5B-FP8
- Colección WeMM-Embedding: https://huggingface.co/collections/tencent/wemm-embedding
- Informe técnico: https://arxiv.org/abs/2612.15097
- Referencia adicional citada en los tags: https://arxiv.org/abs/2608.24053
- Repositorio GitHub: https://github.com/Tencent/WeMM-Embedding
- llama.cpp: https://github.com/ggml-org/llama.cpp

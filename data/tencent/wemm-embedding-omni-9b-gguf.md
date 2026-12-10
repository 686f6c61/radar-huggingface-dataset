# tencent/WeMM-Embedding-Omni-9B-GGUF

## Resumen

WeMM-Embedding-Omni-9B-GGUF es la version cuantizada en formato GGUF del modelo de embeddings omnicanal WeMM-Embedding-Omni-9B, desarrollado por el WeChat Vision Team de Tencent. El modelo proyecta texto, imagenes, documentos visuales, audio y video (incluida la pista de audio de un contenedor de video) a un espacio vectorial compartido, lo que permite busquedas y recuperacion cruzando modalidades con una unica representacion.

La relevancia de esta publicacion concreta esta en el formato: al distribuir los pesos del backbone linguistico en GGUF (Q4_K_M, Q6_K y Q8_0) con soporte para llama.cpp, Tencent facilita el despliegue de un modelo de embeddings multimodal de gran tamano en infraestructura mas modesta que la requerida por los checkpoints BF16 o FP8. El paquete combina un frontend en Python (que carga los pesos de vision y el codificador de audio Whisper) con un worker de llama.cpp fijado a una revision concreta.

El backbone linguistico es de tipo denso (etiqueta `qwen3_5`), con embeddings de 4096 dimensiones y dimensiones Matryoshka de 64 a 4096. La model card reporta 1.078.789.128 parametros en safetensors, un dato que no concuerda con el sufijo "9B" del nombre ni con las cifras de la tabla de evaluacion; conviene tratar el tamano efectivo con cautela. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (backbone linguistico `qwen3_5` + codificador de vision + codificador de audio Whisper con Q-Former) |
| Parametros totales | 1.078.789.128 segun safetensors (el nombre y la tabla de evaluacion indican una variante "9B"; discrepancia no aclarada en la informacion disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (8,52 GiB), Q6_K (9,48 GiB, por defecto), Q8_0 (10,57 GiB); pesos feed-forward del backbone linguistico cuantizados, frontend compartido en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`language-*.gguf`, `mmproj.gguf`, `audio.gguf`) + `frontend.safetensors` en BF16 + ficheros Python de configuracion y modelado |

## Arquitectura y entrenamiento

WeMM-Embedding-Omni combina un backbone linguistico denso (identificado como `qwen3_5`) con un codificador de vision y un codificador de audio basado en Whisper al que se anade un Q-Former. Cada embedding se obtiene del estado oculto de la ultima capa, normalizado en L2, correspondiente a un token dedicado `` que por defecto se coloca al final de la secuencia de entrada. El modelo soporta dimensiones Matryoshka (64, 128, 256, 512, 1024, 2048 y 4096), de modo que se puede elegir una dimension menor para reducir coste de almacenamiento y busqueda manteniendo coherencia entre consulta e indice, y ordenar candidatos por similitud coseno.

La informacion proporcionada no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card remite al informe tecnico (arXiv:2612.15097) para los protocolos de evaluacion y resultados adicionales. La innovacion practica de esta version GGUF es el diseno de runtime hibrido: un frontend en Python carga los pesos de medios y entrega tokens y posiciones MRoPE a un worker de llama.cpp fijado a una revision concreta, mientras que la inferencia de audio y audio-video conjunta usa un runner nativo en C++ (`wemm-native-embed`).

## Capacidades

- Generacion de embeddings multimodales en un espacio vectorial compartido para texto, imagenes, documentos visuales, audio y video.
- Codificacion conjunta de video con su pista de audio (evaluada en MVEB, donde el modelo 9B BF16 obtiene 70,4).
- Procesamiento de entradas que intercalan varias modalidades en una misma secuencia.
- Embeddings con dimensiones Matryoshka seleccionables (64 a 4096) para ajustar coste y precision.
- Recuperacion y ranking por similitud coseno entre modalidades (texto a imagen, texto a video, audio a texto, etc.).
- Soporte de tareas de agente dentro del benchmark MMEB-v3 (47 tareas de agente en la evaluacion).
- No es un modelo generativo: la pipeline declarada es `feature-extraction`, por lo que no produce texto ni soporta tool calling ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Busqueda semantica multimodal en un catalogo de productos: indexar imagenes, fichas de texto y videos de demostracion en un unico indice vectorial y recuperar por consulta textual, gracias al espacio compartido y a las dimensiones Matryoshka para ajustar el coste del indice.
- Recuperacion de documentos visuales (facturas, formularios, capturas de pantalla): el modelo obtiene 82,9 en la categoria de documentos visuales de MMEB-v3, lo que lo hace adecuado para pipelines de extraccion y busqueda sobre PDF escaneado.
- Moderacion y busqueda en contenido audiovisual: codificar video junto con su banda sonora permite detectar duplicados, buscar escenas por descripcion o agrupar clips similares sin transcribir el audio por separado.
- Sistemas de recomendacion basados en contenido: generar embeddings de items heterogeneos (imagenes, trailers, descripciones) y calcular similitud para el filtrado colaborativo o el cold start.
- Deduplicacion y clustering de archivos multimedia a gran escala: usar la variante Q4_K_M (8,52 GiB) para reducir huella de almacenamiento en un indice de miles de millones de vectores.
- Asistentes de accesibilidad: convertir audio en embeddings comparables con texto para generar descripciones o subtitulos buscables en archivos de audio y video.
- Recuperacion aumentada (RAG) sobre archivos de empresa con mezcla de PDF, presentaciones, audio de reuniones y video de formacion, aprovechando el codificador de audio Whisper integrado.

## Benchmarks y rendimiento

Resultados de MMEB-v3 con checkpoints BF16 (la puntuacion global promedia las 190 tareas). El modelo 9B es la variante de referencia de esta ficha; el resto se incluye como contexto de la familia.

| Checkpoint BF16 | Global | Imagen (37) | Video (18) | Documento visual (24) | Audio (11) | Texto (53) | Agente (47) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0.9B | 58,1 | 73,0 | 66,5 | 78,5 | 49,9 | 45,6 | 48,8 |
| 3B | 61,8 | 78,2 | 70,8 | 80,8 | 54,3 | 49,2 | 51,7 |
| 5B | 63,8 | 79,4 | 72,8 | 82,2 | 56,6 | 52,5 | 52,9 |
| **9B** | **64,7** | **81,1** | **74,5** | **82,9** | **57,0** | **52,9** | **54,1** |
| 35B-A3B | 65,4 | 80,8 | 75,1 | 82,7 | 54,1 | 54,8 | 55,2 |

En MVEB, que evalua video con su pista de audio, el 9B BF16 obtiene 70,4. No se han publicado resultados especificos para los pesos GGUF cuantizados en la informacion disponible; la model card indica que todas las cifras corresponden a BF16.

## Requisitos de hardware

- VRAM estimada para el backbone linguistico: aproximadamente 8,52 GiB (Q4_K_M), 9,48 GiB (Q6_K) o 10,57 GiB (Q8_0), a lo que hay que sumar los pesos de vision (`mmproj.gguf`) y audio (`audio.gguf`) y el `frontend.safetensors` en BF16, cuyo tamano no se detalla.
- El frontend en Python puede ejecutarse en CPU (`--device cpu`) o en CUDA (`--device cuda`); el offload de llama.cpp se configura por separado con una build habilitada para CUDA y `--gpu-layers`.
- GPU recomendadas: no disponible de forma explicita. Por el tamano de los ficheros, una GPU consumer de 24 GB (RTX 3090/4090) deberia poder alojar el backbone en Q4_K_M o Q6_K junto con los modulos de medios, aunque la informacion no lo confirma.
- Opciones de despliegue: runtime hibrido propio de WeMM (`runtime.gguf.infer` con el worker `wemm-gguf-embed`) sobre llama.cpp fijado a una revision concreta; runner nativo `wemm-native-embed` para audio y audio-video. No se menciona soporte de vLLM, TGI ni Ollama.
- Dependencias: Git, CMake, compilador C++17, FFmpeg (con ffprobe y librerias compartidas) y builds compatibles de PyTorch, TorchVision y TorchAudio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-9B (GGUF) | 9B (segun nombre; 1,078B en safetensors) | no disponible | Embeddings omnicanal (texto, imagen, video, audio, documento) | Apache 2.0 | GGUF + BF16 + FP8 en Hugging Face |
| WeMM-Embedding-Omni-35B-A3B | 35B totales, 3B activos | no disponible | Igual, variante MoE | Apache 2.0 (presumiblemente, no confirmado) | BF16 en Hugging Face |
| WeMM-Embedding-Omni-0.9B | 0.9B | no disponible | Igual, variante pequena | Apache 2.0 (presumiblemente, no confirmado) | BF16 en Hugging Face |

La informacion proporcionada no incluye modelos de terceros comparables (por ejemplo, CLIP, SigLIP o embeddings multimodales de otros proveedores), por lo que la comparativa se limita a la propia familia WeMM.

## Limitaciones y advertencias

- Discrepancia de tamano: el nombre indica 9B, la tabla de evaluacion habla de un checkpoint 9B, pero los safetensors declaran 1.078.789.128 parametros. Verificar el tamano real antes de dimensionar infraestructura.
- No es un modelo generativo: solo produce embeddings; no sirve para chat, generacion de codigo ni razonamiento.
- Los benchmarks publicados corresponden a BF16; no hay datos de degradacion por cuantizacion en los GGUF.
- El runtime es hibrido y no estandar: requiere clonar el repositorio de WeMM, compilar un worker especifico y fijar llama.cpp a una revision concreta, lo que complica el mantenimiento y las actualizaciones.
- Dependencia de FFmpeg y de builds concretas de PyTorch/TorchVision/TorchAudio para el procesamiento de medios.
- Idiomas soportados no documentados; el rendimiento multilingue es incierto.
- Sesgos conocidos y tasa de alucinacion: no disponibles (al no ser generativo, el riesgo de alucinacion se traslada al sistema de recuperacion que consuma los embeddings).
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos de los componentes de terceros (Whisper, llama.cpp) incluidos en el paquete.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B-GGUF
- Modelo base BF16: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B
- Version FP8: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B-FP8
- Coleccion WeMM-Embedding: https://huggingface.co/collections/tencent/wemm-embedding
- Repositorio GitHub: https://github.com/Tencent/WeMM-Embedding
- Informe tecnico: https://arxiv.org/abs/2612.15097
- Referencia adicional citada en los tags: https://arxiv.org/abs/2608.24053
- llama.cpp: https://github.com/ggml-org/llama.cpp

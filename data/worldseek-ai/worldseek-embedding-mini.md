# WorldSeek-AI/WorldSeek-Embedding-Mini

## Resumen

WorldSeek-Embedding-Mini es un modelo de embeddings multimodales desarrollado por WorldSeek-AI que proyecta texto, imagenes y pares imagen-texto a un unico espacio vectorial de 768 dimensiones con normalizacion L2. Su proposito es servir como base para recuperacion texto-a-imagen, busqueda imagen-a-imagen, similitud semantica, clasificacion y respuesta visual por recuperacion. Con 271 millones de parametros y un fichero de pesos de 196 MB, el modelo esta disenado para despliegues con requisitos de memoria muy reducidos.

El modelo parte de la arquitectura texto-vision de Google EmbeddingGemma 2 (sin rama de audio) y se destila desde Qwen3-VL-Embedding-8B y WeMM-Embedding-9B directamente en formato cuantizado mixto de 3 y 4 bits. Segun la model card, alcanza un Hit@1 medio de 60,8 en las 36 tareas de imagen de MMEB-V2, 3,5 puntos por encima de la puntuacion publicada de su fuente en bf16 con el 22 % del tamano.

Su relevancia actual radica en que combina un tamano muy contenido con soporte de multiples motores de inferencia (vLLM, llama.cpp, ONNX Runtime en CPU, GPU y DirectML, y ONNX Runtime con Qualcomm QNN en NPUs Snapdragon), lo que permite ejecutar busqueda multimodal tanto en servidores como en dispositivos moviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer texto-vision basada en EmbeddingGemma 2 (sin rama de audio); imagenes divididas en parches de 16x16 procesados por un codificador visual de 16 capas |
| Parametros totales | 271.002.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta 3/4 bits (entrenada directamente en ese formato); GGUF mixed34; ONNX native34 |
| Idiomas soportados | Multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors, GGUF, ONNX (escritorio y Android QNN) |
| Dimension de embedding | 768 (normalizados L2) |
| Tamano de pesos | 196,15 MB (SafeTensors); 283,04 MB (GGUF); 224,74 MB (ONNX escritorio); 214,15 MB (ONNX Android) |
| Resolucion de imagen | 960x672 (ONNX escritorio); 480x336 (ONNX Android) |

## Arquitectura y entrenamiento

El modelo reutiliza sin modificaciones la arquitectura texto-imagen de EmbeddingGemma 2, eliminando la rama de audio. Las imagenes se dividen en parches de 16x16 que pasan por un codificador visual de 16 capas. La salida de texto, imagen y pares imagen-texto se proyecta a un espacio comun de 768 dimensiones con normalizacion L2, de modo que el producto escalar equivale a la similitud coseno y permite busqueda conjunta entre modalidades.

El entrenamiento se realiza mediante destilacion desde Qwen3-VL-Embedding-8B y WeMM-Embedding-9B directamente en el formato cuantizado mixto de 3/4 bits final, en lugar de cuantizar tras el entrenamiento. Los pesos liberados son los codigos de cuantizacion usados durante el entrenamiento. Todas las variantes (SafeTensors, GGUF, ONNX escritorio y ONNX Android) provienen de la misma ejecucion de entrenamiento y generan embeddings en el mismo espacio vectorial; SafeTensors y ONNX escritorio conservan los codigos de cuantizacion entrenados, mientras que GGUF y ONNX Android se adaptan a sus motores y obtienen puntuaciones ligeramente inferiores.

## Capacidades

- Generacion de embeddings de texto, imagen y pares imagen-texto en un espacio vectorial comun de 768 dimensiones.
- Recuperacion texto-a-imagen e imagen-a-imagen.
- Similitud semantica entre frases y clasificacion basada en embeddings.
- Respuesta visual a preguntas mediante recuperacion.
- Soporte multilingue.
- Compatibilidad con endpoint OpenAI `/v1/embeddings` mediante vLLM con el plugin incluido.
- Despliegue ligero con llama.cpp (GGUF) y con ONNX Runtime en CPU, NVIDIA CUDA, Windows DirectML y NPU Qualcomm QNN en telefonos Snapdragon.
- No dispone de tool calling, modo de razonamiento ni generacion de texto: es un modelo de extraccion de caracteristicas (feature-extraction).

## Casos de uso

- Busqueda texto-a-imagen en catalogos: indexar imagenes de producto y consultar con descripciones en lenguaje natural gracias al espacio vectorial compartido de 768 dimensiones.
- Busqueda visual imagen-a-imagen: localizar productos o contenidos visualmente similares a partir de una imagen de referencia.
- Clasificacion zero-shot y few-shot: usar los embeddings como entrada de clasificadores ligeros para etiquetado de contenido.
- Respuesta visual por recuperacion (VQA por retrieval): recuperar imagenes o pasajes relevantes antes de pasar la consulta a un modelo generativo.
- Deduplicacion y agrupacion de imagenes y textos: detectar contenido duplicado o agrupar documentos por similitud coseno.
- Despliegue en movil: ejecutar el modelo en la NPU de telefonos Snapdragon mediante ONNX Runtime QNN como servicio HTTP autonomo, con resolucion de imagen de 480x336.
- Servicio de embeddings compatible con OpenAI: exponer `/v1/embeddings` con vLLM para integrarlo en pipelines existentes.
- Filtrado semantico en pipelines de datos: puntuar pares imagen-texto por relevancia antes de entrenar otros modelos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| MMEB-V2 (36 tareas de imagen) | Hit@1 medio de 60,8 | 3,5 puntos por encima de la puntuacion publicada de su fuente en bf16 |

La model card indica que el modelo supera en tareas de imagen de MMEB-V2 a su fuente en bf16 (877,6 MB) y a la version oficial int4/int8 (387,7 MB), con un fichero de pesos de 196 MB. No se han publicado resultados detallados por tarea ni de benchmarks de texto en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en cualquiera de los formatos; el fichero SafeTensors ocupa 196,15 MB y el GGUF 283,04 MB.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA para vLLM o llama.cpp; tambien funciona en CPU mediante ONNX Runtime y en GPUs con DirectML en Windows.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer con CUDA, y tambien en CPU sin GPU dedicada.
- Opciones de despliegue: vLLM con el plugin incluido (SafeTensors, NVIDIA GPU, endpoint `/v1/embeddings`), llama.cpp (GGUF mixed34, con proyector visual separado `mmproj-`), ONNX Runtime en CPU, NVIDIA CUDA o DirectML (escritorio) y ONNX Runtime con Qualcomm QNN HTP (Android).
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card remite a la seccion "Inference speed and format consistency" para la precision de cada formato.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento MMEB-V2 imagen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WorldSeek-Embedding-Mini | 271 M / 196 MB (SafeTensors) | no disponible | Hit@1 medio 60,8 | Apache 2.0 | Hugging Face, ModelScope, GitHub |
| Qwen3-VL-Embedding-8B (fuente de destilacion) | 8B / bf16 (877,6 MB citado en la model card) | no disponible | 3,5 puntos por debajo de WorldSeek-Embedding-Mini segun la model card | no disponible en la informacion | no disponible en la informacion |
| WeMM-Embedding-9B (fuente de destilacion) | 9B | no disponible | no disponible | no disponible en la informacion | no disponible en la informacion |
| Version oficial int4/int8 citada | 387,7 MB | no disponible | inferior a WorldSeek-Embedding-Mini segun la model card | no disponible en la informacion | no disponible en la informacion |

## Limitaciones y advertencias

- Es un modelo de extraccion de caracteristicas: no genera texto ni mantiene conversaciones, por lo que no sirve como modelo generativo.
- La rama de audio de EmbeddingGemma 2 fue eliminada; no procesa audio.
- La longitud de contexto no esta documentada en la informacion disponible.
- GGUF y ONNX Android obtienen puntuaciones ligeramente inferiores a SafeTensors y ONNX escritorio por la adaptacion a sus motores.
- La version ONNX Android fija las formas de entrada, cuantiza activaciones y reduce la resolucion de imagen a 480x336 para ejecutarse en NPU.
- Los resultados de benchmarks publicados se limitan a MMEB-V2 en tareas de imagen; no hay datos de rendimiento en texto ni desglose por tarea.
- Riesgo de sesgos y alucinacion en recuperacion: no hay informacion especifica en la model card; como modelo de embeddings, los sesgos del corpus de destilacion pueden reflejarse en la similitud semantica.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Los motores de inferencia, drivers y runtimes del sistema se instalan por separado.

## Enlaces

- Hugging Face: https://huggingface.co/WorldSeek-AI/WorldSeek-Embedding-Mini
- ModelScope: https://modelscope.cn/models/WorldSeek-AI/WorldSeek-Embedding-Mini
- GitHub: https://github.com/WorldSeek-AI/WorldSeek-Embedding-Mini
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.28382
- Sitio web: https://www.worldseek-ai.com/

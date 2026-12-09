# WorldSeek-AI/WorldSeek-Embedding-Mini

## Resumen

WorldSeek-Embedding-Mini es un modelo de embeddings multimodales desarrollado por WorldSeek-AI que proyecta texto, imágenes y pares imagen-texto en un único espacio vectorial de 768 dimensiones. Con 271 millones de parámetros totales y un fichero de pesos de tan solo 196 MB en formato SafeTensors, el modelo está diseñado para búsqueda texto-imagen, recuperación imagen-imagen, similitud semántica y clasificación mediante recuperación. Su relevancia radica en que combina un tamaño muy reducido con un rendimiento superior al de su modelo fuente en formato bf16 en las tareas de imagen de MMEB-V2.

El modelo reutiliza la arquitectura texto-visión de Google EmbeddingGemma 2 sin modificaciones, eliminando la rama de audio, y se destila desde Qwen3-VL-Embedding-8B y WeMM-Embedding-9B directamente en un formato cuantizado mixto de 3/4 bits. Es decir, la cuantización no es un paso posterior al entrenamiento, sino el propio espacio de entrenamiento: los pesos publicados son los códigos de cuantización usados durante la destilación. Esto permite ofrecer un modelo extremadamente compacto sin sacrificar calidad de recuperación.

Se distribuye en cuatro formatos (SafeTensors para vLLM, GGUF para llama.cpp, ONNX de escritorio para CPU/CUDA/DirectML y ONNX para Android sobre NPU Qualcomm QNN) bajo licencia Apache 2.0, lo que facilita su despliegue tanto en servidores como en dispositivos móviles. El modelo es multilingüe y está orientado a tareas de feature-extraction con endpoints compatibles con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer texto-visión basada en EmbeddingGemma 2 (sin rama de audio), con encoder de visión de 16 capas y encoder de texto de 24 capas |
| Parametros totales | 271.002.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta 3/4 bits nativa (entrenada en ese formato); GGUF mixed34; ONNX con cuantización de activaciones en la versión Android |
| Idiomas soportados | Multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors, GGUF, ONNX (escritorio y Android QNN) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura texto-imagen de EmbeddingGemma 2 sin cambios, con la rama de audio eliminada. Las imágenes se dividen en parches de 16×16 que pasan por un encoder de visión de 16 capas, seguido de un pooling 3×3 y una proyección de 768 a 512 dimensiones; los tokens visuales resultantes ocupan las posiciones de imagen dentro de la secuencia de texto. El encoder de texto consta de 24 capas y produce vectores L2-normalizados de 768 dimensiones, de modo que el producto escalar equivale a la similitud coseno.

El entrenamiento se basa en destilación desde Qwen3-VL-Embedding-8B y WeMM-Embedding-9B, realizada directamente en el formato cuantizado mixto de 3/4 bits que se publica. No se menciona el número de tokens de entrenamiento ni la composición del dataset en la información disponible. La innovación principal es precisamente esa cuantización nativa durante el entrenamiento: los pesos liberados son los códigos usados en la destilación, lo que evita la degradación típica de la cuantización post-entrenamiento y permite que un modelo de 196 MB supere a su fuente bf16 de 877,6 MB en las tareas de imagen de MMEB-V2.

## Capacidades

- Generación de embeddings multimodales: texto, imágenes y pares imagen-texto en un mismo espacio de 768 dimensiones.
- Búsqueda texto-imagen e imagen-imagen mediante similitud coseno.
- Similitud semántica entre frases y clasificación mediante recuperación.
- Recuperación para respuesta visual a preguntas (VQA por recuperación).
- Capacidades multilingües declaradas por el autor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo es de embedding, no generativo).
- Capacidad especial: cuantización nativa mixta 3/4 bits y despliegue en NPU Qualcomm en Android.

## Casos de uso

- Búsqueda visual en catálogos de producto: indexar imágenes de un catálogo y recuperarlas mediante consultas de texto en un espacio común de 768 dimensiones, aprovechando el bajo coste de almacenamiento de los vectores.
- Moderación y clasificación de contenido multimedia: usar la similitud entre embeddings de imagen y texto para clasificar imágenes según descripciones predefinidas.
- Recuperación aumentada para VQA: dado un corpus de imágenes y descripciones, recuperar los pares más relevantes antes de pasar la consulta a un modelo generativo, reduciendo el coste frente a un modelo multimodal completo.
- Búsqueda en aplicaciones móviles: desplegar la versión ONNX Android sobre la NPU de teléfonos Snapdragon como servicio HTTP local para búsqueda de imágenes sin conexión.
- Deduplicación y clustering de imágenes: calcular embeddings de un lote de imágenes y agrupar por similitud coseno para eliminar duplicados en pipelines de datos.
- Sistemas de recomendación visual: representar ítems y preferencias del usuario en el mismo espacio vectorial para recuperar candidatos relevantes con latencia baja.
- Búsqueda semántica multilingüe de texto: indexar documentos en varios idiomas y recuperar por similitud, gracias a la naturaleza multilingüe del modelo.

## Benchmarks y rendimiento

| Benchmark | WorldSeek-Embedding-Mini | Fuente bf16 (877,6 MB) | Release oficial int4/int8 (387,7 MB) |
|---|---|---|---|
| MMEB-V2 image tasks (mean Hit@1, 36 tareas) | 60,8 | 57,3 (3,5 puntos menos) | no disponible el valor exacto |

El modelo alcanza un Hit@1 medio de 60,8 en las 36 tareas de imagen de MMEB-V2, 3,5 puntos por encima de la puntuación publicada de su fuente en bf16, con un 22 % del tamaño de esta. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todos los formatos; los pesos ocupen entre 196 MB (SafeTensors) y 283 MB (GGUF mixed34).
- GPU recomendadas: cualquier GPU NVIDIA para vLLM con el plugin incluido; el formato ONNX de escritorio admite CPU, NVIDIA CUDA y DirectML en Windows.
- Cabe en cualquier GPU de consumo: el tamaño de pesos es inferior a 300 MB, por lo que cualquier GPU con al menos 1 GB de memoria libre es suficiente.
- Opciones de despliegue: vLLM con endpoint compatible con OpenAI `/v1/embeddings`, llama.cpp (CUDA), ONNX Runtime (CPU, CUDA, DirectML) y ONNX Runtime con Qualcomm QNN HTP en Android.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor remite a la sección "Inference speed and format consistency" de la model card, cuyo contenido no se incluye en los datos disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMEB-V2 image (Hit@1) | Licencia | Formatos |
|---|---|---|---|---|---|
| WorldSeek-Embedding-Mini | 271 M | no disponible | 60,8 | Apache 2.0 | SafeTensors, GGUF, ONNX |
| Fuente bf16 (EmbeddingGemma 2 base, según el autor) | no disponible (877,6 MB de pesos) | no disponible | 57,3 | no disponible | no disponible |
| Release oficial int4/int8 (387,7 MB) | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite comparar con la fuente bf16 y con el release oficial int4/int8 citados por el autor; no se dispone de datos de otros modelos de embedding multimodales comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo es de embedding, no generativo: no produce texto ni responde preguntas directamente.
- Los formatos GGUF y ONNX Android puntúan ligeramente por debajo del SafeTensors y del ONNX de escritorio, según advierte el propio autor, por la adaptación a sus motores.
- La versión Android fija las formas de entrada y cuantiza activaciones, lo que limita la flexibilidad de resolución (480×336 frente a 960×672 en escritorio).
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica de forma directa al ser un modelo de recuperación, pero los embeddings pueden producir recuperaciones irrelevantes en dominios alejados de los datos de entrenamiento.
- La longitud de contexto no está especificada, lo que impide garantizar el comportamiento con documentos largos.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de los modelos fuente (Qwen3-VL-Embedding-8B y WeMM-Embedding-9B) para uso comercial en producción.
- El informe técnico está anunciado como "coming soon", por lo que no hay documentación detallada de datos de entrenamiento ni de evaluación completa.

## Enlaces

- Hugging Face: https://huggingface.co/WorldSeek-AI/WorldSeek-Embedding-Mini
- ModelScope: https://modelscope.cn/models/WorldSeek-AI/WorldSeek-Embedding-Mini
- Sitio web: https://www.worldseek-ai.com/
- Informe técnico: anunciado como "coming soon", no disponible

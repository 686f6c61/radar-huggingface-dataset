# WorldSeek-AI/WorldSeek-Embedding-Mini

## Resumen

WorldSeek-Embedding-Mini es un modelo de embeddings multimodales desarrollado por WorldSeek-AI que proyecta texto, imágenes y pares imagen-texto en un único espacio vectorial de 768 dimensiones, L2-normalizado, de modo que el producto escalar entre vectores equivale a la similitud coseno. Está pensado para búsqueda texto-imagen, búsqueda imagen-imagen, pregunta-respuesta visual por recuperación, similitud y clasificación.

El modelo conserva la arquitectura de texto y visión de EmbeddingGemma 2 (de Google) sin modificaciones, eliminando la rama de audio, y se ha destilado a partir de Qwen3-VL-Embedding-8B y WeMM-Embedding-9B directamente en un formato cuantizado mixto de 3/4 bits, en lugar de cuantizar tras el entrenamiento. Con 271 millones de parámetros totales y un archivo de pesos de 196 MB, alcanza un Hit@1 medio de 60,8 en las 36 tareas de imagen de MMEB-V2, 3,5 puntos por encima de su modelo fuente en bf16 y con un 22 % del tamaño.

Su relevancia actual radica en la combinación de tamaño reducido, licencia Apache 2.0 y disponibilidad en cuatro formatos (SafeTensors para vLLM, GGUF para llama.cpp, ONNX de escritorio y ONNX para NPU de Qualcomm), lo que permite desplegarlo desde servidores con GPU NVIDIA hasta móviles con Snapdragon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal texto-vision basado en EmbeddingGemma 2 (sin rama de audio); encoder de vision de 16 capas con parches de 16x16 |
| Parametros totales | 271.002.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta 3/4 bits (mixed34) entrenada de origen; versiones GGUF re-cuantizadas; ONNX con codigos de cuantizacion nativos y, en Android, activaciones cuantizadas |
| Idiomas soportados | Multilingue (idiomas concretos no disponibles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (196,15 MB), GGUF (283,04 MB), ONNX escritorio (224,74 MB), ONNX Android QNN (214,15 MB) |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura texto-imagen de EmbeddingGemma 2 sin cambios, con la rama de audio eliminada. Las imágenes se dividen en parches de 16x16 que pasan por un encoder de visión de 16 capas; el backbone de texto y el proyector de visión se distribuyen por separado en el formato GGUF (el archivo con prefijo `mmproj-` contiene el proyector, con su tabla de embeddings posicionales en FP16). La salida es siempre un vector de 768 dimensiones L2-normalizado, compartido por texto, imagen y pares imagen-texto.

La innovación principal es el esquema de destilación: el entrenamiento se realiza directamente en el formato cuantizado mixto de 3/4 bits que se publica, de modo que los pesos liberados son los códigos usados durante el entrenamiento y no una cuantización posterior. Los modelos profesores son Qwen3-VL-Embedding-8B y WeMM-Embedding-9B. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de embeddings multimodales: texto, imágenes y pares imagen-texto en un único espacio de 768 dimensiones.
- Búsqueda texto-imagen e imagen-imagen mediante similitud coseno (producto escalar de vectores normalizados).
- Pregunta-respuesta visual por recuperación (visual question answering by retrieval).
- Similitud semántica y clasificación a partir de embeddings.
- Soporte multilingüe según la model card (idiomas concretos no detallados).
- Compatibilidad con endpoints OpenAI (`/v1/embeddings`) a través de vLLM con el plugin incluido.
- Despliegue en llama.cpp (GGUF), ONNX Runtime en CPU, CUDA y DirectML, y en NPU Qualcomm QNN para Snapdragon.
- No se mencionan tool calling, capacidades de agente ni modo de razonamiento; es un modelo de extracción de características, no generativo.

## Casos de uso

- Búsqueda visual en catálogos de producto: indexar imágenes de inventario y consultar con texto en lenguaje natural; los vectores de 768 dimensiones normalizados permiten usar una única estructura de índice para consultas de texto e imagen.
- Recuperación multimodal en bases de conocimiento internas: almacenar capturas, diagramas y documentos como embeddings y recuperar el fragmento más relevante ante una pregunta textual, con el modelo ejecutándose en CPU vía ONNX si no hay GPU.
- Moderación y clasificación de contenido visual: calcular la similitud entre imágenes entrantes y conjuntos de referencia etiquetados para clasificar o filtrar contenido.
- Búsqueda en el dispositivo en aplicaciones Android: la versión ONNX-QNN se ejecuta en la NPU de teléfonos Snapdragon como servicio HTTP autónomo, útil para búsqueda de fotos local sin enviar datos a la nube.
- Sistemas de recomendación por similitud: generar embeddings de ítems (texto e imagen) y recomendar por vecinos más cercanos en el espacio vectorial.
- Pregunta-respuesta visual por recuperación: dado un corpus de imágenes con descripciones, recuperar las imágenes relevantes para una pregunta y responder a partir de los resultados.
- Duplicados y near-duplicates en pipelines de datos: detectar imágenes o textos casi idénticos en conjuntos de datos de entrenamiento mediante umbrales de similitud coseno.
- Servicio de embeddings a escala con vLLM: exponer `/v1/embeddings` compatible con OpenAI para integrarlo en pipelines existentes con GPU NVIDIA.

## Benchmarks y rendimiento

| Benchmark | WorldSeek-Embedding-Mini | Fuente bf16 (877,6 MB) | Release oficial int4/int8 (387,7 MB) |
|---|---|---|---|
| MMEB-V2, 36 tareas de imagen (Hit@1 medio) | 60,8 | 57,3 (3,5 puntos menos) | no disponible |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para los pesos en cualquiera de los formatos (196 MB en SafeTensors, 283 MB en GGUF, 224,74 MB en ONNX de escritorio, 214,15 MB en ONNX Android), más el overhead del runtime y del tokenizer (32,17 MB en `tokenizer.json`).
- GPU recomendadas: cualquier GPU NVIDIA con CUDA para vLLM o llama.cpp; el modelo es lo bastante pequeño para ejecutarse en GPUs de gama de entrada.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 1-2 GB de VRAM libre; también en CPU mediante ONNX Runtime.
- Opciones de despliegue: vLLM con el plugin incluido (SafeTensors, GPU NVIDIA), llama.cpp (GGUF, CUDA), ONNX Runtime en CPU, NVIDIA CUDA o DirectML en Windows, y ONNX Runtime con Qualcomm QNN HTP en NPU Snapdragon.
- Latencia y throughput estimados: no disponibles. La model card indica que GGUF y ONNX Android puntúan ligeramente por debajo de SafeTensors y ONNX de escritorio por adaptación a sus motores, pero no publica cifras de velocidad en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros / tamano de pesos | Contexto | Rendimiento MMEB-V2 imagen | Licencia | Formatos |
|---|---|---|---|---|---|
| WorldSeek-Embedding-Mini | 271 M / 196 MB (SafeTensors) | no disponible | Hit@1 medio 60,8 | Apache 2.0 | safetensors, GGUF, ONNX, ONNX-QNN |
| Fuente bf16 citada en la model card | 877,6 MB | no disponible | 3,5 puntos por debajo | no disponible | no disponible |
| Release oficial int4/int8 citada | 387,7 MB | no disponible | no disponible | no disponible | no disponible |
| Qwen3-VL-Embedding-8B (profesor) | 8B | no disponible | no disponible | no disponible | no disponible |
| WeMM-Embedding-9B (profesor) | 9B | no disponible | no disponible | no disponible | no disponible |

Los dos modelos profesores se citan como fuente de destilación, no como alternativas de despliegue equivalentes; no se dispone de sus cifras de MMEB-V2 en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo multilingüe destilado, es previsible un sesgo hacia los idiomas mejor representados en los datos de destilación, pero no se cuantifica.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la recuperación por similitud puede devolver resultados espurios si los umbrales no se calibran; el modelo no verifica la relevancia de lo recuperado.
- Longitud de contexto no disponible: no se puede planificar el truncado de entradas largas sin consultar la configuración del repositorio.
- Diferencias entre formatos: GGUF y ONNX Android rinden ligeramente por debajo de SafeTensors y ONNX de escritorio; en Android se fijan las formas de entrada, se cuantizan activaciones y las imágenes se codifican a 480x336 frente a 960x672 en escritorio.
- La versión SafeTensors requiere el tokenizer, la configuración y el plugin incluidos; no es un checkpoint estándar intercambiable sin ellos.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los motores de inferencia (vLLM, llama.cpp, ONNX Runtime) y de los modelos profesores citados, que no se detallan.
- El informe técnico está anunciado como "coming soon"; no hay documentación publicada sobre datos de entrenamiento ni metodología de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/WorldSeek-AI/WorldSeek-Embedding-Mini
- ModelScope: https://modelscope.cn/models/WorldSeek-AI/WorldSeek-Embedding-Mini
- GitHub: https://github.com/WorldSeek-AI/WorldSeek-Embedding-Mini
- Web del autor: https://www.worldseek-ai.com/
- README en chino: https://huggingface.co/WorldSeek-AI/WorldSeek-Embedding-Mini/blob/main/README-ZH.md
- Informe técnico: no disponible (anunciado como "coming soon")

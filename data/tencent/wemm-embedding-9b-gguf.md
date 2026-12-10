# tencent/WeMM-Embedding-9B-GGUF

## Resumen

WeMM-Embedding-9B-GGUF es la versión cuantizada en formato GGUF del modelo de embeddings multimodales WeMM-Embedding-9B de Tencent. Se trata de un encoder basado en la arquitectura Qwen3.5 que acepta texto, imágenes, vídeos y documentos visuales renderizados como imágenes, de forma individual o intercalada, y devuelve un embedding L2-normalizado de 4.096 dimensiones. El modelo está pensado para tareas de recuperación y búsqueda semántica sobre contenido multimodal, no para generación de texto.

La relevancia de esta variante GGUF radica en que permite ejecutar un encoder multimodal de aproximadamente 7.900 millones de parámetros fuera de entornos de datacenter, combinando un frontend en Python que reutiliza el procesador y el codificador visual originales en BF16 con un worker nativo en C++ sobre llama.cpp para las capas de lenguaje cuantizadas. El paquete incluye tres recetas de cuantización del lenguaje (Q4_K_M, Q6_K y Q8_0) junto con la torre visual compartida.

El modelo soporta Matryoshka Representation Learning (MRL), lo que permite truncar el embedding a 64, 128, 256, 512, 1.024, 2.048 o 4.096 dimensiones y renormalizar, facilitando el ajuste entre coste de almacenamiento y calidad de recuperación. Los idiomas declarados son chino e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder basado en Qwen3.5 (transformer), con torre visual BF16 y proyector multimodal; pooling LAST sobre el token de embedding |
| Parametros totales | 7.935.693.312 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el ejemplo de runtime usa contexto de 8192 |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (capas de lenguaje); torre visual en BF16; proyector visual en F16 |
| Idiomas soportados | zh, en |
| Licencia | other (license_name: apache-2.0, con archivo LICENSE propio) |
| Formato de pesos | GGUF (language-Q4_K_M.gguf, language-Q6_K.gguf, language-Q8_0.gguf, mmproj-F16.gguf) y safetensors (vision.safetensors en BF16) |

## Arquitectura y entrenamiento

WeMM-Embedding-9B es un encoder multimodal construido sobre Qwen3.5. Procesa entradas de texto, imagen, vídeo y documentos visuales, ya sean de una sola modalidad o intercaladas, y produce un único vector de 4.096 dimensiones L2-normalizado. La extracción del embedding se realiza tomando el estado oculto del token final de embedding y aplicando pooling LAST, seguido de normalización L2 en BF16. La receta de cuantización conserva en BF16 la atención, las proyecciones GDN y la tabla de tokens, cuantiza únicamente las capas FFN del lenguaje y omite la cabeza generativa de salida, lo que es coherente con su uso como extractor de características.

El paquete GGUF mantiene el procesador de Hugging Face y el codificador visual original en BF16, y delega las capas de lenguaje cuantizadas en un worker de llama.cpp. Cada GGUF de lenguaje incluye el vocabulario BPE y los metadatos de pooling LAST. El modelo incorpora Matryoshka Representation Learning, de modo que puede truncarse el embedding normalizado a prefijos de 64, 128, 256, 512, 1.024, 2.048 o 4.096 dimensiones y renormalizarse. No se dispone en la información proporcionada de detalles sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de embeddings de texto con normalización L2 y dimensión completa de 4.096.
- Generación de embeddings de imagen a partir de un codificador visual BF16.
- Generación de embeddings de vídeo, con lector de vídeo basado en decord o FFmpeg según el runner.
- Procesamiento de documentos visuales renderizados como imágenes.
- Entradas multimodales intercaladas: el formato de mensajes de chat permite ordenar ítems de imagen, vídeo y texto en una misma petición.
- Embeddings Matryoshka (MRL) truncables a 64, 128, 256, 512, 1.024, 2.048 y 4.096 dimensiones.
- Procesamiento por lotes: el runner nativo acepta un array JSON de peticiones y devuelve resultados en el orden de entrada.
- Salida con el embedding, su dimensión y el número de tokens de entrada.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión generativa o audio: no disponible; es un modelo de extracción de características, no generativo.
- Capacidades multilingües limitadas a chino e inglés según la model card.

## Casos de uso

- Búsqueda semántica multimodal en catálogos: indexar imágenes de producto junto con sus descripciones textuales y recuperar por consulta en lenguaje natural, usando la dimensión MRL de 256 o 512 para reducir el tamaño del índice vectorial.
- Deduplicación y clustering de vídeo: generar embeddings de fragmentos de vídeo y agrupar contenido similar para detección de duplicados o organización de bibliotecas multimedia, aprovechando el soporte nativo de entrada de vídeo.
- Recuperación aumentada (RAG) sobre documentos escaneados: convertir páginas renderizadas como imágenes en embeddings y combinarlas con texto extraído para recuperar fragmentos relevantes en un pipeline de preguntas y respuestas.
- Moderación y clasificación de contenido visual: calcular embeddings de imágenes entrantes y compararlos por similitud coseno contra un conjunto de referencia etiquetado, desplegando la variante Q4_K_M en hardware modesto.
- Búsqueda cruzada texto-imagen en aplicaciones internas: permitir consultas textuales sobre un archivo de imágenes o capturas, con el modelo ejecutándose en local mediante el runner nativo en C++ sin dependencias de Python.
- Sistemas de recomendación basados en contenido: representar ítems multimodales (ficha textual más imagen o vídeo) en un espacio vectorial común y calcular similitudes para sugerencias, ajustando la dimensión del embedding al presupuesto de latencia.
- Verificación de alineación en pipelines de cuantización: usar la variante Q8_0 como referencia cercana al BF16 original para validar que las versiones Q4_K_M y Q6_K mantienen la calidad de recuperación antes de desplegarlas.

## Benchmarks y rendimiento

La model card incluye una evaluación de alineación entre la versión GGUF y la referencia HF en BF16, sobre 6 entradas fijas de texto, imagen y vídeo. Los identificadores de tokens y las posiciones RoPE multimodales coincidieron con la referencia HF en 6 de 6 entradas. La comparación de similitud coseno por variante aparece truncada en la información disponible, por lo que no se recogen los valores numéricos.

| Variante | Tamano GGUF de lenguaje | Cosino medio completo | Cosino mínimo completo | Cosino mínimo en MRL |
|---|---|---|---|---|
| Q4_K_M | no disponible | no disponible | no disponible | no disponible |
| Q6_K | no disponible | no disponible | no disponible | no disponible |
| Q8_0 | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; además, al tratarse de un modelo de embeddings, esas métricas generativas no serían aplicables.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia de orden de magnitud, el repositorio completo ocupa 32,5 GB e incluye tres variantes de lenguaje más la torre visual; el despliegue real solo necesita una variante de lenguaje, el archivo vision.safetensors y el proyector mmproj-F16.gguf.
- GPU recomendadas: no disponibles en la información proporcionada. El runtime admite compilación con `-DGGML_CUDA=ON` y offload de capas de lenguaje mediante `--gpu-layers`, además de seleccionar el dispositivo del frontend visual con `--device cuda:0`.
- Ejecución en CPU: el runner nativo está pensado para funcionar sin dependencias de Python; el ejemplo de Python usa `device="cpu"` para el frontend y `gpu_layers=0` para el worker.
- Cabe en GPU de consumo: no disponible; no se especifican requisitos mínimos de VRAM por variante.
- Opciones de despliegue: runner nativo `wemm-native-embed` sobre llama.cpp, runner `wemm-gguf-embed` invocado desde Python, y script `runtime/encode.py` por línea de comandos. Requiere Python 3.10 o superior, CMake y compilador C++17 para la ruta Python.
- Latencia y throughput: no disponibles en la información proporcionada. El worker acepta parámetros de `threads`, `context` y `batch` (el ejemplo usa 8 hilos, contexto 8192 y batch 512).
- Para vídeo local con el runner nativo se requiere FFmpeg y ffprobe en el PATH.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables (parámetros, contexto, rendimiento o licencia de alternativas). La model card no incluye tabla comparativa con otros encoders multimodales.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WeMM-Embedding-9B-GGUF | 7.935.693.312 | no disponible | other (apache-2.0) | Hugging Face, GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de extracción de características: no genera texto ni responde instrucciones; la cabeza generativa se omite deliberadamente en la receta de cuantización.
- Idiomas limitados a chino e inglés según la model card; el rendimiento en castellano no está documentado.
- La licencia figura como "other" con license_name apache-2.0 y un archivo LICENSE propio; conviene revisar ese archivo antes de un uso comercial, ya que la denominación no es una licencia Apache-2.0 estándar sin matices.
- La cuantización de las capas FFN del lenguaje introduce desviaciones respecto al BF16 original; la model card solo documenta la alineación sobre 6 entradas fijas, una muestra muy reducida.
- La evaluación de alineación se realizó con el frontend visual en cuda:0 y 99 capas en GPU; los resultados pueden diferir con otros ajustes de offload.
- No se documentan sesgos conocidos, tasas de alucinación (no aplica a un encoder) ni límites exactos de longitud de contexto en la información disponible.
- El despliegue requiere compilar código C++ y descargar una revisión fijada de llama.cpp durante la configuración de CMake, lo que añade complejidad frente a un despliegue puramente Python.
- El procesamiento de vídeo depende de decord o FFmpeg según el runner, lo que puede introducir diferencias de preprocesado entre entornos.

## Enlaces

- [Hugging Face: tencent/WeMM-Embedding-9B-GGUF](https://huggingface.co/tencent/WeMM-Embedding-9B-GGUF)
- [Modelo base BF16: tencent/WeMM-Embedding-9B](https://huggingface.co/tencent/WeMM-Embedding-9B)
- [Revisión BF16 de origen](https://huggingface.co/tencent/WeMM-Embedding-9B/tree/00c52839de57a6d4fd5b78cf5522ccf0ac8ea482)
- [Colección WeMM-Embedding en Hugging Face](https://huggingface.co/collections/tencent/wemm-embedding)
- [Informe técnico (arXiv:2608.24053)](https://arxiv.org/abs/2608.24053)
- [Repositorio GitHub: Tencent/WeMM-Embedding](https://github.com/Tencent/WeMM-Embedding)
- [Descarga de FFmpeg](https://ffmpeg.org/download.html)

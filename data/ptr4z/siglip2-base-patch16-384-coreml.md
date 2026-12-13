# ptr4z/siglip2-base-patch16-384-coreml

## Resumen

SigLIP 2 base patch16-384 en formato CoreML es una conversión del modelo de embeddings visión-lenguaje `google/siglip2-base-patch16-384` realizada por el usuario ptr4z. El paquete incluye dos submodelos `.mlpackage` independientes: uno de visión que acepta imágenes RGB de 384×384 y otro de texto que acepta secuencias de tokens de hasta 64 posiciones. Ambos producen embeddings L2-normalizados de 768 dimensiones, lo que permite calcular similitud coseno entre texto e imagen directamente.

La relevancia de esta conversión reside en que traslada el modelo original de PyTorch a CoreML en FP16, habilitando inferencia en el Neural Engine (ANE) de los chips Apple Silicon sin depender de frameworks de servidor. Esto permite búsqueda cross-modal texto-imagen e imagen-imagen completamente en dispositivo, con las ventajas de privacidad y latencia que ello implica.

El repositorio ocupa 0,8 GB y se distribuye bajo licencia Apache 2.0, heredada del modelo base de Google. No se han publicado datos de rendimiento, benchmarks ni información sobre el proceso de conversión más allá de las cifras de paridad coseno frente a PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision transformer con encoder de texto emparejado, similar a CLIP) |
| Parametros totales | no disponible (modelo base "base", tamano exacto no publicado en la informacion disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens de texto (fijado en el submodelo `text.mlpackage`) |
| Tipos de cuantizacion | FP16 (CoreML); el modelo base admite otras cuantizaciones no incluidas aqui |
| Idiomas soportados | multilingue (tokenizer Gemma multilingue); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | CoreML `.mlpackage` (vision.mlpackage, text.mlpackage) + tokenizer.json |
| Dimension del embedding | 768 (L2-normalizado) |
| Resolucion de entrada (vision) | 384×384 RGB |
| Paridad coseno vs PyTorch | 0.999990 (vision), 0.999993 (texto) |
| Tamano del repositorio | 0,8 GB |

## Arquitectura y entrenamiento

El modelo base `google/siglip2-base-patch16-384` es un modelo de visión-lenguaje de la familia SigLIP 2, que emplea una función de pérdida sigmoidea en lugar de softmax contrastivo para alinear pares imagen-texto. El nombre "patch16-384" indica parches de 16×16 píxeles sobre imágenes de 384×384. La conversión aquí publicada separa el modelo en dos grafos CoreML: un encoder de visión que transforma la imagen en un embedding de 768 dimensiones y un encoder de texto que transforma los `input_ids` en otro embedding de la misma dimensión.

No se dispone de información sobre el proceso de conversión (herramientas usadas, calibración, optimizaciones para ANE) más allá de que se trata de una conversión FP16 y de las métricas de paridad coseno reportadas. Tampoco se detallan los datos de entrenamiento del modelo original en la información proporcionada; se sabe que SigLIP 2 se entrena con pares imagen-texto a gran escala, pero el número de tokens, composición del dataset y uso de RLHF/DPO no están disponibles en esta ficha.

## Capacidades

- Generación de embeddings de imagen: entrada RGB 384×384, salida vectorial de 768 dimensiones L2-normalizada.
- Generación de embeddings de texto: entrada `input_ids` de forma `[1, 64]` en int32, salida vectorial de 768 dimensiones L2-normalizada.
- Búsqueda cross-modal texto-a-imagen e imagen-a-imagen mediante similitud coseno.
- Clasificación zero-shot de imágenes usando prompts de texto (capacidad heredada del modelo base SigLIP 2).
- Tokenización multilingüe mediante el tokenizer Gemma incluido.
- Inferencia en dispositivo sobre Apple Silicon (ANE) a través de CoreML.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de embeddings, no generativo.
- No dispone de modo thinking, visión generativa, audio ni capacidades de agente.

## Casos de uso

- Búsqueda de fotos en la biblioteca local del usuario: indexar las imágenes del dispositivo con `vision.mlpackage` y consultarlas con embeddings de texto generados por `text.mlpackage`, todo sin salir del Mac o iPhone.
- Organización automática de archivos multimedia: generar embeddings de imágenes y agruparlas por similitud para etiquetado o deduplicación en aplicaciones de gestión documental.
- Moderación de contenido visual en cliente: comparar embeddings de imágenes subidas contra un conjunto de referencia de contenido no deseado antes de enviarlas a un servidor.
- Recomendación visual en apps de comercio: emparejar descripciones textuales de productos con imágenes del catálogo mediante similitud coseno en el propio dispositivo.
- Accesibilidad: permitir a usuarios describir verbalmente lo que buscan y localizar imágenes relevantes en una app de notas o galería sin conexión.
- Prototipado rápido en macOS/iOS: integrar búsqueda semántica de imágenes en apps Swift mediante CoreML, con latencia baja y sin dependencias de servidor.
- Filtrado previo en pipelines de datos: precomputar embeddings en el dispositivo para reducir el volumen de imágenes que se envían a un modelo mayor en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de paridad frente a la implementación PyTorch del modelo base:

| Metrica | Valor |
|---|---|
| Paridad coseno vision vs PyTorch | 0.999990 |
| Paridad coseno texto vs PyTorch | 0.999993 |

No hay datos de latencia, throughput, MMLU, ImageNet zero-shot ni recuperación multimodal en la información proporcionada.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en el Neural Engine y en memoria unificada de Apple Silicon. El repositorio pesa 0,8 GB en FP16.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con soporte de CoreML y ANE. No está pensado para GPU NVIDIA.
- Cabe en cualquier Mac o dispositivo Apple Silicon con al menos ~1 GB de memoria libre para cargar ambos `.mlpackage`.
- Opciones de despliegue: CoreML directamente (Swift, Python con `coremltools`), integración en apps iOS/macOS. No es compatible con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Embedding | Licencia | Formato |
|---|---|---|---|---|---|
| ptr4z/siglip2-base-patch16-384-coreml | no disponible | 64 tokens | 768 | Apache 2.0 | CoreML |
| google/siglip2-base-patch16-384 | no disponible | no disponible | 768 | Apache 2.0 | safetensors (PyTorch) |
| CLIP ViT-B/32 (OpenAI) | ~151 M | 77 tokens | 512 | MIT | PyTorch |
| SigLIP base patch16-384 (original) | ~375 M (estimado, no confirmado) | no disponible | 768 | Apache 2.0 | PyTorch |

La comparativa con CLIP y con el SigLIP original es aproximada: los datos de parámetros del modelo base no están confirmados en la información disponible. La diferencia clave de esta conversión es el formato CoreML y la orientación a inferencia en dispositivo en Apple Silicon, frente a las alternativas en PyTorch.

## Limitaciones y advertencias

- Modelo de embeddings, no generativo: no produce texto ni respuestas; solo vectores.
- Ventana de texto muy corta (64 tokens), lo que limita consultas largas o descripciones extensas.
- Resolución de imagen fija a 384×384; imágenes de otra relación de aspecto deben redimensionarse, lo que puede afectar a la calidad del embedding.
- No se han publicado evaluaciones de sesgo ni de robustez para esta conversión concreta.
- Riesgo de falsos positivos en búsqueda por similitud coseno si los umbrales no se calibran; la model card menciona un `manifest.json` con política de calibración de score por defecto, pero no se detalla.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Google y de cualquier dataset de referencia usado en la aplicación.
- Sin métricas de latencia ni throughput publicadas; el rendimiento real dependerá del chip y de la versión de CoreML.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ptr4z/siglip2-base-patch16-384-coreml
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-384
- Documentación CoreML: https://developer.apple.com/documentation/coreml
- coremltools: https://github.com/apple/coremltools

# ohanami-app/siglip2-so400m-patch16-384-onnx

## Resumen

SigLIP 2 So400m/16 a 384 px es un codificador vision-lenguaje desarrollado originalmente por Google (equipo big_vision) y publicado en 2025 junto al artículo *SigLIP 2: Multilingual Vision-Language Encoders with Improved Semantic Understanding, Localization, and Dense Features*. Este repositorio concreto, mantenido por `ohanami-app`, no reentrena ni modifica los pesos: se limita a exportar los checkpoints de `timm/ViT-SO400M-16-SigLIP2-384` a formato ONNX en dos grafos independientes (codificador de imagen y codificador de texto), manteniendo los tensores en float32.

El modelo resuelve el problema de obtener embeddings conjuntos imagen-texto de alta calidad para búsqueda semántica, clasificación zero-shot y recuperación multimodal. Su relevancia actual radica en que combina un ViT de 428 M de parámetros con un codificador de texto multilingüe de 708 M, ofreciendo similitud coseno directa entre modalidades mediante producto escalar de embeddings L2-normalizados de 1152 dimensiones.

Esta conversión está pensada para la aplicación de escritorio Ohanami (búsqueda local de capturas de pantalla), pero los ficheros ONNX son reutilizables en cualquier pipeline que use ONNX Runtime. El tamaño total del repositorio es de 4,6 GB y la licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) de dos torres: codificador de imagen + codificador de texto, con proyección a espacio compartido |
| Parametros totales | 428.256.704 (imagen) + 707.782.898 (texto y proyección de texto) = 1.136.039.602 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens de texto (truncado y padding fijo); imagen 384 x 384 px, patch 16 |
| Tipos de cuantizacion | no disponible (los pesos exportados son float32; no se publican variantes cuantizadas) |
| Idiomas soportados | multilingüe (etiqueta `multilingual`; lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 19, IR version 9); tokenizer en JSON (BPE) |
| Dimension del embedding | 1152 (L2-normalizado en el grafo) |
| Tamano del repositorio | 4,6 GB |
| Entrada imagen | float32 `[1, 3, 384, 384]` |
| Entrada texto | int32 `[1, 64]` (ids de token, padding a 64) |
| Batch size | fijo a 1 |

## Arquitectura y entrenamiento

La arquitectura es un par de transformadores independientes que proyectan imagen y texto a un espacio latente común de 1152 dimensiones. El codificador visual es un ViT con patch size 16 sobre imágenes de 384 x 384 (24 x 24 parches por imagen) y 428 M de parámetros. El codificador de texto, con 708 M de parámetros incluyendo la proyección, procesa secuencias de hasta 64 tokens. La función de pérdida original es la *sigmoid loss* introducida en SigLIP (Zhai et al., 2023), que sustituye el softmax de contraste por una sigmoide por par, lo que permite entrenar con batches mayores y mejora la estabilidad.

Los pesos originales fueron entrenados por Google sobre el dataset WebLI. La versión So400m de SigLIP 2 incorpora mejoras en comprensión semántica, localización y características densas respecto a SigLIP 1, y añade capacidades multilingües en la torre de texto. Este repositorio no aporta entrenamiento adicional: la conversión a ONNX se realizó con PyTorch 2.6.0 (CPU) mediante el exportador TorchScript (`dynamo=False`), opset 19, y no aplica cuantización ni edición de pesos. La normalización L2 de la salida está embebida en el grafo, de modo que la similitud entre imagen y texto se calcula como producto escalar directo.

El preprocesado de imagen (redimensionado a 384 x 384 con `resize_mode: squash`, bicúbico, escalado a 0..1 y normalización con media 0,5 y desviación 0,5 por canal) **no** está incluido en el grafo y debe implementarlo el consumidor. El texto se limpia con `canonicalize` de open_clip (minúsculas, eliminación de puntuación, colapso de espacios), se tokeniza con el BPE incluido, se añade `<eos>`, se trunca a 64 tokens y se rellena con `<pad>`.

## Capacidades

- Generación de embeddings de imagen de 1152 dimensiones L2-normalizados, listos para búsqueda por similitud coseno.
- Generación de embeddings de texto de 1152 dimensiones en el mismo espacio latente.
- Búsqueda imagen-texto y texto-imagen (recuperación multimodal).
- Clasificación zero-shot de imágenes mediante prompts de texto.
- Comprensión semántica multilingüe en la torre de texto (etiqueta `multilingual` del modelo base).
- Capacidades de localización y características densas heredadas de SigLIP 2 (según el artículo original).
- No soporta tool calling ni function calling (es un modelo de embeddings, no generativo).
- No soporta razonamiento multi-paso ni modo thinking.
- No procesa audio ni vídeo.

## Casos de uso

- **Búsqueda local de capturas de pantalla**: indexar imágenes por su embedding y recuperarlas mediante consultas en lenguaje natural; es el caso para el que se creó esta conversión (app Ohanami). El modelo cabe en un portátil con GPU moderada y la inferencia por imagen es una sola pasada del ViT.
- **Motor de búsqueda visual en aplicaciones de escritorio**: integrar los dos grafos ONNX en una app nativa mediante ONNX Runtime con execution provider CUDA o CPU; el batch fijo a 1 simplifica el despliegue en entornos de un solo usuario.
- **Clasificación zero-shot de imágenes en pipelines de datos**: generar embeddings de texto para las etiquetas candidatas y asignar a cada imagen la clase con mayor similitud coseno, sin reentrenamiento.
- **Deduplicación y clustering de imágenes**: agrupar imágenes por similitud de embeddings para detectar duplicados o construir colecciones temáticas.
- **Filtrado de contenido y moderación asistida**: comparar embeddings de imágenes contra prompts de texto que describan categorías prohibidas, como señal previa a revisión humana.
- **Recuperación multimodal en bases de datos vectoriales**: usar los embeddings de 1152 dimensiones como vectores de índice en motores como FAISS, Qdrant o pgvector para búsqueda a escala.
- **Anotación automática de datasets de imagen**: generar descripciones candidatas por similitud con un vocabulario controlado, útil para preetiquetar corpus antes de revisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversión no incluye métricas propias; remite a la model card de `timm/ViT-SO400M-16-SigLIP2-384` y al artículo de SigLIP 2 para los resultados del modelo original.

## Requisitos de hardware

- **VRAM estimada para inferencia**: los pesos en float32 suman aproximadamente 4,5 GB (1,7 GB imagen + 2,8 GB texto); en la práctica se necesita algo más por activaciones y buffers de ONNX Runtime, en torno a 5-6 GB en GPU.
- **GPU recomendadas**: NVIDIA A100, H100 o L40S para despliegues de servidor; RTX 4090, RTX 4080 o RTX 3090 para estaciones de trabajo.
- **Consumer GPU**: cabe en GPUs de consumo con al menos 6-8 GB de VRAM (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 en adelante). En GPUs con 4 GB o menos habría que recurrir a CPU o a cuantización externa no publicada.
- **Opciones de despliegue**: ONNX Runtime (probado con la versión 1.31 sobre CUDA execution provider); también funciona en CPU con el execution provider por defecto. No se distribuyen pesos en GGUF, por lo que llama.cpp y Ollama no son aplicables directamente.
- **Latencia y throughput**: no disponible. El batch está fijo a 1, lo que limita el throughput en servidor; para indexación masiva conviene paralelizar por procesos o reexportar con batch dinámico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Embedding | Licencia | Formato |
|---|---|---|---|---|---|
| SigLIP 2 So400m/16 384 (este repo) | 1.136 M totales (428 M imagen + 708 M texto) | 64 tokens | 1152 | Apache 2.0 | ONNX float32 |
| SigLIP 2 So400m/16 384 (`timm`, original) | mismos pesos | 64 tokens | 1152 | Apache 2.0 | safetensors / PyTorch |
| Conversión ONNX de Immich | mismos pesos (imagen byte-idéntica según la model card) | 64 tokens | 1152 | Apache 2.0 (heredada) | ONNX |
| SigLIP 1 So400m/14 384 | ~877 M | 64 tokens | 1152 | Apache 2.0 | safetensors |

La comparación con SigLIP 1 se basa en la arquitectura pública del modelo original; los datos exactos de rendimiento comparado no están disponibles en la información proporcionada. La conversión de Immich se menciona en la propia model card como referencia y, según el autor, produce salidas idénticas en el codificador de imagen.

## Limitaciones y advertencias

- **Sesgos heredados**: al entrenarse sobre WebLI, el modelo arrastra los sesgos de ese corpus (representación desigual por género, etnia, geografía y cultura). La model card remite a la del modelo original para el detalle.
- **Riesgo de alucinación**: no aplica en el sentido generativo, pero la similitud coseno puede producir falsos positivos en búsqueda y clasificación cuando los textos son ambiguos o las imágenes son poco representativas.
- **Límite de contexto de texto**: 64 tokens con truncado fijo; consultas largas pierden información. El padding a 64 es obligatorio.
- **Preprocesado fuera del grafo**: el redimensionado y la normalización de imagen deben replicarse exactamente (`squash`, bicúbico, media 0,5, desviación 0,5) o los embeddings dejarán de ser comparables con los del modelo original.
- **Batch fijo a 1**: no apto para servir a gran escala sin reexportar; el throughput en servidor es limitado.
- **Idiomas**: la etiqueta `multilingual` está presente, pero no se publica una lista cerrada de idiomas soportados; conviene validar el rendimiento en el idioma objetivo antes de producción.
- **Licencia**: Apache 2.0 permite uso comercial, pero se debe conservar `LICENSE` y `NOTICE` con la atribución a Google y a los autores originales.
- **No es un release oficial**: esta conversión no está respaldada por los autores de SigLIP 2; para producción crítica conviene partir de los checkpoints oficiales de `timm` o big_vision.
- **Verificación de integridad**: los SHA-256 publicados en la model card deben comprobarse tras la descarga, ya que la app Ohanami los valida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ohanami-app/siglip2-so400m-patch16-384-onnx
- Modelo base en `timm`: https://huggingface.co/timm/ViT-SO400M-16-SigLIP2-384
- Repositorio de Ohanami (script de conversión): https://github.com/ohanami-app/Ohanami
- Artículo SigLIP 2 (2025): https://arxiv.org/abs/2502.14786
- Artículo SigLIP original (2023): https://arxiv.org/abs/2303.15343
- Código original big_vision: https://github.com/google-research/big_vision

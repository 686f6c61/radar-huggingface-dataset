# wluna2j/wemm-embedding-omni-0.9b-onnx

## Resumen

WeMM-Embedding-Omni-0.9B ONNX es una conversión no oficial del modelo de embeddings multimodales tencent/WeMM-Embedding-Omni-0.9B (revisión `027287f57de3d701f73361bfd35a141c997ebd81`), publicada por el usuario wluna2j en Hugging Face bajo licencia Apache 2.0. El modelo original, desarrollado por Tencent, resuelve la tarea de generación de representaciones vectoriales conjuntas para texto e imagen (feature-extraction multimodal), incorporando soporte de truncamiento Matryoshka para obtener embeddings de dimensión reducida sin reentrenar.

La conversión separa el modelo en dos grafos ONNX: `language.onnx` (838 MB) y `vision.onnx` (119 MB), ejecutables únicamente con ONNX Runtime, NumPy, Pillow y la librería `tokenizers`, sin dependencia de PyTorch ni de Transformers. La salida por defecto es un vector unitario de 1024 dimensiones, con tamaños Matryoshka de 64, 128, 256 y 512 dimensiones renormalizadas.

Su relevancia radica en permitir despliegues ligeros en CPU para búsqueda multimodal y recuperación de información imagen-texto, con una ventana de contexto y arquitectura heredadas del modelo base (las cuales no están detalladas en la información proporcionada).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decoder de 24 capas para texto, vision transformer con patch merger); no disponible el detalle completo del modelo base |
| Parametros totales | ~0.9B (según nombre del modelo base; recuento exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantización ONNX descrita en NOTICE (tipos exactos no disponibles); pesos en precisión reducida respecto al checkpoint PyTorch float32 |
| Idiomas soportados | No disponibles (la evaluación de fidelidad incluye textos en japonés, inglés y código) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`language.onnx`, `vision.onnx`); configuración y tokenizador en JSON |

## Arquitectura y entrenamiento

La conversión divide el modelo original en dos grafos independientes. `language.onnx` integra la incrustación de tokens, la inserción de características de imagen, 24 capas de decodificador y la normalización L2 del último token. `vision.onnx` contiene el vision transformer y el patch merger, cargado únicamente en la primera petición de imagen. Las tablas de interpolación posicional y rotatoria se calculan en el código host (`wemm_onnx.py`).

El modelo base emplea atención con embeddings rotatorios (los grafos reciben `vision_rotary_cos` y `vision_rotary_sin` de 64 dimensiones) y capacidad Matryoshka. La fidelidad medida frente al checkpoint PyTorch original en float32, con 20 textos (japonés, inglés y código) y 5 imágenes, alcanza una similitud coseno mínima de 0.9997 en textos y 0.9995 en imágenes, idéntica en todos los tamaños Matryoshka. No se dispone de información sobre datos de entrenamiento, número de tokens ni uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de embeddings de texto e imagen en un espacio vectorial común de 1024 dimensiones (unidad).
- Truncamiento Matryoshka a 64, 128, 256 o 512 dimensiones con renormalización.
- Recuperación multimodal imagen-texto (búsqueda, similitud, ranking).
- Ejecución sin PyTorch ni Transformers, solo con ONNX Runtime, NumPy, Pillow y `tokenizers`.
- Procesamiento de una secuencia por llamada; dimensión de batch dinámica (sin padding en el código de referencia).
- Capacidad multilingüe inferida de la evaluación (japonés, inglés, código), aunque no hay lista oficial de idiomas.
- Sin soporte de audio, vídeo ni tool calling/agentes en esta conversión.

## Casos de uso

- Búsqueda multimodal imagen-texto en aplicaciones web: indexar una galería de imágenes con `vision.onnx` y consultar con texto mediante `language.onnx`, ambos en el mismo espacio de 1024 dimensiones, para recuperar las imágenes más similares por similitud coseno.
- Motores de recuperación con presupuesto de almacenamiento limitado: usar los tamaños Matryoshka de 256 o 512 dimensiones para reducir el coste del índice vectorial (hasta 4 veces menos memoria que 1024) manteniendo la fidelidad medida (0.9995–0.9997 de similitud coseno frente al original).
- Despliegue en CPU sin dependencias pesadas: integrar los grafos ONNX en servicios backend con ONNX Runtime, evitando instalar PyTorch o Transformers, con latencias medidas de ~0.1 s por texto corto y ~3 s por imagen de ~1400 parches en una CPU portátil de 8 hilos.
- Moderación o clasificación de contenido multimodal: generar embeddings de publicaciones (texto + imagen opcional) y comparar contra vectores de referencia de categorías para detectar contenido similar.
- Sistemas de recomendación visual-textual: calcular el embedding de descripciones y de imágenes de producto y almacenar ambos para recomendaciones cross-modales por vecindad vectorial.
- Indexación de documentación técnica con búsqueda semántica en régimen de bajo coste: procesar chunks de código y texto para un índice local en CPU, aprovechando la evaluación en código y japonés/inglés.
- Deduplicación de imágenes y captions a escala: comparar embeddings para detectar pares casi duplicados imagen-texto sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica medida es la fidelidad frente al checkpoint original: similitud coseno mínima 0.9997 en textos y 0.9995 en imágenes, y tiempos aproximados en CPU portátil (8 hilos) de 0.1 s por texto corto y 3 s por imagen de ~1400 parches.

## Requisitos de hardware

- Tamaño en disco: repo de 1.0 GB (`language.onnx` 838 MB + `vision.onnx` 119 MB + tokenizador y configuración).
- VRAM estimada: no disponible de forma explícita; el modelo base tiene ~0.9B parámetros, por lo que en fp16 rondaría ~1.8 GB más activaciones y KV cache (estimación orientativa, no confirmada).
- Ejecución verificada en CPU: ~0.1 s por texto corto y ~3 s por imagen de ~1400 parches con 8 hilos.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPUs consumer como RTX 3060/4060/4090 con memoria suficiente, aunque no hay validación publicada.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), con el código de referencia `wemm_onnx.py`; no hay artefactos para vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles más allá de los tiempos por elemento medidos en CPU.

## Comparativa con modelos similares

No disponible. No se proporcionan datos de benchmarks ni modelos comparables; la única referencia es el checkpoint original `tencent/WeMM-Embedding-Omni-0.9B` (PyTorch, soporte de audio y vídeo, mayor tamaño) frente a esta conversión ONNX solo texto e imagen.

## Limitaciones y advertencias

- Conversión no oficial: no está publicada ni respaldada por Tencent; los autores originales no la validan.
- No incluye las torres de audio ni el Q-Former ni la ruta de vídeo del modelo original: solo entradas de texto e imagen.
- Una sola secuencia por llamada; el código de referencia no usa padding.
- Sin lista oficial de idiomas soportados; el rendimiento en otras lenguas distintas de japonés e inglés no está verificado.
- Sin métricas de sesgo, alucinación o calidad de recuperación publicadas fuera de la fidelidad frente al original.
- La cuantización aplicada puede introducir degradación no medida más allá de la fidelidad coseno indicada.
- Licencia Apache 2.0: el uso comercial está permitido, pero deben conservarse `LICENSE` y `NOTICE` con la atribución a Tencent, Qwen/Qwen3.5-0.8B y openai/whisper-small.
- Es un modelo de embeddings, no de generación: no admite tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Repositorio ONNX: https://huggingface.co/wluna2j/wemm-embedding-omni-0.9b-onnx
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B

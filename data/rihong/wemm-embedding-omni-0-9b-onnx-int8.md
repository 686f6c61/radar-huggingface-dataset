# Rihong/WeMM-Embedding-Omni-0.9B-ONNX-INT8

## Resumen

WeMM-Embedding-Omni-0.9B-ONNX-INT8 es una exportación no oficial a ONNX con cuantización INT8 mixta del modelo multimodal de embeddings tencent/WeMM-Embedding-Omni-0.9B, desarrollado por el WeChat Vision Team de Tencent. Esta variante, mantenida por el usuario Rihong, empaqueta en un único fichero `model.onnx` la rama de texto e imagen del modelo original, permitiendo generar embeddings L2-normalizados de 1024 dimensiones a partir de texto, imágenes o prompts conjuntos texto+imagen. No incluye las modalidades de audio ni vídeo presentes en el modelo original.

El modelo base emplea una arquitectura Qwen3.5 (según el tag `qwen3_5`) con atención lineal híbrida y un tower de visión, construido sobre Qwen/Qwen3.5-0.8B y openai/whisper-small. Esta exportación resulta relevante para despliegues en entornos con recursos limitados o sin soporte de PyTorch, como aplicaciones web mediante ONNX Runtime Web/WASM, ya que elimina la dependencia de Transformers y reduce el peso del repositorio a aproximadamente 0,9 GB.

La cuantización empleada es una receta mixta que preserva la calidad de los embeddings de imagen: solo las capas `gate_proj`/`up_proj` del MLP del lenguaje usan cuantización dinámica de activaciones, mientras que el resto de capas lineales (tower de visión, `down_proj`, mixers de atención lineal y atención completa) usan INT8 solo en pesos. Esta decisión evita el grave deterioro que sufre una cuantización dinámica INT8 completa, que reduce el top-1 de recuperación imagen-texto de 0,94 a 0,27.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5) con atención lineal híbrida y tower de visión |
| Parametros totales | 0,9B (modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 8192 tokens (`max_sequence_length`) |
| Tipos de cuantizacion | INT8 mixto: pesos INT8 en todas las capas lineales; activaciones dinámicas INT8 solo en `gate_proj`/`up_proj` del MLP del lenguaje |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 18, pesos embebidos en `model.onnx`, ~867 MB) |

## Arquitectura y entrenamiento

El modelo base WeMM-Embedding-Omni-0.9B es un encoder multimodal que combina un backbone de lenguaje Qwen3.5-0.8B con un tower de visión, y genera un embedding unificado de 1024 dimensiones L2-normalizado a partir del último token válido, que debe ser el token especial `` (id 248077). La exportación ONNX mantiene atención lineal implementada como un `Loop` recurrente en float32 de ONNX, lo que la hace portable pero no optimizada para throughput. El grafo acepta batch y longitud de secuencia dinámicos, con hasta 16 imágenes y 4096 parches de visión por prompt.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el modelo original dentro de la información proporcionada. La exportación incluye un `export_manifest.json` con el contrato del grafo (firma de entradas, ajustes de visión, cuantización y estado de validación). La interpolación de posiciones de visión y los cos/sin rotatorios se generan en el host, no en el grafo, y sus parámetros están documentados en `vision_settings` del manifiesto.

## Capacidades

- Generación de embeddings de texto: codifica prompts textuales en vectores de 1024 dimensiones L2-normalizados.
- Generación de embeddings de imagen: procesa imágenes mediante extracción de parches (resize, normalización, patchify) y el tower de visión.
- Embeddings conjuntos texto+imagen: admite prompts que combinan ambas modalidades en una sola representación.
- Recuperación multimodal: soporta búsqueda imagen-a-texto y texto-a-imagen (i2t / t2i).
- Procesamiento por lotes: batch y longitud de secuencia dinámicos en el grafo.
- Capacidades multilingües: no disponible en la información proporcionada.
- No soporta audio ni vídeo: esas modalidades no forman parte de este grafo.
- No soporta tool calling ni razonamiento agéntico: es un modelo de embeddings, no generativo.

## Casos de uso

- Búsqueda semántica de imágenes: indexar un catálogo de fotos con embeddings de 1024 dimensiones y recuperar por consulta textual, aprovechando el top-1 de 0,94 medido en recuperación imagen-a-texto.
- Moderación de contenido visual: comparar embeddings de imágenes entrantes contra un conjunto de referencia de contenido prohibido mediante similitud coseno, desplegable en CPU con ONNX Runtime.
- Recomendación multimodal: combinar embeddings de texto e imagen de productos para calcular similitud y generar recomendaciones en un e-commerce.
- Clasificación zero-shot de imágenes: generar embeddings de descripciones de categorías y asignar cada imagen a la clase más cercana sin entrenamiento adicional.
- Búsqueda en aplicaciones web offline: al ser un bundle ONNX de ~867 MB ejecutable con ONNX Runtime Web/WASM, permite búsqueda semántica de imágenes directamente en el navegador sin backend.
- Deduplicación de imágenes: detectar imágenes duplicadas o casi duplicadas comparando embeddings con similitud coseno, con un coste de memoria reducido gracias a la cuantización INT8.
- Enriquecimiento de bases de datos documentales: generar embeddings de figuras e imágenes embebidas en documentos para búsqueda cruzada texto-imagen.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de fidelidad de la cuantización frente a la exportación FP32 ONNX, medidas sobre 48 fotos, 48 pies de foto y 16 textos adicionales:

| Grafo | Coseno imagen vs FP32 (medio / mínimo) | Coseno texto vs FP32 (medio / mínimo) | Top-1 imagen-texto (i2t / t2i) |
|---|---|---|---|
| FP32 | 1 / 1 | 1 / 1 | 0,94 / 0,92 |
| Este grafo (INT8 mixto) | 0,999 / 0,998 | 0,999 / 0,997 | 0,94 / 0,92 |
| INT8 dinámico en todas las capas | 0,61 / 0,44 | 0,97 / 0,93 | 0,27 / 0,50 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el fichero `model.onnx` ocupa ~867 MB, por lo que cabe en GPUs con 2 GB o más, aunque las capas weight-only se descomprimen a float al cargar la sesión, elevando el consumo de memoria.
- GPU recomendadas: no se especifican; el proveedor de ejecución de referencia es CPU (CPU execution provider).
- Cabe en GPU de consumo: sí, dado el tamaño de ~0,9 GB del repositorio; cualquier GPU con al menos 2-4 GB de memoria libre debería poder cargarlo.
- Opciones de despliegue: ONNX Runtime (CPU o WASM), ONNX Runtime Web para navegador. No soporta `AutoModel.from_pretrained` ni Transformers.js como cargador automático.
- Latencia y throughput: la cuantización weight-only incrementa la latencia aproximadamente un 40 % por forward pass en ONNX Runtime Web/WASM respecto a un grafo INT8 dinámico completo; no se publican cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Formato |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-0.9B-ONNX-INT8 (este) | 0,9B | 8192 | Texto + imagen | Apache 2.0 | ONNX INT8 |
| tencent/WeMM-Embedding-Omni-0.9B (original) | 0,9B | no disponible | Texto + imagen + audio + vídeo | Apache 2.0 | PyTorch (safetensors) |
| Alternativas de embeddings imagen-texto de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento de modelos comparables de la misma categoría para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Exportación no oficial: no está afiliada, respaldada ni publicada por Tencent; el mantenimiento corre a cargo de un tercero.
- Estado de validación pendiente: `export_manifest.json` reporta `validation_status: requires_revalidation`, con revalidación contra la fuente PyTorch pendiente.
- Solo texto e imagen: audio y vídeo no están incluidos en este grafo.
- Padding solo por la derecha: las secuencias no pueden estar vacías y el último token válido debe ser ``.
- Prompts solo de texto requieren una imagen ficticia: un bloque de merge 2x2 con `pixel_values` a cero e `image_token_indices` a -1.
- `position_ids` siempre con 3 ejes, incluso en prompts solo de texto.
- Geometría de visión en el host: la interpolación de posiciones y los cos/sin rotatorios deben generarse fuera del grafo; un error en estos cálculos degrada los embeddings de imagen.
- Rendimiento: la atención lineal exportada como `Loop` recurrente no está optimizada para throughput; el proveedor de referencia es CPU.
- Mayor latencia y memoria que un INT8 dinámico completo: las capas weight-only se descomprimen a float al cargar la sesión (aproximadamente +40 % de latencia por forward pass en WASM).
- Sin cargador automático: requiere ONNX Runtime directamente, sin soporte de `AutoModel` ni Transformers.js.
- Riesgo de sesgos y alucinaciones: no se documentan sesgos específicos en la información disponible; al ser un modelo de embeddings, no genera texto, pero los vectores pueden reflejar sesgos del dataset de entrenamiento original.
- Uso comercial: permitido bajo Apache 2.0, con la obligación de mantener los avisos de atribución de Tencent, Alibaba Cloud (Qwen3.5-0.8B) y OpenAI (whisper-small).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Rihong/WeMM-Embedding-Omni-0.9B-ONNX-INT8
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B
- Repositorio GitHub del proyecto: https://github.com/Tencent/WeMM-Embedding
- Informe técnico: https://arxiv.org/abs/2612.15097
- Referencia adicional citada en los tags: https://arxiv.org/abs/2608.24053

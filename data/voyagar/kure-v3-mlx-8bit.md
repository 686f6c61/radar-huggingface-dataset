# voyagar/KURE-v3-mlx-8bit

## Resumen

KURE-v3-mlx-8bit es una conversión cuantizada del modelo de embeddings `nlpai-lab/KURE-v3`, publicada por el usuario voyagar. Se trata de un modelo de recuperación de información (retrieval) y similitud semántica de 1.140 millones de parámetros, derivado a su vez de `nvidia/Nemotron-3-Embed-1B-BF16` y construido sobre la arquitectura `Ministral3Model`. El objetivo de esta versión es permitir la inferencia local en hardware Apple Silicon mediante el framework MLX, reduciendo el peso de los pesos de 2.176 MB en BF16 a 1.156 MB en 8 bits.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo ni de un lanzamiento del autor original, sino de una conversión de cuantización con propósitos de despliegue en dispositivo. La model card documenta con precisión el proceso de conversión (cuantización afín de 8 bits con `group_size=64` sobre 113 matrices 2D, manteniendo los pesos RMSNorm en BF16) y verifica la fidelidad frente a la referencia BF16 con una similitud coseno de al menos 0,9998 en muestras de recuperación en coreano.

El modelo está especializado en coreano e inglés, soporta pooling medio con normalización L2 y dimensiones Matryoshka (2048, 1024, 512 y 256). Su licencia es Apache-2.0, aunque hereda avisos adicionales de OpenMDW-1.1 procedentes del modelo base de NVIDIA. No se han publicado resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Ministral3Model, base Nemotron-3-Embed-1B) |
| Parametros totales | 1.140.918.272 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine 8-bit (`group_size=64`, `bits=8`); pesos RMSNorm en BF16 |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache-2.0 (con avisos OpenMDW-1.1 heredados) |
| Formato de pesos | safetensors (MLX) |
| Dimension de embedding | 2048 (Matryoshka: 2048, 1024, 512, 256) |
| Pooling | Mean pooling sobre tokens no-pad (`pad_token_id=11`) con normalizacion L2 |
| Prefijos de tarea | `"query: "` para consultas, `"passage: "` para documentos |
| Tamano de pesos | 1.156 MB (frente a 2.176 MB en BF16) |
| Capas | 16 |
| Matrices cuantizadas | 113 matrices 2D (`embed_tokens` + 16 capas x 7 proyecciones) |
| Libreria | sentence-transformers |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer denso `Ministral3Model` de 1.1B parámetros, heredado de `nvidia/Nemotron-3-Embed-1B-BF16`. El modelo original `nlpai-lab/KURE-v3` se orienta a embeddings de recuperación, con pooling medio sobre tokens no-pad y normalización L2, y admite dimensiones Matryoshka que permiten truncar el vector de 2048 a 1024, 512 o 256 dimensiones reaplicando la normalización L2. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La conversión realizada por voyagar aplica cuantización afín de 8 bits de MLX con `group_size=64` y `bits=8` sobre las 113 matrices 2D del modelo, manteniendo los pesos 1D de RMSNorm en BF16. La verificación documentada reporta una similitud coseno de al menos 0,9998 frente a la referencia BF16 en muestras de recuperación en coreano, tanto en 2048 como en 1024 dimensiones (Matryoshka). No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación de información (feature-extraction).
- Recuperación densa (dense retrieval) con prefijos de tarea diferenciados para consultas y pasajes.
- Soporte de dimensiones Matryoshka: truncado a 2048, 1024, 512 o 256 dimensiones con renormalización L2.
- Capacidades multilingües limitadas a coreano e inglés.
- Inferencia local en Apple Silicon mediante MLX (por ejemplo, `tractus-mlx` de Tractus).
- No dispone de tool calling, function calling, razonamiento multi-paso ni modo thinking.
- No dispone de capacidades de visión, audio ni generación de texto libre.

## Casos de uso

- Búsqueda semántica local en coreano e inglés: el modelo genera embeddings normalizados con prefijos `query:` y `passage:` para indexar y recuperar documentos en aplicaciones de escritorio sobre Apple Silicon, aprovechando la cuantización de 8 bits para reducir el uso de memoria.
- Motor de recuperación en asistentes RAG on-device: se puede integrar como codificador de recuperación en pipelines RAG que se ejecuten íntegramente en un Mac, sin depender de APIs externas, gracias a su formato MLX y su tamaño de 1,2 GB.
- Deduplicación y agrupación de documentos: la similitud coseno entre embeddings permite detectar duplicados o agrupar textos similares en corpus coreanos o ingleses.
- Búsqueda en bases de conocimiento internas: con dimensiones Matryoshka de 256 o 512 se pueden construir índices vectoriales compactos que reducen el coste de almacenamiento y aceleran la búsqueda aproximada.
- Clasificación y filtrado semántico: los embeddings sirven como características para clasificadores ligeros de intención o tema en aplicaciones de atención al cliente en coreano.
- Evaluación de calidad de recuperación: al conservar una similitud coseno de al menos 0,9998 frente al modelo BF16, puede usarse como sustituto ligero en pruebas de regresión de pipelines de retrieval sin necesidad de GPU dedicada.
- Prototipado en portátiles Apple: investigadores que necesiten experimentar con embeddings de 1.1B parámetros pueden hacerlo en un Mac sin infraestructura de servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica documentada es la verificación de fidelidad de la cuantización: similitud coseno de al menos 0,9998 frente a la referencia BF16 en muestras de recuperación en coreano, tanto en 2048 como en 1024 dimensiones.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 1,2 GB para los pesos cuantizados a 8 bits, más overhead de activaciones y del runtime MLX.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4), dado que el formato es MLX y no es compatible directamente con CUDA.
- GPU dedicadas (A100, H100, RTX 4090): no aplicable sin reconversión, ya que los pesos están en formato MLX.
- Cabe en cualquier Mac con memoria unificada de 8 GB o superior; el modelo completo en BF16 requeriría unos 2,2 GB.
- Opciones de despliegue: MLX y `tractus-mlx` (Tractus); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| voyagar/KURE-v3-mlx-8bit | 1.1B | no disponible | ko, en | Apache-2.0 | safetensors (MLX 8-bit) |
| nlpai-lab/KURE-v3 | 1.1B | no disponible | ko, en | Apache-2.0 | safetensors (BF16) |
| nvidia/Nemotron-3-Embed-1B-BF16 | 1.1B | no disponible | no disponible | OpenMDW-1.1 | safetensors (BF16) |

La comparativa se limita a las variantes del mismo linaje, ya que no se dispone de datos de rendimiento ni de especificaciones de contexto para contrastar con modelos de embeddings de otros autores. El modelo base `nlpai-lab/KURE-v3` ofrece la misma funcionalidad en BF16 con el doble de tamaño de pesos, mientras que `nvidia/Nemotron-3-Embed-1B-BF16` es el origen arquitectónico y difiere en licencia.

## Limitaciones y advertencias

- Solo soporta coreano e inglés; el rendimiento en castellano u otros idiomas no está documentado y previsiblemente será deficiente.
- Es un modelo de embeddings, no un modelo generativo: no produce texto, no razona de forma multi-paso y no soporta tool calling.
- No se han publicado benchmarks de recuperación (por ejemplo, MTEB, Ko-StrategyQA o MIRACL) en la información disponible, por lo que el rendimiento absoluto es desconocido.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de recuperaciones irrelevantes en dominios fuera de distribución.
- La licencia Apache-2.0 del modelo convertido convive con avisos OpenMDW-1.1 heredados de `nvidia/Nemotron-3-Embed-1B-BF16`; es necesario revisar `LICENSE-OpenMDW-1.1`, `NOTICE` y `THIRD_PARTY_NOTICES.md` antes de un uso comercial.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente utilizable en GPUs NVIDIA o en servidores x86 con CUDA.
- La cuantización a 8 bits introduce una degradación mínima pero no nula (similitud coseno de 0,9998 frente a BF16), que puede acumularse en pipelines de recuperación de múltiples etapas.
- El repositorio no registra descargas ni likes, y fue creado y actualizado el mismo día, lo que sugiere una validación comunitaria inexistente.
- No se documenta la longitud máxima de contexto del modelo base, lo que impide planificar el truncado de documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/voyagar/KURE-v3-mlx-8bit
- Modelo base: https://huggingface.co/nlpai-lab/KURE-v3
- Modelo de origen arquitectónico: https://huggingface.co/nvidia/Nemotron-3-Embed-1B-BF16
- Repositorio Tractus (runtime MLX): https://github.com/sjoon21/Tractus
- Framework MLX: no disponible en la información proporcionada

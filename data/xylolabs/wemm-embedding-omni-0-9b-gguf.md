# Xylolabs/WeMM-Embedding-Omni-0.9B-GGUF

## Resumen

WeMM-Embedding-Omni-0.9B-GGUF es una conversión a formato GGUF del modelo multimodal de embeddings WeMM-Embedding-Omni-0.9B, desarrollado originalmente por Tencent y cuantizado por Xylolabs. Se trata de un modelo de extracción de características (feature-extraction) que genera embeddings densos a partir de texto e imágenes, pensado para tareas de recuperación, búsqueda semántica y similitud vectorial. Su relevancia radica en que permite ejecutar un encoder multimodal de ~750 millones de parámetros en llama.cpp, con soporte de Matryoshka Representation Learning (MRL) para truncar los embeddings a 64, 128, 256, 512 o 1024 dimensiones sin reentrenar.

El modelo base emplea una arquitectura híbrida que combina atención estándar con capas Gated DeltaNet (un mecanismo de atención lineal con estado recurrente), según se deduce del proceso de conversión descrito. El checkpoint original tiene 752.145.216 parámetros y produce un vector por entrada tomando el estado oculto final de un token especial de embedding (ID 248077). La versión GGUF facilita su despliegue en entornos con recursos limitados mediante llama-server.

Esta ficha cubre la variante cuantizada publicada por Xylolabs, que incluye siete archivos de cuantización (desde Q2_K hasta Q8_0-XXL) más un proyector de visión F16. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención estándar y capas Gated DeltaNet (mapeado al conversor Qwen3.5 en llama.cpp) |
| Parametros totales | 752.145.216 (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 8192 tokens en el ejemplo de uso de llama-server (valor configurable; máximo nativo no disponible) |
| Tipos de cuantizacion | Q2_K, Q5_K_M, Q8_0, Q4_K_M-XL, Q6_K-XL, Q8_0-XL, Q8_0-XXL |
| Idiomas soportados | No disponible (la model card no especifica lista de idiomas; los benchmarks incluyen pasajes en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de visión en GGUF F16 |

## Arquitectura y entrenamiento

El modelo base es un encoder multimodal que combina capas de atención transformer convencional con capas Gated DeltaNet, un mecanismo de atención lineal con estado recurrente que reduce el coste computacional en secuencias largas. El proceso de conversión documentado indica que las proyecciones de entrada de atención y Gated DeltaNet se mantienen como tensores separados, y que no se declara ningún bloque MTP (multi-token prediction) porque el checkpoint no lo incluye. El pooling es de tipo LAST: el embedding se extrae del estado oculto final del token `` (ID 248077), que el GGUF añade a cada entrada.

No se dispone de información detallada sobre el dataset de entrenamiento (número de tokens, composición, uso de RLHF/DPO) en la información proporcionada. La model card del repositorio cuantizado se centra en la metodología de cuantización: se usó una importance matrix (imatrix) para Q6_K-XL, Q4_K_M-XL, Q5_K_M y Q2_K, y se aplicó una estrategia de cuantización selectiva en las variantes XL (mantener atención y Gated DeltaNet en BF16 para Q8_0-XL y Q8_0-XXL). El soporte MRL permite truncar el vector a 64, 128, 256, 512 o 1024 dimensiones, aplicando después normalización L2 en BF16 sobre el prefijo truncado.

## Capacidades

- Generación de embeddings de texto con pooling de tipo LAST sobre el token de embedding.
- Generación de embeddings de imagen mediante el proyector de visión F16 (mmproj), que es bit-idéntico al de Tencent.
- Soporte de Matryoshka Representation Learning: truncado del vector a 64, 128, 256, 512 o 1024 dimensiones con normalización L2 en BF16.
- Búsqueda y recuperación semántica mediante similitud coseno entre vectores de query y documento.
- Procesamiento de texto multilingüe (los benchmarks incluyen pasajes en coreano, aunque no se publica lista oficial de idiomas).
- Integración con llama.cpp mediante llama-server con `--embeddings --pooling last`.
- Cliente Python (`wemm_embed.py`) que reproduce el pooling original del checkpoint de forma bit-idéntica en 1024, 256 y 64 dimensiones.
- No soporta audio en esta conversión: la torre de audio de Tencent requiere su propio runtime.

## Casos de uso

- Búsqueda semántica en documentación técnica: indexar fragmentos de documentación como embeddings de 256 o 512 dimensiones y recuperar los más relevantes por similitud coseno ante una consulta en lenguaje natural. El soporte MRL permite reducir el almacenamiento a un cuarto del tamaño original con pérdida mínima de calidad (coseno medio de 0,99967 a 256 dimensiones en Q8_0).
- Recuperación aumentada por generación (RAG) en producción: usar el modelo como retriever en pipelines RAG, con despliegue en llama-server y contexto de hasta 8192 tokens para trocear documentos largos. La licencia Apache 2.0 elimina fricción legal en entornos comerciales.
- Búsqueda multimodal texto-imagen: gracias al proyector de visión, se pueden indexar imágenes y recuperarlas mediante consultas textuales (por ejemplo, "Which recording contains people talking?"), útil en gestores de activos digitales o catálogos de producto.
- Deduplicación y clustering de documentos: generar embeddings de grandes corpus y agrupar por similitud para detectar near-duplicates o organizar temáticamente contenido editorial.
- Moderación de contenido asistida: comparar embeddings de mensajes entrantes contra un conjunto de referencia de contenido problemático para priorizar revisiones humanas.
- Sistemas de recomendación basados en contenido: representar ítems (texto e imagen) en un espacio vectorial común y recomendar por proximidad semántica al perfil del usuario.
- Evaluación de calidad de cuantizaciones: el repositorio incluye `accuracy.csv` y `BENCHMARKS.md` con la metodología de comparación (coseno medio sobre 2.170 textos y SciFact nDCG@10/Recall@10), útil como referencia para quien quiera replicar el análisis con sus propios datos.

## Benchmarks y rendimiento

Los datos publicados comparan cada cuantización con el modelo BF16 original (coseno medio sobre 2.170 textos) y con SciFact (300 queries, 2.400 documentos, 1.024 dimensiones):

| Cuantizacion | Tamano (bytes) | Coseno 1024 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0-XXL | 1.112.937.728 | 0,99987 | 0,99989 | 0,99992 | 0,7727 | 0,9020 |
| Q8_0-XL | 1.030.362.368 | 0,99982 | 0,99985 | 0,99990 | 0,7710 | 0,9003 |
| Q6_K-XL | 904.843.328 | 0,99934 | 0,99947 | 0,99966 | 0,7670 | 0,8930 |
| Q4_K_M-XL | 848.072.768 | 0,99461 | 0,99579 | 0,99734 | 0,7706 | 0,9003 |
| Q8_0 | 811.574.528 | 0,99958 | 0,99967 | 0,99979 | 0,7694 | 0,8997 |
| Q5_K_M | 577.790.016 | 0,99622 | 0,99709 | 0,99822 | 0,7682 | 0,8936 |
| Q2_K | 422.118.464 | 0,88301 | 0,90772 | 0,94098 | 0,6887 | 0,8172 |

El proyector de visión (mmproj-F16, 204.986.624 bytes) es bit-idéntico al de Tencent. La model card indica que Q2_K (4,49 bits por peso) conserva el 90,9 %, 91,3 % y 86,4 % del Recall@10 del modelo BF16 en las tres anchuras. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo es un encoder de embeddings y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB para Q2_K, 0,6 GB para Q5_K_M, 0,8 GB para Q8_0, hasta 1,1 GB para Q8_0-XXL (tamaños de archivo; la VRAM real añade overhead del runtime y del contexto).
- Proyector de visión: ~0,2 GB adicionales en F16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre para las cuantizaciones pequeñas; A100/H100 no son necesarias dado el tamaño reducido, pero pueden acelerar el throughput en lotes grandes.
- Cabe en GPU de consumo: sí, en GTX 1650, RTX 3050, RTX 4060 y superiores; también en Apple Silicon y CPU.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de `--embeddings --pooling last -ngl 99 -c 8192`. No se documenta soporte para vLLM, TGI u Ollama en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimensiones | Licencia | Formato |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-0.9B-GGUF (Xylolabs) | 752 M | 8192 (configurable) | 64-1024 (MRL) | Apache 2.0 | GGUF |
| WeMM-Embedding-Omni-0.9B (Tencent, GGUF) | 752 M | No disponible | No disponible | Apache 2.0 | GGUF |
| WeMM-Embedding-Omni-0.9B (Tencent, original) | 752 M | No disponible | No disponible | Apache 2.0 | Safetensors/PyTorch |

La comparativa se limita al modelo original de Tencent, ya que no se dispone de información sobre otros modelos de embeddings multimodales de tamaño similar en la documentación proporcionada. La ventaja principal de la versión de Xylolabs es la mayor fidelidad al BF16 a igual tamaño de archivo: su Q8_0 (811 MB) es 0,71 veces el tamaño del Q4_K_M de Tencent y logra un coseno medio de 0,99958 frente a 0,99387.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no produce texto, razonamiento ni código; solo vectores.
- No se ha medido la precisión de las entradas de imagen para este tamaño de cuantización; el proyector es idéntico al de Tencent, pero el decoder cuantizado puede afectar ligeramente a los embeddings visuales.
- El audio no está cubierto: la torre de audio de Tencent requiere su propio runtime.
- La cuantización Q2_K degrada notablemente la calidad (coseno de 0,883 a 1024 dimensiones); solo recomendada para entornos con memoria muy limitada.
- El servidor de llama.cpp aplica su propia normalización en FP32 sobre las 1024 dimensiones e ignora la anchura MRL; para reproducir el pooling original hay que usar `wemm_embed.py` con `embd_normalize: -1`.
- No se publica lista oficial de idiomas soportados ni evaluación de sesgos; el rendimiento multilingüe fuera de los idiomas de entrenamiento es incierto.
- Riesgo de alucinación no aplica directamente (no genera texto), pero la recuperación puede devolver documentos semánticamente próximos pero factualmente irrelevantes.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar `NOTICE` para atribuciones del modelo base.
- No se documentan resultados en benchmarks estándar de retrieval (BEIR, MTEB) en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-0.9B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B
- GGUF de Tencent: https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B-GGUF
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: incluidos en el repositorio como `BENCHMARKS.md` y `accuracy.csv`
- Cliente de embeddings: `wemm_embed.py` en el repositorio

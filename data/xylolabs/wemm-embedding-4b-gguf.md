# Xylolabs/WeMM-Embedding-4B-GGUF

## Resumen

WeMM-Embedding-4B-GGUF es la conversión a formato GGUF del modelo multimodal de embeddings WeMM-Embedding-4B desarrollado por Tencent, publicada por Xylolabs. Se trata de un modelo de extracción de características (feature-extraction) que genera representaciones vectoriales densas tanto de texto como de imágenes, con un espacio de embedding compartido de 2.560 dimensiones y soporte de Matryoshka Representation Learning (MRL) que permite truncar el vector a 64, 128, 256, 512 o 1.024 dimensiones sin reentrenar.

El modelo cuenta con aproximadamente 4.205 millones de parámetros (4,2B) y combina atención con capas Gated DeltaNet, según se desprende de la provenance del conversor. Su interés principal reside en que ofrece embeddings multimodales de alta calidad ejecutables en llama.cpp, lo que permite desplegar búsqueda semántica y recuperación multimodal en hardware modesto sin depender de GPUs de datacenter.

La publicación de Xylolabs destaca por su trabajo de cuantización: su Q8_0 ocupa 0,85 veces el tamaño del mejor Q4_K_M público y mantiene una similitud coseno media de 0,99961 frente al modelo BF16, mientras que el Q4_K_M público baja a 0,99473. El repositorio incluye además el proyector de visión en F16, una matriz de importancia (imatrix), un cliente Python de referencia y benchmarks reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención y capas Gated DeltaNet; encoder multimodal texto-imagen |
| Parametros totales | 4.205.131.776 (4,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (configurado en el ejemplo de llama-server) |
| Tipos de cuantizacion | Q8_0-XL, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ3_M, Q2_K; proyector de visión en F16/F32 |
| Idiomas soportados | no disponible (los benchmarks incluyen pasajes en coreano e inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo base original en BF16/safetensors) |
| Dimension de embedding | 2.560, con truncamiento MRL a 64, 128, 256, 512 y 1.024 |
| Token de embedding | ID 248077 (``) |
| Pooling | LAST (último estado oculto del token de embedding) |
| Proyector de vision | mmproj-F16, 672.423.008 bytes |
| Tamano del repo | 24,5 GB |

## Arquitectura y entrenamiento

El modelo base es tencent/WeMM-Embedding-4B, un encoder multimodal que produce embeddings conjuntos de texto e imagen en un mismo espacio vectorial de 2.560 dimensiones. La arquitectura combina mecanismos de atención con capas Gated DeltaNet, una variante de atención lineal con estado recurrente que reduce el coste computacional en secuencias largas. El embedding final se obtiene del último estado oculto del token especial `` (ID 248077), que el GGUF añade a cada entrada, aplicando pooling de tipo LAST seguido de normalización L2 en BF16.

La conversión a GGUF se realizó con llama.cpp b13072 (`ad10e73c`) y una modificación local del conversor: se omite la cabeza de vocabulario (innecesaria para embeddings), se mantienen las proyecciones de entrada de atención y Gated DeltaNet como tensores separados, y se escriben en la cabecera el tipo de pooling LAST y el token de embedding. Las cuantizaciones, excepto Q8_0 y Q8_0-XL, se generaron con `llama-quantize` usando una matriz de importancia calculada sobre 2.600 párrafos de calibración. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de embeddings de texto de alta calidad con 2.560 dimensiones, normalizados en L2.
- Embeddings de imagen en el mismo espacio vectorial que el texto, gracias al proyector de visión F16.
- Búsqueda multimodal: consultas de texto contra documentos de imagen y viceversa (texto-a-imagen e imagen-a-texto).
- Soporte de Matryoshka Representation Learning: truncamiento del vector a 64, 128, 256, 512 o 1.024 dimensiones con renormalización, útil para indexación escalable.
- Ejecución en llama.cpp mediante `llama-server` con `--embeddings --pooling last`.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- Capacidad multilingüe parcial confirmada por el uso de pasajes en coreano e inglés en la evaluación, aunque no se publica la lista completa de idiomas.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso; su función es exclusivamente la extracción de características.

## Casos de uso

- Búsqueda semántica de documentación técnica: indexar manuales y artículos con embeddings de 256 o 512 dimensiones (MRL) para reducir el tamaño del índice, y consultar por similitud coseno con vectores de la misma anchura.
- Recuperación aumentada (RAG) multimodal: almacenar embeddings de texto e imágenes de una base de conocimiento y recuperar fragmentos relevantes para un LLM generativo, usando el mismo espacio vectorial para ambas modalidades.
- Búsqueda de imágenes por descripción textual: el modelo permite consultas como "grabación con gente hablando" (ejemplo de la model card) contra un catálogo de imágenes embebidas con el proyector F16.
- Deduplicación y agrupación de contenido: calcular embeddings de un corpus de artículos o capturas para detectar duplicados o agrupar por temática mediante clustering sobre los vectores normalizados.
- Moderación y clasificación de contenido visual: comparar embeddings de imágenes entrantes contra vectores de referencia de categorías prohibidas para un filtrado previo barato antes de un modelo más costoso.
- Sistemas de recomendación basados en contenido: representar ítems (texto descriptivo e imagen de producto) en un único espacio y recomendar por vecindad semántica.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ3_M (2,16 GB) y Q2_K (1,91 GB) permiten ejecutar el modelo en GPUs de consumo o incluso CPU, con una pérdida de calidad controlada y documentada.
- Evaluación de recuperación científica: los benchmarks SciFact incluidos muestran su uso en recuperación de evidencia biomédica con nDCG@10 en torno a 0,59–0,68 según la cuantización.

## Benchmarks y rendimiento

Los datos publicados por Xylolabs comparan cada cuantización con el modelo BF16 original (similitud coseno media sobre 2.170 textos) y con SciFact (300 consultas, 2.400 documentos, 2.560 dimensiones):

| Cuantizacion | Tamano (bytes) | Coseno 2560 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0-XL | 5.704.395.264 | 0,99981 | 0,99984 | 0,99986 | 0,5978 | 0,7700 |
| Q8_0 | 4.481.739.264 | 0,99961 | 0,99971 | 0,99977 | 0,5957 | 0,7717 |
| Q6_K | 3.463.541.984 | 0,99891 | 0,99923 | 0,99943 | 0,5837 | 0,7599 |
| Q5_K_M | 3.074.473.184 | 0,99741 | 0,99821 | 0,99874 | 0,5921 | 0,7606 |
| Q4_K_M | 2.976.937.184 | 0,99494 | 0,99637 | 0,99736 | 0,5973 | 0,7621 |
| IQ3_M | 2.162.672.864 | 0,96942 | 0,97826 | 0,98404 | 0,5886 | 0,7482 |
| Q2_K | 1.914.957.024 | 0,91058 | 0,93528 | 0,95317 | 0,6816 | 0,8521 |

Para imagen, Q8_0 con proyector F16 se comparó con BF16 sobre 300 imágenes de test de Flickr30k: coseno medio de 0,99744 (mínimo 0,98306), Recall@1 imagen-a-caption del 95,0 % (igual que BF16) y Recall@1 caption-a-imagen del 95,0 % (igual que BF16). Recall@5 del 99,0 % y 98,7 % respectivamente. No se han publicado resultados de MMLU, HumanEval ni GSM8K, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,7 GB para Q8_0-XL, 4,5 GB para Q8_0, 3,5 GB para Q6_K, 3,1 GB para Q5_K_M, 3,0 GB para Q4_K_M, 2,2 GB para IQ3_M y 1,9 GB para Q2_K, más unos 0,67 GB del proyector de visión F16 si se procesan imágenes.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para las cuantizaciones altas con visión; RTX 3060/4060, RTX 4090, A100 o H100 para despliegues de mayor throughput. Las cuantizaciones IQ3_M y Q2_K pueden caber en GPUs de 4 GB o ejecutarse en CPU.
- Cabe en GPU de consumo: sí, todas las cuantizaciones caben en tarjetas de 8 GB o más; Q4_K_M y Q5_K_M caben en 6 GB.
- Opciones de despliegue: llama.cpp (`llama-server` con `--embeddings --pooling last`), y por extensión Ollama u otros frontends basados en llama.cpp. No se documenta soporte para vLLM o TGI en la información disponible.
- Latencia y throughput: no disponible.
- Nota de configuración: es necesario definir `LLAMA_MEDIA_MARKER='<__media__>'` en el entorno del servidor para fijar el marcador de imagen; sin él, la build de llama.cpp elige un marcador aleatorio por petición y rechaza la imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embedding | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|---|
| WeMM-Embedding-4B-GGUF (Xylolabs) | 4,2B | 8.192 | 2.560 (MRL 64–1.024) | Sí (texto+imagen) | Apache 2.0 | GGUF |
| tencent/WeMM-Embedding-4B (original) | 4,2B | no disponible | 2.560 (MRL) | Sí | Apache 2.0 | safetensors/BF16 |
| GGUF públicos de WeMM-Embedding-4B | 4,2B | no disponible | 2.560 | Sí | Apache 2.0 | GGUF |

La model card compara exclusivamente con los GGUF públicos del mismo modelo base, indicando que cada archivo de Xylolabs supera al mejor GGUF público de nivel igual o inferior en tamaño. No se proporcionan comparaciones con otros modelos de embeddings multimodales (por ejemplo, CLIP, SigLIP o E5-V) en la información disponible.

## Limitaciones y advertencias

- El modelo no es generativo: no produce texto, código ni respuestas; solo vectores. No debe evaluarse con benchmarks generativos.
- Riesgo de alucinación no aplicable en sentido estricto, pero sí de recuperaciones irrelevantes si se mezclan anchos de dimensión entre consulta y documento (la model card exige usar la misma anchura para ambos).
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ3_M, Q2_K) degradan la similitud coseno de forma notable (0,91 en Q2_K a 2.560 dimensiones) y se reservan para entornos con memoria muy limitada; además, el Q2_K muestra un nDCG@10 de SciFact anómalamente alto (0,6816), lo que sugiere que la métrica no separa bien diferencias pequeñas con 300 consultas.
- La lista completa de idiomas soportados no está publicada; la evaluación solo confirma pasajes en inglés y coreano.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el archivo NOTICE con la atribución a Tencent y a Xylolabs.
- El uso con imágenes requiere el proyector F16 y la variable `LLAMA_MEDIA_MARKER`; una configuración incorrecta provoca rechazo de la imagen.
- El contexto máximo documentado en el ejemplo es de 8.192 tokens; no se especifica si el modelo soporta ventanas mayores.
- La fecha de creación del repositorio (2026-12-10) es posterior a la fecha actual de referencia habitual; conviene verificar la vigencia de los enlaces y artefactos antes de integrarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-4B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-4B
- Benchmarks detallados: https://huggingface.co/Xylolabs/WeMM-Embedding-4B-GGUF/blob/main/BENCHMARKS.md
- Cliente de referencia: https://huggingface.co/Xylolabs/WeMM-Embedding-4B-GGUF/blob/main/wemm_embed.py
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggml-org/llama.cpp

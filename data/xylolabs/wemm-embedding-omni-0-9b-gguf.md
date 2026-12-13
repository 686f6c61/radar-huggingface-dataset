# Xylolabs/WeMM-Embedding-Omni-0.9B-GGUF

## Resumen

WeMM-Embedding-Omni-0.9B-GGUF es la conversión a formato GGUF del modelo multimodal de embeddings `tencent/WeMM-Embedding-Omni-0.9B`, publicada por Xylolabs. El modelo original, desarrollado por Tencent, genera embeddings unificados para texto, imagen y audio dentro de un mismo espacio vectorial, lo que permite búsquedas y recuperación cruzada entre modalidades. Esta versión GGUF está pensada para ejecutarse en llama.cpp con un consumo de memoria muy inferior al checkpoint original en BF16.

La relevancia de esta publicación concreta no está en el modelo base, sino en el trabajo de cuantización: Xylolabs documenta con métricas reproducibles (similitud coseno frente al modelo BF16, nDCG@10 y Recall@10 sobre SciFact) que sus ficheros Q8_0, Q6_K y Q4_K_M conservan la calidad del original mejor que los GGUF públicos de referencia de igual o mayor tamaño. Además, el modelo soporta Matryoshka Representation Learning (MRL), con lo que un mismo vector puede truncarse a 64, 128, 256, 512 o 1.024 dimensiones sin reindexar.

El checkpoint real contiene 752.145.216 parámetros (aproximadamente 0,75B, pese al "0.9B" del nombre), se distribuye bajo licencia Apache 2.0 y el repositorio ocupa 5,9 GB incluyendo todas las variantes de cuantización, el proyector visual, la importance matrix y el cliente de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención y Gated DeltaNet (mapeada al convertidor Qwen3.5 en llama.cpp); encoder multimodal con torre de visión y torre de audio |
| Parametros totales | 752.145.216 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (valor usado en el ejemplo de despliegue con `-c 8192`) |
| Tipos de cuantizacion | Q8_0-XXL, Q8_0-XL, Q6_K-XL, Q4_K_M-XL, Q8_0, Q5_K_M, Q2_K; proyector en F16 |
| Idiomas soportados | no disponible en la informacion proporcionada (el conjunto de evaluación incluye pasajes en coreano, ingles y codigo) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un encoder multimodal de la familia WeMM que combina capas de atención estándar con capas Gated DeltaNet, una arquitectura de estado recurrente lineal que reduce el coste de cómputo en secuencias largas. En la conversión a GGUF, las proyecciones de entrada de atención y de Gated DeltaNet se mantienen como tensores separados, y el escalar `logit_scale` se descarta. El embedding de cada entrada se extrae como el estado oculto final de un token especial `` (ID 248077) que el GGUF añade a cada input, seguido de un pooling de tipo LAST y una normalización L2 en BF16 sobre las primeras N dimensiones (prefijo Matryoshka).

La conversión se realizó desde el commit `aa20360939990e711569a70294d68fe2ddef4094` del repositorio de Tencent con llama.cpp b13072, aplicando un cambio local al convertidor para mapear la arquitectura WeMM al convertidor de Qwen3.5. No se declara bloque MTP porque el checkpoint no lo contiene. Para las cuantizaciones Q6_K-XL, Q4_K_M-XL, Q5_K_M y Q2_K se usó una importance matrix (`imatrix.gguf`) generada a partir de 2.000 párrafos de calibración. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de embeddings de texto con pooling del último estado oculto y normalización L2.
- Embeddings multimodales: texto e imagen comparten espacio vectorial mediante el proyector visual `mmproj-F16`.
- Soporte de audio en el modelo base, aunque la torre de audio requiere un runtime propio y no está cubierta por esta conversión GGUF.
- Representaciones Matryoshka (MRL): truncado del vector a 64, 128, 256, 512 o 1.024 dimensiones conservando la métrica de similitud.
- Recuperación cross-modal (texto a imagen y viceversa) mediante similitud coseno.
- Compatible con `llama-server` en modo embeddings (`--embeddings --pooling last`).
- Cliente de referencia `wemm_embed.py` que reproduce el pooling original de forma bit-idéntica al checkpoint PyTorch.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Búsqueda semántica de documentos: indexar un corpus con vectores de 1.024 dimensiones y consultar por similitud coseno; el soporte MRL permite reindexar a 256 dimensiones para reducir el espacio en disco sin cambiar de modelo.
- Recuperación aumentada (RAG) en producción: desplegar `llama-server` con el GGUF Q8_0 y usar el endpoint de embeddings para alimentar un pipeline RAG, con la ventaja de que el fichero Q8_0 ocupa 811 MB frente al BF16 original.
- Búsqueda de imágenes por descripción textual: usar el proyector F16 junto con el modelo de lenguaje para generar embeddings de imagen y texto en el mismo espacio y recuperar fotos a partir de una consulta en lenguaje natural.
- Moderación y deduplicación de contenido: calcular embeddings de pasajes cortos y agrupar por similitud para detectar duplicados o contenido casi idéntico en corpus grandes.
- Sistemas de recomendación basados en contenido: representar ítems (texto descriptivo e imágenes de producto) como vectores y calcular vecinos más cercanos para sugerencias.
- Clasificación zero-shot por prototipos: comparar el embedding de un documento con embeddings de etiquetas textuales y asignar la clase más próxima, útil para triaje de tickets o etiquetado de catálogos.
- Evaluación de calidad de cuantización: usar los ficheros Q2_K y Q4_K_M-XL como referencia para medir la pérdida de recall en entornos con memoria limitada (Q2_K conserva el 90,9 % del Recall@10 del BF16 a 1.024 dimensiones).

## Benchmarks y rendimiento

Los datos publicados por Xylolabs comparan cada cuantización con el modelo BF16 original (similitud coseno media sobre 2.170 textos) y con SciFact (300 consultas, 2.400 documentos, nDCG@10 y Recall@10 a 1.024 dimensiones).

| Fichero | Tamano (bytes) | Coseno 1024 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0-XXL | 1.112.937.728 | 0,99987 | 0,99989 | 0,99992 | 0,7727 | 0,9020 |
| Q8_0-XL | 1.030.362.368 | 0,99982 | 0,99985 | 0,99990 | 0,7710 | 0,9003 |
| Q6_K-XL | 904.843.328 | 0,99934 | 0,99947 | 0,99966 | 0,7670 | 0,8930 |
| Q4_K_M-XL | 848.072.768 | 0,99461 | 0,99579 | 0,99734 | 0,7706 | 0,9003 |
| Q8_0 | 811.574.528 | 0,99958 | 0,99967 | 0,99979 | 0,7694 | 0,8997 |
| Q5_K_M | 577.790.016 | 0,99622 | 0,99709 | 0,99822 | 0,7682 | 0,8936 |
| Q2_K | 422.118.464 | 0,88301 | 0,90772 | 0,94098 | 0,6887 | 0,8172 |

El proyector `mmproj-F16` ocupa 204.986.624 bytes y es bit-idéntico al proyector F16 público. La model card indica que los ficheros Q8_0, Q6_K-XL y Q4_K_M-XL superan al mejor Q4_K_M público de igual o mayor tamaño, y que Q8_0-XL y Q6_K-XL superan también al mejor Q6_K público. No se han publicado resultados de benchmarks del modelo base frente a otros modelos de embeddings en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,4 GB (Q2_K) y 1,1 GB (Q8_0-XXL) para los pesos del modelo de lenguaje, más 0,2 GB del proyector visual si se procesan imágenes. El contexto de 8.192 tokens añade memoria para la caché KV.
- GPU recomendadas: cualquier GPU consumer con al menos 2-3 GB libres (GTX 1660, RTX 3060, RTX 4060) es suficiente para las cuantizaciones pequeñas. Para Q8_0-XXL con contexto largo, una RTX 4090 o A100/H100 ofrecen margen de sobra.
- Cabe en GPU consumer: sí, todas las variantes caben en GPUs con 4 GB o más, incluyendo portátiles.
- Opciones de despliegue: `llama-server` de llama.cpp con `--embeddings --pooling last -ngl 99`; el cliente `wemm_embed.py` aplica el pooling Matryoshka correcto. No se documenta soporte para vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles. El uso de Gated DeltaNet sugiere un coste de atención reducido en secuencias largas, pero no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato GGUF |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-0.9B (este) | 752 M | 8.192 | Texto, imagen, audio (runtime propio) | Apache 2.0 | Si |
| Qwen3-Embedding-0.6B | no disponible en la informacion | no disponible | Solo texto | Apache 2.0 | Si (comunidad) |
| BGE-M3 | no disponible en la informacion | no disponible | Solo texto | MIT | Si (comunidad) |
| SigLIP / CLIP (familia) | no disponible en la informacion | no disponible | Texto e imagen | Variable | Parcial |

La comparativa cuantitativa frente a estos modelos no está disponible en la información proporcionada. La model card solo compara las cuantizaciones de Xylolabs con otros GGUF públicos del mismo modelo base.

## Limitaciones y advertencias

- La model card advierte explícitamente de que las comprobaciones de calidad cubren solo texto; la precisión de las entradas de imagen no se midió para este tamaño, aunque usa los mismos tensores del proyector que el F16 público.
- El audio no está cubierto: la torre de audio necesita su propio runtime y no funciona con llama.cpp.
- El modelo no es generativo; no debe usarse para chat, razonamiento ni generación de código.
- La normalización propia de `llama-server` (`embd_normalize` 2) opera en FP32 sobre las 1.024 dimensiones e ignora el ancho Matryoshka, por lo que difiere ligeramente del pooling original. Es necesario usar `wemm_embed.py` o replicar su lógica para obtener resultados bit-idénticos.
- Q2_K queda por debajo de 4,5 bits por peso y solo mantiene entre el 86,4 % y el 91,3 % del Recall@10 del BF16 según el ancho; no es recomendable para producción sensible a recall.
- No se documentan sesgos conocidos, riesgos de alucinación ni limitaciones idiomáticas específicas en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el fichero `NOTICE` de atribución.
- El repositorio se creó y actualizó el 2026-12-10; la versión de llama.cpp usada para la conversión (b13072) puede requerir actualización para cargar correctamente la arquitectura WeMM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-0.9B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B
- Comparativa de cuantizaciones: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-0.9B-GGUF/blob/main/BENCHMARKS.md
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggml-org/llama.cpp

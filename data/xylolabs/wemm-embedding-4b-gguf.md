# Xylolabs/WeMM-Embedding-4B-GGUF

## Resumen

WeMM-Embedding-4B-GGUF es la conversión a formato GGUF del modelo de embeddings multimodales tencent/WeMM-Embedding-4B, publicada por Xylolabs para su uso con llama.cpp. El modelo original es un codificador de características (feature-extraction) de 4.205.131.776 parámetros que genera representaciones vectoriales conjuntas para texto e imagen, lo que permite tareas de búsqueda y recuperación cruzada entre modalidades (texto-a-imagen, imagen-a-texto, texto-a-texto).

La relevancia de esta ficha radica en que el autor ha empaquetado el modelo junto con el proyector multimodal `WeMM-Embedding-4B-mmproj-F16.gguf` (0,67 GB), un script de cliente (`wemm_embed.py`) y cuantizaciones calibradas con técnicas imatrix para Matryoshka Representation Learning (MRL), de modo que se pueden obtener embeddings truncados a 2560, 256 o 64 dimensiones sin reentrenar. La ventana de contexto configurada en el ejemplo es de 8192 tokens y la cuantización Q8_0 cabe en una GPU de 8 GB con 32K de contexto.

La licencia Apache-2.0 coincide con la del modelo base, lo que facilita el uso comercial industrial. El repositorio ocupa 24,5 GB y acumula 6357 descargas desde su creación el 10 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal para embeddings (modelo base tencent/WeMM-Embedding-4B); no se detalla en la información disponible |
| Parametros totales | 4.205.131.776 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens en la configuración de ejemplo; el autor menciona que Q8_0 soporta 32K de contexto en 8 GB de GPU |
| Tipos de cuantizacion | Q8_0-XL, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ3_M, Q2_K (imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF para llama.cpp, más `WeMM-Embedding-4B-mmproj-F16.gguf` (proyector multimodal en F16) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base tencent/WeMM-Embedding-4B ni sus datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO). Lo que sí se documenta es que se trata de un modelo multimodal de embeddings con salida en un estado final de embedding (token ID 248077) que el cliente `wemm_embed.py` extrae y normaliza en L2 usando BF16.

Una innovación técnica destacable es el soporte de Matryoshka Representation Learning (MRL): mediante "prefix pooling" en BF16 el cliente puede recortar el embedding a 2560, 256 o 64 dimensiones manteniendo la similitud coseno con la versión BF16 (0,99981 en Q8_0-XL a 2560 dims, 0,99986 a 64 dims). Además, las cuantizaciones se han calibrado con imatrix para preservar la precisión en tareas de recuperación, como evidencia la evaluación en SciFact (300 queries).

## Capacidades

- Generación de embeddings de texto para tareas de recuperación y similitud semántica.
- Embeddings de imagen de forma nativa mediante el proyector `mmproj-F16` (0,67 GB), soportando búsqueda texto-a-imagen e imagen-a-texto.
- Búsqueda multimodal y cross-modal: el cliente puede consultar con texto y recuperar imágenes, y viceversa.
- Truncado MRL del vector de embedding a 2560, 256 o 64 dimensiones sin pérdida apreciable de calidad, útil para reducir huella en bases vectoriales.
- Integración directa con llama.cpp vía `llama-server --embeddings --pooling last` y marcador `<__media__>` para entradas de imagen.
- Exportación a formato GGUF para despliegue en entornos locales, CPU/GPU o endpoints compatibles.
- Uso en pipelines de feature-extraction (pipeline_tag: feature-extraction).

## Casos de uso

- Búsqueda semántica multimodal en catálogos: indexar fichas de producto con texto e imagen (el modelo combina ambos tipos de entrada) y recuperar resultados por similitud coseno con embeddings de 256 dimensiones, reduciendo el almacenamiento vectorial frente a 2560 dims.
- Recuperación texto-a-imagen en archivos de vídeo o capturas: el ejemplo del autor muestra la consulta "Which recording contains people talking?" sobre imágenes, lo que encaja en sistemas de búsqueda sobre archivos multimedia.
- Verificación de afirmaciones científicas con SciFact: el modelo obtiene nDCG@10 de 0,5973 en Q4_K_M y 0,5978 en Q8_0-XL, adecuado para tareas de retrieval en dominios técnicos.
- Deduplicación y clustering de activos visuales: generar embeddings de imagen con el proyector F16 y agrupar por similitud (mean cosine 0,99744 frente a BF16 en 300 imágenes de Flickr30k, con Recall@1 del 95,0 % en I2C y C2I).
- Recomendadores híbridos texto-imagen: combinar la descripción y la imagen de un artista o artículo en un único vector para alimentar un sistema de recomendación multiformato.
- Servidores de embeddings locales en llama.cpp: desplegar `llama-server` en una GPU de 8 GB con contexto de 8192 tokens para servir embeddings a un microservicio de RAG sin depender de APIs externas.
- Prototipado de RAG multimodal: usar el script `wemm_embed.py` para generar embeddings de documentos y consultas durante pruebas de concepto antes de escalar a producción.

## Benchmarks y rendimiento

Los resultados publicados comparan las cuantizaciones frente a BF16 en similitud coseno media (2.170 textos y búsqueda SciFact con 300 consultas):

| Cuantizacion | Tamaño (bytes) | Cosine 2560 | Cosine 256 | Cosine 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0-XL | 5.704.395.264 | 0,99981 | 0,99984 | 0,99986 | 0,5978 | 0,7700 |
| Q8_0 | 4.481.739.264 | 0,99961 | 0,99971 | 0,99977 | 0,5957 | 0,7717 |
| Q6_K | 3.463.541.984 | 0,99891 | 0,99923 | 0,99943 | 0,5837 | 0,7599 |
| Q5_K_M | 3.074.473.184 | 0,99741 | 0,99821 | 0,99874 | 0,5921 | 0,7606 |
| Q4_K_M | 2.976.937.184 | 0,99494 | 0,99637 | 0,99736 | 0,5973 | 0,7621 |
| IQ3_M | 2.162.672.864 | 0,96942 | 0,97826 | 0,98404 | 0,5886 | 0,7482 |
| Q2_K | 1.914.957.024 | 0,91058 | 0,93528 | 0,95317 | 0,6816 | 0,8521 |

Además, en 300 imágenes de Flickr30k con Q8_0 y `mmproj-F16`, la similitud coseno media frente a BF16 es 0,99744, con Recall@1 del 95,0 % tanto en imagen-a-texto (I2C) como en texto-a-imagen (C2I).

## Requisitos de hardware

- VRAM estimada: Q8_0 (4,48 GB de archivo de pesos) cabe en una GPU de 8 GB con 32K de contexto según el autor; Q4_K_M (2,98 GB) y Q5_K_M (3,07 GB) caben en GPUs de 6-8 GB; IQ3_M (2,16 GB) y Q2_K (1,91 GB) permiten despliegues en GPUs de 4-6 GB.
- GPU recomendadas: una GPU de 8 GB (p. ej. RTX 4060/3070) es suficiente para Q8_0 con contexto de 8K-32K. Para Q8_0-XL se recomienda 8 GB o más, o bien 16 GB si se necesita contexto muy largo.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB con cuantizaciones hasta Q8_0; también puede ejecutarse en CPU vía llama.cpp si no hay GPU disponible.
- Opciones de despliegue: llama.cpp (`llama-server --embeddings --pooling last`), y cualquier endpoint compatible con la API de llama.cpp. No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado resultados de benchmarks comparativos frente a otros modelos de embeddings multimodales en la información proporcionada.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| WeMM-Embedding-4B-GGUF | 4,21 B | 8K (ejemplo); 32K en 8 GB | Apache-2.0 | GGUF | Multimodal texto+imagen, MRL |
| Modelos alternativos | no disponible | no disponible | no disponible | no disponible | Sin datos comparativos en la información |

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos demográficos, culturales o idiomaticos del modelo base.
- Riesgo de alucinacion: al ser un modelo de embeddings, no genera texto; el riesgo se reduce a errores de recuperación cuando los textos o imágenes son ambiguos o fuera del dominio de entrenamiento.
- El truncado MRL a 64 dimensiones degrada la precisión (coseno 0,953 en Q2_K) y puede afectar a tareas sensibles a matices semánticos; debe validarse en el dominio concreto.
- Las cuantizaciones por debajo de 4,5 bpw (IQ3_M, Q2_K) están pensadas para entornos con poca memoria; el autor advierte de que la precisión cae notablemente en Q2_K (coseno 0,91 a 2560 dims).
- La licencia Apache-2.0 permite uso comercial sin restricciones, pero el usuario debe mantener los ficheros LICENSE y NOTICE.
- La ventana de contexto en el ejemplo de arranque es 8192; el autor indica 32K en Q8_0 con 8 GB, pero no se han publicado mediciones independientes de degradación con contexto largo.
- El cliente `wemm_embed.py` requiere extraer el token de embedding con ID 248077 y normalizar en BF16; no usar ese flujo con otros scripts puede producir vectores inconsistentes.
- El repositorio no documenta los idiomas soportados, por lo que la cobertura lingüística multilingüe debe verificarse empíricamente.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Xylolabs/WeMM-Embedding-4B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-4B
- Guía de uso en Model Zoo: https://modelzoo.xylolabs.com/m/wemm-embedding-4b-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs referenciado en el logo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de benchmarks del autor: `BENCHMARKS.md` y `accuracy.csv` en el propio repositorio.

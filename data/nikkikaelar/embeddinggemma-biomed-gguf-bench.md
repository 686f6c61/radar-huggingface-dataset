# nikkikaelar/embeddinggemma-biomed-gguf-bench

## Resumen

`nikkikaelar/embeddinggemma-biomed-gguf-bench` es un conjunto de cuantizaciones GGUF, junto con sus proyecciones multimodales (`mmproj`), derivadas de `google/embeddinggemma-biomed`, un modelo de embeddings orientado al dominio biomédico y publicado por Google. El repositorio lo mantiene el usuario `nikkikaelar` (bajo la etiqueta ANTIMEME SYSTEMWORKS) y su propósito es doble: ofrecer versiones ligeras listas para `llama.cpp` y documentar un banco de pruebas reproducible sobre recuperación de literatura biomédica, verificación de afirmaciones y recuperación radiológica imagen-texto.

El modelo base tiene 271.002.648 parámetros y produce embeddings de hasta 768 dimensiones con truncamiento Matryoshka (768, 512, 256 y 128 dimensiones). El repositorio ocupa 1,9 GB e incluye seis cuantizaciones de texto K-quant (de `Q6_K` a `Q2_K`) y dos builds `mmproj` (`Q6_K` y `Q4_K_M`) para la torre de visión/audio, cuantizadas a partir de `ggml-org/embeddinggemma-biomed-GGUF` en BF16 con `llama.cpp b13578`.

Su relevancia práctica es que permite ejecutar un modelo de embeddings biomédico multimodal en hardware modesto: la build `Q6_K` ocupa 245,8 MB y mantiene una similitud coseno media de 0,998937 frente a BF16, mientras que el stack multimodal completo `Q4_K_M + Q4_K_M` cabe en 543,6 MB. La licencia es `health-ai-developer-foundations` de Google, con términos específicos para uso en salud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings derivado de EmbeddingGemma; arquitectura interna no detallada en la información proporcionada) |
| Parametros totales | 271.002.648 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Texto: `BF16`, `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`, `Q4_0`, `Q3_K_M`, `Q2_K`. Visión/audio (`mmproj`): `BF16`, `Q8_0`, `Q6_K`, `Q4_K_M` |
| Idiomas soportados | inglés y multilingüe |
| Licencia | `health-ai-developer-foundations` (licencia "other", términos en developers.google.com/health-ai-developer-foundations/terms) |
| Formato de pesos | GGUF (librería `llama.cpp`), más ficheros `mmproj` para la torre multimodal |
| Dimensiones de embedding | 768 por defecto, con truncamiento Matryoshka a 512, 256 y 128 |
| Tamaño del repositorio | 1,9 GB |
| Modelo base | `google/embeddinggemma-biomed` (cuantizado desde `ggml-org/embeddinggemma-biomed-GGUF`, rev `40155151d596`) |

## Arquitectura y entrenamiento

No se detalla en la información disponible la arquitectura interna del modelo base (número de capas, tipo de atención, composición del dataset de entrenamiento ni si hubo etapas de RLHF o DPO). Lo que sí se documenta es que se trata de un modelo de extracción de características (`feature-extraction`) con soporte multimodal: además de texto, incorpora una torre de visión/audio que se carga mediante ficheros `mmproj` separados, con un límite por defecto de 280 tokens por imagen (`--image-max-tokens`).

La innovación técnica más destacable del repositorio no está en el modelo en sí, sino en el proceso de cuantización y evaluación: las builds se generaron con `llama.cpp b13578` y se compararon sistemáticamente contra BF16 usando bootstraps emparejados de 2.000 remuestreos con intervalos de confianza al 95%. Se emplean los prefijos de tarea oficiales de Google (`task: search result | query:` para `mteb/nfcorpus`, `task: fact checking | query:` para `mteb/scifact`, y `title: {title} | text: {content}` para documentos), lo que es relevante porque el rendimiento de un modelo de embeddings depende críticamente de aplicar el prefijo correcto. El entrenamiento del modelo base no se describe en la información proporcionada.

## Capacidades

- Generación de embeddings de texto para recuperación de información y búsqueda semántica, con dimensiones configurables mediante truncamiento Matryoshka (768, 512, 256 y 128).
- Embeddings multimodales imagen-texto: la torre `mmproj` permite codificar imágenes (y audio, según las etiquetas del repositorio) en el mismo espacio que el texto, habilitando recuperación texto-a-imagen e imagen-a-texto.
- Especialización biomédica: evaluado en recuperación de literatura científica (`nfcorpus`), verificación de afirmaciones (`scifact`) y radiología (`ROCOv2-radiology`).
- Soporte multilingüe declarado en las etiquetas del modelo, aunque las evaluaciones publicadas se centran en inglés.
- Compatibilidad con `llama.cpp` y `llama-server`, incluyendo la API `/v1/embeddings` con formato OpenAI.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni modo de pensamiento, ya que su pipeline es `feature-extraction`.

## Casos de uso

- Búsqueda semántica en literatura biomédica: indexar artículos de PubMed o corpus propios con la build `Q6_K` (245,8 MB, 90,3 documentos/s en CPU de 8 hilos) y recuperar pasajes relevantes aplicando el prefijo `task: search result | query:` en las consultas, lo que según el benchmark rinde 0,3525 en `nfcorpus` a 768 dimensiones.
- Verificación de afirmaciones científicas: usar el prefijo `task: fact checking | query:` para comparar una hipótesis o afirmación contra un corpus de resúmenes y calcular la similitud coseno, con resultados de 0,8420 en `scifact` a 768 dimensiones con `Q6_K`.
- Recuperación radiológica imagen-texto: desplegar `Q6_K` de texto junto con `mmproj-Q6_K` (441,1 MB) para buscar informes o descripciones asociados a radiografías, con R@1 de 0,5333 en texto-a-imagen y 0,4867 en imagen-a-texto sobre 300 pares de `ROCOv2-radiology`.
- Sistemas de recomendación de casos clínicos similares: codificar historiales o descripciones de casos y recuperar casos análogos por similitud vectorial, aprovechando que el truncamiento a 256 dimensiones reduce el almacenamiento a un tercio con una pérdida de aproximadamente 1 punto en recuperación.
- Despliegue en entornos con recursos limitados: ejecutar la build `Q4_K_M` (181,7 MB) en CPU para pipelines de indexación masiva en servidores sin GPU, manteniendo resultados dentro del intervalo de confianza del 95% respecto a BF16 a 768 dimensiones.
- Clasificación y agrupamiento de documentos biomédicos: generar embeddings y aplicar clustering o clasificación por vecino más cercano para organizar repositorios de informes, patentes o notas clínicas.
- Filtrado de duplicados y deduplicación de corpus: comparar embeddings de documentos para detectar contenido redundante, usando la similitud coseno como umbral; el propio repositorio reporta 0,998937 de similitud media de `Q6_K` frente a BF16 sobre 9.439 vectores, lo que indica que la cuantización no introduce deriva apreciable.

## Benchmarks y rendimiento

Recuperación de texto (deltas e intervalos de confianza al 95% mediante bootstrap emparejado de 2.000 remuestreos contra BF16 a 768 dimensiones; servidor `llama-server b13578`, CUDA 12.4, RTX 5090 de 32 GB):

| Cuantizacion | Tamaño (MB) | nfcorpus 768d | nfcorpus 256d | scifact 768d | scifact 256d | scifact 128d | Coseno medio vs BF16 | GPU doc/s | CPU 8T doc/s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 (ggml-org) | 558,0 | 0,3504 | 0,3393 | 0,8436 | 0,8354 | 0,7585 | 1,000000 | 113 | 52,8 |
| Q8_0 (ggml-org) | 309,9 | 0,3512 | 0,3400 | 0,8410 | 0,8367 | 0,7610 | 0,999848 | 216 | 84,1 |
| Q6_K | 245,8 | 0,3525 | 0,3408 | 0,8420 | 0,8346 | 0,7578 | 0,998937 | 220 | 90,3 |
| Q5_K_M | 212,8 | 0,3472 | 0,3374 | 0,8377 | 0,8317 | 0,7526 | 0,997390 | 151 | no disponible |
| Q4_K_M | 181,7 | 0,3500 | 0,3387 | 0,8391 | 0,8302 | 0,7527 | 0,991533 | 144 | 58,3 |
| Q4_0 | 177,6 | 0,3517 | 0,3376 | 0,8261 | 0,8171 | 0,7214 | 0,983987 | 154 | no disponible |
| Q3_K_M | 148,9 | 0,3380 | 0,3173 | 0,8108 | 0,8053 | 0,7126 | 0,969584 | 136 | no disponible |
| Q2_K | 120,4 | 0,2830 | 0,2631 | 0,6942 | 0,6782 | 0,5102 | 0,907070 | 161 | no disponible |

Recuperación multimodal sobre 300 pares de `eltorio/ROCOv2-radiology` (semilla 20261221, `--image-max-tokens` por defecto de 280):

| Texto + mmproj | Total (MB) | T2I R@1 (768d) | T2I R@5 (768d) | I2T R@1 (768d) | I2T R@5 (768d) | Coseno imagen vs BF16 | RTX 5090 img/s |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 + BF16 | 1540,0 | 0,5267 | 0,8333 | 0,4800 | 0,7867 | 1,00000 | 18,4 |
| BF16 + Q8_0 | 1112,8 | 0,5200 | 0,8367 | 0,4733 | 0,7900 | 0,99988 | 24,3 |
| BF16 + Q6_K | 999,1 | 0,5333 | 0,8433 | 0,4867 | 0,7867 | 0,99960 | 26,2 |
| BF16 + Q4_K_M | 919,8 | 0,5500 | 0,8300 | 0,4667 | 0,7700 | 0,99686 | 23,1 |
| Q8_0 + Q8_0 | 864,7 | 0,5233 | 0,8333 | 0,4867 | 0,7967 | 0,99978 | 33,8 |
| Q4_K_M + Q4_K_M | 543,6 | 0,5400 | 0,8000 | 0,4667 | 0,7633 | 0,98900 | 37,4 |

Conclusiones destacadas por el autor:

- `Q6_K` (245,8 MB, 2,27 veces menor que BF16) se mantiene dentro del ruido de bootstrap en ambas tareas y es la build más rápida en GPU (220 doc/s) y CPU (90,3 doc/s).
- `Q4_K_M` (181,7 MB) se mantiene dentro del intervalo de confianza al 95% de BF16 a 768 dimensiones, mientras que `Q4_0` (solo 4 MB menor) pierde 1,75 puntos en `scifact`.
- Por debajo de 4 bits la degradación es notable: `Q3_K_M` pierde 3,28 puntos en `scifact` y `Q2_K` pierde 14,94 puntos, con un coseno mínimo de 0,7970.
- El truncamiento Matryoshka de 768 a 512 dimensiones pierde menos de 0,1 puntos; de 512 a 256 cuesta aproximadamente 1 punto; las 128 dimensiones no entrenadas pierden unos 7,5 puntos. Omitir la re-normalización L2 en float32 a 256 dimensiones cuesta entre 1,19 y 1,54 puntos adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia de texto: entre 0,12 GB (`Q2_K`) y 0,56 GB (`BF16`), más el overhead de contexto y del servidor de `llama.cpp`. El stack multimodal completo `Q4_K_M + Q4_K_M` ocupa 543,6 MB y `BF16 + BF16` alcanza 1540,0 MB.
- GPU recomendadas: el benchmark se ejecutó en una RTX 5090 de 32 GB con CUDA 12.4. Dado el tamaño reducido del modelo, cualquier GPU consumer con al menos 2-4 GB de VRAM es suficiente; no se publican mediciones en A100 o H100.
- Cabe holgadamente en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, y también en equipos sin GPU mediante CPU.
- Opciones de despliegue: `llama.cpp` (incluido `llama-server` con `--embedding` y `--mmproj`), y cualquier runtime compatible con GGUF. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: en RTX 5090, 220 documentos/s con `Q6_K` (frente a 113 con BF16) y 90,3 documentos/s en CPU de 8 hilos con `Q6_K`. Para visión, entre 18,4 img/s (`BF16 + BF16`) y 37,4 img/s (`Q4_K_M + Q4_K_M`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimensiones | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (`embeddinggemma-biomed` GGUF) | 271 M | no disponible | 768 con Matryoshka (512/256/128) | `health-ai-developer-foundations` | GGUF para `llama.cpp`, multimodal con `mmproj` |
| `ggml-org/embeddinggemma-biomed-GGUF` | 271 M | no disponible | 768 | misma licencia base | GGUF en BF16, Q8_0 y otras builds de referencia |
| `google/embeddinggemma-biomed` | 271 M | no disponible | 768 | `health-ai-developer-foundations` | Pesos originales en safetensors (según el modelo base en el Hub) |

No se dispone en la información proporcionada de modelos comparables de otros proveedores con métricas en `nfcorpus`, `scifact` o `ROCOv2-radiology`; por tanto, no se incluyen cifras comparativas que no estén documentadas.

## Limitaciones y advertencias

- Licencia `health-ai-developer-foundations`: es una licencia específica de Google para aplicaciones de salud con términos propios; es obligatorio revisar sus restricciones antes de cualquier uso comercial o clínico.
- El modelo no es generativo: no sirve para chat, agentes ni tool calling; su única salida son vectores de embedding.
- Riesgo de degradación severa con cuantizaciones bajas: `Q2_K` pierde 14,94 puntos en `scifact` y `Q3_K_M` pierde 3,28 puntos; no se recomienda bajar de `Q4_K_M` en producción.
- Trampa conocida de `llama-server` (b13578): enviar `{"content": "<__media__>", "image_data": [...]}` a `/embedding` devuelve HTTP 200 con un vector aparentemente válido pero omite silenciosamente el codificador de visión (`cos(img0, img1) = 1.000000`, T2I R@1 = 0,0033). Para usar `mmproj` hay que enviar un array `content` al estilo OpenAI a `/v1/embeddings`.
- Las evaluaciones publicadas son en inglés; el soporte multilingüe está declarado en las etiquetas pero no se aportan métricas por idioma.
- Las métricas de recuperación absolutas son moderadas (T2I R@1 en torno a 0,52-0,55 y I2T R@1 en torno a 0,47-0,49 sobre ROCOv2-radiology), por lo que en producción conviene combinar la recuperación vectorial con re-ranking o filtros adicionales.
- No se documenta la longitud de contexto máxima ni el comportamiento con entradas muy largas.
- La re-normalización L2 en float32 es necesaria al truncar a 256 dimensiones: omitirla cuesta entre 1,19 y 1,54 puntos de rendimiento.
- El repositorio lo mantiene un autor individual, no Google; la trazabilidad de las builds depende de la revisión de `llama.cpp` (b13578) y del commit de origen (`40155151d59681797c8a9500ee9ec8bc0bb91c2e`).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nikkikaelar/embeddinggemma-biomed-gguf-bench
- Modelo base: https://huggingface.co/google/embeddinggemma-biomed
- GGUF de referencia: https://huggingface.co/ggml-org/embeddinggemma-biomed-GGUF
- Dataset de benchmarks: https://huggingface.co/datasets/nikkikaelar/embeddinggemma-biomed-quant-bench
- Demo interactiva (selector de cuantización): https://huggingface.co/spaces/nikkikaelar/embeddinggemma-biomed-quant-picker
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Datasets de evaluación citados: https://huggingface.co/datasets/mteb/nfcorpus, https://huggingface.co/datasets/mteb/scifact, https://huggingface.co/datasets/eltorio/ROCOv2-radiology

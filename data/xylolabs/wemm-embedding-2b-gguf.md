# Xylolabs/WeMM-Embedding-2B-GGUF

## Resumen

WeMM-Embedding-2B-GGUF es la conversión a formato GGUF del modelo de embeddings multimodales tencent/WeMM-Embedding-2B, publicada por Xylolabs. El modelo original, desarrollado por Tencent, genera representaciones vectoriales conjuntas de texto e imagen en un mismo espacio semántico, lo que permite tareas de recuperación cruzada (búsqueda de imágenes mediante texto y viceversa) además de recuperación puramente textual. Con 1.881.329.472 parámetros (~1,88 mil millones), se sitúa en la gama de embeddings de tamaño medio, adecuado para despliegue en servidores con una sola GPU.

La relevancia de esta conversión reside en que traslada el modelo a llama.cpp, lo que habilita inferencia en CPU, GPU consumer y entornos con recursos limitados mediante cuantización. Incluye soporte de Matryoshka Representation Learning (MRL), de modo que un único vector de 2048 dimensiones puede truncarse a 1024, 512, 256, 128 o 64 dimensiones con renormalización L2, reduciendo costes de almacenamiento e índice vectorial. La arquitectura combina atención con capas Gated DeltaNet (estado recurrente lineal), según se deduce de las proyecciones mencionadas en la procedencia de la conversión.

El repositorio incluye el modelo de lenguaje en GGUF, un proyector visual mmproj-F16 bit a bit idéntico al de Tencent, una matriz de importancia para la cuantización, un cliente Python (wemm_embed.py) que aplica el pooling del checkpoint y documentación de benchmarks. La licencia es Apache-2.0, igual que el modelo original, lo que permite uso comercial. No se han publicado resultados de benchmarks completos en la información disponible: las comprobaciones de calidad de la cuantización figuran como pendientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención y capas Gated DeltaNet (estado recurrente lineal); codificador multimodal texto-imagen |
| Parametros totales | 1.881.329.472 (~1,88 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens en el ejemplo de despliegue con llama-server |
| Tipos de cuantizacion | Q8_0, Q8_0-XL, Q4_K_M (atención y Gated DeltaNet en Q6_K); resto de variantes no detalladas |
| Idiomas soportados | no disponible (la calibración incluye pasajes en coreano e inglés; la model card no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (modelo de lenguaje + mmproj-F16 para visión) |

## Arquitectura y entrenamiento

El modelo base es un codificador de embeddings multimodales que produce un vector a partir del estado oculto final de un token especial `` (ID 248077), que el GGUF añade a cada entrada. La arquitectura combina mecanismos de atención con capas Gated DeltaNet, un tipo de capa recurrente lineal con compuertas que reduce el coste computacional frente a la atención completa en secuencias largas. El pooling es de tipo LAST: se toma el estado final del token de embedding y se normaliza en L2 sobre las 2048 dimensiones en BF16; para dimensiones reducidas (MRL) se truncan los primeros valores y se renormalizan.

En cuanto al entrenamiento, la información disponible no detalla el número de tokens, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden a la model card del modelo original de Tencent, no incluida aquí. La conversión a GGUF se realizó con llama.cpp b13072 sobre el commit `bbd6cd4bf52cfc6716f752a2df80b2706720bd95` del modelo de Tencent, con un cambio local en el conversor: se omite la cabeza de vocabulario (el embedding usa el estado oculto final), se mantienen las proyecciones de atención y Gated DeltaNet como tensores separados y se escriben en la cabecera el tipo de pooling LAST y el token de embedding. Las cuantizaciones usan llama-quantize con una matriz de importancia derivada de 2600 párrafos de calibración renderizados en el formato de entrada del modelo, salvo Q8_0 y Q8_0-XL. Q8_0-XL mantiene en BF16 la atención, Gated DeltaNet y las proyecciones down del feed-forward.

## Capacidades

- Generación de embeddings de texto: representaciones densas de 2048 dimensiones con truncamiento MRL a 1024, 512, 256, 128 y 64 dimensiones.
- Embeddings multimodales: codifica imágenes mediante el proyector mmproj-F16 y las proyecta al mismo espacio que el texto, habilitando recuperación texto-imagen e imagen-texto.
- Recuperación semántica: similitud coseno entre consultas y documentos para búsqueda, ranking y deduplicación.
- Soporte de Matryoshka Representation Learning: permite elegir el ancho del vector en función del compromiso entre precisión y coste de almacenamiento.
- Procesamiento de secuencias largas: contexto de hasta 8192 tokens en el despliegue de referencia.
- Integración con llama.cpp: compatible con llama-server y el endpoint de embeddings, con cliente Python incluido para aplicar el pooling correcto.
- Multilingüismo: la calibración incluye pasajes en coreano e inglés, lo que sugiere cobertura multilingüe, aunque no se declara una lista formal de idiomas.
- No soporta generación de texto libre ni tool calling: es un modelo de extracción de características (feature-extraction), no un modelo generativo.

## Casos de uso

- Búsqueda semántica de documentación técnica: indexar manuales y artículos como vectores de 256 o 512 dimensiones (MRL) y recuperar por similitud coseno, reduciendo el tamaño del índice hasta 8 veces frente a 2048 dimensiones.
- Búsqueda multimodal en catálogos de producto: indexar imágenes de producto con el proyector visual y permitir consultas en lenguaje natural ("camiseta azul de manga corta"), usando el mismo espacio vectorial para ambas modalidades.
- Deduplicación de datasets: calcular embeddings de 64 dimensiones sobre millones de registros y agrupar por similitud para eliminar duplicados con un coste de almacenamiento mínimo.
- Moderación y clasificación de contenido: usar los vectores como características de entrada para clasificadores posteriores (spam, toxicidad, temática) en pipelines de bajo coste.
- Recuperación aumentada (RAG) sobre corpus mixtos: combinar texto e imágenes en una única base vectorial para asistentes que deban citar tanto pasajes textuales como figuras o capturas.
- Sistemas de recomendación por contenido: representar ítems textuales y visuales en un espacio común para calcular similitud entre ítems y perfiles de usuario.
- Búsqueda en archivos multimedia: localizar fragmentos de vídeo o audio transcritos junto a fotogramas clave, usando el contexto de 8192 tokens para pasajes largos.

## Benchmarks y rendimiento

La model card declara las comprobaciones de calidad como pendientes. La tabla publicada incluye una única variante (Q8_0) con todas las métricas marcadas como "pending": similitud coseno frente al modelo BF16 en 2048, 256 y 64 dimensiones, y nDCG@10 y Recall@10 en SciFact. La metodología prevista evalúa 2170 textos (2000 párrafos de calibración y 170 pasajes reservados de Wikipedia en coreano y código) y 300 consultas de test de SciFact contra 2400 documentos.

| Metrica | Q8_0 | Referencia BF16 |
|---|---|---|
| Cosine 2048 | pendiente | 1,0 (referencia) |
| Cosine 256 | pendiente | 1,0 (referencia) |
| Cosine 64 | pendiente | 1,0 (referencia) |
| SciFact nDCG@10 | pendiente | no disponible |
| SciFact Recall@10 | pendiente | no disponible |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 2,7 GB; el archivo Q8_0 pesa 2.011.480.224 bytes (~1,87 GiB) y el proyector mmproj-F16 668.226.656 bytes (~637 MiB). Para inferencia con contexto de 8192 tokens conviene reservar entre 4 y 6 GB de VRAM en total.
- GPU recomendadas: cualquier GPU con 8 GB o más (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090); en servidor, A100, H100 o L40S para alto throughput por lotes.
- Cabe en GPU consumer: sí, en modelos con 6-8 GB de VRAM usando cuantizaciones Q4_K_M; Q8_0 requiere alrededor de 4 GB solo para pesos, más caché KV.
- Opciones de despliegue: llama.cpp (llama-server con `--embeddings --pooling last -ngl 99 -c 8192`), con el cliente `wemm_embed.py` para aplicar el pooling del checkpoint; no se documenta soporte para vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles. Como referencia estructural, un modelo de ~1,9 B parámetros en Q8_0 sobre una RTX 4090 puede procesar lotes de cientos de textos por segundo, pero no hay cifras publicadas para esta conversión.
- Nota de despliegue: es obligatorio definir `LLAMA_MEDIA_MARKER='<__media__>'` en llama-server; sin esta variable, la compilación de llama.cpp elige un marcador aleatorio por petición y rechaza las imágenes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimensiones | Licencia | Formato |
|---|---|---|---|---|---|
| WeMM-Embedding-2B-GGUF | ~1,88 B | 8192 | 2048 (MRL 64-1024) | Apache-2.0 | GGUF |
| tencent/WeMM-Embedding-2B | ~1,88 B | no disponible | 2048 (MRL) | Apache-2.0 | safetensors (BF16) |
| Alternativas de embeddings multimodales de ~2 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa documentada es con el modelo original de Tencent en BF16, del que esta conversión deriva; la model card prevé comparar el tamaño de archivo, la similitud coseno y las métricas de SciFact frente a los GGUF de Tencent. No se dispone de datos de rendimiento de terceros para establecer una comparativa cuantitativa con otros modelos de embeddings de tamaño similar.

## Limitaciones y advertencias

- Las comprobaciones de calidad de la cuantización están pendientes: no hay garantía publicada de que las variantes cuantizadas preserven la precisión del modelo BF16.
- La verificación de imágenes frente al modelo BF16 tampoco ha finalizado, por lo que el comportamiento del proyector visual en esta conversión no está validado.
- Es un modelo de embeddings, no generativo: no produce texto, no soporta tool calling y no debe usarse para tareas de razonamiento o diálogo.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de recuperaciones irrelevantes si se mezclan anchos de vector distintos entre consulta y documento; la model card exige usar la misma dimensión en ambos lados.
- El truncamiento MRL a 64 dimensiones degrada la precisión; la documentación solo prevé un suelo de usabilidad (80 % del Recall@10 del BF16 en SciFact) para archivos por debajo de 4,5 bits por peso.
- No se declara una lista formal de idiomas soportados; la cobertura multilingüe se infiere de la calibración (coreano e inglés) y no está garantizada para otras lenguas.
- El despliegue con llama.cpp exige configuración específica (marcador de medios, pooling LAST, token de embedding) y un cliente propio; un uso incorrecto del pooling produce vectores inválidos.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de atribución (LICENSE y NOTICE) y cumplir las condiciones del modelo original de Tencent.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-2B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-2B
- Repositorio de Xylolabs (herramientas de cuantización): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de benchmarks de la conversión: https://huggingface.co/Xylolabs/WeMM-Embedding-2B-GGUF/blob/main/BENCHMARKS.md
- Cliente de embeddings: https://huggingface.co/Xylolabs/WeMM-Embedding-2B-GGUF/blob/main/wemm_embed.py
- llama.cpp: https://github.com/ggml-org/llama.cpp

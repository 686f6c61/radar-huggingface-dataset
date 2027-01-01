# Tiendat88/granite-embedding-311m-multilingual-r2-mlx-6bit

## Resumen

`Tiendat88/granite-embedding-311m-multilingual-r2-mlx-6bit` es una conversión comunitaria a cuantización de 6 bits en formato MLX del modelo de embeddings `ibm-granite/granite-embedding-311m-multilingual-r2` de IBM. No es un modelo generativo, sino un encoder de frases orientado a similitud semántica y búsqueda vectorial, empaquetado para ejecutarse en Apple Silicon mediante la librería `mlx-embeddings`.

El modelo resuelve el problema de generar representaciones vectoriales densas y multilingües (hasta 49 idiomas declarados) para tareas de recuperación de información, clustering y búsqueda semántica. Su relevancia radica en que reduce el peso original de 623 MB a 273 MB manteniendo, según las mediciones del autor, la calidad en tareas de recuperación en vietnamita (XQuAD vi y un corpus legal de Zalo) con una similitud coseno de 0,9997 respecto al modelo original.

La arquitectura base es ModernBERT, según las etiquetas del repositorio, con alrededor de 311 millones de parámetros y una ventana de proceso de 512 tokens en los ejemplos de uso. La licencia es Apache 2.0, heredada del modelo original, y el repo ocupa 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder) |
| Parametros totales | no disponible (el nombre indica 311 M; el recuento no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (usado en los ejemplos y mediciones del autor; maximo no declarado) |
| Tipos de cuantizacion | 6 bits (MLX) |
| Idiomas soportados | 49 idiomas: ar, az, bg, bn, ca, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr, hu, id, is, it, ja, ka, kk, km, ko, lt, lv, mr, ms, nl, no, pl, pt, ro, ru, sk, sl, sq, sr, sv, sw, te, th, tl, tr, uk, ur, uz, vi, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, cuantizado a 6 bits) |

## Arquitectura y entrenamiento

El modelo base es `ibm-granite/granite-embedding-311m-multilingual-r2`, un encoder basado en ModernBERT (según las etiquetas del repositorio) que produce embeddings de frase mediante pooling del token CLS. La versión publicada aquí es una cuantización de 6 bits realizada con MLX para hardware Apple Silicon, que aplica la librería `mlx-embeddings` al cargar el modelo.

No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, técnicas de contraste o ajuste como RLHF/DPO). El autor remite explícitamente a la model card de IBM para los detalles de entrenamiento, limitaciones y citación. La conversión comunitaria no está afiliada a los autores originales del modelo.

## Capacidades

- Generación de embeddings de frases para similitud semántica y búsqueda vectorial (pipeline `sentence-similarity`).
- Recuperación de documentos multilingüe en 49 idiomas, incluidos español, catalán, inglés, francés, alemán, árabe, chino, hindi, vietnamita, etc.
- Pooling de token CLS aplicado por la librería `mlx-embeddings`.
- Uso en tareas de clustering, deduplicación y reranking semántico.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Ejecución nativa en Apple Silicon mediante MLX.

## Casos de uso

- Búsqueda semántica en aplicaciones de escritorio para macOS: el modelo se carga con `mlx-embeddings` y permite indexar y consultar documentos localmente sin conexión, aprovechando el peso reducido de 273 MB.
- Motor de recuperación multilingüe en RAG: genera embeddings de fragmentos de documentos y consultas en cualquiera de los 49 idiomas soportados para alimentar un sistema de generación aumentada por recuperación.
- Deduplicación de contenidos en pipelines de datos: compara embeddings coseno para detectar documentos o registros duplicados o casi duplicados en corpus multilingües.
- Clasificación y agrupamiento de tickets de soporte: agrupa incidencias por similitud semántica sin necesidad de etiquetas previas, útil en centros de atención al cliente multilingües.
- Búsqueda en corpus legales o normativos: el autor valida el modelo sobre un corpus de artículos legales en vietnamita (Zalo Legal), lo que demuestra su idoneidad para recuperación en dominios especializados.
- Filtrado y reranking de resultados de motores de búsqueda léxicos: se combinan los embeddings del modelo con BM25 para mejorar la precisión de recuperación en aplicaciones web.
- Prototipado rápido en portátiles Apple: al ser una cuantización de 6 bits y 273 MB, permite experimentar con búsqueda vectorial en un MacBook sin GPU dedicada.

## Benchmarks y rendimiento

El autor publica mediciones únicamente en vietnamita, con textos truncados a 512 tokens:

| Modelo | Tamano | XQuAD vi nDCG@10 | Zalo Legal nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original | 623 MB | 91,5 | 90,7 | — |
| MLX 8-bit | 351 MB | 91,4 | 90,7 | 1,0000 |
| MLX 6-bit (este) | 273 MB | 91,6 | 90,9 | 0,9997 |

Notas del autor: XQuAD vi consta de 600 preguntas sobre 240 pasajes; Zalo Legal consta de 400 preguntas sobre una muestra de 2.000 artículos extraídos de un corpus de 61.425, por lo que los valores no son comparables con tablas de clasificación públicas y solo se ha medido vietnamita. No hay benchmarks en otros idiomas ni en tareas distintas a la recuperación.

## Requisitos de hardware

- VRAM/unified memory estimada: aproximadamente 273 MB de pesos en cuantización de 6 bits, más overhead de tokenizer y activaciones; cabe en cualquier Mac con Apple Silicon.
- GPU recomendadas: Apple M1, M2, M3 y M4 (cualquier variante con suficientes GB de memoria unificada); no está pensado para GPU CUDA.
- Cabe en hardware de consumo: sí, en cualquier Mac con chip Apple Silicon; no es ejecutable directamente con llama.cpp u Ollama por estar en formato MLX.
- Opciones de despliegue: `mlx-embeddings` (librería indicada por el autor); no se documentan despliegues con vLLM, TGI ni llama.cpp.
- Latencia y throughput: no disponibles; el autor no publica mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/Hardware | Rendimiento (XQuAD vi / Zalo Legal) | Licencia |
|---|---|---|---|---|---|
| ibm-granite/granite-embedding-311m-multilingual-r2 (original) | 311 M | no disponible (512 en ejemplos) | safetensors / multiplataforma | 91,5 / 90,7 | apache-2.0 |
| Tiendat88/…-mlx-8bit | 311 M (8-bit) | 512 en ejemplos | MLX / Apple Silicon | 91,4 / 90,7 | apache-2.0 |
| Tiendat88/…-mlx-6bit (este) | 311 M (6-bit) | 512 en ejemplos | MLX / Apple Silicon | 91,6 / 90,9 | apache-2.0 |

No se dispone de comparación con otros modelos de embeddings multilingües de tamano similar en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión comunitaria no afiliada a IBM; la calidad y el mantenimiento dependen del autor de la conversión.
- Solo hay mediciones publicadas en vietnamita; no se ha verificado el rendimiento en español ni en el resto de los 49 idiomas declarados.
- Las métricas de Zalo Legal se calcularon sobre una muestra de 2.000 artículos, no sobre el corpus completo, y no son comparables con leaderboards.
- Los textos se truncan a 512 tokens en los ejemplos y pruebas; documentos más largos requieren fragmentación previa.
- Al ser un modelo de embeddings, no genera texto; no debe emplearse para tareas generativas ni de razonamiento.
- El formato MLX limita su uso a hardware Apple Silicon; no es directamente compatible con CUDA, llama.cpp ni Ollama.
- La cuantización a 6 bits introduce una pequeña deriva respecto al original (coseno 0,9997), potencialmente relevante en tareas sensibles a la precisión.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar la model card del modelo base de IBM para detalles de atribución y citación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tiendat88/granite-embedding-311m-multilingual-r2-mlx-6bit
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-311m-multilingual-r2
- Versión MLX 8-bit: https://huggingface.co/Tiendat88/granite-embedding-311m-multilingual-r2-mlx-8bit
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings

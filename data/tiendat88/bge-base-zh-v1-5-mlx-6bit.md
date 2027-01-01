# Tiendat88/bge-base-zh-v1.5-mlx-6bit

## Resumen

`Tiendat88/bge-base-zh-v1.5-mlx-6bit` es una cuantización a 6 bits del modelo de embeddings `BAAI/bge-base-zh-v1.5`, convertida a formato MLX para su ejecución en Apple Silicon (Mac con chip de la serie M). El modelo resultante ocupa 83 MB y se distribuye como un repositorio de 0,1 GB en Hugging Face, con pesos en safetensors bajo la librería `mlx` y la tarea `sentence-similarity`.

Se trata de una arquitectura BERT base (familia BGE, *BAAI General Embedding*) especializada en recuperación semántica y búsqueda de documentos en chino. La conversión es de tipo comunitario, no oficial de los autores originales, y mantiene la licencia MIT del modelo base. Su relevancia práctica radica en que permite ejecutar búsqueda semántica local en chino sobre hardware Apple sin GPU dedicada, con una pérdida de calidad muy baja respecto al original (0,9972 de similitud coseno media frente a los vectores del modelo de 409 MB).

El contexto de trabajo recomendado es de 512 tokens (límite usado en la evaluación del autor), con normalización L2 de los vectores de salida y extracción del token CLS en lugar de *mean-pooling*.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (familia BGE), transformer encoder |
| Parametros totales | no disponible (el repo tiene 0,1 GB cuantizado; el modelo base BGE base de la familia tiene ~110 M, dato inferido del nombre "base" pero no confirmado en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncación empleada en la evaluación del autor) |
| Tipos de cuantizacion | 6-bit MLX (existe también una versión de 8 bits, 109 MB, publicada por el mismo autor) |
| Idiomas soportados | chino (zh) |
| Licencia | MIT (misma que el modelo original) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del `BAAI/bge-base-zh-v1.5`: un codificador BERT base entrenado por BAAI con objetivos de recuperación contrastiva para generar representaciones densas de frases y párrafos en chino. La ficha de este repositorio no describe datos de entrenamiento propios, RLHF/DPO ni procesos de ajuste, ya que se trata de una conversión pura del checkpoint original a cuantización de 6 bits para MLX.

La innovación concreta de esta publicación es la cuantización y el ajuste de la inferencia para Apple Silicon mediante la librería `mlx-embeddings`. Debe señalarse un detalle técnico relevante: los embeddings deben extraerse del token inicial (CLS) y no de la salida `text_embeds` que ofrece por defecto la librería, que aplica *mean-pooling* sobre esta arquitectura. Los vectores se normalizan con norma L2 antes de calcular la similitud. En la evaluación del autor se emplearon textos truncados a 512 tokens y únicamente corpus en chino.

## Capacidades

- Generación de embeddings de texto en chino para búsqueda semántica, similitud entre pasajes y recuperación densa (dense retrieval).
- Salida de vectores normalizados L2 aptos para recuperación por similitud coseno.
- Soporte de codificación por lotes con máscara de atención y truncación configurable (hasta 512 tokens).
- Capacidad de funcionar íntegramente en local sobre Apple Silicon con `mlx-embeddings`, sin GPU dedicada ni acceso a red.
- No es un modelo generativo: no produce texto, no faz razonamiento ni soporte explícito de tool calling o agentes.
- No dispone de capacidades multimodales (visión, audio) ni multilingües más allá del chino.

## Casos de uso

- **Búsqueda semántica de documentos en chino en local**: codificando pasajes y consultas con el modelo y ordenando por similitud coseno, se obtiene un motor de búsqueda semántica ejecutable en un Mac sin GPU; su tamaño de 83 MB lo hace viable incluso en procesos embebidos. Sus resultados en XQuAD zh (92,9 nDCG@10) respaldan esta aplicación.
- **Aplicaciones de recuperación aumentada (RAG) en chino sobre hardware Apple**: el modelo actúa como codificador del índice y de las consultas; la ventana de 512 tokens es suficiente para fragmentos de documento típicos y el requisito de memoria es mínimo.
- **Clasificación y filtrado de contenidos por similitud**: comparación de mensajes, tickets o noticias contra prototipos de categoría mediante similitud coseno, con baja latencia y sin salida de datos del dispositivo.
- **Deduplicación y clustering de textos en chino**: agrupación de fragmentos duplicados o casi duplicados (por ejemplo, anuncios, opiniones de comercio electrónico) calculando la matriz de similitud del lote codificado, dado el rendimiento medido en el corpus Ecom (91,3 nDCG@10).
- **Módulo de embedding en un servicio de recetas o recomendaciones en chino**: indexación de ítems y generación de representaciones de consultas del usuario en tiempo real dentro de una app de escritorio o móvil con Apple Silicon.
- **Búsqueda de similitud en bases pequeñas y embebidas**: con 83 MB de pesos, el modelo cabe junto al resto del proceso en aplicaciones de escritorio o en plugins que necesitan una capa de similitud semántica sin infraestructura externa.

## Benchmarks y rendimiento

El autor publica una comparativa con el modelo original y su propia versión de 8 bits (evaluación solo en chino, textos truncados a 512 tokens):

| Modelo | Tamaño | XQuAD zh nDCG@10 ↑ | Ecom nDCG@10 ↑ | Coseno con el original ↑ |
|---|---|---|---|---|
| Original (BAAI/bge-base-zh-v1.5) | 409 MB | 93,2 | 91,6 | – |
| Tiendat88/bge-base-zh-v1.5-mlx-8bit | 109 MB | 93,1 | 91,6 | 0,9998 |
| Tiendat88/bge-base-zh-v1.5-mlx-6bit | 83 MB | 92,9 | 91,3 | 0,9972 |

Notas metodológicas del autor: XQuAD zh con 600 consultas sobre 240 documentos; Ecom con 400 consultas sobre 2.000 documentos muestreados de un corpus de 100.902 documentos. Al tratarse de corpus reducidos, las puntuaciones no son comparables con rankings públicos. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria: no se especifica cifra exacta; el repositorio ocupa 0,1 GB y el autor indica un tamaño de modelo de 83 MB, por lo que la inferencia cabe con holgura en memoria unificada de cualquier chip Apple Silicon.
- GPU recomendadas: Apple Silicon (serie M); no está verificado el soporte en GPU NVIDIA/AMD, dado que el formato es MLX y no GGUF ni safetensors estándar de PyTorch.
- Consumer GPU: no aplica o no está confirmado; el objetivo declarado es Mac con chip Apple.
- Despliegue: librería `mlx-embeddings` (instalación vía `pip install mlx-embeddings`); no se informa de soporte para vLLM, llama.cpp, Ollama o TGI, que no son compatibles con este formato de forma directa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Rendimiento (chino) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiendat88/bge-base-zh-v1.5-mlx-6bit | 83 MB | 512 tokens (uso) | XQuAD zh 92,9; Ecom 91,3 nDCG@10 | MIT | MLX / Apple |
| Tiendat88/bge-base-zh-v1.5-mlx-8bit | 109 MB | 512 tokens (uso) | XQuAD zh 93,1; Ecom 91,6 nDCG@10 | MIT | MLX / Apple |
| BAAI/bge-base-zh-v1.5 (original) | 409 MB | 512 tokens (uso) | XQuAD zh 93,2; Ecom 91,6 nDCG@10 | MIT | PyTorch/safetensors |

No se dispone de datos comparativos frente a alternativas de embeddings en chino de otros fabricantes (p. ej. modelos de seno o m3e); no disponibles en la información proporcionada.

## Limitaciones y advertencias

- Solo se evaluó y declara soporte para chino; el rendimiento en otros idiomas no está medido.
- La ventana de 512 tokens trunca textos largos; en documentos extensos hay que fragmentar.
- Es una conversión comunitaria no oficial; puede contener discrepancias con la implementación de referencia de BAAI y no cuenta con el respaldo de los autores originales.
- No se proporcionan datos de sesgo, alucinación ni seguridad del modelo base; la ficha recomienda consultar la model card de `BAAI/bge-base-zh-v1.5` para más información sobre entrenamiento y limitaciones.
- Requiere extraer el token CLS y normalizar con L2; usar la salida `text_embeds` de la librería (que aplica *mean-pooling*) daría representaciones incorrectas.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base al integrarlo en productos.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta; ha recibido muy poca validación externa.

## Enlaces

- [Repositorio Hugging Face: Tiendat88/bge-base-zh-v1.5-mlx-6bit](https://huggingface.co/Tiendat88/bge-base-zh-v1.5-mlx-6bit)
- [Modelo base: BAAI/bge-base-zh-v1.5](https://huggingface.co/BAAI/bge-base-zh-v1.5)
- [Versión de 8 bits del mismo autor](https://huggingface.co/Tiendat88/bge-base-zh-v1.5-mlx-8bit)
- [Repositorio mlx-embeddings](https://github.com/Blaizzy/mlx-embeddings)

# orange-data-mining/text-embedders

## Resumen

`orange-data-mining/text-embedders` es un repositorio de modelos de embeddings de texto empaquetados en formato ONNX para su uso dentro del widget Document Embedding de Orange3-Text, el complemento de mineria de texto de Orange Data Mining. No es un modelo unico, sino una coleccion de nueve familias de embedders (ocho basados en transformers y una familia fastText para 31 idiomas) convertidos a ONNX Runtime para ejecucion local sin dependencias de Python mas alla de ONNX Runtime y la libreria `tokenizers`.

El repositorio resuelve un problema practico: ofrecer a los usuarios de Orange (una herramienta de analisis de datos orientada a investigacion y docencia) un catalogo curado de embedders de texto que se descargan bajo demanda y se ejecutan en local, con pooling y prompts ya integrados. Cada modelo conserva la licencia de su autor original, por lo que el repositorio se distribuye bajo licencia `other` (various) con un `LICENSE.md` que detalla la licencia de cada componente.

La relevancia actual radica en que agrupa en un solo paquete modelos de referencia de 2024 y 2025 (E5, Nomic Embed v1.5, BGE-M3, Qwen3-Embedding-0.6B, SPECTER2, MiniLM, Harrier) con conversiones verificadas (similitud coseno >= 0.9998 frente a sentence-transformers), lo que simplifica la evaluacion comparativa de embedders en tareas de clustering, clasificacion y busqueda semantica. El tamano total del repositorio es de 7.7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion de modelos transformer encoder (BERT, XLM-R, etc.) exportados a ONNX opset 20, mas vectores fastText estaticos |
| Parametros totales | No disponible de forma agregada; varia por submodelo (desde ~22M en all-MiniLM-L6-v2 hasta ~568M en bge-m3) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma agregada; depende de cada submodelo (p. ej. nomic-embed-text-v1.5 admite 8192 tokens; all-MiniLM-L6-v2, 256-512) |
| Tipos de cuantizacion | Pesos almacenados en float16 y convertidos a float32 dentro del grafo ONNX; fastText en matrices float16 (.npy) |
| Idiomas soportados | Multilingue en varios submodelos (multilingual-e5-small, bge-m3, paraphrase-multilingual-MiniLM-L12-v2); fastText cubre 31 idiomas |
| Licencia | `other` (various): MIT, Apache 2.0 y CC BY-SA 3.0 segun el submodelo |
| Formato de pesos | ONNX (`<name>-f16.onnx`), tokenizer JSON (`<name>.tokenizer.json`), matrices NumPy float16 (`.npy`) y vocabulario `.txt` para fastText |

Submodelos incluidos:

| Prefijo | Modelo original | Pooling | Licencia |
|---|---|---|---|
| `harrier-oss-v1-270m` | microsoft/harrier-oss-v1-270m | last token | MIT |
| `all-MiniLM-L6-v2` | sentence-transformers/all-MiniLM-L6-v2 | mean | Apache 2.0 |
| `multilingual-e5-small` | intfloat/multilingual-e5-small | mean | MIT |
| `nomic-embed-text-v1.5` | nomic-ai/nomic-embed-text-v1.5 | mean | Apache 2.0 |
| `bge-m3` | BAAI/bge-m3 | CLS | MIT |
| `Qwen3-Embedding-0.6B` | Qwen/Qwen3-Embedding-0.6B | last token | Apache 2.0 |
| `specter2` | allenai/specter2_base + adaptador proximity | CLS | Apache 2.0 |
| `paraphrase-multilingual-MiniLM-L12-v2` | sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2 | mean | Apache 2.0 |
| `fasttext-<lang>` | fastText Common Crawl vectors | no aplica | CC BY-SA 3.0 |

## Arquitectura y entrenamiento

Los ocho submodelos transformer son encoder-only (familia BERT y derivados como XLM-RoBERTa en los multilingues) exportados a ONNX opset 20 con el pooling de embeddings de token ya integrado en el grafo. Las entradas son `input_ids` y `attention_mask` (int64, right-padded) y la salida `sentence_embedding` es el embedding de documento ya agregado pero sin normalizar. Los pesos se almacenan en float16 y se convierten a float32 dentro del grafo, de modo que el calculo se ejecuta en float32. La verificacion del autor indica similitud coseno de al menos 0.9998 frente a los modelos originales en sentence-transformers.

Orange antepone los prompts recomendados por los autores de cada modelo para tareas simetricas (clustering, clasificacion, similitud) y aplica normalizacion L2 a los embeddings; esta logica reside en `local_models.py` de Orange3-Text. La familia fastText no es un transformer: son vectores de palabra estaticos del corpus Common Crawl, reducidos a las 200.000 palabras mas frecuentes por idioma con dimension 300 y almacenados como matrices float16 acompanadas de un vocabulario en texto plano. No se proporcionan datos sobre el entrenamiento de los modelos originales (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion disponible; los modelos originales cuentan con sus propios papers y model cards enlazados en las referencias.

## Capacidades

- Generacion de embeddings de frases y documentos para tareas de similitud semantica, clustering y clasificacion.
- Extraccion de caracteristicas (`pipeline_tag: feature-extraction`) mediante ONNX Runtime, sin necesidad de GPU ni de framework de deep learning completo.
- Soporte multilingue en `multilingual-e5-small`, `bge-m3` y `paraphrase-multilingual-MiniLM-L12-v2`; fastText cubre 31 idiomas.
- Embeddings de dominio cientifico con `specter2` (base + adaptador proximity), orientado a articulos academicos.
- Embeddings de contexto largo con `nomic-embed-text-v1.5` (hasta 8192 tokens segun su model card original).
- Embeddings de alta calidad con `Qwen3-Embedding-0.6B` y `bge-m3`, orientados a tareas de recuperacion y reranking.
- Pooling configurable por submodelo: mean, CLS o last token, ya integrado en el grafo ONNX.
- No se mencionan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento; el repositorio esta orientado exclusivamente a embeddings de texto.

## Casos de uso

- Clustering de documentos en Orange: el widget Document Embedding descarga el modelo bajo demanda y proyecta corpus de noticias, resenas o articulos a un espacio vectorial que alimenta algoritmos de clustering como k-means o jerarquico, sin salir del entorno de Orange.
- Clasificacion de texto con embeddings como caracteristicas: usar los embeddings normalizados L2 como entrada a clasificadores de Orange (regresion logistica, SVM, random forest) para tareas de analisis de sentimiento o clasificacion de temas en corpus etiquetados.
- Busqueda semantica y recuperacion de informacion: con `bge-m3` o `Qwen3-Embedding-0.6B` se pueden indexar documentos y recuperar los mas similares por similitud coseno, util en exploracion de corpus y sistemas de preguntas sobre documentacion interna.
- Analisis de literatura cientifica con `specter2`: generar embeddings de abstracts y articulos para agrupar por tematica, encontrar trabajos relacionados o construir mapas de ciencia con el adaptador proximity.
- Procesamiento multilingue en local: con `multilingual-e5-small` o `paraphrase-multilingual-MiniLM-L12-v2` se pueden comparar documentos en varios idiomas sin enviar datos a servicios externos, adecuado para entornos con requisitos de privacidad.
- Analisis de textos largos con `nomic-embed-text-v1.5`: embeder documentos extensos (informes, contratos, capitulos) aprovechando su ventana de contexto de hasta 8192 tokens sin troceado agresivo.
- Embeddings rapidos en CPU con fastText: para prototipado o corpus muy grandes donde se prioriza velocidad y bajo coste computacional, usando los vectores de palabra reducidos a 200.000 terminos por idioma.
- Docencia y formacion en mineria de texto: el catalogo curado permite comparar distintos embedders en el mismo flujo de trabajo de Orange, ilustrando el impacto de la eleccion del modelo en tareas de clustering y clasificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado por el autor es la equivalencia numerica de las conversiones ONNX: similitud coseno de al menos 0.9998 frente a los modelos originales en sentence-transformers.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma agregada; depende del submodelo. Como referencia orientativa, los modelos de ~22M a ~33M parametros (all-MiniLM-L6-v2, paraphrase-multilingual-MiniLM-L12-v2) caben en menos de 1 GB; los de ~118M a ~278M (multilingual-e5-small, nomic-embed-text-v1.5, specter2, harrier-oss-v1-270m) requieren entre 0.5 y 2 GB; bge-m3 (~568M) y Qwen3-Embedding-0.6B (~0.6B) requieren del orden de 2 a 3 GB en float32.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente para todos los submodelos; en entornos de servidor, A100 o H100 solo serian necesarias para procesar lotes muy grandes.
- Cabe en GPU consumer: si, todos los submodelos caben en GPUs consumer con 8 GB o menos; la ejecucion en CPU es viable gracias a ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (via Orange3-Text y su `local_models.py`); los ficheros ONNX tambien pueden cargarse con cualquier runtime compatible con ONNX (onnxruntime, ONNX Runtime Web, etc.). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

El repositorio no es un modelo unico, por lo que la comparativa se plantea frente a los modelos originales que empaqueta y frente a alternativas de embedding de texto de proposito general:

| Aspecto | orange-data-mining/text-embedders | sentence-transformers (originales) | BGE-M3 (original) | Qwen3-Embedding-0.6B (original) |
|---|---|---|---|---|
| Formato | ONNX opset 20 + tokenizer JSON | PyTorch / safetensors | PyTorch / safetensors | PyTorch / safetensors |
| Dependencias | ONNX Runtime + tokenizers | torch + sentence-transformers | torch + FlagEmbedding | torch + transformers |
| Pooling integrado | Si, dentro del grafo ONNX | Configurable en pipeline | Si (CLS) | Si (last token) |
| Licencia | Various (MIT, Apache 2.0, CC BY-SA 3.0) | Segun modelo | MIT | Apache 2.0 |
| Equivalencia numerica | Coseno >= 0.9998 frente al original | Referencia | Referencia | Referencia |
| Uso principal | Widget Document Embedding de Orange | Uso general en Python | Recuperacion multilingue | Embedding y reranking |

Frente a alternativas fuera del repositorio (p. ej. text-embedding-3 de OpenAI, Cohere Embed), la diferencia principal es que este paquete se ejecuta integramente en local y sin coste por token, a cambio de requerir gestion local de los ficheros y de no ofrecer una API gestionada.

## Limitaciones y advertencias

- Licencia `other` (various): cada submodelo conserva la licencia de su autor original (MIT, Apache 2.0 o CC BY-SA 3.0). Es obligatorio revisar `LICENSE.md` antes de uso comercial, especialmente para los vectores fastText, que estan bajo CC BY-SA 3.0 (licencia copyleft que puede afectar a obras derivadas).
- Los vectores fastText son una version reducida (200.000 palabras mas frecuentes por idioma) de los vectores originales de Common Crawl; no son equivalentes a los vectores completos.
- Los modelos transformer no incluyen normalizacion L2 en el grafo ONNX: la salida `sentence_embedding` no esta normalizada y debe normalizarse aguas abajo (Orange lo hace automaticamente).
- Los prompts recomendados por los autores para tareas simetricas se anteponen desde Orange3-Text; si se usan los ficheros ONNX fuera de Orange, hay que replicar esa logica para obtener resultados comparables.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluaciones de robustez en la documentacion proporcionada; al tratarse de modelos de embedding, el riesgo de alucinacion no aplica de la misma forma que en modelos generativos, pero si el riesgo de sesgos heredados de los corpus de entrenamiento originales.
- La longitud de contexto y el rendimiento varian por submodelo; no hay una ficha unificada con estos datos y deben consultarse las model cards originales enlazadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de un paquete reciente y poco validado por la comunidad.
- El tamano del repositorio (7.7 GB) implica descargas considerables si se usan varios submodelos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/orange-data-mining/text-embedders
- Orange3-Text (GitHub): https://github.com/biolab/orange3-text
- Orange Data Mining: https://orangedatamining.com
- microsoft/harrier-oss-v1-270m: https://huggingface.co/microsoft/harrier-oss-v1-270m
- sentence-transformers/all-MiniLM-L6-v2: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- intfloat/multilingual-e5-small: https://huggingface.co/intfloat/multilingual-e5-small
- nomic-ai/nomic-embed-text-v1.5: https://huggingface.co/nomic-ai/nomic-embed-text-v1.5
- BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
- Qwen/Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- allenai/specter2_base: https://huggingface.co/allenai/specter2_base
- allenai/specter2 (adaptador proximity): https://huggingface.co/allenai/specter2
- sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- fastText Common Crawl vectors: https://fasttext.cc/docs/en/crawl-vectors.html
- Libreria tokenizers: https://github.com/huggingface/tokenizers
- Paper E5 (arXiv:2402.05672): https://arxiv.org/abs/2402.05672
- Paper Nomic Embed (arXiv:2402.01613): https://arxiv.org/abs/2402.01613
- Paper BGE M3 (arXiv:2402.03216): https://arxiv.org/abs/2402.03216
- Paper Qwen3 Embedding (arXiv:2506.05176): https://arxiv.org/abs/2506.05176

# netprojects/Nemotron-3.5-Embed-8B-mlx-4bit

## Resumen

Nemotron-3.5-Embed-8B-mlx-4bit es una conversion a formato MLX del modelo de embeddings nvidia/Nemotron-3.5-Embed-8B-BF16, realizada por NetProjects para ejecutarse en Apple Silicon. Se trata de un modelo de recuperacion de informacion (retrieval) que proyecta consultas de texto y documentos, ya sean texto o imagenes de pagina, en un mismo espacio vectorial, lo que permite busqueda semantica sobre corpus heterogeneos (texto e imagenes de documentos escaneados).

La conversion cuantiza a 4 bits la torre de lenguaje con cuantizacion afin de grupo 64, y mantiene en bf16 el codificador de vision, el proyector, las capas de normalizacion y las operaciones de mean pooling y normalizacion L2 (calculadas en float32). El resultado ocupa unos 5,0 GB en disco y conserva el soporte de Matryoshka (vectores reducibles a dimensioes menores como 1024 o 512) y de hasta 32.768 tokens de contexto.

Su relevancia radica en que permite ejecutar localmente en Mac con Apple Silicon un modelo de embeddings de 8B de parametros para recuperacion multimodal y de documentos largos, con resultados medidos que practicamente igualan a los del modelo original en float32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (tower de lenguaje Mistral3 + vision encoder y proyector) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 4 bits afines, grupo 64 (solo tower de lenguaje); vision encoder, proyector y normas en bf16; pooling y L2 en float32 |
| Idiomas soportados | ingles (en) |
| Licencia | OpenMDW License Agreement, version 1.1 (other) |
| Formato de pesos | safetensors (MLX), repositorio de 5,4 GB |

## Arquitectura y entrenamiento

El modelo es un derivado cuantizado de nvidia/Nemotron-3.5-Embed-8B-BF16, construido sobre mistralai/Ministral-3-8B-Instruct-2512-BF16 (Apache-2.0). La arquitectura combina una torre de lenguaje de tipo transformer Mistral3 con un codificador de vision y un proyector, lo que le permite recibir consultas de texto y documentos de texto o imagenes de pagina (una imagen por documento). El proceso de embedding incluye mean pooling y normalizacion L2, y soporta representaciones Matryoshka, es decir, vectores de dimensionalidad reducible.

La cuantizacion a 4 bits se aplica unicamente a la torre de lenguaje con cuantizacion afin de grupo 64; el codificador de vision, el proyector, las normas y las operaciones numericas de pooling y normalizacion se mantienen en bf16/float32 para preservar la fidelidad de representacion. La conversion parte de la revision upstream 781e779ee4ca9c2d2a4f38321993556baeab49a1. No se disponible informacion sobre datos de entrenamiento, composicion del dataset ni procesos de RLHF/DPO desde la informacion proporcionada; la model card solo documenta el proceso de conversion, el formato y los resultados de fidelidad respecto al modelo original.

## Capacidades

- Generacion de embeddings de texto para frases, documentos y consultas.
- Recuperacion multimodal: textos contra imagenes de pagina (por ejemplo, PDFs escaneados o tablas), una imagen por documento.
- Sentence-similarity y busqueda semantica con similitud coseno (vectores L2-normalizados).
- Representaciones Matryoshka: reduccion de dimensionalidad (512, 1024, etc.) para tradeoffs memoria/recall.
- Soporte de contexto largo: hasta 32.768 tokens por documento.
- Formato de entrada tipado: validacion de consultas con «query: ...» y documentos con «passage: ...» mediante la plantilla de chat de NVIDIA.
- Despliegue local con libreria MLX mediante la clase Embedder y servidor OpenAI-style (/v1/embeddings) y Cohere/Jina-style (/v1/rerank).
- Soporte de imagenes en rutas, bytes, PIL.Image o data URL/base64.
- No dispone de capacidades de generacion autoregresiva, vision generativa ni tool calling; se limita a extraccion de caracteristicas (feature-extraction).

## Casos de uso

- Busqueda semantica de documentos empresariales: el modelo indexa como vectores tanto el texto como las imagenes de pagina (escaneos, tablas, figuras), permitiendo que una consulta de texto recupere informacion de documentos heterogeneos con nDCG@10 medido de 0,7732 en ViDoRe v3 CS.
- RAG sobre corpus en ingles: su ventana de 32.768 tokens permite indexar fragmentos largos sin trocear en exceso, y sus embeddings admiten retrieval contra una base vectorial (FAISS, Qdrant, Chroma) con normalizacion L2 para usar producto escalar.
- Recuperacion de paginas de libros tecnicos o papers: con una imagen por documento, el modelo indexa paginas concretas y localiza visualmente figuras o tablas a partir de consultas textuales.
- Re-ranking y filtrado de resultados: el servidor incluido expone /v1/rerank con estilo Cohere/Jina, util para reordenar candidatos recuperados por un retriever ligero antes de pasarlos a un LLM.
- Asistentes de busqueda en dispositivos Apple: al ejecutarse con MLX en Apple Silicon, permite embeddings privados en local sin enviar contenido sensible a la nube, con un pico de memoria medido de 5,04 GB a 506 tokens.
- Deduplicacion y clustering semantico de documentos: la similitud coseno sobre vectores L2-normalizados permite detectar duplicados o agrupar documentos de forma eficiente en memoria.
- Reduccion de dimension con Matryoshka: para sistemas con restricciones de almacenamiento o latencia, se pueden generar vectores de 512 o 1024 dimensiones con caida controlada de calidad (0,6678 y 0,7479 de nDCG@10 respectivamente en ViDoRe v3 CS).

## Benchmarks y rendimiento

Resultados medidos en esta build. La referencia es el codigo de transformers de NVIDIA en float32.

Fidelidad respecto a NVIDIA:

| Conjunto de prueba | Entradas | Coseno a NVIDIA (min / media) | Top-1 coincidente | Solapamiento top-10 |
|---|---|---|---|---|
| SciFact (consultas y abstracts) | 200 | 0,9786 / 0,9836 | 39/40 | 0,95 |
| Documentos largos (4K+ tokens) e imagenes de pagina | 52 (3 largos, 8 imagenes) | 0,9702 / 0,9831 | 10/10 | 0,95 |

Coseno minimo en imagenes de pagina: 0,9702; en documentos de 4K+ tokens: 0,9940. La tokenizacion es identica a la original en todas las entradas.

Recuperacion de imagenes de pagina (ViDoRe v3 Computer Science, ingles, nDCG@10):

| Configuracion | nDCG@10 | Recall@100 |
|---|---|---|
| Esta build | 0,7732 | 0,9783 |
| Puntuacion publicada de NVIDIA (MTEB) | 0,7736 | — |
| Esta build, vectores Matryoshka 1024-d | 0,7479 | — |
| Esta build, vectores Matryoshka 512-d | 0,6678 | — |

Recuperacion de texto (SciFact BEIR slice): nDCG@10 de 0,9080 (original: 0,9134) sobre 100 consultas de test.

Velocidad (texto, documentos/segundo):

| Tokens por entrada | Batch | Docs/s | Tokens/s | Memoria pico |
|---|---|---|---|---|
| 506 | 1 | 6,36 | 3.221 | 5,04 GB |
| 506 | 16 | 5,34 | 2.704 | 5,75 GB |
| 506 | 64 | 5,35 | 2.709 | 8,59 GB |
| 4096 | 1 | 0,58 | 2.384 | 5,46 GB |
| 4096 | 16 | 0,58 | 2.379 | 12,78 GB |
| 4096 | 64 | 0,58 | 2.363 | 37,71 GB |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no es un modelo generativo.

## Requisitos de hardware

- VRAM/memoria unificada estimada: pico medido de 5,04 GB para 506 tokens con batch 1; 5,75 GB con batch 16; 8,59 GB con batch 64; 37,71 GB con batch 64 a 4096 tokens. Tamanio en disco: 5,0 GB (repo de 5,4 GB).
- Plataforma objetivo: Apple Silicon con MLX. El modelo se construyo y probo en Apple M5 Max con 128 GB de memoria unificada.
- GPU recomendadas: no hay datos para GPU CUDA en la informacion proporcionada; el formato MLX esta orientado a Apple Silicon. Las pruebas de velocidad se realizaron en Apple M5 Max.
- Cabe en Mac con al menos ~6-9 GB de memoria unificada disponible para inferencia de texto; para imagenes y documentos largos se requiere mas margen (hasta ~38 GB con batch 64 a 4096 tokens).
- Opciones de despliegue: MLX (clase Embedder de nemotron_mlx), servidor local incluido (python -m nemotron_mlx.server con /v1/embeddings y /v1/rerank), y librerias subyacentes MLX, mlx-lm y mlx-vlm.
- Latencia y throughput: 6,36 docs/s (3.221 tokens/s) a 506 tokens batch 1; 0,58 docs/s (2.384 tokens/s) a 4096 tokens batch 1 en Apple M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Embed-8B-mlx-4bit (esta build) | 8B (no verificado) | 32.768 tokens | safetensors MLX 4-bit | OpenMDW 1.1 | Hugging Face / NetProjects |
| nvidia/Nemotron-3.5-Embed-8B-BF16 (original) | 8B (no verificado) | 32.768 tokens | safetensors BF16 | OpenMDW 1.1 | Hugging Face / NVIDIA |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 (base) | 8B | no disponible | safetensors BF16 | Apache-2.0 | Hugging Face / Mistral AI |

La diferenciacion clave frente al original es el formato (MLX 4-bit) y la plataforma (Apple Silicon), con calidad practicamente equivalente en retrieval (Msmarco nDCG@10 0,7732 frente a 0,7736) y menor huella de memoria. No se dispone de datos de otros modelos de embeddings comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: solo ingles (en); no hay soporte declarado para castellano ni otros idiomas, por lo que su rendimiento en textos en espanol no esta garantizado ni documentado.
- Tipo de modelo: no es generativo; solo genera embeddings, por lo que no puede usarse para chat, respuesta a preguntas ni generacion de codigo. Requiere un LLM adicional para tareas de RAG generativo.
- Fidelidad: la cuantizacion 4-bit introduce degradacion pequena pero medida; el coseno minimo observado es de 0,9702 en imagenes de pagina. No se garantiza que coincida exactamente con el original en todos los casos.
- Matryoshka: reducir a 512 dimensiones implica una caida notable de calidad en viDoRe (nDCG@10 de 0,6678 frente a 0,7732), por lo que hay que validar el tradeoff en cada caso.
- Procesamiento de imagenes: se admite una imagen por documento; no hay soporte documentado para multiples imagenes por documento.
- Licencia: OpenMDW License Agreement 1.1; el modelo base Ministral-3-8B es Apache-2.0 y se incluye un archivo NOTICE. Es responsabilidad del usuario revisar los terminos de OpenMDW 1.1 para uso comercial; esta build no esta afiliada a NVIDIA.
- Entorno: el build esta destinado a Apple Silicon con MLX; no es directamente ejecutable en CUDA/GPU NVIDIA sin reconvertir o usar el original en BF16.
- Riesgo de alucinacion indirecta: al ser un modelo de retrieval, los embeddings no "alucinan" texto, pero un retriever con baja precision puede devolver pasajes irrelevantes que degraden los resultados de un sistema RAG posterior.
- Sesgos y datos de entrenamiento: no hay informacion disponible sobre los datos de entrenamiento del modelo base en la documentacion proporcionada, por lo que no se pueden evaluar sesgos especificos.
- El recuento de parametros del repositorio no esta verificado; el tamano de los pesos no debe inferirse a partir del mismo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Nemotron-3.5-Embed-8B-mlx-4bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Embed-8B-BF16
- Codigo de conversion y servidor: https://github.com/internet-projects/nemotron-retrieval-mlx
- No está disponible un paper técnico del modelo base en la información proporcionada.
- MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Coleccion NetProjects MLX builds: https://huggingface.co/collections/netprojects/netprojects-mlx-builds-6ae3b2683a59a1b4fc4c0c3a
- Todos los modelos de NetProjects: https://huggingface.co/netprojects
- Sitio del autor de la conversion: https://netprojects.com

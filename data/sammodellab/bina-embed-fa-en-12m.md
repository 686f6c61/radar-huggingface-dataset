# SamModelLab/bina-embed-fa-en-12m

## Resumen

Bina-Embed-Fa-12M es un modelo de embeddings estáticos bilingüe persa-inglés desarrollado por SamModelLab. Proyecta texto en persa (farsi) y en inglés a un mismo espacio vectorial de 256 dimensiones usando una tabla de pesos cuantizada a int8 de 12,4 MB (más 1,2 MB de tokenizador), lo que permite ejecutarlo íntegramente en CPU y sin conexión. Se distribuye con licencia Apache 2.0 y arquitectura Model2Vec (embeddings estáticos con pooling por media de vectores de token y normalización L2).

El modelo se obtuvo por destilación del transformer `Qwen/Qwen3-Embedding-4B` (4.000 M de parámetros, 2.560 dimensiones), comprimido a 256 dimensiones mediante PCA (66,37 % de varianza explicada) y entrenado con destilación tipo Tokenlearn sobre 470.000 pasajes en persa e inglés. Conserva el 76 % de la media de 30 tareas de su profesor con aproximadamente 1/650 del tamaño de pesos.

Su relevancia práctica radica en la relación rendimiento/tamaño: alcanza 54,27 de media en 30 tareas de MTEB 2.28.4 (por delante de `potion-multilingual-128M` en las tres suites y muy cerca de `blink-multilingual-64M` en recuperación con 1/20 del tamaño), a costa de un rendimiento mucho más débil en minería de textos paralelos persa-inglés (Tatoeba: 61,96 frente a 84,81 de blink).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estáticos (Model2Vec): tabla de embeddings de tokens con pooling por media y normalización L2; sin capas de atención ni transformer |
| Parametros totales | 12,3 M (tabla de 48.000 × 256 en int8); el alcance del recuento de parámetros en el Hub no está verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado explícito en el ejemplo de uso) |
| Tipos de cuantizacion | int8 con escalas por fila (`embeddings_int8` + `scales`); existe un recorte de 128 dimensiones (6,1 M de parámetros, 6,2 MB) |
| Idiomas soportados | Persa (fa) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model_int8.safetensors`), tokenizador WordPiece en `tokenizer.json`, normalizador en `normalizer.py` |

## Arquitectura y entrenamiento

La arquitectura es la de Model2Vec: el texto se normaliza con `normalizer.py` (unifica variantes arábigas y persas, elimina diacríticos y tatweel, convierte dígitos persas y arábigo-índicos a ASCII, sustituye el ZWNJ por espacio y pasa ASCII a minúsculas), se tokeniza con un WordPiece equilibrado de 48.000 tokens (`clean_48k_wp`) y cada token se mapea a una fila de una tabla de 48.000 × 256 en int8. El vector de la frase es la media de los vectores de sus tokens, reescalados por las escalas almacenadas, y posteriormente normalizado a norma unitaria. Al no haber orden posicional, las frases que emplean las mismas palabras en papeles sintácticos distintos pueden obtener puntuaciones altas.

El entrenamiento se organizó en dos fases. En la primera, se ajustó una PCA de 2.560 a 256 dimensiones sobre 80.000 textos con embeddings de Qwen3-Embedding-4B; la tabla se inicializó proyectando los embeddings de tokens del profesor con esa PCA y ponderando con pesos SIF de frecuencia documental ([PAD] y [UNK] a cero). Profesores: `Qwen/Qwen3-Embedding-4B` (destilación principal y reranking) y `BAAI/bge-m3` (1.024d) para el 50 % del objetivo relacional (matriz de Gram) previo a la PCA. En la segunda fase se ejecutó una destilación Tokenlearn con `EmbeddingBag` sobre 470.000 pasajes en persa e inglés (`wikimedia/wikipedia` fa/en, `epfml/FineWeb2-HQ`, `HuggingFaceFW/fineweb-edu`, más consultas de entrenamiento y frases paralelas muestreadas) con pérdida coseno Matryoshka.

## Capacidades

- Generación de embeddings de texto en persa e inglés en un único espacio vectorial de 256 dimensiones (recortable a 128).
- Recuperación de información y búsqueda semántica bilingüe (consultas en inglés sobre documentos en persa y viceversa).
- Clasificación y agrupamiento (clustering) por similitud coseno, por ejemplo detección de duplicados.
- Similitud semántica de frases cortas, con la limitación de que no captura el orden de las palabras.
- Inferencia offline en CPU con dependencias mínimas (numpy, tokenizers, safetensors, huggingface_hub).
- No dispone de tool calling, modo pensamiento, capacidades multimodales ni de agente: es un extractor de features estático.
- Truncado controlado a 512 tokens por fragmento; los textos largos deben trocearse.

## Casos de uso

- Indexación bilingüe de soporte técnico: construir un índice vectorial de artículos de ayuda en persa e inglés con las 256 dimensiones del modelo y responder consultas en cualquiera de los dos idiomas. El tamaño de 12,4 MB permite empaquetar el modelo dentro de aplicaciones de escritorio o móviles.
- Búsqueda semántica offline en entornos sin GPU: procesar lotes de documentos en un servidor CPU con un rendimiento muy superior al de un transformer de 4.000 M de parámetros del mismo profesor, por ejemplo para la recuperación inicial (recuperación en primera fase) antes de un reranker.
- Deduplicación y agrupamiento de noticias o reseñas: agrupar textos en persa o inglés por similitud coseno con el modelo en modo solo CPU; el truncado a 512 tokens cubre titulares, resúmenes y extractos.
- Filtrado de contenidos en pipelines de datos: puntuar la relevancia de pasajes de Wikipedia, FineWeb2 o FineWeb-Edu frente a consultas semilla en inglés o persa, tal como se hizo en la construcción de los datos de entrenamiento.
- Sistemas de recomendación basados en contenido: codificar descripciones de productos en ambos idiomas y recuperar semánticamente productos del catálogo; los dos benchmarks adicionales en persa (MIRACL-fa dev y PersianWeb) documentan el comportamiento en recuperación real.
- Detección de similitud en atención al cliente: medir la semejanza entre la consulta del usuario y la base de conocimiento para enrutar tickets, teniendo en cuenta que frases con el mismo vocabulario y distinto orden pueden puntuar alto.
- Recorte a 128 dimensiones para búsqueda a gran escala: usar la variante recortada (6,2 MB, media de 51,71 en 30 tareas) cuando el coste de memoria del índice prime sobre la precisión.

## Benchmarks y rendimiento

Evaluación bajo MTEB 2.28.4 con las mismas 30 tareas en todas las filas (16 tareas persas de FaMTEB, 13 de recuperación en inglés de NanoBEIR y minería de textos paralelos Tatoeba persa-inglés). Puntuaciones sobre 100.

| Modelo | Tipo | Tamano en disco | FaMTEB (16) | NanoBEIR (13) | Tatoeba (pes–eng) | Media 30 tareas |
|---|---|---:|---:|---:|---:|---:|
| `Qwen/Qwen3-Embedding-4B` (profesor) | Transformer (4B) | ~8,0 GB | 70,80 | 69,73 | 93,62 | 71,10 |
| `intfloat/multilingual-e5-small` | Transformer (118M) | ~470 MB | 63,10 | 58,20 | 86,26 | 61,75 |
| `minishlab/blink-multilingual-64M` | Estático / Model2Vec (64M) | ~256 MB | 58,70 | 48,02 | 84,81 | 54,94 |
| **`SamModelLab/bina-embed-fa-12m` (256d int8)** | **Estático (12,3M)** | **12,4 MB** | **59,49** | **47,24** | **61,96** | **54,27** |
| `SamModelLab/bina-embed-fa-12m` (recorte 128d) | Estático (6,1M) | 6,2 MB | 58,36 | 43,35 | 54,02 | 51,71 |
| `minishlab/potion-multilingual-128M` | Estático / Model2Vec (128M) | 488,6 MB | 55,58 | 36,65 | 53,42 | 47,31 |

Los tamaños de bina son solo de pesos; hay que añadir 1,2 MB de `tokenizer.json`. El tamaño de `potion-multilingual-128M` corresponde a su tensor de embeddings en fp32 (128.090.368 parámetros). El profesor se evaluó en bfloat16 con `max_seq_length=512`.

Benchmarks adicionales de recuperación en persa con consultas y documentos codificados desde la tabla int8 y vectores en float32 (sin cuantización del índice), nDCG@10 multiplicado por 100:

| Conjunto | nDCG@10 (×100) | Detalles |
|---|---:|---|
| MIRACL-fa dev | 58,49 | Grupo reducido de 56.405 documentos |
| PersianWeb | 47,65 | Corpus completo de 166.819 documentos |

## Requisitos de hardware

- Inferencia en CPU: es el modo previsto. Los pesos ocupan 12,4 MB en int8 más 1,2 MB de tokenizador; el ejemplo de la model card utiliza únicamente numpy, tokenizers y safetensors, sin framework de deep learning.
- VRAM estimada en GPU: no disponible como cifra oficial. El cálculo es una media de vectores de 256 dimensiones en float32, con un pico de memoria proporcional al lote de textos; no es necesario cargar el modelo en GPU y, de hacerlo, 12,4 MB de pesos caben sobradamente en cualquier GPU consumer.
- GPU recomendadas: no aplica para carga de pesos; cualquier RTX, A100 o H100 puede ejecutar la operación con numpy/CUDA o un backend de inferencia estándar sin beneficio claro frente a CPU.
- Cabe en GPU consumer: sí, en cualquier modelo con más de 20 MB libres, de forma trivial.
- Opciones de despliegue: el ejemplo oficial usa `huggingface_hub.snapshot_download` + `tokenizers` + `safetensors.numpy`; la librería declarada en el Hub es `sentence-transformers`, aunque el modelo no es un transformer. No se menciona soporte específico de vLLM, TGI, llama.cpp ni Ollama.
- Latencia y rendimiento: no se han publicado cifras de latencia ni de throughput en la información disponible. El coste computacional por texto es una codificación WordPiece más una media de vectores de 256 dimensiones.
- Almacenamiento del índice: 256 dimensiones en float32 suponen 1 KB por documento; recortar a 128 dimensiones reduce el índice a la mitad.

## Comparativa con modelos similares

| Aspecto | bina-embed-fa-12m (256d int8) | minishlab/blink-multilingual-64M | minishlab/potion-multilingual-128M | intfloat/multilingual-e5-small |
|---|---|---|---|---|
| Arquitectura | Estático (Model2Vec) | Estático (Model2Vec) | Estático (Model2Vec) | Transformer (118M) |
| Parámetros | 12,3 M | 64 M | 128 M | 118 M |
| Tamaño en disco | 12,4 MB + 1,2 MB tokenizador | ~256 MB | 488,6 MB | ~470 MB |
| Idiomas declarados | fa, en | Multilingüe | Multilingüe | Multilingüe |
| Media 30 tareas MTEB 2.28.4 | 54,27 | 54,94 | 47,31 | 61,75 |
| FaMTEB (16) | 59,49 | 58,70 | 55,58 | 63,10 |
| Tatoeba (pes–eng) | 61,96 | 84,81 | 53,42 | 86,26 |
| Licencia | Apache 2.0 | no disponible en la información proporcionada | no disponible en la información proporcionada | no disponible en la información proporcionada |
| Disponibilidad | Hub de Hugging Face (44 descargas, 3 likes) | Hub de Hugging Face | Hub de Hugging Face | Hub de Hugging Face |

Frente a blink-multilingual-64M, bina-embed-fa-12m está al mismo nivel en la media de 30 tareas (54,27 frente a 54,94) con un tamaño de pesos unas 20 veces menor, pero es claramente inferior en minería de textos paralelos (61,96 frente a 84,81) y ligeramente inferior en NanoBEIR. Frente a potion-multilingual-128M, supera en las tres suites con un tamaño unas 40 veces menor. Frente a `multilingual-e5-small` (transformer de 118 M, ~470 MB), pierde en las tres suites (7,5 puntos en la media), pero a cambio funciona en CPU sin atención y con un tamaño 38 veces menor.

## Limitaciones y advertencias

- Pérdida de orden de las palabras: al ser un promedio de vectores de token sin posiciones, frases que comparten vocabulario pero con papeles distintos pueden puntuar alto; es un defecto estructural, no un problema de entrenamiento.
- Rendimiento débil en minería de textos paralelos persa-inglés: 61,96 en Tatoeba, frente a 84,81 de blink-multilingual-64M y 93,62 del profesor; no es adecuado para alinear corpus paralelos.
- Solo dos idiomas: persa e inglés. Otros idiomas no están soportados y producen, en buena medida, tokens desconocidos.
- Entradas vacías o con solo tokens desconocidos: el modelo devuelve un vector cero; hay que descartar esos vectores al construir índices.
- Límite de 512 tokens: los textos más largos se truncan y deben trocearse en fragmentos; el recorte a 128 dimensiones reduce la precisión (media de 51,71 frente a 54,27).
- Reproducibilidad del índice: hay que fijar la misma revisión del modelo para documentos y consultas, y reconstruir el índice si cambian tokenizador o pesos. El autor verifica el hash SHA-256 de `normalizer.py` en el ejemplo de uso; conviene replicar esa comprobación.
- Licencia Apache 2.0: permite uso comercial sin restricciones destacadas; aun así, debe conservarse el aviso de licencia y atribución.
- Sesgos: no se publica ningún análisis de sesgos en la información disponible. Los datos de entrenamiento (Wikipedia fa/en, FineWeb2-HQ, FineWeb-Edu) pueden introducir sesgos de procedencia y de idioma, y el contexto persa de las fuentes abiertas es menor que el inglés.
- Adopción incipiente: 44 descargas y 3 likes en el Hub; el modelo se publicó el 12 de diciembre de 2026, por lo que hay poca evidencia externa independiente sobre su comportamiento en producción.
- El alcance del recuento de parámetros del Hub no está verificado; las cifras de tamaño proceden de la model card (12,4 MB de pesos int8), no del recuento del Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SamModelLab/bina-embed-fa-12m
- Profesor principal: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- Profesor secundario para el objetivo relacional: https://huggingface.co/BAAI/bge-m3
- Modelo comparable mencionado: https://huggingface.co/minishlab/blink-multilingual-64M
- Modelo comparable mencionado: https://huggingface.co/minishlab/potion-multilingual-128M
- Modelo comparable mencionado: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset de entrenamiento mencionado: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset de entrenamiento mencionado: https://huggingface.co/datasets/epfml/FineWeb2-HQ
- Dataset de entrenamiento mencionado: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper de Model2Vec: no disponible en la información proporcionada
- Repositorio de código, demo o blog del autor: no disponible en la información proporcionada

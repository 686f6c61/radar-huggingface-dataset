# scrubghetti/NanoSig-Ettin-150M

## Resumen

NanoSig-Ettin-150M es un codificador de estilo de escritura de 768 dimensiones desarrollado por scrubghetti, obtenido mediante ajuste fino del Ettin Encoder 150M de JHU CLSP (licencia MIT). Con 149.014.272 parámetros, su propósito es transformar colecciones de documentos en vectores que capturen la firma estilométrica de un autor, no su temática. Se distribuye bajo licencia Apache 2.0 y está orientado exclusivamente al inglés.

El modelo se basa en la arquitectura ModernBERT y se entrenó por destilación de conocimiento desde cuatro profesores especializados en similitud de estilo (LUSR, StyleDistance, LUAR-CRUD y STAR), combinando objetivos de coincidencia de embeddings, similitud por pares, pares de textos de una misma cuenta y 64 características estilométricas. El conjunto de entrenamiento reúne 81.000 textos de validación y 5.069 de validación, procedentes de Reddit, Hacker News, Goodreads, GitHub, Bluesky, Cosmopedia, FineWeb-Edu y Gutenberg English.

Su relevancia actual radica en que ofrece una alternativa ligera (0,6 GB de repositorio) para tareas de agrupación y recuperación basadas en estilo, con un pipeline de preprocesado bien definido (fragmentación en bloques de 1.022 tokens, promedio de estados ocultos y similitud coseno) y advertencias explícitas sobre sus límites, especialmente la prohibición de usarlo como prueba de autoría o de generación por IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder) |
| Parametros totales | 149.014.272 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible de forma explícita; el pipeline de referencia fragmenta en bloques de 1.022 tokens con CLS y SEP |
| Tipos de cuantizacion | No disponible (pesos safetensors en precisión original; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, SHA-256 47bf3b7cd3870bdb413c7c71a9fbdd4856b3c5a95e098140a5d6f8094f6bc48c) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT independiente, ajustado a partir de jhu-clsp/ettin-encoder-150m. El pipeline de referencia divide cada documento en hasta seis fragmentos consecutivos de 1.022 tokens, añade CLS y SEP y promedia los estados ocultos finales no rellenados, incluyendo los tokens especiales; después promedia los fragmentos por documento y los documentos por colección. La salida es un vector de 768 dimensiones que debe compararse con similitud coseno. Cargar el modelo solo con AutoModel no aplica este pooling.

El entrenamiento se realizó durante 3 épocas con AdamW, tasa de aprendizaje máxima del encoder de 1e-4 y decaimiento de peso de 0.01. Se usaron cuatro profesores compartidos (LUSR, StyleDistance, LUAR-CRUD y STAR) para destilar embeddings y similitudes por pares, junto con objetivos adicionales sobre pares de textos de una misma cuenta y 64 características estilométricas. Los datos cubren 81.000 textos de entrenamiento y 5.069 de validación, con separación de cuentas dentro de cada fuente en los cinco primeros conjuntos (Reddit, Hacker News, Goodreads, GitHub y Bluesky) y filtrado de textos cortos y duplicados en las fuentes en streaming (Cosmopedia, FineWeb-Edu y Gutenberg English). La model card advierte de que no se conservaron los manifiestos exactos de filas ni las revisiones de los profesores, por lo que la receta no permite una reproducción bit a bit.

## Capacidades

- Extracción de embeddings de estilo de escritura (feature-extraction) con vectores de 768 dimensiones.
- Agrupación (clustering) y recuperación (retrieval) de textos por similitud estilística mediante similitud coseno.
- Procesamiento de colecciones de documentos: acepta listas de documentos y devuelve un vector por colección.
- Comparación de estilo entre autores o cuentas dentro de un mismo pipeline de preprocesado.
- Captura de rasgos estilométricos (64 características usadas como objetivo auxiliar durante el entrenamiento).
- No es un modelo generativo: no produce texto, no hace razonamiento, no soporta tool calling ni agentes.
- Sin capacidades multilingües: entrenado y orientado al inglés.
- No dispone de modo de pensamiento ni de capacidades de visión o audio.

## Casos de uso

- Agrupación de cuentas o autores por estilo: el modelo permite generar un vector por colección de textos de una cuenta y aplicar clustering para explorar grupos de escritura similar, útil en análisis de comunidades en foros o redes.
- Recuperación de textos con estilo parecido: dado un documento de consulta, se puede buscar en un corpus los fragmentos con mayor similitud coseno para estudios de estilo o detección de plantillas.
- Análisis de estilometría en investigación lingüística: los vectores de 768 dimensiones sirven como representación compacta para estudiar variación de estilo entre géneros (reseñas, comentarios técnicos, prosa literaria) sin entrenar un modelo desde cero.
- Exploración de corpus de discusión en línea: con datos de Hacker News o Bluesky, se pueden comparar estilos de comentarios entre comunidades o periodos, siempre dentro del mismo pipeline de preprocesado.
- Detección de textos plantilla o generados de forma masiva: aunque la model card prohíbe usarlo como prueba de autoría o de uso de IA, puede emplearse como señal exploratoria para localizar grupos de textos con estilo casi idéntico.
- Filtrado y deduplicación estilística en pipelines de datos: al ser un encoder de 150M parámetros y 0,6 GB, se puede integrar en procesos de curación de datasets para agrupar documentos con firma de escritura similar.
- Servicio de embeddings en producción ligera: es compatible con text-embeddings-inference y endpoints, lo que permite desplegarlo como servicio de extracción de características con requisitos de memoria reducidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,6 GB en safetensors; con 149M parámetros en fp32 se requieren aproximadamente 0,6 GB de pesos, más memoria para activaciones y lotes. No se documentan cifras oficiales de VRAM.
- GPU recomendadas: no disponible. Por tamaño, cabe en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090, y también en aceleradores de datacenter (A100, H100) si se necesita alto throughput.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (149M parámetros); no se especifica una lista oficial de GPU validadas.
- Opciones de despliegue: transformers (con el código local encoder.py), text-embeddings-inference y endpoints compatibles según los tags del Hub. No se mencionan llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput estimados: no disponible. La model card solo describe una prueba de humo en CPU con versiones fijadas (torch 2.7.1, numpy 2.5.5, safetensors 0.8.0, huggingface_hub 0.36.2, transformers 4.57.3) y señala que son normales pequeñas diferencias entre hardware y versiones de librerías.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NanoSig-Ettin-150M | 149.014.272 | Fragmentos de 1.022 tokens (hasta 6 por documento) | Embeddings de estilo | Apache 2.0 | Hugging Face |
| jhu-clsp/ettin-encoder-150m (modelo base) | 150M (aproximado, según nombre) | No disponible | Encoder general | MIT | Hugging Face |
| LUSR | No disponible | No disponible | Similitud de estilo | No disponible | Hugging Face |
| StyleDistance | No disponible | No disponible | Similitud de estilo | No disponible | Hugging Face |
| LUAR-CRUD | No disponible | No disponible | Similitud de estilo | No disponible | Hugging Face |
| STAR | No disponible | No disponible | Similitud de estilo | No disponible | Hugging Face |

Los cuatro últimos se emplearon como profesores durante la destilación, por lo que son la referencia natural de comparación, aunque la información disponible no incluye sus especificaciones completas ni resultados de benchmarks.

## Limitaciones y advertencias

- La similitud coseno alta no es una probabilidad calibrada de autoría común; el tema, las citas, las plantillas, la longitud del documento y los cambios de estilo de un autor afectan al resultado.
- No debe usarse por sí solo para identificar a una persona ni para decidir si alguien ha usado IA.
- Los vectores solo son comparables dentro del mismo modelo y del mismo pipeline de preprocesado.
- El entrenamiento está orientado al inglés; el rendimiento puede variar en otros idiomas, dialectos o comunidades.
- Las etiquetas de cuenta son proxies de autor, no identidades verificadas; además, una misma persona puede usar varias cuentas.
- En las fuentes en streaming, distintos extractos de un mismo libro pueden aparecer en entrenamiento y validación.
- No se conservaron los manifiestos exactos de filas ni las revisiones de los profesores, por lo que la receta de datos no es reproducible bit a bit.
- La carga con AutoModel no aplica el pooling de referencia; es necesario usar el código local encoder.py, que debe revisarse antes de ejecutarse.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de uso de cada conjunto de datos de origen.
- El modelo no es generativo y no sirve para tareas de razonamiento, código, matemáticas ni diálogo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scrubghetti/NanoSig-Ettin-150M
- Modelo base Ettin Encoder 150M: https://huggingface.co/jhu-clsp/ettin-encoder-150m
- Profesor LUSR: https://huggingface.co/rrivera1849/LUSR
- Profesor StyleDistance: https://huggingface.co/StyleDistance/styledistance
- Profesor LUAR-CRUD: https://huggingface.co/rrivera1849/LUAR-CRUD
- Profesor STAR: https://huggingface.co/AIDA-UPM/star
- Dataset Reddit (jed-lee/mirm_style_datasets): https://huggingface.co/datasets/jed-lee/mirm_style_datasets
- Dataset Hacker News: https://huggingface.co/datasets/open-index/hacker-news
- Dataset Goodreads: https://huggingface.co/datasets/vngclinh/goodreads-reviews
- Dataset GitHub issues: https://huggingface.co/datasets/open-index/open-github-issues
- Dataset Bluesky: https://huggingface.co/datasets/withalim/bluesky-posts
- Dataset Cosmopedia: https://huggingface.co/datasets/HuggingFaceTB/cosmopedia
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset Gutenberg English: https://huggingface.co/datasets/sedthh/gutenberg_english
- Artículo arXiv referenciado en los tags: arxiv:2606.31741 (no se dispone de URL verificada en la información proporcionada)

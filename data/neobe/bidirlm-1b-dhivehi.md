# Neobe/BidirLM-1B-dhivehi

## Resumen

BidirLM-1B-dhivehi es un modelo de embeddings de frases (sentence-transformers) desarrollado por Neobe mediante ajuste fino de BidirLM/BidirLM-1B-Embedding sobre datos en dhivehi (escritura thaana) y pares dhivehi-inglés. Se dirige a tareas de recuperación de información, búsqueda semántica, RAG y emparejamiento bilingüe dhivehi↔inglés, un ámbito con muy poca cobertura de modelos abiertos frente a la mayoría de modelos de embeddings centrados en inglés.

El modelo tiene aproximadamente 1.000 millones de parámetros (999.885.952 según los metadatos del Hub), produce vectores de 1.152 dimensiones y se distribuye con los pesos en bfloat16, ocupando unos 2 GB en el repositorio. Su relevancia práctica reside en que mejora de forma notable la búsqueda en dhivehi respecto a su modelo base (MRR@10 de 0,753 frente a 0,522 en búsqueda de noticias dhivehi) y permite consultas en inglés sobre documentos en dhivehi, con una precisión top-1 de 0,982/0,983 en NTREX-128.

Es un modelo de embedding puro, no un modelo generativo: no admite tool calling ni razonamiento multi-paso; su función es codificar consultas y documentos en un espacio vectorial común. La licencia deriva del modelo base, Gemma 3, y por tanto se rige por los Gemma Terms of Use.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de embeddings tipo BidirLM (codificador bidireccional de frases); detalles internos de capas y atención no disponibles |
| Parametros totales | 999.885.952 (~1,0 B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se publican en bfloat16; no se documentan variantes cuantizadas oficiales) |
| Idiomas soportados | dhivehi (dv, escritura thaana) e inglés (en) |
| Licencia | gemma (Gemma Terms of Use y Gemma Prohibited Use Policy) |
| Formato de pesos | safetensors (repo de 2,0 GB), con código personalizado incluido que requiere `trust_remote_code=True` |
| Dimension de embedding | 1152 |
| Libreria / etiqueta de pipeline | sentence-transformers / sentence-similarity (tambien feature-extraction y retrieval) |
| Modelo base | BidirLM/BidirLM-1B-Embedding |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de BidirLM/BidirLM-1B-Embedding, un codificador bidireccional de 1.000 millones de parámetros que genera representaciones de frase de 1.152 dimensiones. La model card no detalla la configuración de capas, el mecanismo de atención ni la longitud máxima de secuencia; sí indica que el código necesario para cargar el modelo (`trust_remote_code=True`) proviene del modelo base y está incluido en el propio repositorio, y que la arquitectura deriva de Gemma 3 (de ahí la licencia gemma).

El ajuste fino se realizó sobre pares de textos relacionados en dhivehi e inglés procedentes de noticias, preguntas y respuestas, textos legales, entradas de diccionario, Wikipedia, texto web, transliteraciones y frases paralelas. Entre los conjuntos públicos citados figuren wikimedia/wikipedia (dhivehi), d3b4g/dhivehi-corpus, cis-lmu/GlotCC-V1, HuggingFaceFW/fineweb-2 y varios datasets de alakxender (QA, resúmenes, historias, pares paralelos dhivehi-inglés, traducciones y pares de transliteración). El autor indica que los datos de evaluación quedaron fuera del entrenamiento y que los pesos se publican en bfloat16, la misma precisión a la que se midieron los resultados. No se documentan técnicas de RLHF/DPO, ni número total de tokens de entrenamiento, ni detalles de la función de pérdida o del esquema de muestreo.

El uso previsto incluye dos modos diferenciados: `encode_query`/`encode_document` para recuperación con asimetría consulta-documento, y `prompt_name="bitext"` en ambos lados para emparejamiento de frases dhivehi↔inglés.

## Capacidades

- Generación de embeddings de frase de 1.152 dimensiones para similitud semántica y recuperación (pipeline sentence-similarity, feature-extraction y retrieval).
- Búsqueda semántica en dhivehi (escritura thaana) sobre noticias, textos legales, Wikipedia y texto web.
- Emparejamiento bilingüe dhivehi↔inglés mediante `prompt_name="bitext"` en consulta y documento.
- Recuperación entre idiomas: consultas formuladas en inglés sobre corpus en dhivehi.
- Encodificación asimétrica consulta-documento (`encode_query`, `encode_document`) con soporte de batching.
- Integración con búsqueda híbrida combinando los vectores con BM25 por palabras clave.
- Compatible con endpoints (`endpoints_compatible`) y con flujos de RAG que requieran un recuperador multilingüe de bajo coste.
- No ofrece generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni razonamiento multi-paso: es exclusivamente un modelo de representación.

## Casos de uso

- Buscador de noticias en dhivehi: indexar titulares y cuerpos de artículos con `encode_document` y consultar con `encode_query`; la evaluación del autor en búsqueda de noticias dhivehi (titular → artículo) da un MRR@10 de 0,753 frente a 0,522 del modelo base.
- RAG sobre legislación maldiva con preguntas en inglés: codificar los artículos legales en dhivehi y recuperar los fragmentos relevantes para una pregunta en inglés; el autor reporta nDCG@10 de 0,361 frente a 0,153 del base en esta tarea, lo que permite construir un asistente legal con un LLM generativo posterior.
- Búsqueda híbrida en portales de contenido dhivehi: combinar el vector semántico con BM25; el autor midió una subida de MRR@10 de 0,753 a 0,778 al añadir BM25 en búsqueda de noticias.
- Deduplicación y agrupación de documentos bilingües: usar `prompt_name="bitext"` para alinear artículos, pares paralelos o entradas de diccionario dhivehi-inglés, útil en la curación de corpus de entrenamiento y en la construcción de memorias de traducción.
- Recuperación de traducciones y concordancias: dado un texto en dhivehi, recuperar frases paralelas en inglés del corpus (precisión top-1 de 0,982 en NTREX-128 dhivehi→inglés y 0,983 en inglés→dhivehi), por ejemplo para herramientas de traducción asistida o glosarios técnicos.
- Clasificación y filtrado semántico de contenido: generar embeddings de documentos dhivehi y aplicar similitud coseno frente a prototipos para moderación temática, detección de duplicados o etiquetado de categorías en pipelines de ingesta.
- Construcción de índices vectoriales para aplicaciones de servicio público: un único modelo de ~2 GB en bfloat16 permite desplegar recuperación en dhivehi en una GPU modesta, cubriendo casos como portales de salud, educación o administración local con contenido en thaana.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluación propia, no resultados oficiales de MTEB):

| Prueba | BidirLM-1B-dhivehi | Modelo base (BidirLM-1B-Embedding) |
|---|---:|---:|
| Búsqueda de noticias dhivehi, titular → artículo (MRR@10) | 0,753 | 0,522 |
| NTREX-128 dhivehi→inglés / inglés→dhivehi (precisión top-1) | 0,982 / 0,983 | 0,847 / 0,796 |
| Preguntas en inglés sobre texto legal en dhivehi (nDCG@10) | 0,361 | 0,153 |
| Búsqueda en inglés, NanoBEIR (nDCG@10) | 0,563 | 0,627 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de MTEB oficial, ya que el modelo no es generativo. El autor indica además que la búsqueda únicamente en inglés empeora ligeramente respecto al modelo base (0,563 frente a 0,627 en NanoBEIR).

## Requisitos de hardware

- VRAM estimada: aproximadamente 2 GB en bfloat16 según el autor para la inferencia del modelo; en fp32 serían unos 4 GB. El consumo crece de forma significativa con el tamaño del lote y la longitud de los documentos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para uso interactivo con lotes pequeños; en producción conviene una GPU de 16-24 GB (por ejemplo, L4, A10G, RTX 4090, A100 o H100) para procesar lotes de documentos largos.
- GPU de consumo: cabe holgadamente en tarjetas como RTX 3060 (12 GB), RTX 4070, RTX 4090 o incluso GTX 1660 (6 GB) con batching reducido; el autor recomienda lotes de alrededor de 8 para documentos largos.
- Opciones de despliegue: sentence-transformers con `trust_remote_code=True`; el código personalizado y la dependencia de Gemma 3 condicionan la compatibilidad con servidores de inferencia, por lo que no se documenta soporte verificado en vLLM, TGI, Ollama ni llama.cpp (no disponible).
- Latencia y throughput: no disponibles; el autor solo advierte que el coste de memoria crece rápido con el tamaño de lote y que en búsqueda híbrida conviene mantener lotes pequeños.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| Neobe/BidirLM-1B-dhivehi | ~1,0 B | 1152 | dhivehi, en | no disponible | gemma | Hugging Face |
| Neobe/embeddinggemma-300m-dhivehi | ~300 M (no disponible en detalle) | no disponible | dhivehi, en | no disponible | gemma (modelo Gemma 3 derivado) | Hugging Face |
| BidirLM/BidirLM-1B-Embedding (base) | ~1,0 B | 1152 | en (y datos multilingües no documentados) | no disponible | gemma | Hugging Face |

Respecto al modelo base, el ajuste de dhivehi sacrifica algo de rendimiento en inglés (NanoBEIR: 0,563 frente a 0,627) a cambio de mejoras sustanciales en dhivehi y en recuperación cruzada (noticias dhivehi: 0,753 frente a 0,522; pregunta en inglés sobre ley dhivehi: 0,361 frente a 0,153). La variante de 300 M de Neobe se presenta como alternativa más rápida y ligera (unos 1,2 GB de memoria según la model card), a costa de capacidad y calidad no detalladas. No se han encontrado otras alternativas especializadas en dhivehi con datos comparables; los modelos de embeddings multilingües generalistas no cuentan con resultados documentados en la información disponible.

## Limitaciones y advertencias

- La búsqueda en inglés empeora frente al modelo base (NanoBEIR nDCG@10: 0,563 frente a 0,627): si el caso de uso es mayoritariamente en inglés, el modelo base puede ser preferible.
- Los lotes grandes con textos largos consumen mucha memoria GPU; hay que limitar el tamaño de lote o fragmentar documentos.
- No es un modelo generativo: no produce respuestas, no razona y no ejecuta herramientas; debe combinarse con un LLM o un motor de búsqueda para completar un sistema RAG.
- Cobertura lingüística restringida a dhivehi (thaana) e inglés; otros idiomas no están soportados.
- No se documentan la longitud máxima de contexto ni el comportamiento ante consultas ambiguas, negaciones o tipos de documento no representados en el entrenamiento; riesgo de falsos positivos en consultas cortas o jerga técnica no presente en el corpus.
- Los resultados publicados proceden de la evaluación del propio autor y no de MTEB oficial ni de una revisión independiente.
- Licencia Gemma Terms of Use y Gemma Prohibited Use Policy: hay obligaciones de atribución y usos prohibidos definidos por Google, por lo que conviene revisar las condiciones antes de un uso comercial.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código incluido en el repositorio: evaluar el código antes de desplegarlo en entornos de producción.
- El repositorio no muestra tracción de la comunidad (0 descargas y 0 likes en el momento de la consulta), por lo que conviene validar el modelo con datos propios antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neobe/BidirLM-1B-dhivehi
- Modelo base: https://huggingface.co/BidirLM/BidirLM-1B-Embedding
- Alternativa ligera: https://huggingface.co/Neobe/embeddinggemma-300m-dhivehi
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- Datasets citados: https://huggingface.co/datasets/wikimedia/wikipedia, https://huggingface.co/datasets/d3b4g/dhivehi-corpus, https://huggingface.co/datasets/cis-lmu/GlotCC-V1, https://huggingface.co/datasets/HuggingFaceFW/fineweb-2, https://huggingface.co/datasets/alakxender/dhivehi-qa-dataset, https://huggingface.co/datasets/alakxender/dhivehi-qa-dataset-01, https://huggingface.co/datasets/alakxender/dhivehi-summaries, https://huggingface.co/datasets/alakxender/dhivehi-stories, https://huggingface.co/datasets/alakxender/dhivehi-english-parallel, https://huggingface.co/datasets/alakxender/dhivehi-english-translations, https://huggingface.co/datasets/alakxender/dhivehi-english-pairs-with-metadata, https://huggingface.co/datasets/alakxender/dhivehi-transliteration-pairs, https://huggingface.co/datasets/alakxender/dhivehi-translit-mixed

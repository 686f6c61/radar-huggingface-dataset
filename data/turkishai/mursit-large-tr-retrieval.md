# turkishai/Mursit-Large-TR-Retrieval

## Resumen
Mursit-Large-TR-Retrieval es un modelo de embeddings en castellano de la familia Mursit, desarrollado por NewMindAI y redistribuido en un repositorio de Turkish AI. Se basa en la arquitectura ModernBERT-large (403M parámetros) y está entrenado desde cero sobre un corpus de aproximadamente 112.700 millones de tokens predominantemente en turco, con un ajuste posterior específico para tareas de recuperación densa de información.

El modelo resuelve la búsqueda semántica en textos legales turcos: permite formular una pregunta con lenguaje cotidiano y recuperar la cláusula contractual o el artículo correspondiente, superando la dependencia de coincidencias léxicas exactas. Destaca por su especialización en el dominio jurídico, un tokenizador propio entrenado sobre documentos legales y una ventana de contexto de 2.048 tokens.

Es relevante ahora porque alcanza 56,87 en MTEB y 46,56 en Legal Score, con licencia Apache 2.0 y formatos safetensors y ONNX, lo que facilita su integración en pipelines RAG y en sistemas de búsqueda y contratación automatizada en turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT-large (transformer encoder) |
| Parametros totales | 403,6 M (403.629.056 pesos en metadatos Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | safetensors y ONNX; cuantizacion GGUF no indicada (existe referencia a base_model:quantized) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

Otras especificaciones: dimension del embedding 1.024, 28 capas, hidden size 1.024, FFN 2.624, 16 cabezas de atención de 64 dimensiones, ventana deslizante de 128 y vocabulario de 59.008 tokens.

## Arquitectura y entrenamiento
ModernBERT-large con atención alterna local y global, normalización previa a cada capa mediante RMSNorm, activaciones GeGLU en las capas MLP y embeddings posicionales rotatorios (RoPE) con θ=20.000. Emplea 28 capas, 1.024 de dimensión oculta y 16 cabezas de atención, con ventana de 128 tokens en las capas de atención local.

El preentrenamiento utilizó enmascaramiento de lenguaje (MLM) con probabilidad de enmascarado del 15% y una estrategia de enmascarado que la model card detalla parcialmente (80%). El corpus asciende a unos 112.700 millones de tokens: fuentes legales como Yargıtay (10,3M secuencias, ~3.430M tokens), Danıştay (151K secuencias, ~110M tokens) y tesis académicas YÖKTEZ (21,1M secuencias, ~9.610M tokens tras procesado DocsOCR); y fuentes generales en turco como FineWeb2 y CulturaX (~212M secuencias, ~96.170M tokens). Se aplicó deduplicación semántica con SemHash, filtrado de calidad de FineWeb, filtrado por URL y page-packing para los documentos de YÖKTEZ.

El ajuste posterior para embeddings se realizó mediante aprendizaje contrastivo sobre el conjunto MS MARCO-TR, y el tokenizador fue entrenado sobre documentos legales. No se indica en la información disponible el uso de RLHF o DPO.

## Capacidades
- Generación de embeddings de frase y documento para similitud semántica y extracción de características.
- Recuperación densa de información (dense retrieval) en turco, con especial énfasis en el dominio jurídico.
- Similitud semántica entre consultas en lenguaje coloquial y cláusulas contractuales formales.
- Bilingüe tr/en según los metadatos del modelo.
- Compatible con la librería sentence-transformers y con text-embeddings-inference.
- No se indican capacidades de generación de texto, visión, audio, tool calling ni agentes.

## Casos de uso
- Búsqueda de cláusulas contractuales: codificar una pregunta cotidiana como "¿quién paga el transporte?" y recuperar el artículo que atribuye el gasto al comprador, gracias a la ventana de 2.048 tokens y al ajuste contrastivo en el dominio legal.
- Asistentes jurídicos RAG: indexar sentencias de Yargıtay y Danıştay como embeddings y recuperar los pasajes más relevantes para alimentar un LLM generador.
- Atención al cliente en comercio electrónico: enlazar consultas de usuarios con condiciones de servicio y políticas de devolución mediante similitud densa.
- Sistemas de preguntas y respuestas sobre tesis académicas: usar los embeddings para localizar fragmentos de tesis YÖKTEZ relevantes a una consulta.
- Deduplicación y clasificación de documentos legales: calcular la similitud coseno entre fragmentos para detectar duplicados o agrupar textos por temática.
- Motor de búsqueda semántica multilingüe tr/en: combinar consultas en ambos idiomas sobre un corpus mixto aprovechando el soporte bilingüe.
- Evaluación y filtrado en pipelines de contratación automatizada: emparejar requisitos y ofertas mediante puntuaciones de similitud producidas por el modelo.

## Benchmarks y rendimiento
Solo se dispone de puntuaciones agregadas en la información proporcionada:

| Benchmark | Resultado |
|---|---|
| MTEB Score | 56,87 |
| Legal Score | 46,56 |

Las métricas declaradas en los metadatos son ndcg@10, mrr@10 y map@100. No se han publicado resultados desglosados por tarea ni comparativas numéricas con modelos concretos en la información disponible.

## Requisitos de hardware
- VRAM estimada: alrededor de 0,8–1,6 GB en pesos fp32 (403M parámetros) y aproximadamente 0,4–0,8 GB en fp16/bf16, más el consumo de activaciones y batch.
- GPU recomendadas: cualquier GPU con 4 GB o más; RTX 3060, RTX 4090, A100 y H100 son adecuadas según el volumen de peticiones.
- Cabe en GPU de consumo: sí, en cualquier tarjeta moderna con 4 GB o más de VRAM, incluso en fp32 para lotes pequeños.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (se declara compatibilidad con endpoints), ONNX Runtime y, presumiblemente, vLLM mediante backend de embeddings; no se detalla soporte de llama.cpp ni Ollama.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares
No se dispone de datos numéricos de modelos comparables en la información proporcionada.

| Modelo | Parametros | Contexto | MTEB | Legal Score | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mursit-Large-TR-Retrieval | 403M | 2.048 | 56,87 | 46,56 | Apache 2.0 | Hugging Face |
| Alternativas turcas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos: entrenado sobre corpus predominantemente turco con fuentes legales concretas (Yargıtay, Danıştay, YÖKTEZ, web general); el rendimiento fuera de esos dominios o registros puede degradarse.
- Riesgo de alucinación: como modelo de embeddings no genera texto, pero la recuperación puede devolver fragmentos léxicamente parecidos y semánticamente irrelevantes si la consulta es ambigua.
- Limitación de contexto: 2.048 tokens; documentos más largos deben trocearse antes de la codificación.
- Idioma: el uso principal es turco; el soporte de inglés no está cuantificado en los benchmarks disponibles.
- Licencia: Apache 2.0 permite uso comercial con atribución; el repositorio de Turkish AI indica que se deben citar los trabajos originales.
- Caveat de producción: el repositorio es una redistribución de newmindai/Mursit-Large-TR-Retrieval; conviene verificar la versión original y su fecha de actualización antes de desplegar.

## Enlaces
- Repositorio Hugging Face (redistribución Turkish AI): https://huggingface.co/turkishai/Mursit-Large-TR-Retrieval
- Modelo original: https://huggingface.co/newmindai/Mursit-Large-TR-Retrieval
- Modelo base: https://huggingface.co/newmindai/Mursit-Large
- Repositorio GitHub: https://github.com/newmindai/mecellem-models
- Espacio Hugging Face Mizan: https://huggingface.co/spaces/newmindai/Mizan
- Dataset MS MARCO-TR triplets: https://huggingface.co/datasets/newmindai/ms-marco-turkish-triplets
- Dataset EuroHPC-Legal: https://huggingface.co/datasets/newmindai/EuroHPC-Legal
- Dataset contract-retrieval: https://huggingface.co/datasets/newmindai/contract-retrieval
- Tarjeta interactiva: https://turkishai-blog.static.hf.space/kartlar/mursit-large-tr-retrieval.html
- Artículo: https://turkishai-blog.static.hf.space/posts/turkce-rag-arama.html
- Catálogo de modelos: https://turkishai-blog.static.hf.space/modeller.html
- Pappers referenciados: arxiv:2601.16018 y arxiv:2402.03216 (ModernBERT)
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

# Ramos-Ramos/harrier-oss-v1-27b

## Resumen

harrier-oss-v1-27b es un modelo de embeddings de texto multilingüe desarrollado por Microsoft, publicado originalmente bajo el identificador `microsoft/harrier-oss-v1-27b` y redistribuido en este repositorio por el usuario Ramos-Ramos con una corrección aplicada (referenciada en la discusión 3 del repositorio original). Se trata del miembro de mayor tamaño de la familia harrier-oss-v1, que también incluye variantes de 270M y 0,6B de parámetros. El modelo emplea una arquitectura decoder-only derivada de Gemma 3 (tag `gemma3_text`) y produce embeddings densos de 5.376 dimensiones mediante last-token pooling seguido de normalización L2.

El modelo resuelve el problema de generar representaciones vectoriales de alta calidad para tareas de recuperación de información, clustering, similitud semántica, clasificación, minería de bitextos y reranking en más de 90 idiomas. Su relevancia radica en que, según la model card, alcanza resultados state-of-the-art en el benchmark Multilingual MTEB v2 con una puntuación de 74,3 en la fecha de su lanzamiento, superando a las variantes menores de la misma familia (66,5 y 69,0 respectivamente).

Con 27.009.346.304 parámetros totales (según los pesos safetensors) y una ventana de contexto de 32.768 tokens, el modelo está pensado para escenarios de recuperación y búsqueda semántica de alta exigencia donde la precisión del embedding justifica el coste computacional de un modelo de este tamaño. La licencia MIT facilita su uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 text, `gemma3_text`) con last-token pooling y normalización L2 |
| Parametros totales | 27.009.346.304 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el ejemplo oficial usa `dtype="auto"`) |
| Idiomas soportados | Multilingüe: 90+ idiomas (af, am, ar, as, az, be, bg, bn, br, bs, ca, cs, cy, da, de, el, en, eo, es, et, eu, fa, fi, fr, fy, ga, gd, gl, gu, ha, he, hi, hr, hu, hy, id, is, it, ja, jv, ka, kk, km, kn, ko, ku, ky, la, lo, lt, lv, mg, mk, ml, mn, mr, ms, my, ne, nl, no, om, or, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, so, sq, sr, su, sv, sw, ta, te, th, tl, tr, ug, uk, ur, uz, vi, xh, yi, zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamaño del repo: 54,1 GB) |
| Dimension del embedding | 5.376 |
| Libreria | sentence-transformers / transformers |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only basada en Gemma 3 (tag `gemma3_text`), adaptada para producir embeddings de texto en lugar de generación autoregresiva. La representación se obtiene mediante last-token pooling sobre los estados ocultos finales, con gestión explícita del padding (izquierdo o derecho) para seleccionar el token correcto, seguida de normalización L2 que permite calcular similitudes mediante producto escalar. El resultado es un vector denso de 5.376 dimensiones.

El entrenamiento se realizó con objetivos de aprendizaje contrastivo sobre una mezcla a gran escala de datasets multilingües que cubren diversas tareas (recuperación, clustering, similitud semántica, clasificación, bitext mining y reranking). Según la model card, las variantes de 270M y 0,6B incorporan adicionalmente destilación de conocimiento desde modelos de embedding mayores, aunque no se especifica si la variante de 27B se beneficia de esta técnica ni el número exacto de tokens de entrenamiento. Tampoco se detalla la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO (no aplicables habitualmente a modelos de embedding puros). El modelo soporta instrucciones de tarea mediante prompts preconfigurados (`web_search_query`, `sts_query`, `bitext_query`) o instrucciones personalizadas con el formato `Instruct: <tarea>\nQuery: <consulta>`.

## Capacidades

- Generación de embeddings densos de texto de 5.376 dimensiones para cualquier fragmento de hasta 32.768 tokens.
- Recuperación de información (retrieval) multilingüe con instrucciones de tarea específicas.
- Clustering y similitud semántica sobre textos en más de 90 idiomas.
- Clasificación de texto mediante representaciones vectoriales.
- Bitext mining (alineación de pares de frases entre idiomas).
- Reranking de resultados de búsqueda.
- Soporte de prompts de instrucción preconfigurados y personalizados para adaptar el embedding a la tarea.
- Compatible con `sentence-transformers`, `transformers` y `text-embeddings-inference`.
- No es un modelo generativo: no produce texto, tool calling ni razonamiento multi-step. Su salida es exclusivamente un vector de embedding.

## Casos de uso

- Búsqueda semántica multilingüe en producción: indexar un corpus documental en varios idiomas y recuperar pasajes relevantes ante consultas en cualquier idioma soportado, aprovechando la ventana de 32.768 tokens para indexar documentos largos sin truncar y el prompt `web_search_query` para alinear la consulta con el espacio de recuperación.
- Sistemas RAG (retrieval-augmented generation): generar embeddings de chunks de documentación técnica o bases de conocimiento para alimentar un LLM generativo, usando las 5.376 dimensiones para maximizar la precisión del recuperado antes de la generación.
- Clustering de grandes volúmenes de texto: agrupar noticias, tickets de soporte o reseñas en 90+ idiomas en clusters semánticos sin necesidad de traducción previa, gracias a la naturaleza multilingüe del espacio de embeddings.
- Deduplicación y near-duplicate detection: comparar embeddings normalizados mediante producto escalar para identificar documentos casi idénticos en corpus multilingües, útil en pipelines de limpieza de datos.
- Bitext mining para creación de corpus paralelos: alinear frases entre pares de idiomas usando el prompt `bitext_query`, facilitando la construcción de datasets de traducción automática.
- Reranking de resultados de motores de búsqueda léxicos: reordenar los top-K resultados de BM25 u otro retrieval inicial usando la similitud coseno entre query y documento con el embedding de 27B, mejorando la precisión final.
- Clasificación de texto zero-shot o few-shot: usar los embeddings como features de entrada para clasificadores ligeros (regresión logística, SVM) en tareas de moderación de contenido o enrutamiento de tickets.

## Benchmarks y rendimiento

Los únicos datos de benchmark publicados en la información disponible corresponden al Multilingual MTEB v2, comparando las tres variantes de la familia harrier-oss-v1:

| Modelo | Parametros | Dimension embedding | Max tokens | MTEB v2 Score |
|---|---|---|---|---|
| harrier-oss-v1-270m | 270M | 640 | 32.768 | 66,5 |
| harrier-oss-v1-0.6b | 0,6B | 1.024 | 32.768 | 69,0 |
| harrier-oss-v1-27b | 27B | 5.376 | 32.768 | 74,3 |

No se han publicado resultados desglosados por tarea (retrieval, STS, clustering, classification, bitext mining, reranking) ni comparaciones con modelos de otros desarrolladores en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (probablemente bf16/fp16): aproximadamente 54 GB solo para pesos, más overhead de activaciones y KV cache. Se recomienda un mínimo de 64-80 GB de VRAM para batches pequeños.
- GPU recomendadas: NVIDIA A100 80GB, H100 80GB, o múltiples GPU con tensor parallelism (2× A100 40GB o 2× RTX 4090 24GB con sharding). Para batches grandes o secuencias de 32.768 tokens, se recomienda H100 o A100 80GB.
- No cabe en una única GPU consumer (RTX 4090 24GB, RTX 3090 24GB) en precisión completa. Requeriría cuantización agresiva (no documentada oficialmente) o sharding multi-GPU.
- Opciones de despliegue: `sentence-transformers` (referencia oficial en la model card), `transformers` con pooling manual, `text-embeddings-inference` (tag `text-embeddings-inference`), y endpoints compatibles (tag `endpoints_compatible`). No se menciona soporte explícito de vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | MTEB v2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| harrier-oss-v1-27b | 27B | 32.768 | 5.376 | 74,3 | MIT | Hugging Face (repo original y espejo) |
| harrier-oss-v1-0.6b | 0,6B | 32.768 | 1.024 | 69,0 | MIT | Hugging Face |
| harrier-oss-v1-270m | 270M | 32.768 | 640 | 66,5 | MIT | Hugging Face |

No se dispone en la información proporcionada de datos de benchmarks ni especificaciones de modelos competidores de otros desarrolladores (por ejemplo, modelos de embedding multilingües de otros proveedores) para establecer una comparativa cruzada fiable. Los únicos puntos de comparación documentados son las variantes de la propia familia harrier-oss-v1.

## Limitaciones y advertencias

- Es un modelo exclusivamente de embedding: no genera texto, no soporta tool calling, no razona de forma multi-step y no produce respuestas en lenguaje natural.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí existe riesgo de recuperaciones semánticamente plausibles pero factualmente incorrectas si el corpus indexado contiene información errónea.
- Sesgos: no se documentan en la model card los sesgos conocidos del modelo base Gemma 3 ni del dataset de entrenamiento contrastivo. Al derivar de Gemma 3, puede heredar sesgos de género, culturales o geográficos presentes en dicho modelo.
- Limitaciones de contexto: aunque soporta 32.768 tokens, el rendimiento en documentos muy largos puede degradarse; no se publican curvas de rendimiento por longitud.
- Limitaciones de idioma: aunque se listan 90+ idiomas, no se especifica el rendimiento por idioma ni si todos tienen la misma calidad; los idiomas de bajos recursos podrían rendir peor.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificación y redistribución con atribución. No obstante, al derivar de Gemma 3, conviene verificar que los términos de la licencia original de Gemma 3 (Gemma Terms of Use) no impongan restricciones adicionales que prevalezcan sobre la MIT en el modelo derivado.
- Este repositorio es un espejo de terceros (`Ramos-Ramos/harrier-oss-v1-27b`) con una corrección aplicada; para producción se recomienda evaluar el repositorio original de Microsoft y verificar la integridad de los pesos.
- No se documentan tipos de cuantización oficiales ni recetas de despliegue en hardware limitado, lo que puede dificultar el despliegue en infraestructura modesta.
- El coste computacional de un modelo de 27B para embeddings es elevado en comparación con alternativas de 270M-0,6B; la ganancia de 5-8 puntos en MTEB v2 debe justificar el coste en el caso de uso concreto.

## Enlaces

- Repositorio Hugging Face (espejo): https://huggingface.co/Ramos-Ramos/harrier-oss-v1-27b
- Repositorio original de Microsoft: https://huggingface.co/microsoft/harrier-oss-v1-27b
- Discusión con la corrección aplicada: https://huggingface.co/microsoft/harrier-oss-v1-27b/discussions/3
- Variante 270M: https://huggingface.co/microsoft/harrier-oss-v1-270m
- Variante 0.6B: https://huggingface.co/microsoft/harrier-oss-v1-0.6b
- Leaderboard Multilingual MTEB v2: https://huggingface.co/spaces/mteb/leaderboard

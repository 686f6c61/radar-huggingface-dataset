# runelab-ai/kenning-turkish-legal-v1

## Resumen

Kenning Turkish Legal v1 (`runelab-ai/kenning-turkish-legal-v1`) es un modelo de embeddings de pesos abiertos especializado en recuperación semántica sobre texto jurídico turco: contratos, jurisprudencia (içtihat) y normativa (mevzuat). Lo desarrolla RuneLab y es un fine-tune de EmbeddingGemma 2 de Google, un modelo de texto de 271 millones de parámetros. Se publicó con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo resuelve un problema acotado: encontrar la cláusula, el artículo o la sentencia relevante dentro de un corpus jurídico turco grande. Frente al modelo base, mejora en 2,50 puntos de nDCG@10 en el conjunto Mizan Legal (48,44 → 50,94) y mantiene el rendimiento general en turco, inglés y multilingüe. Soporta embeddings Matryoshka (`truncate_dim=768`), lo que permite reducir la dimensión del vector sin reentrenar, y se integra con Sentence Transformers mediante los prompts oficiales de EmbeddingGemma 2.

Es relevante ahora porque es el primer fine-tune de EmbeddingGemma 2 para turco jurídico, publicado al día siguiente del lanzamiento del modelo base, y porque iguala a bge-m3 en recuperación jurídica (media legal de 50,94 frente a 51,14) siendo un modelo 271M mucho más ligero que alternativas multilingües de mayor tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder de EmbeddingGemma 2 (fine-tune), con embeddings Matryoshka |
| Parametros totales | 271.002.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada en la model card) |
| Idiomas soportados | tr, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria / pipeline | sentence-transformers / sentence-similarity |
| Modelo base | google/embeddinggemma-2 |
| Dimension de embedding | 768 (configuracion de evaluacion via `truncate_dim=768`) |
| Tamano del repo | 1,1 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de EmbeddingGemma 2 de Google: un encoder de texto de 271 millones de parámetros orientado a representaciones densas, con soporte nativo de embeddings Matryoshka y prompts por tarea (`task: search result | query: ...`). RuneLab parte de esos pesos y los adapta por fine-tuning al dominio jurídico turco, de modo que el modelo conserva el comportamiento general del original en turco, inglés y multilingüe.

La model card no detalla el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas como RLHF o DPO; tampoco indica estrategia de decodificación especulativa ni mecanismos de atención lineal. La evaluación se realiza con la tarea de recuperación sobre los conjuntos Mizan (Contracts, Caselaw, Regulation) descritos más abajo, usando el prompt de búsqueda de EmbeddingGemma 2 y vectores de 768 dimensiones.

## Capacidades

- Generación de embeddings para recuperación semántica (feature-extraction y sentence-similarity) sobre contratos, jurisprudencia y normativa turcos.
- Recuperación en dos fases típica de RAG: actúa como retriever de primer nivel que devuelve candidatos para un domino posterior.
- Soporte nativo de prompts de EmbeddingGemma 2 (`task: search result | query: ...`) para consultas de búsqueda.
- Embeddings Matryoshka: permite truncar la dimensión a 768 mediante `truncate_dim=768` manteniendo la configuración de evaluación.
- Multilingüe limitado a turco e inglés, con rendimiento general equivalente al del modelo base según el autor.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes: es exclusivamente un modelo de embeddings.

## Casos de uso

- Búsqueda semántica en contratos turcos: indexar cláusulas con embeddings de 768 dimensiones y recuperar las más cercanas a una consulta; el resultado de 81,27 nDCG@10 en Mizan Contracts indica buen comportamiento específico en este tipo documental.
- Primer nivel de RAG jurídico: usar el modelo como retriever que devuelve los k candidatos más relevantes para que un LLM genere la respuesta final con citas a mevzuat o içtihat.
- Búsqueda de jurisprudencia en herramientas de investigación legal: recuperar sentencias de Yargıtay análogas a una descripción libre de un caso, con revisión humana posterior (30,51 nDCG@10 en Caselaw).
- Localización de normativa aplicable: recuperar artículos de leyes y reglamentos relevantes para una consulta; en Regulation obtiene 41,04 frente a los 38,04 de bge-m3.
- Deduplicación y agrupación documental en expedientes: comparar embeddings de fragmentos para detectar cláusulas repetidas o versiones casi idénticas dentro de un corpus jurídico.
- Revisión documental asistida en despachos: generar una lista corta de pasajes candidatos a partir de un hecho descrito en lenguaje natural, con enlazado directo al documento fuente para validación humana.
- Clasificación y etiquetado mediante embeddings congelados: servir vectores a un clasificador ligero para categorizar cláusulas contractuales o tipos de decisión sin entrenar un modelo nuevo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en tareas de recuperación, nDCG@10 con dimensión 768:

| Conjunto de evaluacion | nDCG@10 (768d) |
|---|---|
| Mizan Legal (media de Contracts, Caselaw, Regulation) | 50.94 |
| Mizan Contracts (`newmindai/contract-retrieval`, test) | 81.27 |
| Mizan Caselaw (`newmindai/caselaw-retrieval`, test) | 30.51 |
| Mizan Regulation (`newmindai/regulation-retrieval`, test) | 41.04 |

Comparaciones declaradas por el autor:

- Modelo base EmbeddingGemma 2 en Mizan Legal: 48,44 → 50,94 con Kenning (+2,50 nDCG@10).
- bge-m3 en Mizan Legal: 51,14; Kenning queda en 50,94 (paridad), pero supera al modelo base en Regulation (41,04 vs 38,04) y Caselaw (30,51 vs 29,30) y queda por debajo en Contracts (81,27 vs 86,08).

## Requisitos de hardware

- Pesos completos de 271 millones de parámetros; el repo ocupa 1,1 GB en safetensors, lo que cabe holgadamente en GPU de 8 GB en precisión completa (fp16 implicaría unos 540 MB de pesos más activaciones y memoria del tokenizador).
- Cabe en cualquier GPU de consumo: RTX 3060 12 GB, RTX 3070, RTX 4070, RTX 4090 y superiores, así como en Apple Silicon (M-series) con Sentence Transformers o en CPU para cargas por lotes moderadas.
- Inferencia en servidor: se puede servir desde CPU si el throughput de ingesta no es crítico; en GPU, A10, L4, RTX 4090, A100 y H100 están sobradamente dimensionados.
- Opciones de despliegue: Sentence Transformers (vía oficial), pipelines de características de Transformers, endpoints compatibles (tag `endpoints_compatible`) y frameworks de indexación de vectores (FAISS, Qdrant, Milvus) para el índice. No constan conversiones oficiales a GGUF para llama.cpp ni despliegue en Ollama en la información disponible.
- Dependencias indicadas por el autor: `transformers==5.19.0`, `sentence-transformers==6.1.0`, además de `torchvision` y `pillow` para cargar modelos EmbeddingGemma 2.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Mizan Legal (nDCG@10) | Registro/idioma | Licencia |
|---|---|---|---|---|---|
| Kenning Turkish Legal v1 | 271M | no disponible | 50,94 (media de Contracts 81,27, Caselaw 30,51, Regulation 41,04) | Turco, inglés (jurídico turco) | Apache 2.0 |
| EmbeddingGemma 2 (base) | 271M | no disponible | 48,44 (2025/2026 según autor) | Multilingüe | Apache 2.0 (heredada) |
| bge-m3 | no disponible en la información proporcionada | no disponible | 51,14 en el conjunto Mizan Legal del autor; 86,08 en Contracts; 29,30 en Caselaw; 38,04 en Regulation | Multilingüe | no disponible en la información proporcionada |

Comparación sin métricas: Kenning Turkish Legal v1 parte de EmbeddingGemma 2, del mismo tamaño y licencia, y supera al base en su dominio específico. Frente a bge-m3 destaca por su menor número de parámetros (271M) y su buen comportamiento en normativa y jurisprudencia, aunque queda por detrás en contratos.

## Limitaciones y advertencias

- No debe usarse como sustituto de asesoramiento legal ni como base para decisiones legales automatizadas sin revisión humana, tal y como señala el propio autor.
- Sesgos conocidos: no se documentan análisis de sesgos; al estar entrenado sobre corpus jurídico turco, puede sobrerrepresentar terminología institucional de Turquía y penalizar formulaciones coloquiales.
- Riesgo de alucinación: al ser un modelo de embeddings no genera texto, pero una recuperación errónea (especialmente en Caselaw, con 30,51 nDCG@10) puede inducir respuestas incorrectas en pipelines RAG posteriores.
- Idiomas y cobertura: solo declarado para turco e inglés; no se han evaluado corpus jurídicos de otras jurisdicciones.
- Longitud de contexto y comportamiento con documentos largos: no disponibles; la truncación de contexto no está documentada y puede afectar la calidad de recuperación en textos extensos.
- Uso comercial: permitido bajo licencia Apache 2.0, sujeta a las obligaciones habituales de atribución.
- En usos generales de embedding en turco el autor advierte de que el modelo rinde a la par que el base, sin mejora; no es una opción adecuada para STS como objetivo principal ni para trabajo fuera del dominio jurídico.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`).

## Enlaces

- Hugging Face: https://huggingface.co/runelab-ai/kenning-turkish-legal-v1
- Página del modelo en RuneLab (EN): https://runelab.ai/en/models/kenning-turkish-legal
- Página del modelo en RuneLab (TR): https://runelab.ai/models/kenning-turkish-legal
- Artículo interactivo (EN): https://runelab.ai/en/blog/post/finding-the-right-clause
- Artículo interactivo (TR): https://runelab.ai/blog/post/dogru-maddeyi-bulmak
- Sitio del autor: https://runelab.ai
- Modelo base: google/embeddinggemma-2
- Conjuntos de evaluación citados: `newmindai/contract-retrieval`, `newmindai/caselaw-retrieval`, `newmindai/regulation-retrieval`

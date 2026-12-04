# Synlabs-ai/synrag

## Resumen

Synapse v2 es un codificador de texto multilingüe de 21,3 millones de parámetros que produce embeddings de 256 dimensiones, desarrollado por SynLabs (Synlabs-ai) como componente central de su motor de búsqueda synrag. Su propósito es la recuperación híbrida (BM25 + vectores) para pipelines de RAG y agentes de IA que se ejecutan en CPU convencional, sin necesidad de GPU. Se distribuye junto a un reranker ligero (Reranker v1, 65,8K parámetros) que reordena los resultados mediante interacción tardía (MaxSim).

El modelo no se publica como checkpoint de PyTorch o safetensors, sino en el formato binario propietario de synrag (`.synm`), cargable únicamente por el motor synrag, su SDK de Python y su servidor MCP. Está optimizado para alto rendimiento en inferencia CPU: el autor reporta unos 51.600 documentos por segundo en un Ryzen 5 7500F de 6 núcleos.

Es relevante para despliegues de recuperación de información en entornos sin GPU, especialmente en colecciones multilingües que incluyen lenguas de bajos recursos (kazajo, uzbeko, kirguís, tayiko) donde los modelos de embeddings grandes rinden peor. Su licencia es propia (synrag-community-license), no estándar de código abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de texto tipo transformer (detalles de capas y atención no disponibles) |
| Parametros totales | 21,3 M (Synapse v2); 65,8 K (Reranker v1) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato binario propio, no cuantizable por el usuario) |
| Idiomas soportados | Multilingüe: en, ru, uk, kk, uz, ky, tg, az, tr, de, es, fr, ar, fa, ur, hi, zh |
| Licencia | synrag-community-license (licencia propia, no estándar) |
| Formato de pesos | Binario propietario `.synm` (Synapse) y `.synr` (Reranker); no safetensors ni GGUF |
| Dimension de embedding | 256 |
| Tamano del repositorio | 0,1 GB (86 MB Synapse + 0,26 MB Reranker) |
| Plataforma | Linux x86-64 |

## Arquitectura y entrenamiento

Synapse v2 es un codificador de texto que genera representaciones vectoriales de 256 dimensiones por documento o consulta. El autor no detalla el número de capas, cabezas de atención ni la composición del corpus de entrenamiento. El modelo está diseñado explícitamente para combinarse con BM25 en un esquema de recuperación híbrida: la fusión de señales léxicas y vectoriales es parte del diseño, no un añadido posterior.

El Reranker v1 opera sobre los estados por token de Synapse mediante interacción tardía (MaxSim) y una cabeza aprendida de 65,8K parámetros entrenada sobre listas de candidatos generadas por BM25. Reordena los 30 mejores resultados con un coste declarado de aproximadamente 11,5 ms de CPU por consulta. No se especifica si hubo RLHF, DPO ni el volumen de tokens de entrenamiento.

## Capacidades

- Generación de embeddings de texto multilingüe para búsqueda semántica y recuperación de documentos.
- Recuperación híbrida: fusión de BM25 con vectores en el motor synrag.
- Reordenación de resultados mediante el reranker de interacción tardía (MaxSim).
- Indexación de colecciones de documentos, wikis, bases de conocimiento de soporte y código.
- Procesamiento de consultas en 18 idiomas, con énfasis en lenguas de bajos recursos de Asia Central y Cáucaso.
- Integración con agentes de IA a través de servidor MCP (`synrag-mcp`).
- API HTTP y SDK de Python para incrustar en pipelines propios.
- Inferencia en CPU sin GPU, con throughput declarado de ~51.600 documentos/s en 6 núcleos.
- No soporta tool calling, generación de texto ni razonamiento: es exclusivamente un modelo de recuperación.

## Casos de uso

- Búsqueda en bases de conocimiento internas: indexar wikis y documentación corporativa con synrag y consultar por similitud semántica en servidores sin GPU, aprovechando el throughput de ~51.600 documentos/s para reindexaciones frecuentes.
- RAG para agentes locales: el servidor MCP expone la búsqueda al agente, que recupera contexto citado de los documentos indexados; el reranker mejora la precisión de los 30 primeros resultados con ~11,5 ms por consulta.
- Atención al cliente automatizada: recuperación de artículos de soporte multilingües (español, inglés, árabe, hindi, etc.) para alimentar respuestas fundamentadas en documentación existente.
- Búsqueda multilingüe en lenguas de bajos recursos: colecciones en kazajo, uzbeko, kirguís o tayiko donde los modelos de embeddings grandes rinden peor según el autor.
- Búsqueda sobre código fuente: indexación de repositorios y consulta semántica de fragmentos de código dentro del mismo motor.
- Despliegue en portátiles y servidores modestos: el binario de 3 MB y los modelos de 86 MB permiten ejecutar recuperación completa en hardware sin GPU, útil para entornos de desarrollo o edge.
- Indexación a gran escala: el autor reporta 8,8 millones de pasajes de MS MARCO indexados en 2,4 minutos en un servidor y 7–10 ms por consulta.

## Benchmarks y rendimiento

Resultados declarados por el autor (nDCG@10 en particiones de test públicas; synrag en Ryzen 5 7500F de 6 núcleos, modelos transformer en RTX 5060 Ti):

| Sistema | Hardware | BEIR (SciFact, NFCorpus, FiQA) | MLQA (5 idiomas) | Belebele (14 idiomas) |
|---|---|---:|---:|---:|
| synrag + Synapse + reranker | CPU | 0,455 | 0,664 | 0,874 |
| Elasticsearch BM25 | CPU | 0,424 | 0,585 | 0,791 |
| Tantivy + Model2Vec (Rust) | CPU | 0,430 | 0,644 | 0,815 |
| multilingual-e5-small | GPU | 0,430 | 0,624 | no disponible |
| bge-small-en-v1.5 | GPU | 0,478 | 0,224 | no disponible |
| EmbeddingGemma | GPU | 0,503 | 0,658 | 0,852 |
| Elasticsearch + modelo de embeddings | GPU | 0,455–0,474 | 0,641–0,657 | 0,843–0,853 |

Velocidad declarada: FiQA (57,6K documentos) indexable en 1,6 s tras el arranque en 6 núcleos; los modelos de embeddings comparados tardan 60–282 s en GPU y de 16 min a 1,7 h en la misma CPU.

## Requisitos de hardware

- VRAM: no requiere GPU; inferencia exclusivamente en CPU.
- CPU: el benchmark de referencia usa un AMD Ryzen 5 7500F de 6 núcleos.
- Plataforma: Linux x86-64 (el motor synrag solo se distribuye para esta arquitectura).
- Almacenamiento: 86 MB para Synapse v2 y 0,26 MB para el reranker; el binario del motor ocupa 3 MB.
- Despliegue: instalador oficial (`install.sh`), SDK de Python (`pip install synrag`), servidor MCP (`uvx synrag-mcp`), API HTTP y Docker según la documentación del repositorio.
- Throughput declarado: ~51.600 documentos/s en embedding; 7–10 ms por consulta; ~11,5 ms por consulta para el reranker.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI: los pesos en formato `.synm` solo los carga el motor synrag.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Hardware | BEIR | MLQA | Belebele | Licencia | Formato |
|---|---|---:|---|---:|---:|---:|---|---|
| Synapse v2 + reranker (synrag) | 21,3 M | 256 | CPU | 0,455 | 0,664 | 0,874 | Propia (community) | `.synm` / `.synr` |
| multilingual-e5-small | No disponible | No disponible | GPU | 0,430 | 0,624 | no disponible | MIT (según modelo original) | safetensors |
| bge-small-en-v1.5 | No disponible | No disponible | GPU | 0,478 | 0,224 | no disponible | MIT (según modelo original) | safetensors |
| EmbeddingGemma | No disponible | No disponible | GPU | 0,503 | 0,658 | 0,852 | Gemma terms | safetensors |

Synapse destaca en eficiencia CPU y en cobertura de lenguas de bajos recursos, pero pierde frente a bge-small y EmbeddingGemma en inglés (0,02–0,05 nDCG) y frente a EmbeddingGemma en lenguas grandes como hindi, persa, ruso, árabe, turco y alemán. Los datos de parámetros y dimensión de los modelos comparados no se incluyen en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona dentro del motor synrag: los pesos en formato propietario no se pueden cargar con PyTorch, transformers ni otras herramientas estándar.
- Plataforma limitada a Linux x86-64.
- Rendimiento inferior a modelos transformer en inglés (0,02–0,05 nDCG por debajo de bge-small y EmbeddingGemma en GPU); en ArguAna, Synapse empeora ligeramente respecto a BM25 solo.
- Búsqueda translingüe débil: consultas y documentos en idiomas distintos rinden mal según el propio autor.
- Synapse sin BM25 está al nivel de Model2Vec y por debajo de los modelos transformer de embeddings.
- En lenguas grandes (hindi, persa, ruso, árabe, turco, alemán) EmbeddingGemma es superior; la ventaja multilingüe se concentra en lenguas de bajos recursos.
- Licencia propia no estándar: es necesario revisar `LICENSE.md` antes de uso comercial; no es una licencia de código abierto reconocida.
- No apta para decisiones sobre personas ni como modelo genérico de embeddings de frases fuera de synrag, según el uso previsto declarado por el autor.
- Riesgo de alucinación no aplica directamente (no genera texto), pero la recuperación puede devolver fragmentos irrelevantes que degraden la calidad del RAG si el corpus está mal indexado.
- No se detallan sesgos del corpus de entrenamiento ni la composición del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synlabs-ai/synrag
- Repositorio GitHub: https://github.com/Synlabs-ai/synrag
- Benchmarks: https://github.com/Synlabs-ai/synrag/blob/main/BENCHMARKS.md
- Web y documentación: https://ai.synlabs.pro
- SDK Python en PyPI: https://pypi.org/project/synrag/
- Servidor MCP en PyPI: https://pypi.org/project/synrag-mcp/
- Registro MCP: `io.github.Synlabs-ai/synrag`
- Instalador: https://ai.synlabs.pro/install.sh

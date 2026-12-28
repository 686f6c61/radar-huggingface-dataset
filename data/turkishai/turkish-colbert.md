# turkishai/turkish-colbert

## Resumen
Turkish-ColBERT es un modelo de recuperación de pasajes en turco basado en la arquitectura ColBERT (interacción tardía de múltiples vectores) y publicado bajo el identificador `turkishai/turkish-colbert` en Hugging Face. Se trata de una réplica de pesos del modelo original `ytu-ce-cosmos/turkish-colbert`, que parte del checkpoint `ytu-ce-cosmos/turkish-base-bert-uncased` y se afinó sobre 500.000 tripletas (consulta, pasaje positivo, pasaje negativo) procedentes de una traducción al turco del conjunto MS MARCO. El modelo resuelve el problema de la búsqueda semántica y la recuperación densa de pasajes en turco, un idioma con poca cobertura en los sistemas de embeddings multilingües genéricos.

El modelo está orientado a pipeline `sentence-similarity` y se utiliza como recuperador multi-vector: cada consulta y cada documento se representan como una matriz de embeddings por token que se comparan mediante MaxSim. Con 110.813.952 parámetros y un repositorio de 0,4 GB, es lo bastante pequeño para ejecutarse en GPU de consumo y para integrarse en pipelines de RAG en turco. La licencia MIT facilita su uso comercial, y la disponibilidad de formatos `safetensors` y de integración con Sentence Transformers y RAGatouille lo hace directamente desplegable.

La relevancia actual radica en que la mayoría de modelos de recuperación densa están entrenados o evaluados principalmente en inglés; Turkish-ColBERT cubre el hueco de la recuperación léxico-semántica en turco, incluyendo el tratamiento de la «i sin punto» (ı), un detalle de preprocesado crítico para el tokenizador uncased.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) con interacción tardía ColBERT |
| Parámetros totales | 110.813.952 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en `safetensors`; admisible cuantización genérica de BERT, sin valores publicados) |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | Safetensors (repositorio de 0,4 GB) |
| Librería | sentence-transformers (MultiVectorEncoder) |
| Pipeline | sentence-similarity / passage-retrieval |
| Modelo base | ytu-ce-cosmos/turkish-base-bert-uncased |
| Dimensión de embedding por token | 256 (según el ejemplo de la model card) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura ColBERT: un encoder tipo BERT que produce un embedding por cada token de la consulta y del documento, y una puntuación de relevancia calculada mediante MaxSim (para cada token de la consulta se toma el máximo de similitud con los tokens del documento y se suman). El checkpoint base es `ytu-ce-cosmos/turkish-base-bert-uncased`, un BERT base para turco con vocabulario uncased.

El ajuste fino se realizó sobre 500.000 tripletas (consulta, pasaje positivo, pasaje negativo) derivadas de la traducción al turco de MS MARCO (`parsak/msmarco-tr`). No se indica en la información disponible la composición exacta del dataset, el número total de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO (no procede en un modelo de recuperación). La innovación destacable es la interacción tardía, que permite recuperación de pasajes con mayor fidelidad léxica que los embeddings de frase únicos, y el preprocesado específico para el turco: convertir la «I» mayúscula a «ı» antes de pasar a minúsculas (`text.replace("I", "ı").lower()`) para compensar una incidencia conocida del tokenizador uncased.

## Capacidades
- Recuperación de pasajes (passage retrieval) en turco mediante puntuación MaxSim de múltiples vectores.
- Similitud semántica entre consultas y documentos (pipeline `sentence-similarity`).
- Generación de embeddings por token (multi-vector), no un único vector por frase.
- Integración con Sentence Transformers (`MultiVectorEncoder`) y con RAGatouille para pipelines de RAG.
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference`) y con endpoints de Hugging Face (tag `endpoints_compatible`).
- Soporte de búsqueda léxico-semántica sensible a términos exactos, útil en dominios con jerga o nombres propios.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es exclusivamente un modelo de representación y recuperación.

## Casos de uso
- Búsqueda documental en turco: indexar un corpus de documentos y recuperar los pasajes más relevantes para una consulta del usuario mediante MaxSim, aprovechando la representación por token para capturar coincidencias parciales.
- RAG sobre conocimiento en turco: usar el modelo como recuperador en un pipeline RAG para alimentar a un LLM generador con pasajes turcos relevantes, integrando vía RAGatouille.
- Atención al cliente en turco: recuperar respuestas de una base de conocimiento a partir de preguntas de usuarios, con preprocesado correcto de la «I» mayúscula para no degradar la recuperación.
- Búsqueda jurídica o administrativa: localizar artículos o cláusulas relevantes en documentación turca donde los términos exactos importan y los embeddings de frase únicos fallan.
- Evaluación de recuperación en turco: servir como sistema de referencia en experimentos sobre el conjunto `trmteb/tquad` u otros benchmarks de recuperación turcos.
- Filtrado previo en pipelines de clasificación: recuperar candidatos relevantes de un corpus grande antes de aplicar un modelo más costoso (reranker o generador).
- Búsqueda en catálogos y e-commerce en turco: encontrar productos o descripciones similares a una consulta del usuario con coincidencia léxica fina.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: los pesos son de 110.813.952 parámetros; en FP16 rondan 0,22 GB de pesos, y en FP32 unos 0,44 GB. Con overhead de activaciones y embeddings multi-vector, la huella práctica es de aproximadamente 1-2 GB en GPU.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM es suficiente; se puede ejecutar en RTX 3060, RTX 4060, RTX 4090, A100 o H100 sin problema. En A100/H100 el rendimiento estará limitado por el tamaño del corpus indexado, no por el modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna con 4 GB o más; también en CPU para cargas pequeñas.
- Opciones de despliegue: Sentence Transformers (MultiVectorEncoder), RAGatouille, Text Embeddings Inference (TGI), y Hugging Face Inference Endpoints (`endpoints_compatible`). No se ha publicado integración específica con vLLM, llama.cpp u Ollama (son orientados a modelos generativos).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| turkishai/turkish-colbert | BERT + ColBERT (multi-vector) | 110,8 M | No disponible | MIT | Hugging Face |
| ytu-ce-cosmos/turkish-colbert | BERT + ColBERT (multi-vector) | 110,8 M | No disponible | MIT | Hugging Face (original) |
| ytu-ce-cosmos/turkish-base-bert-uncased | BERT encoder | No disponible en la búsqueda | No disponible | No disponible | Hugging Face (modelo base) |

El modelo `turkishai/turkish-colbert` conserva los pesos del original `ytu-ce-cosmos/turkish-colbert`; la diferencia es la autoría de la ficha y los ejemplos, no la arquitectura ni el entrenamiento. Frente al BERT base sin ajuste, ColBERT añade la cabeza de recuperación multi-vector y el ajuste sobre tripletas de MS MARCO traducido, que es lo que le permite funcionar como recuperador de pasajes.

## Limitaciones y advertencias
- Requiere preprocesado manual de la «I» mayúscula a «ı» antes de pasar a minúsculas; omitir este paso degrada la calidad de la recuperación en consultas con mayúsculas (problema conocido del tokenizador uncased).
- Entrenado únicamente en turco; no está destinado a otros idiomas.
- Al ser un modelo de recuperación, puede devolver pasajes irrelevantes o alucinar relevancia cuando la consulta está fuera de dominio; no genera texto ni respuestas.
- La licencia MIT permite uso comercial, pero el autor pide citar el trabajo original (`ytu-ce-cosmos/turkish-colbert`) en lugar de la réplica.
- Es una copia del modelo original; para citas y trazabilidad debe referenciarse la versión de `ytu-ce-cosmos`.
- No hay datos publicados de benchmarks ni de longitud de contexto máxima, por lo que el comportamiento con pasajes muy largos no está documentado.
- La cuantización no está documentada específicamente para este modelo; cualquier cuantización aplicada debe validarse empíricamente para no degradar la puntuación MaxSim.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/turkishai/turkish-colbert
- Modelo original: https://huggingface.co/ytu-ce-cosmos/turkish-colbert
- Versión fuente (commit): https://huggingface.co/ytu-ce-cosmos/turkish-colbert/tree/d6cd4638259216e769feac1cacf6a3bc29c272ac
- Modelo base: https://huggingface.co/ytu-ce-cosmos/turkish-base-bert-uncased
- Dataset de entrenamiento (MS MARCO traducido): https://huggingface.co/datasets/parsak/msmarco-tr
- Dataset de evaluación (trmteb/tquad): https://huggingface.co/datasets/trmteb/tquad
- Paper de ColBERT: https://doi.org/10.48550/arXiv.2112.01488
- Incidencia conocida del tokenizador: https://github.com/huggingface/transformers/issues/6680
- Tarjeta interactiva de Turkish AI: https://turkishai-blog.static.hf.space/kartlar/turkish-colbert.html
- Artículo relacionado: https://turkishai-blog.static.hf.space/posts/turkce-rag-arama.html
- Otros modelos de Turkish AI: https://turkishai-blog.static.hf.space/modeller.html
- Licencia MIT: https://opensource.org/license/mit

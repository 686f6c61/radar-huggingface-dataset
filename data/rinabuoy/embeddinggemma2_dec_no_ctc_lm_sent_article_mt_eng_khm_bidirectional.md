# rinabuoy/embeddinggemma2_dec_no_ctc_lm_sent_article_mt_eng_khm_bidirectional

## Resumen

Este repositorio contiene un modelo derivado de EmbeddingGemma 2, la familia de modelos de embeddings de texto de Google basada en la arquitectura Gemma 2. El identificador del modelo (`embeddinggemma2_dec_no_ctc_lm_sent_article_mt_eng_khm_bidirectional`) sugiere un ajuste fino orientado a tareas de emparejamiento bilingüe inglés-jemer (khmer), con un decodificador sin CTC y un codificador bidireccional para similitud de frases y artículos. El autor del repositorio es el usuario `rinabuoy`, no Google, por lo que se trata de un derivado comunitario y no de un lanzamiento oficial.

El modelo cuenta con 270.609.432 parámetros según los pesos en safetensors, lo que lo sitúa en la gama de modelos de embeddings ligeros (~270M), aptos para inferencia en CPU y GPU de consumo. El repositorio ocupa 9,8 GB, un tamaño desproporcionado para el número de parámetros, lo que apunta a la presencia de múltiples checkpoints, optimizadores u otros artefactos de entrenamiento además de los pesos finales.

La relevancia de esta ficha es limitada: el modelo tiene 4 descargas, 0 likes, acceso restringido (gated) y no declara licencia, idiomas ni pipeline. Se documenta aquí como referencia técnica de un derivado comunitario de EmbeddingGemma 2, con las salvedades propias de un artefacto de muy baja adopción y metadatos incompletos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de EmbeddingGemma 2 (encoder bidireccional, sin CTC en el decodificador) |
| Parametros totales | 270.609.432 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/ONNX no publicadas) |
| Idiomas soportados | no disponible (el identificador sugiere ingles y jemer) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repo | 9,8 GB |
| Acceso | restringido (gated) |
| Descargas / likes | 4 / 0 |
| Fecha de creacion | 2026-12-06 |
| Fecha de actualizacion | 2026-12-09 |

## Arquitectura y entrenamiento

La etiqueta `embedding_gemma2_text` indica que el modelo parte de la arquitectura de embeddings de texto de Gemma 2, un transformer encoder que produce representaciones densas de frases y documentos. El sufijo `dec_no_ctc_lm_sent_article_mt_eng_khm_bidirectional` sugiere un ajuste fino con decodificador de lenguaje sin CTC (Connectionist Temporal Classification), objetivo de similitud de frases (`sent`) y artículos (`article`), y emparejamiento de traducción automática (`mt`) inglés-jemer (`eng_khm`) con codificación bidireccional.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o destilación. Tampoco hay documentación sobre innovaciones técnicas específicas (atención lineal, decodificación especulativa, etc.). El tamaño del repositorio (9,8 GB) frente a los ~1,1 GB que ocuparían los pesos en fp16 sugiere la inclusión de checkpoints intermedios u otros artefactos, pero no se puede confirmar sin acceso al repositorio.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación de información.
- Emparejamiento bilingüe inglés-jemer según el identificador del modelo (no confirmado por documentación).
- Codificación bidireccional de frases y artículos, orientada a tareas de sentence similarity y article matching.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta modo thinking, visión, audio ni otras capacidades multimodales.
- Capacidades multilingües: no disponibles más allá de la inferencia del identificador.

## Casos de uso

- Búsqueda semántica bilingüe inglés-jemer: el modelo generaría embeddings de consultas y documentos para recuperación por similitud coseno, adecuado por su tamaño contenido (~270M) que permite indexar grandes corpus en CPU.
- Deduplicación de artículos periodísticos: la codificación bidireccional de artículos permitiría detectar near-duplicates comparando embeddings, útil en pipelines de agregación de noticias.
- Emparejamiento de frases en traducción automática: el sufijo `mt_eng_khm` sugiere uso como componente de scoring en sistemas de MT inglés-jemer, evaluando similitud entre hipótesis y referencias.
- Clasificación de textos por similitud a prototipos: con embeddings de frases se pueden construir clasificadores zero-shot comparando con centroides de clases.
- Filtrado de contenido en pipelines de datos: embeddings de artículos para agrupar y filtrar temáticamente corpus multilingües antes del entrenamiento.
- Búsqueda dentro de aplicaciones de documentación: integración en bases vectoriales para RAG sobre documentación técnica en inglés y jemer, dado el bajo coste de inferencia del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,55 GB en fp16 (270M parámetros), ~1,1 GB en fp32. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: sí, en todas las GPU modernas e incluso en CPU para lotes pequeños.
- Opciones de despliegue: al ser un modelo de embeddings con pesos safetensors, es compatible con sentence-transformers, Hugging Face Transformers, vLLM (si la arquitectura es compatible), TGI y ONNX Runtime. No se han publicado conversiones a GGUF ni a Ollama.
- Latencia y throughput estimados: no disponibles. Por el tamaño, se espera throughput alto en GPU (miles de frases por segundo en lote) y decenas a cientos de frases por segundo en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (rinabuoy/embeddinggemma2...) | 270,6M | no disponible | no disponible | gated, 4 descargas |
| EmbeddingGemma (Google) | ~300M (aprox.) | no disponible | Gemma Terms of Use | público |
| BGE-M3 (BAAI) | ~568M | 8192 | MIT | público |
| multilingual-e5-small (Microsoft) | ~118M | 512 | MIT | público |

La comparación es orientativa: los datos de EmbeddingGemma oficial no están confirmados en la información disponible y este derivado no declara licencia ni contexto, lo que impide una comparación rigurosa de rendimiento.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial permitido; el acceso restringido añade una barrera adicional.
- Metadatos incompletos: sin pipeline, idiomas ni contexto documentados, la integración en producción requiere inspección manual del repositorio.
- Adopción prácticamente nula (4 descargas, 0 likes): sin validación comunitaria ni reportes de calidad.
- Riesgo de alucinación y sesgos: no evaluados; al ser un derivado comunitario sin model card, no hay análisis de sesgos publicado.
- El identificador sugiere un alcance muy específico (inglés-jemer, similitud de frases y artículos); su uso fuera de ese dominio no está garantizado.
- El tamaño del repo (9,8 GB) frente al de los pesos sugiere artefactos adicionales que pueden complicar el despliegue.
- Acceso gated: requiere aceptar condiciones en Hugging Face, lo que puede bloquear automatizaciones y CI/CD.

## Enlaces

- Hugging Face: https://huggingface.co/rinabuoy/embeddinggemma2_dec_no_ctc_lm_sent_article_mt_eng_khm_bidirectional
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.

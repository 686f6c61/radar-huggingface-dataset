# NooYume/breadcrumbs

## Resumen

Breadcrumbs v5 es un conjunto de modelos de recuperación de información (retrieval y reranking) desarrollado por el usuario NooYume para el proyecto Breadcrumbs: History Assistant, una extensión de Chrome con backend local que responde preguntas sobre el historial de navegación del propio usuario sin enviar datos a la nube. El paquete incluye tres componentes: un retriever de primera etapa basado en Snowflake/snowflake-arctic-embed-l-v2.0 (embeddings de dimensión 1024), un cross-encoder reranker afinado a partir de Alibaba-NLP/gte-reranker-modernbert-base y una cabeza LightGBM lambdarank que combina señales del cross-encoder con características temporales y de frecuencia de visita.

El modelo resuelve un problema concreto: la búsqueda semántica sobre historiales de navegación personales, donde las consultas son cortas, ambiguas y muy dependientes del contexto temporal ("la página del hotel que miré el martes"). Frente a un buscador léxico tradicional, la combinación retriever + reranker aprende a ordenar entradas del historial por relevancia respecto a una pregunta en lenguaje natural.

Es relevante para desarrolladores que construyen asistentes personales locales o sistemas RAG sobre datos privados, porque demuestra un pipeline completo (embedding, reranking y learning-to-rank) empaquetado con instrucciones de despliegue reproducibles. La licencia es de solo investigación, lo que limita su uso comercial. El repositorio ocupa 2,9 GB y los pesos están en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de tres etapas: bi-encoder (retriever), cross-encoder (reranker) y cabeza LightGBM lambdarank |
| Parametros totales | no disponible (el retriever deriva de arctic-embed-l-v2.0; el reranker de gte-reranker-modernbert-base; la cabeza LTR es un modelo de árboles) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | other / research-only (pesos derivados de MS MARCO y ORCAS, uso no comercial) |
| Formato de pesos | safetensors (retriever y reranker); LightGBM para la cabeza ltr-v5 |
| Dimension de embedding | 1024 (retriever) |
| Tamano del repositorio | 2,9 GB |
| Modelos base | Snowflake/snowflake-arctic-embed-l-v2.0 y Alibaba-NLP/gte-reranker-modernbert-base (ambos Apache-2.0) |

## Arquitectura y entrenamiento

El sistema sigue una arquitectura de recuperación en cascada. La primera etapa es un bi-encoder derivado de snowflake-arctic-embed-l-v2.0 que proyecta la pregunta y cada entrada del historial a un espacio de 1024 dimensiones, permitiendo una búsqueda por similitud vectorial rápida sobre todo el historial. La segunda etapa es un cross-encoder afinado desde gte-reranker-modernbert-base, que puntúa conjuntamente pregunta y candidato con atención completa, mejorando la precisión sobre el top-k del retriever. La tercera etapa es una cabeza LightGBM con objetivo lambdarank que recibe las puntuaciones del cross-encoder junto con características temporales y de frecuencia de visita, y produce el orden final.

El entrenamiento se realizó con búsquedas y páginas clicadas de ORCAS y MS MARCO, complementadas con historiales de navegación sintéticos. No se especifica en la información disponible el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO; al tratarse de modelos de ranking, el ajuste se orienta a objetivos de recuperación (contrastivos para el bi-encoder y lambdarank para la cabeza LTR). La innovación destacable es la combinación de señales semánticas con señales de comportamiento (hora, número de visitas) mediante learning-to-rank, algo poco habitual en pipelines RAG genéricos.

## Capacidades

- Recuperación semántica de entradas de historial de navegación a partir de preguntas en lenguaje natural.
- Reranking de candidatos mediante cross-encoder con puntuación conjunta pregunta-documento.
- Ordenación final con learning-to-rank que integra características temporales y de frecuencia de visita.
- Funcionamiento completamente local: no requiere llamadas a APIs externas.
- Integración con un modelo de respuesta Qwen (descargado aparte por el script del repositorio) para generar la respuesta final.
- Soporte exclusivo de inglés.
- No se documentan capacidades de tool calling, agentes, visión ni audio; el paquete es específico de retrieval y reranking.

## Casos de uso

- Asistente de historial personal: el retriever indexa todas las páginas visitadas y el reranker ordena los candidatos para responder preguntas como "¿qué artículo leí sobre Rust la semana pasada?", manteniendo los datos en la máquina del usuario.
- Búsqueda semántica sobre corpus privados: el pipeline puede reutilizarse para indexar notas, correos o documentos locales, sustituyendo el historial de navegación por otra colección y aprovechando el cross-encoder para mejorar la precisión del top-k.
- RAG local con privacidad estricta: al ejecutarse íntegramente en local junto con el modelo Qwen de respuesta, encaja en entornos donde no se permite enviar documentos a servicios en la nube (sanidad, legal, sector público).
- Reordenación de resultados en buscadores internos: la cabeza LTR puede adaptarse para incorporar señales de uso (clics, recencia) y mejorar el orden de resultados de una intranet.
- Investigación en learning-to-rank: el repositorio incluye documentación de decisiones y un informe de investigación que sirven como referencia reproducible para experimentos con lambdarank sobre características semánticas y de comportamiento.
- Prototipado de extensiones de navegador: el proyecto GitHub asociado proporciona scripts de descarga y configuración que permiten montar un asistente de historial funcional en pocos pasos, útil para validar ideas de producto antes de invertir en infraestructura.

## Benchmarks y rendimiento

| Conjunto de prueba | R@1 | R@10 |
|---|---|---|
| Historial real del autor, 140 preguntas cortas (solo agregados) | 0,79 | 0,84 |
| Historial sintético, validación cruzada | 0,83 | 0,94 |

No se han publicado resultados comparativos con otros modelos de retrieval o reranking en la información disponible, ni métricas de latencia o throughput.

## Requisitos de hardware

- El repositorio completo ocupa 2,9 GB, por lo que los pesos caben holgadamente en GPUs de consumo.
- VRAM estimada: no disponible de forma explícita; un bi-encoder de tipo arctic-embed-l y un cross-encoder ModernBERT de tamaño base deberían ejecutarse en GPUs con 8-16 GB de VRAM en precisión completa, y en menos con cuantización, aunque no se documentan cifras.
- GPU recomendadas: no disponible; por tamaño, una RTX 4090 o incluso GPUs de gama media serían suficientes para inferencia, pero no hay datos oficiales.
- Despliegue: el repositorio GitHub proporciona scripts propios (`./scripts/download-models`) y configuración mediante variables de entorno (`EMBEDDER`, `RERANKER`); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que además no aplican directamente a modelos de embedding y reranking.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Breadcrumbs v5 (este) | Retriever + reranker + LTR | no disponible | no disponible | research-only | Hugging Face, 0 descargas |
| Snowflake/snowflake-arctic-embed-l-v2.0 | Bi-encoder | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Alibaba-NLP/gte-reranker-modernbert-base | Cross-encoder | no disponible | no disponible | Apache-2.0 | Hugging Face |

La comparativa directa de rendimiento no está disponible: no se han publicado métricas de Breadcrumbs v5 frente a sus modelos base ni frente a alternativas como BGE o E5 en los mismos conjuntos de evaluación.

## Limitaciones y advertencias

- Licencia research-only: los pesos derivan de MS MARCO y ORCAS, con licencia de uso no comercial; no pueden usarse en productos comerciales sin autorización.
- Solo inglés: no hay soporte documentado para otros idiomas.
- Evaluación limitada: los resultados se basan en 140 preguntas del historial del propio autor y en historiales sintéticos, sin evaluación externa independiente.
- Riesgo de sobreajuste al dominio: el modelo está especializado en historiales de navegación; su rendimiento en otros corpus (documentos técnicos, correos) no está validado.
- Sesgos: al entrenarse con búsquedas y páginas de ORCAS y MS MARCO, puede heredar sesgos de esos conjuntos en cuanto a temas, fuentes y distribución lingüística.
- Riesgo de alucinación: el pipeline incluye un modelo generativo Qwen para la respuesta final; las respuestas pueden contener afirmaciones no respaldadas por las entradas recuperadas si no se aplica verificación.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; proyecto de investigación personal sin garantías de mantenimiento.
- Contexto máximo: no documentado, lo que dificulta planificar el tamaño de los fragmentos indexados.

## Enlaces

- Hugging Face: https://huggingface.co/NooYume/breadcrumbs
- Repositorio GitHub del proyecto: https://github.com/Adi-Ram123/Breadcrumbs-History-Assistant
- Licencia MS MARCO: https://microsoft.github.io/msmarco/
- Modelo base retriever: https://huggingface.co/Snowflake/snowflake-arctic-embed-l-v2.0
- Modelo base reranker: https://huggingface.co/Alibaba-NLP/gte-reranker-modernbert-base

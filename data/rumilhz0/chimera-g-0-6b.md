# Rumilhz0/Chimera-G-0.6B

## Resumen
Chimera-G-0.6B es un modelo de reranking (pipeline `text-ranking`) de 595 millones de parámetros desarrollado por el usuario Rumilhz0 como parte de la serie Chimera-G. Deriva mediante fine-tuning del modelo base Yuanbao-Reranker-0.6B de Tencent Yuanbao-Search Team y está pensado como un "juez de memoria" local y ligero para pipelines RAG de agentes de IA, en particular dentro del proyecto Chimera Memory. Se distribuye como un único fichero safetensors fusionado en BF16 y sin `lm_head`, listo para usar como modelo de ranking plug-and-play.

Su relevancia radica en que ofrece reranking listwise y puntuación de relevancia documental con una huella muy reducida (1,29 GB en BF16 y un tier recomendado de 4 GB de VRAM), con latencias medidas de 454 ms en p50 para 28 documentos sobre una RTX 3060 Laptop de 6 GB. Está orientado a escenarios de memoria de agente y selección de segmentos de contexto, donde el modelo puntúa y ordena candidatos recuperados antes de alimentar al LLM principal.

Pertenece a una serie más amplia de modelos de routing y memoria con licencia Apache 2.0, de la que forma parte este modelo junto con sus variantes de mayor tamaño (tier 2 y superiores, según la matriz de hardware del repositorio).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3 según los tags del Hub); trained como reranker listwise, pesos fusionados en BF16 sin `lm_head` |
| Parametros totales | 595.776.512 (aproximadamente 0,6B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; NF4 opcional mediante `bitsandbytes>=0.45.0` |
| Idiomas soportados | Chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (merged, sin `lm_head`); repo de 1,2 GB |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura transformer del base Yuanbao-Reranker-0.6B (etiquetado como familia Qwen3 en los tags del Hub), adaptada para producción de puntuaciones de relevancia en modo listwise y pointwise. Los pesos se distribuyen fusionados en precisión BF16 con la cabeza de lenguaje eliminada, de modo que el modelo emite directamente puntuaciones de ranking sin necesidad de generar texto.

El fine-tuning se ha realizado sobre el modelo base Yuanbao-Reranker-0.6B de Tencent Yuanbao-Search Team, presumiblemente con datos orientados a memoria de agente y segmentación de contexto (los tags incluyen `agent-memory`, `chimera-memory`, `listwise-reranking` y `text-ranking`), aunque el número de tokens de entrenamiento, la composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada. El autor declara que solo se distribuyen pesos limpios en `.safetensors` y ficheros de configuración, sin logs privados de usuario ni datasets propietarios.

## Capacidades
- Reranking de documentos en modo listwise y pointwise: ordena y puntúa candidatos recuperados por un retriever inicial.
- Juicio de memoria de agente: evalúa la relevancia y utilidad de segmentos de memoria almacenados para seleccionar qué entregar al LLM principal.
- Segmentación y selección de fragmentos en pipelines RAG (tarea "topic-switch", con rendimiento reportado de ROC-AUC 0,9936).
- Puntuación de relevancia binaria/document-level en inglés y chino.
- Funciona como modelo independiente, sin generación de texto (no genera respuestas, solo puntúa).
- No consta soporte de tool calling, function calling, razonamiento multi-paso ni modalidades de visión o audio.

## Casos de uso
- Selección de contexto en pipelines RAG de agentes: ordenar cientos de segmentos recuperados por un retriever denso o BM25 y entregar solo los top-k al LLM principal, reduciendo el contexto y los costes de decodificación con el reranker de 4 GB de VRAM.
- Gestión de memoria de agente a largo plazo: evaluar qué recuerdos almacenados (interacciones previas, hechos de usuario, notas) son relevantes para la petición actual en un sistema de memoria tipo Chimera Memory.
- Atención al cliente con base de conocimiento: reordenar artículos y fragmentos de FAQ antes de generar la respuesta, con soporte conjunto para chino e inglés.
- Segmentación de conversaciones largas: la tarea "topic-switch" (ROC-AUC 0,9936) permite puntuar y separar cambios de tema en hilos largos, útil para chunking semántico previo a la indexación.
- Deduplicación y filtrado de candidatos en búsqueda interna: puntuar resultados de búsqueda empresarial para descartar documentos irrelevantes antes de mostrarlos o antes de pasarlos a un modelo generativo.
- Gestión de contexto en copilotos de código: ordenar fragmentos de repositorio y documentación recuperados para ejecutar tareas de agentes de código, con la latencia p50 de 454 ms adecuada para uso interactivo.
- Filtrado de datos para entrenamiento o evaluación: usar el score del modelo como juez para filtrar pares consulta-documento en pipelines de fine-tuning de retrievers.

## Benchmarks y rendimiento
El autor publica resultados internos de su benchmark "Blind" y métricas de latencia en la model card. No se dispone de resultados en benchmarks estándar de reranking (como BEIR o MTEB) en la información proporcionada.

| Metrica | Valor | Contexto |
|---|---|---|
| Blind ROC-AUC | 0,9005 | Benchmark interno del autor |
| Blind ROC-AUC (1P) | 0,8992 | Subconjunto 1P del benchmark interno |
| Hard-split @Rec80% FP | 132 | Benchmark interno, split duro |
| Topic-Switch (ROC-AUC) | 0,9936 | Tarea de detección de cambio de tema |
| Latencia p50 | 454 ms | 28 documentos, RTX 3060 Laptop 6 GB |
| Latencia p95 | 5,00 s | 15 segmentos, RTX 3060 Laptop 6 GB |
| VRAM (BF16) | 1,29 GB | Inferencia en BF16 |

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,3 GB en BF16 (dato del autor); con cuantización NF4 se reduce por debajo de 1 GB.
- GPU recomendadas: toda GPU con 4 GB o más de VRAM; el tier recomendado del autor es "Tier 1 · 4 GB VRAM".
- Cabe en GPU de consumo: sí, incluidas RTX 3060 Laptop de 6 GB, RTX 3060/4060 de escritorio, RTX 4090 y GPUs Apple con Metal.
- Opciones de despliegue: servidor propio `chimera_g.server` (endpoints `/v1/rerank` y `/v1/spinal`) del repositorio `rumilhz/chimera-g`; al ser safetensors estándar de transformers, también puede cargarse con vLLM (para tareas de scoring) o `sentence-transformers` (cross-encoder) y cuantizarse con `bitsandbytes`.
- Latencia y throughput: p50 de 454 ms para 28 documentos y p95 de 5,00 s para 15 segmentos, medidos en una RTX 3060 Laptop de 6 GB en BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chimera-G-0.6B (este) | 0,596B | no disponible | Reranking listwise / judge de memoria de agente | Apache 2.0 | Hugging Face + GitHub |
| Yuanbao-Reranker-0.6B (base) | 0,6B | no disponible | Reranking textual | Apache 2.0 | Hugging Face |
| BGE-reranker-base | 0,278B | no disponible | Cross-encoder de reranking | MIT | Hugging Face |
| Qwen3-Reranker-0.6B | 0,6B | no disponible | Reranking multilingüe | Apache 2.0 | Hugging Face |

Comparativamente, Chimera-G-0.6B se distingue del base por el ajuste específico para memoria de agente y listwise reranking y por su empaquetado sin `lm_head`, pero los datos de comparación directa en benchmarks públicos no están disponibles.

## Limitaciones y advertencias
- Solo admite chino e inglés; no hay soporte declarado para castellano ni otros idiomas.
- No genera texto: es un modelo de puntuación y ranking, no un LLM completo; no puede usarse para generación.
- Los benchmarks publicados son internos ("Blind Benchmark", hard-split, topic-switch) y no comparables con BEIR/MTEB, por lo que las cifras de rendimiento están limitadas a su propio protocolo.
- La ventana de contexto no está publicada, lo que dificulta dimensionar la longitud máxima de los documentos o segmentos que se pueden puntuar en una pasada.
- Riesgo de sesgo propio del entrenamiento en chino e inglés y de los datasets del modelo base; el autor no documenta evaluaciones de sesgo.
- Riesgo de alucinación de relevancia: como juez de memoria puede puntuar alto documentos superficialmente similares; se recomienda validar con un set de evaluación propio.
- La licencia Apache 2.0 permite uso comercial sin restricciones, pero el modelo es una derivación de comunidad no afiliada ni respaldada por Tencent.
- El ecosistema de despliegue es reducido: el servidor recomendado (`chimera_g.server`) es propio del proyecto, con pocas estrellas y usuarios; conviene integrar el modelo en un stack estándar (transformers/sentence-transformers) para producción.
- El p95 de 5,00 s en 15 segmentos puede ser insuficiente para aplicaciones con requisitos estrictos de latencia en cargas grandes.

## Enlaces
- Hugging Face: https://huggingface.co/Rumilhz0/Chimera-G-0.6B
- Modelo base: https://huggingface.co/Yuanbao-Search/Yuanbao-Reranker-0.6B
- Repositorio del servidor: https://github.com/rumilhz/chimera-g
- Repositorio de memoria de agente: https://github.com/rumilhz/chimera-memory
- Documentación de la matriz de hardware: https://github.com/rumilhz/chimera-g#readme
- Paper o blog técnico: no disponible
- Demo: no disponible

# rohan21s/hintweave-memory

## Resumen

HintWeave Memory es un sistema de recuperación de memoria conversacional desarrollado por rohan21s. Su función es localizar, dentro de un historial de chat extenso, los mensajes antiguos que responden a una pregunta formulada en un turno posterior. No genera respuestas: devuelve los mensajes relevantes con una puntuación para que un modelo de lenguaje los utilice como contexto.

El sistema combina dos etapas de 65,3 millones de parámetros totales: un buscador de interacción tardía (estilo ColBERT, 33,2 M) y un reranker cross-encoder (32,0 M) que reexamina los 50 mejores candidatos junto con sus mensajes vecinos. Está afinado a partir de `answerdotai/answerai-colbert-small-v1` y `cross-encoder/ettin-reranker-32m-v1`, ambos con licencia Apache-2.0.

Es relevante porque resuelve un cuello de botella habitual en agentes conversacionales de larga duración: recuperar hechos mencionados muchas sesiones atrás sin depender de un LLM. Su tamaño reducido permite ejecutarlo en un portátil, y su media de 0,614 en las seis tareas de diálogo del benchmark LMEB (nDCG@10) supera la del mejor modelo individual del leaderboard a 30 de diciembre de 2026 según la ejecución del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: recuperador de interacción tardía (ColBERT) + reranker cross-encoder |
| Parametros totales | 65,3 M (33,2 M en la etapa de búsqueda + 32,0 M en la de re-verificación) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Consultas truncadas a 64 tokens; mensajes truncados a 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (tamaño del repo: 0,3 GB) |

## Arquitectura y entrenamiento

HintWeave Memory es un sistema de ranking en dos fases. La primera, de búsqueda, emplea interacción tardía (late interaction) al estilo ColBERT: compara cada token de la pregunta con cada token de cada mensaje del historial. La segunda, de re-verificación, es un cross-encoder que relee los 50 mejores candidatos junto con el mensaje inmediatamente anterior y posterior, aprovechando la estructura de sesión y turno (`session` y `turn` son campos obligatorios en la entrada) para desambiguar.

Ambas etapas se obtienen por fine-tuning de modelos base con licencia Apache-2.0: `answerdotai/answerai-colbert-small-v1` y `cross-encoder/ettin-reranker-32m-v1`. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El modelo está diseñado para operar junto a una librería auxiliar (`hintweave_memory`) que se descarga junto con los pesos del repositorio.

## Capacidades

- Recuperación de mensajes relevantes en historiales de conversación largos a partir de una pregunta en lenguaje natural.
- Puntuación de relevancia por mensaje (devuelve pares mensaje-puntuación ordenados).
- Ranking en dos etapas con re-verificación contextual de los candidatos vecinos.
- Codificación previa reutilizable (`memory.encode` + `memory.rank`) para hacer múltiples preguntas sobre un mismo chat sin recomputar embeddings.
- Uso de metadatos de sesión, turno, tiempo y hablante para mejorar el ranking.
- No es un modelo generativo: no produce respuestas, no hace tool calling ni razonamiento multi-paso por sí mismo.
- Soporte multilingüe: solo inglés.

## Casos de uso

- **Asistentes de memoria a largo plazo para chat**: el sistema indexa las sesiones previas de un usuario y, ante una nueva pregunta, recupera los mensajes concretos que contienen el dato (por ejemplo, quién cuida de la mascota durante un viaje). Encaja en arquitecturas RAG conversacional donde el LLM final solo recibe los fragmentos relevantes.
- **Agentes conversacionales de atención al cliente**: el modelo permite mantener el hilo entre interacciones separadas por días recuperando compromisos o preferencias expresadas anteriormente, gracias a los campos `session`, `turn` y `time`.
- **Búsqueda semántica sobre exportaciones de chats**: aplicaciones que procesan transcripciones de Slack, Discord o WhatsApp pueden usar HintWeave Memory para responder preguntas sobre el historial sin integrar un LLM completo.
- **Generación de contexto para LLM en producción**: insertar la recuperación del sistema como paso previo a la inferencia de un LLM permite reducir el tamaño del prompt y la factura de tokens, porque solo se envían los 3-50 mensajes candidatos en lugar del historial completo.
- **Evaluación de memoria en agentes**: al operar sobre las tareas estándar de LMEB (REALTALK, LoCoMo, TMD, LongMemEval, MemBench, ConvoMem), es útil como línea base reproducible en experimentos de investigación sobre memoria conversacional.
- **Indexación offline de corpus de diálogos**: la API `encode` permite precomputar representaciones de historiales enteros y servirlas posteriormente para búsquedas interactivas con latencias bajas en CPU.

## Benchmarks y rendimiento

Resultados reportados por el autor en las seis tareas de diálogo de LMEB (nDCG@10, MTEB 2.28.17). La columna "Mejor otro modelo" refleja la mejor puntuación entre los 106 modelos del leaderboard de MTEB a 30 de diciembre de 2026.

| Tarea | HintWeave Memory | Mejor otro modelo |
|---|---:|---:|
| REALTALK | 0.528 | 0.496 |
| LoCoMo | 0.608 | 0.565 |
| TMD | 0.354 | 0.384 |
| LongMemEval | 0.850 | 0.857 |
| MemBench | 0.712 | 0.765 |
| ConvoMem | 0.634 | 0.710 |
| Media de las seis | 0.614 | 0.599 |

El autor advierte de que la comparación no es como para como: HintWeave Memory es un sistema de dos etapas con reranker, mientras que casi todos los modelos del leaderboard son codificadores únicos. Solo se han ejecutado 6 de las 22 tareas de LMEB, y estos resultados no están aún cargados en el leaderboard.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos a 32 bits (65,3 M de parámetros, repo de 0,3 GB); cabe holgadamente en CPU.
- GPU recomendadas: el modelo está pensado para funcionar en portátil; no requiere A100 ni H100. Cualquier GPU con al menos 1-2 GB de VRAM es suficiente.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual (por ejemplo RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: `transformers` (>=5), `torch`, `safetensors` y la librería `hintweave_memory` descargada con `huggingface_hub.snapshot_download`. Compatible con `endpoints_compatible` según las etiquetas del repositorio.
- Latencia y throughput: no disponibles; el tamaño permite esperar latencias de milisegundos en CPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|
| HintWeave Memory | 65,3 M | 2-etapas (ColBERT + reranker) | Apache-2.0 | Hugging Face |
| DataScience-UIBK/uibk-embedding-v1 | 179 M | Codificador único | No disponible | Hugging Face (leaderboard MTEB) |
| answerdotai/answerai-colbert-small-v1 | No disponible | ColBERT de interacción tardía | Apache-2.0 | Hugging Face |
| cross-encoder/ettin-reranker-32m-v1 | 32 M | Cross-encoder | Apache-2.0 | Hugging Face |

Nota: el resto de modelos del leaderboard MTEB/LMEB no cuentan con datos comparables publicados en la información disponible.

## Limitaciones y advertencias

- **Tiempo relativo**: no maneja bien preguntas del tipo "¿de qué hablamos hace dos sesiones?". Según el autor, obtiene entre 0,00 y 0,12 en esas porciones de TMD porque no cuenta sesiones ni días.
- **Vínculos implícitos**: se pierden preferencias y pistas que no comparten semántica con la pregunta.
- **Solo inglés**: las preguntas se truncan a 64 tokens y los mensajes a 512, por lo que mensajes más largos pueden verse recortados.
- **Falso positivo garantizado**: el sistema siempre devuelve algo, incluso cuando el historial no contiene la respuesta; el consumidor debe filtrar por la puntuación.
- **No genera respuestas**: requiere integrarse con un LLM o aplicar reglas sobre los fragmentos recuperados.
- **Resultados propios sin validación externa**: los benchmarks reportados son de una única ejecución del autor y no están replicados en el leaderboard de MTEB.
- **Comparación no equitativa**: al ser un sistema de dos etapas, la comparación con codificadores únicos del leaderboard puede no reflejar el mismo coste computacional.
- **Licencia**: Apache-2.0 permite uso comercial; los modelos base implicados (`answerai-colbert-small-v1` y `ettin-reranker-32m-v1`) también son Apache-2.0.

## Enlaces

- Hugging Face: https://huggingface.co/rohan21s/hintweave-memory
- Paper de LMEB: https://arxiv.org/abs/2603.12572
- MTEB leaderboard (tarea LMEB): https://mteb-leaderboard.hf.space/benchmark/LMEB
- Modelo base etapa 1: https://huggingface.co/answerdotai/answerai-colbert-small-v1
- Modelo base etapa 2: https://huggingface.co/cross-encoder/ettin-reranker-32m-v1
- Referencia de comparación: https://huggingface.co/DataScience-UIBK/uibk-embedding-v1

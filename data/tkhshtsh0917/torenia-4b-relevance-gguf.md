# tkhshtsh0917/torenia-4B-relevance-GGUF

## Resumen
torenia-4B-relevance-GGUF es la exportación en formato GGUF (para llama.cpp) del modelo torenia-4B-relevance, un modelo de 4.841.450.496 parámetros desarrollado por el usuario tkhshtsh0917 y especializado en reranking de pasajes en japonés para pipelines de búsqueda y recuperación (retrieval). Su tarea concreta no es generar texto libre, sino emitir una puntuación de decisión para cada par pregunta-pasaje, indicando si el pasaje responde explícitamente al menos a una parte de la pregunta.

El modelo está diseñado como una "decision model" (interfaz propia de torenia, expuesta en llama.cpp mediante el endpoint `/v1/systemone`), y no como un modelo de chat convencional. La versión documentada es la v0.2.0, con pesos idénticos a la v0.3.0 del repositorio `torenia-4B-GGUF`; el autor recomienda migrar a esta última para nuevas descargas, manteniendo los pesos actuales si ya se dispone de ellos. La longitud máxima de entrada es de 2.048 tokens, incluyendo prompt y esquema.

Su relevancia radica en que ofrece una alternativa open source (licencia Apache 2.0) para reranking en japonés, con resultados de evaluación publicados sobre el split de desarrollo de Japanese MIRACL (MAP de 0,8324 y recall de positivos en la mitad superior del 89,02 % con Q8_0), superando a la base previa al entrenamiento torenia (Qwen3.5-4B, MAP 0,7674) y a una comparación exploratoria con Ruri v3 310M (MAP 0,7819). El tamaño del repo GGUF es de 53,9 GB, lo que indica la presencia de múltiples cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo transformer del que no se detalla arquitectura interna; el modelo base es Qwen3.5-4B segun la evaluacion) |
| Parametros totales | 4.841.450.496 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 2.048 tokens (maximo, incluyendo prompt y esquema; los excesos deben rechazarse) |
| Tipos de cuantizacion | GGUF; Q8_0 es la referencia recomendada; el repositorio contiene varias variantes (53,9 GB en total) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); existe exportacion BF16 en `tkhshtsh0917/torenia-4B-relevance` |

## Arquitectura y entrenamiento
El modelo es una especialización del modelo base torenia-4B-relevance, que a su vez parte de Qwen3.5-4B (citado en la evaluación como "Qwen3.5-4B before torenia training"). No se detalla en la información disponible la arquitectura interna (número de capas, atención, tipo de posición, etc.), ni el número de tokens de entrenamiento, la composición del dataset o si se empleó RLHF/DPO.

La innovación principal es la interfaz de decisión "torenia": en lugar de generar texto, el modelo recibe un estado (pregunta y evidencias) y un esquema de preguntas tipificadas (por ejemplo, `type: "noul"` con instrucciones y criterios true/false) y devuelve una puntuación por pasaje, que se utiliza para ordenar candidatos (campo `answers.q.noul`). El uso recomendado es puntuar un pasaje cada vez y presentar primero los más prometedores a un revisor humano. Los pipelines estándar de text-generation y sequence-classification de Transformers no implementan esta interfaz; se requiere el servidor llama.cpp con el endpoint `/v1/systemone` (probado con build 13368) o el código del repositorio `torenia`.

## Capacidades
- Reranking de pasajes en japonés: puntuación de relevancia de pares pregunta-pasaje mediante la interfaz de decisión torenia.
- Decisión booleana tipificada (`noul` u otros tipos de pregunta del esquema) con criterios false/true configurables por el usuario.
- Integración con búsqueda y recuperación: ordenación de resultados de un pool fijo de candidatos, preservando el orden de recuperación en caso de empate.
- Soporte de conversación (tag `conversational` en el Hub), aunque el uso documentado es el reranking.
- Compatibilidad con llama.cpp mediante el endpoint `/v1/systemone` y el cliente de ejemplo `examples/rank_passages.py`.
- En la v0.3.0 (mismos pesos) se añade, como función experimental, la sugerencia de orden para verificar afirmaciones en la fuente original ("single-source claim review"), documentada en la guía del proyecto.
- No se documentan capacidades de visión, audio, tool calling ni agentes.

## Casos de uso
- Reranking en motores de búsqueda interna en japonés: tras una recuperación inicial (BM25, embeddings o búsqueda híbrida), puntuar cada pasaje candidato con la interfaz de decisión y presentar primero los más prometedores al usuario o revisor.
- Asistencia a revisión documental: en flujos donde un analista debe verificar afirmaciones contra una colección de documentos, usar el modelo para ordenar los pasajes que contienen al menos parte de la respuesta, reduciendo el número de pasajes que revisar a mano.
- Sistemas de preguntas frecuentes con evidencia: dada una pregunta en japonés y un conjunto de fragmentos de manuales o bases de conocimiento, ordenar los fragmentos que responden explícitamente antes de mostrarlos, dejando la validación final a un humano.
- Filtrado de candidatos en pipelines RAG: como etapa de reranking previa a un generador, priorizando los pasajes más relevantes para reducir el contexto que se pasa al modelo de generación.
- Evaluación de calidad de corpus de recuperación: puntuar pares pregunta-pasaje anotados para medir o auditar la calidad de un conjunto de datos de búsqueda en japonés (la propia evaluación usó Japanese MIRACL dev con 738 preguntas y 7.663 pasajes juzgados).
- Verificación de afirmaciones en la fuente (v0.3.0, experimental): sugerir el orden en que un revisor debería comprobar afirmaciones contra los pasajes originales, como función adicional al ranking por relevancia.
- Investigación sobre reranking ligero: el modelo ocupa ~4,8 B de parámetros y cabe en una GPU de consumo en Q8_0, lo que permite experimentar con reranking en japonés sin infraestructura de gran escala.

## Benchmarks y rendimiento

Evaluación publicada sobre 738 preguntas de Japanese MIRACL dev (7.663 pasajes juzgados, 1.594 positivos), con Q8_0 como referencia:

| Modelo | Mean AP (MAP) | Recall de positivos en la mitad superior |
|---|---:|---:|
| torenia 4B relevance Q8_0 | 0,8324 | 89,02 % |
| Qwen3.5-4B antes del entrenamiento torenia, misma interfaz | 0,7674 | 84,76 % |
| Ruri v3 310M (similitud de embeddings) | 0,7819 | 83,06 % |

El autor indica una mejora predeclarada frente a la base de +0,0650 MAP (intervalo emparejado del 95 %: +0,0476 a +0,0823, 4.000 remuestreos de 647 grupos de preguntas conectados). La comparación con Ruri fue exploratoria. Estas métricas miden reranking dentro de un pool fijo de pasajes juzgados; no miden recuperación sobre índice completo, latencia ni ahorro de tiempo humano.

Advertencia sobre calibración: revisando la mitad superior por pregunta (redondeo al alza) se cubren 3.942 pasajes y se pierden 175 positivos; de las puntuaciones ≥ 0,9, 878 de 2.134 se juzgan negativas; de las puntuaciones ≤ 0,1, 201 de 4.950 son positivas. El autor recomienda tratar las puntuaciones como señales de orden, revisar posiciones bajas y mantener revisión humana.

Las verificaciones de cuantización comparan formatos GGUF (GiB, MAP, recall en la mitad superior y coincidencia con la primera opción de Q8_0), pero la tabla está cortada en la información proporcionada, por lo que los resultados por formato distintos de Q8_0 no están disponibles.

## Requisitos de hardware
- VRAM estimada: con 4.841.450.496 parámetros, Q8_0 requiere aproximadamente 5 GB de pesos más overhead del servidor llama.cpp; los formatos menores (FP16/BF16, si estuvieran en el repo, o cuantizaciones Q4/Q5) no tienen cifras confirmadas en la información disponible.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cabe en GPUs de consumo (RTX 4090, RTX 3090, etc. con ≥ 8 GB en Q8_0, o ≥ 12 GB con margen). No hay recomendaciones de A100/H100 publicadas.
- Cabe en consumer GPU: sí, el modelo en Q8_0 es compatible con GPU de consumo de gama alta; el tamaño reduce la necesidad de hardware de centro de datos.
- Despliegue: llama.cpp con el endpoint `/v1/systemone` (build 13368 probado), arrancado con `llama-server -m torenia-4b-Q8_0.gguf -c 2048 --parallel 1 --flash-attn on --no-context-shift`; también se ofrece un cliente Python (`examples/rank_passages.py` del repo `torenia`) y existe exportación BF16 para Transformers, aunque la interfaz no es compatible con los pipelines estándar.
- Latencia y throughput: no disponibles; la evaluación no mide latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MAP (MIRACL dev ja) | Recall mitad superior | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| torenia-4B-relevance-GGUF (Q8_0) | 4,84 B | 2.048 tokens | 0,8324 | 89,02 % | Apache 2.0 | GGUF en HF y BF16 en `tkhshtsh0917/torenia-4B-relevance` |
| Qwen3.5-4B pre-torenia (misma interfaz) | 4 B aprox. | No disponible | 0,7674 | 84,76 % | No disponible | Base de torenia, no publicada como reranker específico |
| Ruri v3 310M (similitud de embeddings) | 310 M | No disponible | 0,7819 | 83,06 % | No disponible | Modelo de embeddings; comparación exploratoria |

## Limitaciones y advertencias
- Es un modelo de decisión, no un generador de chat: no debe usarse con pipelines estándar de text-generation o sequence-classification; requiere la interfaz torenia y el endpoint `/v1/systemone`.
- No está pensado para asignar etiquetas de verdad automáticamente ni para decidir cuándo detener la búsqueda; el autor recomienda explícitamente revisar también los candidatos de baja puntuación y mantener revisión humana.
- Calibración imperfecta de las puntuaciones: hay falsos positivos con puntuación ≥ 0,9 (878 de 2.134) y falsos negativos con puntuación ≤ 0,1 (201 de 4.950); las puntuaciones son señales de ordenación, no probabilidades.
- Límite estricto de 2.048 tokens incluyendo prompt y esquema; los excesos deben rechazarse y no se debe recortar evidencia silenciosamente.
- Solo japonés (ja); no hay evaluación ni soporte documentado para otros idiomas.
- La evaluación proviene de un único conjunto (Japanese MIRACL dev) con posibles solapamientos con trabajo previo y exposición previa durante el preentrenamiento de la base; no mide recuperación completa, latencia ni ahorro de tiempo.
- Riesgo de alucinación: no aplica de forma directa al no generar texto, pero sí la posibilidad de puntuaciones erróneas que ordenen mal los pasajes.
- Riesgo de confusión de versiones: la revisión por defecto del repositorio sirve el modelo antiguo de v0.1.0 (parada de búsqueda); para nuevas descargas hay que usar `--revision v0.3.0` en `torenia-4B-GGUF` o fijar el commit de v0.2.0. Los servicios deben mantenerse separados.
- Licencia Apache 2.0: permite uso comercial, pero no se documentan políticas de uso responsable adicionales.
- Si la descarga con el CLI de Hugging Face se detiene, reintentar con `HF_HUB_DISABLE_XET=1`; verificar los archivos con `SHA256SUMS`.

## Enlaces
- Hugging Face (este repo): https://huggingface.co/tkhshtsh0917/torenia-4B-relevance-GGUF
- Exportación BF16: https://huggingface.co/tkhshtsh0917/torenia-4B-relevance
- Repositorio GGUF v0.3.0 (migración recomendada): https://huggingface.co/tkhshtsh0917/torenia-4B-GGUF/tree/v0.3.0
- Versión v0.1.0 (servicio de parada de búsqueda): https://huggingface.co/tkhshtsh0917/torenia-4B-GGUF/tree/d4cd8e66e0bec4270e2517388f24dc14d1a7a435
- Código torenia (v0.3.0): https://github.com/tkhshtsh0917/torenia/tree/v0.3.0
- Código torenia (main): https://github.com/tkhshtsh0917/torenia
- Guía de relevancia: https://github.com/tkhshtsh0917/torenia/blob/main/docs/guides/relevance.md
- Guía de verificación de afirmaciones: https://tkhshtsh0917.github.io/torenia/guides/review/
- Dataset Japanese MIRACL: https://huggingface.co/datasets/miracl/miracl/tree/5be20db9509754dadad47689368639fcec739c00/miracl-v1.0-ja
- Corpus MIRACL (revisión usada): https://huggingface.co/datasets/miracl/miracl-corpus/tree/d921ec7e349ce0d28daf30b2da9da5ee698bef0d

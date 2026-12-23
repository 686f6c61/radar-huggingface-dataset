# tkhshtsh0917/torenia-4B-relevance-GGUF

## Resumen
torenia 4B relevance GGUF v0.2.0 es un modelo de clasificación y ordenación de pasajes para recuperación de información en japonés, publicado por el usuario tkhshtsh0917. Se distribuye como cuantizaciones GGUF de un modelo base de 4.841.450.496 parámetros (BF16) llamado `tkhshtsh0917/torenia-4B-relevance`, y su función es puntuar pares pregunta-pasaje para reordenar resultados de búsqueda japoneses según la probabilidad de que el pasaje responda explícitamente al menos a una parte de la pregunta.

No es un modelo generativo de propósito general: expone una interfaz de decisión propietaria ("systemone") que devuelve una puntuación por par pregunta-pasaje, y el autor advierte explícitamente de que no debe usarse para etiquetado automático de relevancia ni para detener la búsqueda. La versión v0.2.0 está orientada a ranking de pasajes en japonés y convive con v0.1.0, que mantiene su propio prompt, umbral y configuración.

Su relevancia práctica radica en que ofrece una alternativa de reranking de 4B parámetros ejecutable en llama.cpp con contexto máximo de 2.048 tokens (incluyendo prompt y esquema), con evaluación publicada sobre Japanese MIRACL dev (738 preguntas, 7.663 pasajes juzgados) y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 4,84B parámetros; familia no especificada en la información) |
| Parametros totales | 4.841.450.496 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2.048 tokens incluyendo prompt y esquema |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, Q3_K_L, Q3_K_M, Q3_K_S, Q2_K, Q5_0, Q4_0, IQ4_XS, IQ4_NL |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); export BF16 en Transformers en el repo base |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna del modelo base más allá de que es un transformer de 4,84B parámetros (comparado en la evaluación con Qwen3.5-4B antes del entrenamiento torenia). El modelo se presenta como un "decision-model" con una interfaz específica accesible mediante el endpoint `/v1/systemone` de llama.cpp (probado con build 13368); los pipelines estándar de Transformers de text-generation y sequence-classification no implementan esta interfaz.

No se documentan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La evaluación publicada compara el modelo con su base preentrenado (Qwen3.5-4B) usando la misma interfaz de decisión, lo que sugiere un ajuste específico para la tarea de relevancia, pero el procedimiento de entrenamiento no se describe.

## Capacidades
- Puntuación de relevancia pregunta-pasaje en japonés: evalúa si un pasaje responde explícitamente a al menos parte de la pregunta, no si la responde por completo.
- Reranking de resultados de búsqueda: ordena pasajes candidatos por probabilidad de respuesta, con soporte para preguntas con múltiples requisitos (el ejemplo de la model card pide los años de apertura de dos bibliotecas).
- Interfaz de decisión estructurada: entrada JSON con estado (pregunta y evidencias numeradas) y definición de preguntas con criterios true/false; salida con puntuación por par.
- Soporte de múltiples preguntas dentro de una misma llamada (`questions.q.noul` como campo de ordenación).
- Preservación de orden de recuperación en caso de empates y mantenimiento de identificadores.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido según la información disponible.
- Capacidad multilingüe limitada al japonés.

## Casos de uso
- Reranking en motores de búsqueda japoneses: el modelo puntúa cada pasaje candidato frente a la consulta y permite reordenar los resultados antes de mostrarlos al usuario, aprovechando que la evaluación en Japanese MIRACL dev reporta un MAP de 0,8324 y un 89,02 % de recall de positivos en la mitad superior.
- Asistencia a revisores humanos en flujos de anotación: la model card indica explícitamente que el modelo sirve para priorizar pasajes prometedores ante un revisor, no para etiquetar automáticamente; se usaría como filtro previo que ordena la cola de revisión.
- Sistemas de preguntas y respuestas documentales en japonés: con contexto de 2.048 tokens, se puede pasar una pregunta y un conjunto acotado de pasajes para obtener una ordenación que alimente un pipeline de QA extractivo.
- Búsqueda empresarial interna sobre corpus japoneses: integrado vía llama-server en un servicio local (`--host 127.0.0.1 --port 8100`), permite reranking on-premise sin dependencia de APIs externas.
- Evaluación de calidad de recuperación: el modelo puede usarse como juez de relevancia parcial en experimentos de recuperación, siempre con revisión humana de las puntuaciones bajas, dado que el autor documenta 201 positivos con puntuación ≤ 0,1 sobre 4.950 casos.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_M (2,886 GiB) y Q3_K_M (2,395 GiB) permiten ejecutar el modelo en GPUs de consumo, aunque el autor recomienda Q8_0 (4,804 GiB) para ranking por fidelidad.
- Filtrado de candidatos en pipelines de RAG japonés: ordenar pasajes recuperados antes de pasarlos a un modelo generador, reduciendo el número de fragmentos enviados al LLM.

## Benchmarks y rendimiento
Evaluación sobre Japanese MIRACL dev: 738 preguntas, 7.663 pasajes juzgados (1.594 positivos), corpus en revisión `d921ec7e349ce0d28daf30b2da9da5ee698bef0d`.

| Modelo | Mean AP | Recall de positivos en la mitad superior |
|---|---:|---:|
| torenia 4B relevance Q8_0 | 0,8324 | 89,02 % |
| Qwen3.5-4B antes del entrenamiento torenia, misma interfaz | 0,7674 | 84,76 % |
| Ruri v3 310M (similitud de embeddings) | 0,7819 | 83,06 % |

La comparación con el base reporta +0,0650 MAP (intervalo pareado del 95 %: +0,0476 a +0,0823, 4.000 remuestreos de 647 grupos conectados de preguntas). Ruri v3 fue una comparación exploratoria.

Comprobaciones de cuantización (mismas 738 preguntas):

| Formato | GiB | MAP | Recall mitad superior | Mismo top-1 que Q8_0 |
|---|---:|---:|---:|---:|
| BF16 | 9,030 | 0,8323 | 89,02 % | 722/738 |
| Q8_0 | 4,804 | 0,8324 | 89,02 % | 738/738 |
| Q6_K | 3,712 | — | — | — |
| Q5_K_M | 3,286 | — | — | — |
| Q5_K_S | 3,192 | — | — | — |
| Q4_K_M | 2,886 | 0,8338 | 89,21 % | 637/738 |
| Q4_K_S | 2,724 | — | — | — |
| Q3_K_L | 2,570 | — | — | — |
| Q3_K_M | 2,395 | — | — | — |
| Q3_K_S | 2,182 | — | — | — |
| Q2_K | 2,033 | — | — | — |
| Q5_0 | 3,192 | — | — | — |
| Q4_0 | 2,702 | — | — | — |
| IQ4_XS | 2,706 | — | — | — |
| IQ4_NL | 2,804 | — | — | — |

El autor recomienda Q8_0 para ranking; Q4_K_M no superó todas las comprobaciones locales de ranking pese a su MAP ligeramente superior.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 4,8 GiB para Q8_0, 2,9 GiB para Q4_K_M, 2,4 GiB para Q3_K_M y 2,0 GiB para Q2_K (tamaños de fichero indicados en la tabla de cuantizaciones; el consumo real en ejecución será algo mayor).
- GPU recomendadas: no se especifican modelos concretos en la información; por tamaño, cualquier GPU con 6-8 GB de VRAM puede ejecutar Q8_0, y GPUs de 4 GB pueden ejecutar cuantizaciones Q4 o inferiores.
- Cabe en GPU de consumo: sí, en tarjetas con 4-8 GB de VRAM según la cuantización elegida.
- Opciones de despliegue: llama.cpp mediante `llama-server` con el endpoint `/v1/systemone` (build 13368 probado); el repo base ofrece export BF16 para Transformers, aunque la interfaz de decisión no está implementada en los pipelines estándar.
- Configuración de servidor de referencia: `-c 2048 --parallel 1 --flash-attn on --no-context-shift`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (MAP MIRACL ja dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| torenia 4B relevance Q8_0 | 4,84B | 2.048 tokens | 0,8324 (89,02 % recall mitad superior) | Apache 2.0 | GGUF en Hugging Face; BF16 en repo base |
| Qwen3.5-4B (base, misma interfaz) | ~4B | no disponible | 0,7674 (84,76 %) | no disponible en la información | no disponible en la información |
| Ruri v3 310M (embeddings) | 310M | no disponible | 0,7819 (83,06 %) | no disponible en la información | no disponible en la información |

## Limitaciones y advertencias
- El modelo no debe usarse para etiquetado automático de relevancia ni para detener la búsqueda; el autor indica explícitamente que los pasajes de rango bajo deben revisarse.
- Las puntuaciones son señales de ordenación, no probabilidades calibradas: de 2.134 puntuaciones ≥ 0,9, 878 fueron juzgadas negativas; de 4.950 puntuaciones ≤ 0,1, 201 fueron positivas.
- El límite de contexto es de 2.048 tokens incluyendo prompt y esquema; los inputs que lo superen deben rechazarse, sin recortar evidencias silenciosamente.
- Solo soporta japonés.
- La evaluación cubre reranking dentro de un conjunto fijo de pasajes juzgados; no mide recuperación sobre índice completo, latencia ni ahorro de tiempo humano.
- Existe posibilidad de exposición previa del base durante el preentrenamiento, según reconoce el autor.
- La interfaz de decisión no funciona con los pipelines estándar de Transformers; requiere llama.cpp con `/v1/systemone` o la interfaz torenia.
- v0.2.0 no es compatible con el prompt, umbral y contexto de v0.1.0; el autor recomienda mantener ambos servicios separados.
- Q4_K_M no superó todas las comprobaciones locales de ranking (637/738 coincidencias de top-1 con Q8_0).
- Licencia Apache 2.0: permite uso comercial, pero no se documentan restricciones adicionales.

## Enlaces
- Modelo GGUF: https://huggingface.co/tkhshtsh0917/torenia-4B-relevance-GGUF
- Modelo base BF16: https://huggingface.co/tkhshtsh0917/torenia-4B-relevance
- Versión v0.1.0: https://huggingface.co/tkhshtsh0917/torenia-4B-GGUF/tree/d4cd8e66e0bec4270e2517388f24dc14d1a7a435
- Repositorio torenia: https://github.com/tkhshtsh0917/torenia
- Guía de relevancia: https://github.com/tkhshtsh0917/torenia/blob/main/docs/guides/relevance.md
- Dataset Japanese MIRACL dev: https://huggingface.co/datasets/miracl/miracl/tree/5be20db9509754dadad47689368639fcec739c00/miracl-v1.0-ja
- Corpus MIRACL (revisión usada): https://huggingface.co/datasets/miracl/miracl-corpus/tree/d921ec7e349ce0d28daf30b2da9da5ee698bef0d

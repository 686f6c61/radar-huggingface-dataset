# tencent/Tencent-Yuanbao-Reranker-v1.5-2B

## Resumen

Yuanbao-Reranker v1.5 — 2B es un modelo de reranking denso de tipo pointwise desarrollado por Tencent, publicado en Hugging Face bajo el identificador `tencent/Tencent-Yuanbao-Reranker-v1.5-2B`. No es un modelo generativo de propósito general, sino un cross-encoder especializado en puntuar la relevancia de un documento respecto a una consulta, y se distribuye con el pipeline `text-ranking`. Su función es reordenar candidatos recuperados por un sistema de búsqueda o RAG, devolviendo una probabilidad de relevancia por documento.

El modelo se obtiene mediante poda estructural del checkpoint Yuanbao-Reranker v1 (4.022B, 36 capas) en tres ejes simultáneos: anchura de la FFN, grupos de cabezas GQA y profundidad. El resultado es un modelo denso de 2.370B parámetros con arquitectura Qwen3 estándar, sin máscaras ni kernels dispersos, que carga por la ruta convencional de `transformers`. Conserva el 58,93% de los parámetros del modelo fuente y el 54,55% de los FLOPs lineales.

La relevancia actual del modelo radica en su relación calidad/tamaño: con 2.370B parámetros alcanza un promedio de 71,59 en el protocolo de cinco paneles del autor, superando en 0,92 puntos a una variante derivada de Qwen3-Reranker-4B podada a la misma arquitectura de 2.370B. Está pensado para despliegues donde el coste de inferencia y la huella de memoria importan, manteniendo una calidad de ranking competitiva frente a modelos casi el doble de grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Qwen3 (cross-encoder pointwise), con GQA |
| Parametros totales | 2.370.212.864 (2.370B; embedding atado contado una vez) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | tencent-yuanbao-reranker-license (license: other) |
| Formato de pesos | safetensors (4,41 GiB, bfloat16) |
| Tamano oculto / dim de cabeza | 2560 / 128 |
| Capas | 24 (prefijo contiguo del modelo fuente de 36 capas) |
| Cabezas de atencion | Q24 / KV6 (G = 4 preservado; fuente Q32/KV8) |
| Tamano intermedio FFN | 8192 (fuente 9728) |
| Vocabulario | 151.669 |
| Precision | bfloat16 |
| Libreria | transformers |
| Pipeline | text-ranking |

## Arquitectura y entrenamiento

El modelo es un transformer denso con arquitectura Qwen3 sin modificaciones de runtime: no emplea máscaras especiales, kernels dispersos ni código personalizado. La atención usa GQA con 24 cabezas de consulta y 6 de clave/valor, manteniendo una ratio de grupo G = 4. La dimensión oculta es 2560 con dimensión de cabeza 128, y el vocabulario es de 151.669 tokens.

El entrenamiento parte del checkpoint Yuanbao-Reranker v1 (4.022B, 36 capas) y aplica poda estructural en tres ejes: reducción de la anchura intermedia de la FFN de 9728 a 8192, reducción de cabezas de Q32/KV8 a Q24/KV6, y recorte de profundidad de 36 a 24 capas conservando un prefijo contiguo y descartando el sufijo. Tras la poda, la calidad de ranking se recupera mediante un objetivo sensible al ranking a la profundidad completa del modelo fuente, combinando poda estructural con destilación de conocimiento. El resultado conserva el 58,93% de los parámetros, el 54,55% de los FLOPs lineales y el 54,20% de los FLOPs del decodificador con T = 2048.

Una innovación destacable es la preservación de la plantilla de prompt de Yuanbao-Reranker v1, distinta de la de Qwen3: el prefijo del asistente emite el bloque de saltos de línea como parte de la respuesta, de modo que el prompt de servicio termina con la secuencia de cuatro saltos de línea (cinco tokens contando el salto propio de la cabecera) y los logits de relevancia se leen en esa última posición. La puntuación se calcula como `sigmoid(z_yes - z_no)` sobre los tokens `yes` (ID 9693) y `no` (ID 2152), ambos tokens únicos.

## Capacidades

- Reranking pointwise de documentos: puntúa la relevancia de un candidato respecto a una consulta, devolviendo una probabilidad en [0, 1].
- Cross-encoder: procesa conjuntamente consulta y documento en una sola pasada, capturando interacciones finas entre ambos.
- Soporte de instrucciones: acepta una instrucción de tarea (por defecto, recuperación de pasajes web relevantes para una consulta de búsqueda).
- Multilingüe: entrenado y evaluado en inglés, chino y otros idiomas (multilingual), con paneles de evaluación que incluyen CMTEB-R, MMTEB-R, BEIR, MLDR y MTEB-Code.
- Ranking por margen o por probabilidad: el margen `z_yes - z_no` y la probabilidad de dos tokens `softmax([z_no, z_yes])[yes]` ordenan de forma idéntica, ya que la probabilidad es monótona en el margen.
- Compatibilidad con pilas Qwen3: al ser arquitectura Qwen3 estándar, se sirve en cualquier stack compatible con Qwen3.
- No incluye tool calling, function calling, agentes, visión ni audio: es un modelo de ranking, no un generador de propósito general.

## Casos de uso

- Reordenación en pipelines RAG: tras la recuperación inicial de, por ejemplo, 100 candidatos con un modelo de embeddings como Qwen3-Embedding-0.6B, el reranker puntúa cada par consulta-documento y reordena por relevancia antes de pasarlos al generador, mejorando la precisión del contexto inyectado.
- Búsqueda web y motores de búsqueda internos: dado que su instrucción por defecto está orientada a consultas de búsqueda web, encaja en la segunda etapa de un motor de búsqueda para afinar los resultados recuperados por BM25 o búsqueda vectorial.
- Búsqueda de código: el panel MTEB-Code de su evaluación (78,28) indica uso en reordenación de fragmentos de código o documentación técnica recuperados por similitud.
- Recuperación multilingüe: con soporte para inglés, chino y multilingüe, sirve para reordenar resultados en sistemas de búsqueda que operan sobre corpus en varios idiomas, incluyendo el panel MLDR (documentos largos multilingües).
- Atención al cliente con base de conocimiento: reordenar artículos de ayuda o FAQs recuperados para una consulta de usuario antes de que un modelo generativo redacte la respuesta, reduciendo el riesgo de respuestas basadas en pasajes irrelevantes.
- Despliegue con restricciones de memoria: con 2.370B parámetros y pesos en bfloat16 de 4,41 GiB, es viable en GPUs de consumo para reordenar lotes de candidatos en aplicaciones de búsqueda personal o prototipos.
- Evaluación y ajuste de sistemas de recuperación: usar las puntuaciones como señal para comparar configuraciones de recuperación (distintos embedders, tamaños de Top-K) en experimentos de evaluación offline.

## Benchmarks y rendimiento

Protocolo de cinco paneles del autor: reordenación de los Top-100 candidatos recuperados por Qwen3-Embedding-0.6B, MTEB v1.38.9, inferencia en FP16, nDCG@10 × 100.

| Modelo | Parametros | CMTEB-R | MMTEB-R | BEIR | MLDR | MTEB-Code | Media | Delta vs este |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Yuanbao-Reranker v1.5 2B (este modelo)** | **2.370** | 77,05 | 72,27 | 62,73 | 67,61 | 78,28 | **71,59** | — |
| Yuanbao-Reranker v1 4B (publicado) | 4.022 | 78,31 | 74,08 | 64,74 | 70,04 | 80,98 | 73,63 | +2,04 |
| Yuanbao-Reranker v1.5, solo I+L | 2.527 | 77,23 | 72,54 | 62,91 | 68,86 | 79,15 | 72,14 | +0,55 |
| Qwen3-Reranker-4B (publicado) | 4.022 | 76,05 | 71,29 | 63,66 | 69,35 | 80,33 | 72,13 | +0,54 |
| Qwen3-Reranker-4B I+L, misma forma 2.527B | 2.527 | 77,28 | 72,13 | 62,72 | 68,27 | 79,41 | 71,96 | +0,37 |
| Qwen3-Reranker-4B I+H+L, misma forma 2.370B | 2.370 | 75,70 | 70,84 | 61,82 | 68,02 | 76,95 | 70,67 | −0,92 |

Lectura de los datos según el autor: a igual número de parámetros, este modelo supera en 0,92 puntos a la variante derivada de Qwen3-Reranker-4B podada a la misma arquitectura de 2.370B; la poda de cabezas elimina un 6,2% adicional de parámetros a cambio de 0,55 puntos respecto al hermano I+L de 2.527B; y frente a su predecesor Yuanbao-Reranker v1 4B cede 2,04 puntos con un 41% menos de parámetros.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bfloat16 ocupan 4,41 GiB; con overhead de activaciones y KV cache para lotes pequeños, se puede estimar un uso en torno a 6-8 GiB en GPU, aunque el dato exacto no está publicado.
- GPU recomendadas: no disponibles de forma explícita; por tamaño, cabría en GPUs de consumo como RTX 4090 (24 GB) e incluso en GPUs de 8-12 GB con cuantización, aunque no se publican recetas de cuantización.
- Cabe en GPU de consumo: sí, por la huella de pesos de 4,41 GiB en bfloat16; la viabilidad exacta depende del tamaño de lote y de la longitud de secuencia.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (ruta de referencia en la model card); al ser arquitectura Qwen3 estándar, es compatible con stacks que soporten Qwen3 (por ejemplo, vLLM o TGI), aunque la model card no documenta configuraciones específicas. El ejemplo oficial usa `device_map="cuda"` y `use_cache=False`.
- Latencia y throughput: no disponibles. El autor reporta FLOPs relativos (54,55% lineales y 54,20% del decodificador con T = 2048 respecto al modelo fuente), pero no cifras absolutas de latencia ni throughput.
- Nota de batching: la puntuación es pointwise, un candidato por pasada en la ruta de referencia; si se agrupa en lotes, hay que rellenar por la izquierda (`tokenizer.padding_side = "left"`) para que el índice -1 siga siendo la posición de decisión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media (5 paneles) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Yuanbao-Reranker v1.5 2B (este) | 2.370B | no disponible | 71,59 | tencent-yuanbao-reranker-license | Hugging Face |
| Yuanbao-Reranker v1 4B | 4.022B | no disponible | 73,63 | licencia Yuanbao (no detallada) | Hugging Face |
| Qwen3-Reranker-4B | 4.022B | no disponible | 72,13 | no disponible en la informacion | Hugging Face |
| Yuanbao-Reranker v1.5, solo I+L | 2.527B | no disponible | 72,14 | tencent-yuanbao-reranker-license | Hugging Face |

La comparación relevante es a igualdad de parámetros: frente a la variante Qwen3-Reranker-4B podada a 2.370B (70,67), este modelo obtiene 71,59. Frente a modelos de 4B, cede entre 0,54 y 2,04 puntos según el caso, a cambio de aproximadamente la mitad de parámetros.

## Limitaciones y advertencias

- Es un modelo de ranking, no un generador: no debe usarse para generación de texto libre, razonamiento abierto ni tareas de agente.
- La plantilla de prompt es específica de Yuanbao-Reranker v1; usar la plantilla de Qwen3 (`\n\n`) altera silenciosamente la secuencia de tokens y, por tanto, la puntuación.
- El relleno por la derecha en batching lee los logits de un token de relleno y produce puntuaciones incorrectas; hay que rellenar por la izquierda.
- Licencia `tencent-yuanbao-reranker-license` (license: other): las condiciones exactas de uso comercial no están detalladas en la información disponible y deben consultarse en el archivo LICENSE del repositorio.
- Riesgo de sesgo y alucinación: no hay información publicada sobre sesgos; al ser un modelo de puntuación, el riesgo de alucinación se manifiesta como falsos positivos de relevancia, no como texto inventado.
- Cobertura idiomática declarada limitada a en, zh y multilingüe; el rendimiento en idiomas distintos del inglés y el chino no está cuantificado en los paneles publicados.
- Longitud de contexto no documentada; el protocolo de evaluación usa documentos recuperados como candidatos, pero no se especifica el límite máximo de tokens de entrada.
- El modelo ha sido podado y recuperado con un objetivo de ranking; su calidad fuera del dominio de reranking (por ejemplo, como encoder de propósito general) no está validada.
- La información de benchmarks procede del propio autor; no hay evaluación independiente disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/Tencent-Yuanbao-Reranker-v1.5-2B
- Licencia del modelo: https://huggingface.co/tencent/Tencent-Yuanbao-Reranker-v1.5-2B/blob/main/LICENSE
- Página corporativa de Tencent: https://www.tencent.com/
- Sobre Tencent: https://www.tencent.com/en-us/about.html.html
- Tencent en Wikipedia: https://en.wikipedia.org/wiki/Tencent

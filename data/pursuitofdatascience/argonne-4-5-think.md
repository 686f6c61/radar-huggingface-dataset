# PursuitOfDataScience/Argonne-4.5-think

## Resumen

Argonne-4.5-think es un modelo de razonamiento causal de 2,06 mil millones de parámetros desarrollado por PursuitOfDataScience y entrenado desde cero sobre el modelo base argonne-4.5-base-ctx13568. Su propósito es resolver problemas matemáticos de enunciado y tareas de razonamiento general mediante una traza de cadena de pensamiento corta (etiquetas think) seguida de una respuesta final encerrada en `\boxed{}`.

Es el modelo de razonamiento de la línea 4.5 y se ha obtenido mediante un pipeline de post-entrenamiento que combina SFT, DPO, SFT con cadena de pensamiento, destilación on-policy desde Argonne-3.5-think (2,88B), pasadas de reparación y una ronda de RL a partir de recompensas verificables (RLVR-DPO). El post-entrenamiento elevó la precisión agregada en cuatro conjuntos de problemas aritméticos de 38,40 a 60,43.

Su relevancia actual radica en que documenta de forma exhaustiva el coste y el rendimiento de cada etapa de post-entrenamiento, incluyendo evaluaciones pareadas con McNemar exacto, y muestra que duplicar parámetros respecto a Argonne-4.0-think (1,04B) no mejora el razonamiento matemático, aunque sí aporta capacidad general (+3,08 en la media de 8 tareas de lm-eval). La longitud de contexto no está indicada en la información disponible, aunque el nombre del modelo base sugiere 13.568 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal-lm), con código personalizado (`custom_code`) |
| Parametros totales | 2.063.639.552 (2,06B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base se denomina ctx13568, lo que sugiere 13.568 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer causal de 2,06B parámetros entrenado desde cero, con decodificación autoregresiva y un modo de razonamiento explícito: genera una traza corta entre etiquetas think, la cierra y emite la respuesta final en `\boxed{}`. Requiere `trust_remote_code` por el uso de código personalizado en la librería transformers.

El entrenamiento parte de argonne-4.5-base-ctx13568 y aplica un pipeline escalonado: SFT, DPO, SFT con cadena de pensamiento, cinco rondas de destilación on-policy desde el profesor Argonne-3.5-think (2,88B), dos pasadas de reparación, una ronda adicional de destilación con reparación, repetición sobre problemas no vistos y, finalmente, RLVR-DPO con reparación. Los conjuntos de datos citados son HuggingFaceH4/ultrachat_200k, argilla/dpo-mix-7k, AI-MO/NuminaMath-CoT y openai/gsm8k. La destilación aportó la mayor parte de la mejora (+15,27 puntos agregados en la primera fase), mientras que las pasadas de reparación y RLVR-DPO añadieron unos +3 puntos cada una. El número total de tokens de entrenamiento no está disponible.

## Capacidades

- Generación de texto y razonamiento mediante cadena de pensamiento con etiquetas think y respuesta final en `\boxed{}`.
- Resolución de problemas matemáticos de enunciado (ASDiv, SVAMP, GSM-Plus, MAWPS).
- Modo de razonamiento con presupuesto de tokens controlable (budget-forcing y budget-extend).
- Comportamiento conversacional (etiqueta `conversational` en los metadatos).
- Extracción de características (etiqueta `feature-extraction` en los metadatos).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso general: no disponible.
- Capacidades multilingües: no; solo inglés.
- Capacidades especiales: self-consistency@8 y pass@8 evaluados; no se mencionan visión ni audio.

## Casos de uso

- Tutoría matemática automatizada: el modelo emite una traza de razonamiento verificable antes de la respuesta final, lo que permite mostrar el paso a paso al estudiante y auditar dónde se equivoca cuando falla.
- Evaluación de pipelines de razonamiento: al documentar el rendimiento por etapa de post-entrenamiento, sirve como referencia para medir el impacto de técnicas como destilación on-policy o RLVR en modelos pequeños.
- Generación de respuestas con verificación por muestreo: con self-consistency@8 el modelo alcanza 67,83 puntos agregados frente a 60,43 en greedy, por lo que es adecuado en escenarios donde se puede pagar 8 muestras y votar por mayoría.
- Investigación sobre test-time compute: el modelo permite comparar greedy, budget-forcing, budget-extend y pass@8 sobre las mismas 3.000 preguntas, útil para estudiar cuánto rinde alargar la traza de pensamiento.
- Clasificación y extracción de características: los metadatos incluyen `feature-extraction`, por lo que puede emplearse para obtener representaciones internas en tareas de análisis.
- Prototipado en entornos con recursos limitados: con 2,06B parámetros y licencia Apache 2.0, es viable para experimentos académicos y pruebas de concepto sin restricciones comerciales.
- Generación de conversaciones asistidas: la etiqueta `conversational` y el entrenamiento con ultrachat_200k lo hacen apto para diálogo de un solo turno con razonamiento explícito.

## Benchmarks y rendimiento

Evaluación con decodificación greedy salvo indicación contraria, emparejada sobre los mismos ítems, con McNemar exacto. n = 1000 para ASDiv y SVAMP; n = 500 para GSM-Plus y MAWPS. Agregado sobre 3.000 ítems.

| Pool | Argonne-4.0-think (1,04B) | Argonne-4.5-think (2,06B) | Delta | p |
|---|---:|---:|---:|---:|
| ASDiv | 70,80 | 69,40 | −1,40 | 0,35 |
| SVAMP | 60,40 | 62,30 | +1,90 | 0,28 |
| GSM-Plus | 36,00 | 39,60 | +3,60 | 0,13 |
| MAWPS | 58,80 | 59,60 | +0,80 | 0,72 |
| Agregado cuatro pools | 59,53 | 60,43 | +0,90 | 0,32 |

| Pool | Argonne-3.5-think (2,88B, profesor) | Argonne-4.5-think (2,06B) | Delta | p |
|---|---:|---:|---:|---:|
| ASDiv | 73,20 | 69,40 | −3,80 | 0,01 |
| SVAMP | 68,00 | 62,30 | −5,70 | 4,8e-4 |
| GSM-Plus | 42,20 | 39,60 | −2,60 | 0,32 |
| MAWPS | 60,80 | 59,60 | −1,20 | 0,53 |
| Agregado cuatro pools | 64,23 | 60,43 | −3,80 | 1,7e-5 |

Progreso por etapa de post-entrenamiento (agregado cuatro pools):

| Etapa | Greedy | p | Self-consistency@8 | pass@8 | Sin cierre de traza % | Sin respuesta % |
|---|---:|---|---:|---:|---:|---:|
| 3: CoT-SFT (inicio) | 38,40 | | 49,33 | 67,83 | 3,6 | 2,3 |
| 4: + 5 rondas de destilación on-policy | 53,67 | 1,6e-59 | 62,57 | 75,47 | 17,4 | 3,2 |
| 5: + 2 pasadas de reparación | 56,73 | 3,4e-5 | 64,47 | 77,20 | 13,0 | 0,0 |
| 6: + una ronda más de destilación y reparación | 56,53 | 0,83 | 65,60 | 78,50 | 14,1 | 0,8 |
| 7: + lo mismo sobre problemas no vistos | 57,47 | 0,25 | 66,80 | 79,70 | 11,9 | 2,6 |
| 8: + RLVR-DPO y reparación (este modelo) | 60,43 | 2,9e-5 | 67,83 | 79,97 | 11,2 | 0,0 |

Test-time compute (mismos pesos):

| Pool | Greedy | Self-consistency@8 | Budget-forcing | Budget-extend | pass@8 |
|---|---:|---:|---:|---:|---:|
| ASDiv | 69,40 | 77,10 | 71,00 | 71,90 | 87,30 |
| SVAMP | 62,30 | 72,30 | 63,30 | 64,00 | 86,40 |
| GSM-Plus | 39,60 | 47,20 | 38,40 | 39,40 | 63,60 |
| MAWPS | 59,60 | 61,00 | 59,60 | 59,80 | 68,80 |
| Agregado | 60,43 | 67,83 | 61,10 | 61,83 | 79,97 |

Otros datos reportados: media de 8 tareas de lm-eval de 51,04 frente a 47,96 de Argonne-4.0-think (+3,08), con hellaswag +9,24 y boolq +12,11. El modelo base perdió capacidad matemática en la etapa de contexto largo (gsm8k de 20,62 a 4,78) y el post-entrenamiento tuvo que recuperarla. En greedy sobre los 3.000 ítems: 60,43% correctos, 28,33% respuesta incorrecta y 11,23% sin cerrar la traza en 512 tokens nuevos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: alrededor de 4,1 GB solo para pesos, más overhead de activaciones y caché KV (el tamaño del repositorio es de 4,1 GB).
- En cuantización de 8 bits: aproximadamente 2,1 GB de pesos; en 4 bits: aproximadamente 1,1 GB, aunque no se han publicado tipos de cuantización oficiales.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría en GPUs de consumo con 8 GB o más en bf16 y en GPUs de 4-6 GB con cuantización, pero el autor no lo confirma.
- Opciones de despliegue: transformers con `trust_remote_code` (requerido por el código personalizado). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modelo tiene una tasa de 11,23% de trazas que no cierran dentro de 512 tokens nuevos, lo que afecta al coste de inferencia en producción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Agregado cuatro pools | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Argonne-4.5-think | 2,06B | No disponible | 60,43 | Apache 2.0 | Hugging Face |
| Argonne-4.0-think | 1,04B | No disponible | 59,53 | No disponible | Hugging Face |
| Argonne-3.5-think (profesor) | 2,88B | No disponible | 64,23 | No disponible | Hugging Face |

Frente a Argonne-4.0-think, el modelo no muestra diferencias significativas en ningún pool (todos los p ≥ 0,13) ni en self-consistency@8 (67,83 frente a 67,03) ni en pass@8 (79,97 frente a 80,27), pero sí gana +3,08 en la media de 8 tareas de lm-eval. Frente al profesor Argonne-3.5-think queda 3,80 puntos por debajo en el agregado aritmético, con diferencias significativas en ASDiv y SVAMP.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; el entrenamiento se limita a inglés y a datasets de chat y matemáticas, por lo que es previsible un sesgo hacia ese dominio.
- Riesgo de alucinación: el 28,33% de las respuestas en greedy son incorrectas y el 11,23% de las trazas no cierran dentro de 512 tokens nuevos, lo que puede producir salidas truncadas o sin respuesta.
- Limitación de idioma: solo inglés; no hay evaluación multilingüe.
- Limitación de contexto: la longitud de contexto no está confirmada en la ficha; el nombre del modelo base sugiere 13.568 tokens, pero no se aporta evaluación específica de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo requiere `trust_remote_code`, lo que implica ejecutar código del autor y debe revisarse antes de desplegar en producción.
- Caveat de producción: el modelo base perdió capacidad matemática durante la etapa de contexto largo (gsm8k de 20,62 a 4,78) y el post-entrenamiento solo la recuperó parcialmente; el rendimiento en matemáticas es equivalente al de un modelo de la mitad de tamaño.
- La decodificación greedy no aprovecha el potencial del modelo: pass@8 alcanza 79,97 frente a 60,43 en greedy, por lo que en producción conviene usar self-consistency o un verificador.
- El alargamiento de la traza de pensamiento apenas ayuda (+0,67 con budget-forcing y +1,40 con budget-extend), por lo que no es una palanca fiable para mejorar la precisión.

## Enlaces

- Hugging Face: https://huggingface.co/PursuitOfDataScience/Argonne-4.5-think
- Modelo base: https://huggingface.co/PursuitOfDataScience/argonne-4.5-base-ctx13568
- Modelo profesor: https://huggingface.co/PursuitOfDataScience/Argonne-3.5-think
- Modelo comparable: https://huggingface.co/PursuitOfDataScience/Argonne-4.0-think
- Dataset: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset: https://huggingface.co/datasets/argilla/dpo-mix-7k
- Dataset: https://huggingface.co/datasets/AI-MO/NuminaMath-CoT
- Dataset: https://huggingface.co/datasets/openai/gsm8k

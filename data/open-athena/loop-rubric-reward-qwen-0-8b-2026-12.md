# open-athena/loop-rubric-reward-qwen-0.8b-2026.12

## Resumen

Loop-rubric reward model es un modelo de recompensa (reward model) de tipo regresión desarrollado por open-athena dentro del ecosistema Marin. Se construye mediante fine-tuning del modelo base Qwen/Qwen3.5-0.8B y su función es asignar una puntuación escalar bruta a una traza de rollout renderizada, aproximando el comportamiento de un juez de rúbrica. Concretamente, detecta y penaliza comportamientos problemáticos en agentes: bucles, divagación, comportamiento fuera de política, ciclos repetidos de herramientas y estancamientos prolongados.

El modelo emplea la arquitectura `Qwen3_5ForSequenceClassification` con una única etiqueta de regresión. El backbone de texto y la cabeza de regresión escalar fueron entrenados, mientras que los parámetros de visión no utilizados permanecieron congelados. Cuenta con 852.986.944 parámetros totales y un tamaño de repositorio de 3,4 GB. Está pensado como artefacto de investigación para evaluar trazas de agentes en pipelines de RL y filtrado de datos.

Su relevancia radica en que aborda un problema específico y poco cubierto: la evaluación automática de la calidad de trazas de agentes multi-paso, en particular la detección de bucles y estancamientos. El autor recomienda como checkpoint principal la variante de 2B, aunque esta de 0,8B se ofrece como referencia de menor coste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForSequenceClassification (transformer con cabeza de regresión escalar) |
| Parametros totales | 852.986.944 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens Qwen (entradas renderizadas por encima de este límite se excluyen sin truncar) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | openmdw-1.1 (la licencia Apache-2.0 del modelo base Qwen se conserva en LICENSE.Qwen-Apache-2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B (revisión `2fc06364715b967f1860aea9cf38778875588b17`) y se adapta a clasificación de secuencias con una cabeza de regresión de una sola etiqueta. El backbone de texto y la cabeza escalar se entrenaron; los parámetros de visión no utilizados quedaron congelados. La salida es un escalar bruto de recompensa sobre la traza de rollout renderizada.

Los datos de entrenamiento consisten en trazas de rollout de codificación, uso de herramientas y razonamiento puntuadas por rúbrica, procedentes de las series de logbooks de Marin #105, #115 y #91. El profesor fue GLM-5.3-Flash, reutilizando veredictos archivados de #105 para los criterios originales. Las señales de herramienta repetida y estancamiento prolongado se añadieron mediante el framework VerifyIt. Cualquier criterio marcado recibe -1; en caso contrario, el objetivo es `0.1 + 0.9 * min(generated_tokens / 32768, 1)`. Los errores y entradas de juez incompletas no tienen objetivo. El catálogo congelado de 25 ejecuciones contiene 17.111 trazas de entrenamiento y 27.078 de validación, con ejecuciones disjuntas entre train y validación (las tareas pueden repetirse entre ejecuciones).

El entrenamiento usó una época, semilla 17, AdamW fusionado a 2e-5, schedule lineal, warmup 0,03, weight decay 0,01 y batch efectivo 32, con autocast BF16, parámetros FP32 y gradient checkpointing. Los ajustes mayores usaron ocho H100 con FSDP1 full-shard. El ajuste de 0,8B reanudó desde un checkpoint verificado en el paso 500 y todos los modelos finales completaron el paso 535. El coste medido de la tarea de ajuste retenida fue de 9,0067 horas-GPU H100 (17,1145 para todas las tareas de ajuste intentadas; 22,1691 para todas las tareas listadas de sonda/ajuste/evaluación).

## Capacidades

- Asignación de una recompensa escalar bruta a una traza de rollout renderizada, aproximando un juez de rúbrica.
- Detección de bucles (looping) en trazas de agentes.
- Detección de divagación (rambling) y comportamiento fuera de política.
- Detección de ciclos repetidos de herramientas.
- Detección de estancamientos prolongados (long stalls).
- Regresión sobre trazas de codificación, uso de herramientas y razonamiento.
- Soporte de entradas largas de hasta 65.536 tokens Qwen.
- No soporta tool calling ni function calling: es un modelo de clasificación/regresión, no un generador.
- Capacidades multilingües limitadas al inglés.
- No dispone de modo thinking, visión ni audio operativos (los parámetros de visión quedaron congelados y sin uso).

## Casos de uso

- Filtrado de datos de RL: puntuar trazas de rollout generadas por agentes y descartar las que reciben recompensas negativas (bucles, estancamientos) antes de incorporarlas al entrenamiento, aprovechando que el modelo distingue trazas limpias de problemáticas con una precisión de signo del 92,4 % en el conjunto retenido.
- Evaluación de agentes en producción: monitorizar trazas de agentes multi-paso y activar alertas cuando la recompensa cae por debajo de cero, señal de comportamiento fuera de política o ciclos repetidos de herramientas.
- Detección temprana de bucles en pipelines de codificación: integrar el modelo como juez en un pipeline de CI/CD para abortar ejecuciones de agentes que entran en bucles de herramienta repetida, usando las señales de VerifyIt con las que fue entrenado.
- Control de calidad de trazas de razonamiento: puntuar trazas de razonamiento y codificación para priorizar las de mayor calidad en la curación de datasets, dado que el modelo se entrenó sobre trazas de las series #105, #115 y #91.
- Referencia de bajo coste en experimentos de reward modeling: emplear esta variante de 0,8B como línea base económica (9,0067 horas-GPU H100 de ajuste retenido) frente a las variantes de 2B y 4B en estudios comparativos de jueces de rúbrica.
- Investigación sobre jueces automáticos: usar el modelo como aproximación de un juez de rúbrica para estudiar la concordancia con profesores (GLM-5.3-Flash) y analizar los límites de la evaluación automática de trazas de agentes.

## Benchmarks y rendimiento

Métricas de comparación-v1 en el conjunto retenido (acuerdo con el profesor con umbral de signo cero sin cambios sobre las salidas brutas de la cabeza). La recall negativa es la fracción de objetivos negativos del profesor predichos por debajo de cero; la recall limpia es la fracción de objetivos no negativos predichos en o por encima de cero. Las pertenencias a series se solapan.

| Cohorte | N | MSE | Precision de signo | Pearson | Spearman | Recall negativa | Recall limpia |
|---|---:|---:|---:|---:|---:|---:|---:|
| overall | 27.078 | 0,114907 | 92,422 % | 0,714056 | 0,597299 | 75,892 % | 95,366 % |
| 105 | 2.922 | 0,120248 | 90,623 % | 0,806550 | 0,722545 | 91,322 % | 90,382 % |
| 115 | 21.753 | 0,108258 | 92,516 % | 0,721548 | 0,584144 | 77,150 % | 95,221 % |
| 91 | 5.325 | 0,142065 | 92,038 % | 0,694137 | 0,662950 | 71,002 % | 95,966 % |

Líneas base solo de entrenamiento sobre el mismo conjunto retenido: MSE constante 0,220971 / precisión de signo 84,881 %; OLS solo de longitud MSE 0,216680 / precisión de signo 85,479 % / Spearman -0,425041. La característica de longitud es `min(generated_tokens/32768,1)`.

Comparación con la variante de 2B (checkpoint recomendado): el 2B mejora el MSE un 2,762 % y la precisión de signo solo 0,0406 puntos porcentuales (11 signos correctos adicionales) respecto al 0,8B; la recall negativa mejora en #115 y cae en #105/#91. El coste de ajuste retenido del 2B es aproximadamente un 42 % mayor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 852.986.944 parámetros, una carga en BF16 requeriría del orden de 1,7 GB de pesos, más overhead de activaciones y contexto.
- GPU recomendadas: el entrenamiento usó ocho H100 con FSDP1; para inferencia de un modelo de este tamaño basta una GPU de gama media-alta.
- Cabe en GPU consumer: sí, previsiblemente en RTX 4090 y GPUs con 8-16 GB de VRAM en precisión reducida, aunque no se han publicado requisitos oficiales.
- Opciones de despliegue: transformers (librería declarada); compatible con endpoints. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El coste de entrenamiento medido fue de 9,0067 horas-GPU H100 para el ajuste retenido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MSE (overall) | Precision de signo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| loop-rubric-reward-qwen-0.8b-2026.12 | 852.986.944 | 65.536 tokens | 0,114907 | 92,422 % | openmdw-1.1 | Hugging Face |
| loop-rubric-reward-qwen-2b-2026.12 | no disponible | no disponible | mejora 2,762 % sobre 0,8B | 92,463 % (aprox., +0,0406 pp) | openmdw-1.1 | Hugging Face |
| loop-rubric-reward-qwen-4b-2026.12 | no disponible | no disponible | peor que 2B en métricas globales | no disponible | openmdw-1.1 | Hugging Face |

Según el autor, el 2B es el checkpoint recomendado por tener el mejor MSE, precisión de signo, Pearson, Spearman y recall negativa globales. El 0,8B se mantiene como referencia de menor coste. El 4B cuesta más y pierde frente al 2B en las métricas globales, con compensaciones en métricas individuales de #91.

## Limitaciones y advertencias

- Artefacto de investigación: el autor declara que el modelo no ha sido probado ni evaluado adecuadamente y que no es necesariamente seguro; su uso en producción es bajo propio riesgo.
- Sesgos conocidos: errores del profesor (GLM-5.3-Flash), solapamiento de tareas entre ejecuciones, pertenencias solapadas a series y exclusiones de longitud enriquecidas con negativos limitan la interpretación.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la recompensa escalar puede ser inexacta; la recall negativa global es solo del 75,892 %, por lo que una fracción relevante de trazas problemáticas no se detecta.
- Limitaciones de contexto: las entradas renderizadas por encima de 65.536 tokens Qwen se excluyen sin truncar, lo que puede sesgar la evaluación de trazas muy largas.
- Limitaciones de idioma: solo inglés.
- Restricciones de licencia: licencia openmdw-1.1 con la Apache-2.0 del modelo base Qwen preservada en LICENSE.Qwen-Apache-2.0; el uso comercial debe verificarse contra los términos completos de OpenMDW 1.1.
- Entrenado con una sola semilla y un subconjunto de entrenamiento congelado, lo que limita la generalización de las métricas reportadas.
- El repositorio contiene solo archivos de modelo y metadatos descriptivos; las trazas de entrenamiento y los registros de juicio por traza permanecen en sus almacenes restringidos originales.

## Enlaces

- Hugging Face: https://huggingface.co/open-athena/loop-rubric-reward-qwen-0.8b-2026.12
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Checkpoint recomendado (2B): https://huggingface.co/open-athena/loop-rubric-reward-qwen-2b-2026.12
- Experimento y discusión: https://github.com/marin-community/marin-logbooks/issues/130
- Rama de código: https://github.com/marin-community/marin-logbooks/tree/codex/130-loop-rubric-reward
- Código y notebook congelados: https://github.com/marin-community/marin-logbooks/blob/ffa5225554e9ccdd651f3ec60e20e17a8623f9ac/logbooks/130-loop-rubric-reward/notebook.md

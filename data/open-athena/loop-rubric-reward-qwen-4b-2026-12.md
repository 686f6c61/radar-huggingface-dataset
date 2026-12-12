# open-athena/loop-rubric-reward-qwen-4b-2026.12

## Resumen

Loop-rubric-reward-qwen-4b-2026.12 es un modelo de recompensa (reward model) de tipo regresión desarrollado por open-athena dentro del ecosistema Marin. Se construye mediante fine-tuning supervisado sobre Qwen/Qwen3.5-4B y su función es asignar una puntuación escalar bruta a una traza de rollout renderizada, aproximando el juicio de un evaluador con rúbrica sobre comportamientos patológicos en agentes: bucles, divagación, comportamiento fuera de política, ciclos repetidos de herramientas y estancamientos prolongados.

El modelo emplea la arquitectura Qwen3_5ForSequenceClassification con una única etiqueta de regresión. Con 4.539.268.096 parámetros totales, se entrenó sobre trazas de codificación, uso de herramientas y razonamiento puntuadas con rúbrica, procedentes de las series de logbooks de Marin #105, #115 y #91, usando GLM-5.3-Flash como profesor. Es un artefacto de investigación, no un modelo de propósito general.

Su relevancia radica en que aborda un problema específico de los pipelines de RL y evaluación de agentes: detectar automáticamente fallos de comportamiento que las métricas de tarea no capturan. No obstante, el propio autor recomienda el checkpoint de 2B por encima de este de 4B según las métricas globales retenidas, lo que conviene tener en cuenta antes de desplegarlo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForSequenceClassification (transformer con cabeza de regresión escalar, una etiqueta) |
| Parámetros totales | 4.539.268.096 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens Qwen (las entradas renderizadas por encima de este límite se excluyen sin truncar); entrenamiento con objetivo normalizado a 32.768 tokens generados |
| Tipos de cuantización | no disponible (el repo contiene safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | en (inglés) |
| Licencia | openmdw-1.1 (con LICENSE.Qwen-Apache-2.0 preservada para el modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B en la revisión `851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a` y sustituye la cabeza de lenguaje por una cabeza de regresión escalar (un único label). Se entrenaron el backbone de texto y la cabeza de regresión; los parámetros de visión no utilizados permanecieron congelados. La salida es un reward escalar bruto por traza de rollout renderizada.

Los datos de entrenamiento son trazas puntuadas con rúbrica de las series de logbooks de Marin #105, #115 y #91, con GLM-5.3-Flash como profesor y reutilización de veredictos archivados de #105. Las señales de herramienta repetida y estancamiento largo se incorporaron mediante el framework VerifyIt. Cualquier criterio marcado recibe -1; en caso contrario el objetivo es `0.1 + 0.9 * min(generated_tokens / 32768, 1)`. Los errores y entradas de juez incompletas no tienen objetivo. El catálogo congelado de 25 ejecuciones contiene 17.111 trazas de entrenamiento y 27.078 retenidas; las ejecuciones se asignan íntegras a validación cuando los primeros 16 dígitos hexadecimales de SHA256(run) son cero módulo cinco.

La configuración de entrenamiento fue uniforme en todos los tamaños: una época, semilla 17, AdamW fusionado a 2e-5, schedule lineal, warmup 0.03, weight decay 0.01, batch efectivo 32, autocast BF16, parámetros en FP32 y gradient checkpointing. Los ajustes mayores usaron FSDP1 full-shard en ocho H100. Todos los modelos finales completaron el paso 535. El coste retenido del ajuste fue de 27,7576 horas-GPU H100 (35,2368 horas-GPU contando todas las tareas de sonda, ajuste y evaluación).

## Capacidades

- Puntuación de recompensa escalar: asigna un valor bruto a una traza de rollout completa, aproximando un juez con rúbrica.
- Detección de bucles: identifica comportamiento repetitivo y ciclos repetidos de herramientas.
- Detección de divagación y comportamiento fuera de política (off-policy).
- Detección de estancamientos largos en trazas de agente.
- Puntuación de trazas de codificación, uso de herramientas y razonamiento.
- Clasificación de texto en el pipeline `text-classification` con cabeza de regresión.
- No soporta tool calling, generación de texto, visión ni modos de pensamiento: es exclusivamente un modelo de recompensa.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Filtrado de rollouts en RL: puntuar trazas generadas por un agente de codificación antes de incorporarlas al buffer de entrenamiento, descartando aquellas con recompensa negativa por bucles o estancamientos.
- Control de calidad en pipelines de agentes: ejecutar el modelo sobre las trazas de producción para detectar sesiones que entran en ciclos repetidos de herramientas y disparar alertas o reintentos.
- Evaluación de políticas candidatas: comparar la distribución de recompensas entre dos versiones de un agente para decidir cuál promueve menos comportamiento divagante.
- Construcción de datasets de preferencias: usar la puntuación escalar como señal de ordenación para generar pares preferidos/no preferidos en entrenamiento por RLHF o DPO.
- Monitorización de coste en agentes de tool use: identificar trazas con estancamientos largos que consumen tokens sin progreso, gracias al término de longitud del objetivo.
- Investigación en jueces automáticos: servir como aproximación barata a un juez con rúbrica basado en LLM, reduciendo el coste de evaluación frente a un profesor como GLM-5.3-Flash.
- Detección de comportamiento off-policy en entornos de simulación: marcar trazas donde el agente se desvía de la política esperada para su revisión manual.

## Benchmarks y rendimiento

Métricas de comparación-v1 sobre el conjunto retenido (27.078 trazas), acordadas con el profesor con umbral de signo cero sin cambios sobre las salidas brutas de la cabeza:

| Cohorte | N | MSE | Exactitud de signo | Pearson | Spearman | Recall negativo | Recall limpio |
|---|---:|---:|---:|---:|---:|---:|---:|
| overall | 27.078 | 0,112981 | 92,333 % | 0,718477 | 0,619166 | 75,721 % | 95,292 % |
| 105 | 2.922 | 0,143943 | 90,862 % | 0,769682 | 0,703385 | 84,513 % | 93,051 % |
| 115 | 21.753 | 0,104714 | 92,410 % | 0,728837 | 0,610720 | 77,150 % | 95,097 % |
| 91 | 5.325 | 0,146753 | 92,019 % | 0,685435 | 0,665532 | 70,167 % | 96,100 % |

Líneas base solo de entrenamiento sobre el mismo conjunto retenido: MSE constante 0,220971 / exactitud de signo 84,881 %; OLS solo de longitud MSE 0,216680 / exactitud de signo 85,479 % / Spearman -0,425041. La característica de longitud es `min(generated_tokens/32768,1)`.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 9 GB solo para pesos (4,54 mil millones de parámetros); con overhead de activaciones y contexto largo, se recomienda al menos 16-24 GB.
- GPU recomendadas: H100 o A100 para lotes grandes y contexto de 65.536 tokens; RTX 4090 (24 GB) viable en BF16 con lotes pequeños.
- Cabe en GPU de consumo: sí, en RTX 4090 y GPUs con 24 GB o más en BF16; en GPUs de 16 GB requeriría cuantización, no documentada por el autor.
- Opciones de despliegue: transformers (librería declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El coste de entrenamiento reportado es de 27,7576 horas-GPU H100 para el ajuste retenido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Métricas globales retenidas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loop-rubric-reward-qwen-4b-2026.12 (este) | 4,54 B | 65.536 | MSE 0,112981; signo 92,333 %; Pearson 0,718477; recall negativo 75,721 % | openmdw-1.1 | Hugging Face |
| open-athena/loop-rubric-reward-qwen-2b-2026.12 | no disponible | no disponible | Mejor MSE, exactitud de signo, Pearson, Spearman y recall negativo que el 4B; MSE mejora 2,762 % y exactitud de signo 0,0406 puntos sobre el 0,8B | no disponible | Hugging Face (recomendado por el autor) |
| open-athena/loop-rubric-reward-qwen-0.8b (referencia de bajo coste) | no disponible | no disponible | Peor MSE que el 2B; referencia viable de menor coste | no disponible | Hugging Face |

El autor recomienda explícitamente el checkpoint de 2B sobre este de 4B: cuesta más y pierde frente al 2B en las métricas globales, aunque presenta compensaciones en métricas individuales de la cohorte #91. El 2B tiene un coste de ajuste retenido aproximadamente un 42 % superior al del 0,8B.

## Limitaciones y advertencias

- Artefacto de investigación: el autor declara que no ha sido probado ni evaluado adecuadamente y que no es necesariamente seguro; uso en producción bajo responsabilidad del usuario.
- Una sola semilla y un único subconjunto de entrenamiento congelado: los resultados pueden no generalizar.
- Errores del profesor, solapamiento de tareas entre ejecuciones y pertenencia solapada de series: las métricas de cohortes no son independientes entre sí.
- Conjunto retenido enriquecido en negativos por longitud: puede sesgar las métricas hacia la detección de trazas largas.
- Solo inglés: no hay soporte multilingüe documentado.
- Licencia openmdw-1.1 con la licencia Apache-2.0 del modelo base preservada; revisar ambas antes de uso comercial.
- No es un modelo generativo: no puede usarse para texto, código, tool calling ni agentes; únicamente puntúa trazas.
- Las trazas de entrenamiento y los registros de juicio por traza permanecen en almacenes restringidos y no se publican.
- El modelo de 4B pierde frente al de 2B en las métricas globales retenidas, por lo que su elección debe justificarse por las métricas específicas de la cohorte #91.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-athena/loop-rubric-reward-qwen-4b-2026.12
- Checkpoint recomendado (2B): https://huggingface.co/open-athena/loop-rubric-reward-qwen-2b-2026.12
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Experimento y discusión: https://github.com/marin-community/marin-logbooks/issues/130
- Rama de código: https://github.com/marin-community/marin-logbooks/tree/codex/130-loop-rubric-reward
- Código congelado y notebook: https://github.com/marin-community/marin-logbooks/blob/ffa5225554e9ccdd651f3ec60e20e17a8623f9ac/logbooks/130-loop-rubric-reward/notebook.md

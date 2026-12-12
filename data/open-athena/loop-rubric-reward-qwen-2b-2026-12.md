# open-athena/loop-rubric-reward-qwen-2b-2026.12

## Resumen

Loop-rubric reward-qwen-2b-2026.12 es un modelo de recompensa (reward model) de tipo regresión construido por open-athena sobre el backbone de Qwen3.5-2B. Su función no es generar texto, sino asignar una puntuación escalar única a una traza de ejecución (rollout trace) de un agente, aproximando el juicio de un evaluador con rúbrica. Está diseñado específicamente para detectar comportamientos patológicos en agentes: bucles repetitivos, divagación, comportamiento fuera de política, ciclos de herramientas repetidos y pausas largas.

El modelo emplea la arquitectura `Qwen3_5ForSequenceClassification` con una única etiqueta de regresión. Se entrenó sobre trazas de codificación, uso de herramientas y razonamiento puntuadas con rúbrica, procedentes de las series de logbooks de Marin (#105, #115 y #91), usando GLM-5.3-Flash como profesor. Los parámetros de visión del backbone base permanecieron congelados; solo se entrenaron el backbone de texto y la cabeza de regresión escalar.

Es relevante ahora porque los pipelines de agentes en producción necesitan mecanismos automáticos de control de calidad que detecten cuándo un agente entra en bucle o se desvía, y este checkpoint ofrece una señal de recompensa ligera (2B parámetros) y desplegable en hardware modesto, con métricas de acuerdo con el profesor publicadas sobre un conjunto de validación de 27.078 trazas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForSequenceClassification (transformer con cabeza de regresión escalar) |
| Parametros totales | 2.213.243.712 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens Qwen (entradas mayores se excluyen sin truncar) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | openmdw-1.1 (con licencia Apache-2.0 del modelo base Qwen preservada en LICENSE.Qwen-Apache-2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B (revisión `15852e8c16360a2fea060d615a32b45270f8a8fc`) y sustituye la cabeza de lenguaje por una cabeza de clasificación de secuencia con una sola etiqueta de regresión. La salida es un escalar crudo que aproxima la puntuación de un juez con rúbrica. Los parámetros de visión del backbone quedaron congelados durante el entrenamiento; solo se actualizaron el backbone de texto y la cabeza de regresión.

Los datos de entrenamiento son trazas puntuadas con rúbrica de las series de logbooks de Marin #105, #115 y #91, con GLM-5.3-Flash como profesor y reutilización de veredictos archivados de #105. Las señales de herramientas repetidas y pausas largas se incorporaron mediante el framework VerifyIt. La función objetivo asigna -1 a cualquier criterio marcado; en caso contrario, el objetivo es `0.1 + 0.9 * min(generated_tokens / 32768, 1)`. Los errores y entradas de juez incompletas no tienen objetivo. El catálogo congelado contiene 17.111 trazas de entrenamiento y 27.078 de validación, con runs disjuntos (asignación por SHA256 del run módulo cinco). Se usó una época, semilla 17, AdamW fusionado a 2e-5, schedule lineal, warmup 0.03, weight decay 0.01, batch efectivo 32, autocast BF16, parámetros FP32 y gradient checkpointing; los ajustes grandes usaron FSDP1 en ocho H100. Todos los modelos finales completaron el paso 535. El coste de ajuste retenido medido fue de 12,8024 horas-GPU H100 (12,5560 horas-GPU dentro de `Trainer.train`).

## Capacidades

- Puntuación de recompensa escalar: asigna un valor numérico crudo a una traza de ejecución completa renderizada.
- Detección de bucles: aproxima un juez de rúbrica para comportamiento en bucle y ciclos de herramientas repetidos.
- Detección de divagación y comportamiento fuera de política (off-policy).
- Detección de pausas largas (long stalls) en trazas de agente.
- Evaluación de trazas de codificación, uso de herramientas y razonamiento.
- Modelo de clasificación/regresión: no genera texto ni mantiene conversación.
- No soporta tool calling ni function calling como capacidad generativa.
- No soporta agentes ni razonamiento multi-paso por sí mismo; es un evaluador de los mismos.
- Capacidad multilingüe limitada al inglés (`en`).
- No dispone de modo thinking, visión ni audio activos (parámetros de visión congelados y no usados).

## Casos de uso

- Control de calidad en pipelines de agentes: puntuar cada traza de ejecución antes de aceptarla en producción, usando el escalar de recompensa para descartar rollouts con bucles o divagación.
- Filtrado de datos para RLHF/DPO: usar la puntuación como señal de recompensa o filtro para seleccionar trazas limpias de un corpus de rollouts, aprovechando la alta recall de casos limpios (95,292 % en overall).
- Detección de bucles en agentes de codificación: integrar el modelo en el bucle de un agente que ejecuta herramientas repetidamente, cortando la ejecución cuando la puntuación cae por debajo de cero.
- Monitorización de agentes de uso de herramientas: evaluar trazas de tool use para detectar ciclos repetidos y pausas largas mediante las señales del framework VerifyIt.
- Evaluación automática de razonamiento: puntuar cadenas de razonamiento largas para detectar divagación, con ventana de 65.536 tokens que cubre trazas extensas.
- Investigación en reward modeling: servir como referencia ligera (2B) para experimentos de jueces con rúbrica, con métricas de acuerdo con el profesor publicadas y reproducibles.
- Despliegue en hardware modesto: al ser un modelo de 2B, puede ejecutarse en una sola GPU consumer para scoring en lote de trazas, con coste de ajuste documentado de 12,8 horas-GPU H100.

## Benchmarks y rendimiento

Métricas de comparación-v1 sobre el conjunto de validación (acuerdo con el profesor, umbral de signo cero sobre las salidas crudas de la cabeza):

| Cohorte | N | MSE | Precision de signo | Pearson | Spearman | Recall negativo | Recall limpio |
|---|---:|---:|---:|---:|---:|---:|---:|
| overall | 27.078 | 0,111733 | 92,463 % | 0,725216 | 0,651492 | 76,575 % | 95,292 % |
| 105 | 2.922 | 0,126473 | 91,786 % | 0,801215 | 0,722782 | 85,981 % | 93,787 % |
| 115 | 21.753 | 0,103035 | 92,452 % | 0,738804 | 0,652756 | 78,378 % | 94,929 % |
| 91 | 5.325 | 0,147267 | 92,507 % | 0,682118 | 0,636399 | 69,570 % | 96,791 % |

Líneas base solo de entrenamiento sobre el mismo conjunto de validación: MSE constante 0,220971 / precisión de signo 84,881 %; OLS solo de longitud MSE 0,216680 / precisión de signo 85,479 % / Spearman -0,425041. La característica de longitud es `min(generated_tokens/32768,1)`.

Comparación interna entre tamaños: frente al modelo de 0,8B, el 2B mejora el MSE un 2,762 % y la precisión de signo solo 0,0406 puntos porcentuales (11 signos adicionales correctos); el recall negativo mejora en #115 y empeora en #105/#91; su coste de ajuste retenido es aproximadamente un 42 % mayor. El modelo de 4B cuesta más y pierde frente al 2B en las métricas globales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2.213 millones de parámetros, en BF16 requiere aproximadamente 4,4 GB de pesos, más overhead de activaciones para contexto largo.
- GPU recomendadas: H100 para ajuste (el autor usó ocho H100 con FSDP1); para inferencia, cualquier GPU con suficiente VRAM para el contexto usado.
- Cabe en GPU consumer: probable en tarjetas con 8-16 GB para contextos moderados, aunque no se documenta oficialmente.
- Opciones de despliegue: transformers (librería declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Coste de ajuste medido: 12,8024 horas-GPU H100 (tareas de ajuste retenidas); 16,6503 horas-GPU incluyendo sondas, ajuste y evaluación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MSE (overall) | Precision de signo | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| loop-rubric-reward-qwen-2b-2026.12 | 2,21B | 65.536 | 0,111733 | 92,463 % | openmdw-1.1 | Hugging Face |
| loop-rubric-reward 0,8B (referencia del autor) | no disponible | no disponible | no disponible (mejora del 2,762 % frente a este) | no disponible (0,0406 pp menos) | no disponible | referencia interna |
| loop-rubric-reward 4B (referencia del autor) | no disponible | no disponible | peor que 2B en métricas globales | no disponible | no disponible | referencia interna |

No se dispone de comparación con modelos de recompensa externos en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: el autor declara que no ha sido probado ni evaluado adecuadamente y que no es necesariamente seguro; uso en producción bajo propio riesgo.
- Una sola semilla y un único subconjunto de entrenamiento congelado; los resultados pueden no generalizar.
- Errores del profesor, solapamiento de tareas entre runs y pertenencia solapada a series afectan a las métricas.
- Recall negativo limitado (76,575 % overall; 69,570 % en #91): puede dejar pasar trazas negativas.
- Solo inglés; sin soporte multilingüe.
- Entradas renderizadas por encima de 65.536 tokens Qwen se excluyen sin truncar, lo que puede descartar trazas largas.
- El repositorio contiene solo archivos de modelo y metadatos; las trazas de entrenamiento y los registros de juicio por traza permanecen en almacenes restringidos.
- Licencia openmdw-1.1 con la Apache-2.0 del modelo base preservada; verificar condiciones para uso comercial.
- No es un modelo generativo: no debe usarse para conversación, tool calling ni generación de código.

## Enlaces

- Hugging Face: https://huggingface.co/open-athena/loop-rubric-reward-qwen-2b-2026.12
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Experimento y discusión: https://github.com/marin-community/marin-logbooks/issues/130
- Rama de código: https://github.com/marin-community/marin-logbooks/tree/codex/130-loop-rubric-reward
- Código y notebook congelados: https://github.com/marin-community/marin-logbooks/blob/ffa5225554e9ccdd651f3ec60e20e17a8623f9ac/logbooks/130-loop-rubric-reward/notebook.md

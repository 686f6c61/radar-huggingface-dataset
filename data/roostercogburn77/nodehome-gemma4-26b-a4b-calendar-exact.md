# RoosterCogburn77/nodehome-gemma4-26b-a4b-calendar-exact

## Resumen

nodehome-gemma4-26b-a4b-calendar-exact es un adaptador LoRA (PEFT) entrenado por RoosterCogburn77 sobre el modelo base google/gemma-4-26B-A4B-it de Google DeepMind, en el marco de la competición White Circle Halo (Track 14). No es un modelo completo, sino un conjunto de pesos de adaptación de 0,1 GB que se aplica sobre el modelo base para especializarlo en una tarea concreta: aritmética de calendario determinista, evaluada mediante un verificador exacto fijado por sha256.

El problema que aborda es específico y medible: el modelo base tiende a consumir su presupuesto de razonamiento en un canal de pensamiento largo y se trunca antes de emitir la respuesta cuando se le limita a 2048 tokens. El fine-tuning reduce esa truncación del 96,25% al 1,88% en el conjunto OOD reservado, lo que eleva la tasa de acierto del 3,75% al 53,75% y reduce la latencia mediana de 22,39 s a 2,01 s.

Es relevante como caso de estudio de compresión de presupuesto de razonamiento mediante SFT con LoRA, más que como mejora general de capacidades: el modelo base ya es casi perfecto (96,15-100%) en las filas donde no se trunca. La ficha se basa exclusivamente en los datos publicados en la model card; cualquier dato no presente se indica como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer (modelo base Gemma 4, presumiblemente MoE por la nomenclatura A4B; no confirmado en la informacion) |
| Parametros totales | No disponible para el adaptador; el modelo base se denomina 26B (no confirmado) |
| Parametros activos | No disponible (la nomenclatura A4B sugiere ~4B activos, sin confirmar) |
| Longitud de contexto | No disponible en la model card; el entrenamiento uso max_length=2048 |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con license_link a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA SFT con r=64 y alpha=128 aplicado sobre las proyecciones q_proj, k_proj, v_proj y o_proj del modelo de lenguaje del base. Se entrenó con expert_parallel_size=1 y gradient checkpointing activado. La configuración de la etapa 1 usó max_length=2048, max_steps=110 (2 épocas sobre 55 pasos empaquetados), scheduler coseno con 6 pasos de warmup, packing activado (220 bloques empaquetados de 2048 tokens por época) y un campo reasoning_effort.

Los datos de entrenamiento son 1200 filas del split sft_train del dataset calendar_exact_v1, con SHA-256 fijado en DATASET_CARD.md, sin corpus externo ni datos personales. El entrenamiento se ejecutó en HF Jobs con 1x H200 (hopper-1.3.0), con un runtime de 146,63 s y 873.692 tokens de entrada vistos y 558.648 tokens de salida sin enmascarar. La pérdida bajó de 1,1847 a 0,003347 en el paso global 110. El coste total de la etapa 1 fue de 2,69 dólares (0,32 de entrenamiento y 2,37 de evaluación emparejada).

## Capacidades

- Generación de texto y razonamiento dentro del dominio de aritmética de calendario determinista (tarea calendar_exact_v1).
- Ejecución de razonamiento multi-paso bajo un presupuesto de tokens restringido, con reducción drástica de la truncación antes de la respuesta.
- Soporte del campo reasoning_effort en el entrenamiento, lo que sugiere control del esfuerzo de razonamiento (no documentado como capacidad de inferencia general).
- Capacidades heredadas del modelo base Gemma 4 (no detalladas en la model card): no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, thinking mode): no disponible más allá del canal de pensamiento implícito del base.

## Casos de uso

- Cálculo determinista de fechas y calendarios: el adaptador responde dentro del presupuesto de 2048 tokens en lugar de truncarse, lo que lo hace adecuado para tareas de conversión y aritmética de fechas donde se exige una respuesta exacta verificable.
- Automatización de respuestas con latencia acotada: la reducción de latencia mediana de 22,39 s a 2,01 s en OOD lo hace viable para flujos interactivos donde el modelo base resultaba demasiado lento por el canal de pensamiento largo.
- Evaluación de pipelines de verificación exacta: sirve como referencia para integrar verificadores sha256 en pipelines de CI que validen salidas de modelos de lenguaje.
- Investigación sobre compresión de presupuesto de razonamiento: útil para estudiar cómo el SFT con LoRA reduce la truncación sin mejorar la precisión condicional, un fenómeno relevante para diseñar límites de max_tokens en producción.
- Prototipado de asistentes de agenda: como base para tareas de scheduling donde la corrección de la fecha es crítica, aunque con la advertencia de que la familia epoch_conv sigue fallando (0,0250).
- Experimentos de bajo coste con PEFT: el adaptador (0,1 GB) y el coste de entrenamiento (2,69 dólares) lo convierten en un ejemplo reproducible para equipos que quieran replicar un ciclo SFT + evaluación emparejada en una sola GPU H200.

## Benchmarks y rendimiento

Resultados medidos en calendar_exact_v1 (base frente al adaptador, mismo servidor, max_tokens=2048, reasoning_effort=medium, semillas 42/137/2026 a T=0,7 más greedy, IC bootstrap del 95% y McNemar exacto bilateral):

| Split | Base pass | Adapter pass | Delta | IC 95% | McNemar p | Truncacion (base -> adaptador) |
|---|---|---|---|---|---|---|
| eval_seen (200 items) | 0,1250 | 0,7563 | +0,6313 | [+0,5750, +0,6876] | 3,78e-140 | 696 -> 3 |
| eval_ood (200 items, reservado) | 0,0375 | 0,5375 | +0,5000 | [+0,4425, +0,5588] | 7,21e-113 | 770 -> 15 |
| eval_canary (60 items) | 0,8375 | 0,9750 | +0,1375 | [+0,0708, +0,2083] | 3,61e-08 | 39 -> 0 |

En eval_ood, los tokens de finalización medios pasaron de 2033,1 a 203,9 y la latencia mediana de 22,39 s a 2,01 s (unas 10 veces menos). La truncación por límite de pensamiento en OOD bajó del 96,25% al 1,88%. La familia más difícil, epoch_conv, se mantiene en 0,0250 (5/200) para el adaptador. La precisión condicional del adaptador en sus propias filas no truncadas en eval_ood es 430/785 = 0,5478, frente a 30/30 = 1,0000 del base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el adaptador LoRA pesa 0,1 GB y requiere cargar el modelo base completo, cuyo tamaño exacto no se detalla.
- GPU recomendadas: H200 (usada en entrenamiento y evaluación con vLLM 0.32.0-1.3.0); no se documentan otras.
- ¿Cabe en GPU de consumo? No disponible; depende del modelo base, no confirmado.
- Opciones de despliegue: vLLM con --enable-lora (probado); PEFT como librería de carga del adaptador; otras opciones no documentadas.
- Latencia y throughput: latencia mediana en eval_ood de 2,01 s con el adaptador frente a 22,39 s del base; throughput no disponible.

## Comparativa con modelos similares

No se dispone de comparaciones con otros adaptadores o modelos de la misma categoría en la información proporcionada. La model card solo compara el adaptador con su modelo base (google/gemma-4-26B-A4B-it) en los splits de calendar_exact_v1, cuyos resultados figuran en la sección de benchmarks. Alternativas comparables: no disponible.

## Limitaciones y advertencias

- La mejora es compresión de presupuesto de razonamiento bajo max_tokens=2048, no una mejora general de capacidad: el base ya acierta el 96,15-100% en las filas no truncadas.
- La familia epoch_conv (OOD reservada) se queda en 0,0250 (5/200); el fine-tune no resuelve esa conversión.
- En eval_ood, la precisión condicional del adaptador en sus filas no truncadas (0,5478) es inferior a la del base (1,0000): responde dentro del presupuesto pero no siempre correctamente.
- Evaluación limitada a un conjunto de semillas (42/137/2026) más greedy, una sola H200 y un único dataset (calendar_exact_v1).
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no cuantificado en la model card; la tarea usa verificador exacto, lo que mitiga el riesgo en ese dominio pero no lo caracteriza fuera de él.
- Idiomas soportados: no disponible; la model card no detalla capacidades multilingües.
- Licencia Apache 2.0 con enlace a la licencia de Gemma 4; conviene revisar los términos del modelo base para uso comercial, ya que el adaptador hereda las restricciones del base.
- Advertencia de producción: el adaptador está especializado en una tarea estrecha y no debe desplegarse como sustituto general del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/RoosterCogburn77/nodehome-gemma4-26b-a4b-calendar-exact
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset: https://huggingface.co/datasets/RoosterCogburn77/calendar-exact-v1
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Paper, blog, repositorio o demo adicionales: no disponible

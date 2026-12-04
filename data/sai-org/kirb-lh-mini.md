# sai-org/Kirb-LH-Mini

## Resumen

Kirb-LH-Mini es un modelo de lenguaje causal de tipo Llama desarrollado por sai-org, concebido como un checkpoint de ingeniería para el estudio del razonamiento en modelos compactos. Con 162,83 millones de parámetros en float32, se ha entrenado mediante destilación sobre el corpus Kirb Heavy Reasoning Distillation Data, compuesto por 35.927 filas de trazas de razonamiento verificadas de forma independiente, más 3.992 filas de validación reservadas. El modelo se distribuye bajo licencia Apache 2.0 en un único archivo safetensors de 651 MB.

La arquitectura sigue el esquema transformer de la familia Llama, con 30 capas, dimensión oculta de 576 y 9 cabezas de atención (3 cabezas KV mediante GQA), una longitud de contexto configurada de 8.192 tokens y un vocabulario de 49.152 entradas. El entrenamiento se realizó durante 3 épocas, 3.369 pasos globales y 107.808 muestras vistas, con una tasa de aprendizaje de 2e-05 y un tamaño de lote efectivo de 32 en 2 GPUs Tesla T4, completándose en 5.663 segundos.

Su relevancia radica en que documenta de forma transparente una mejora medida en evaluación local pareada (9 victorias, 1 regresión, 1 sin cambio) sobre benchmarks como ARC, HellaSwag, PIQA y Winogrande, sin presentarse como un asistente de propósito general ni como un resultado de leaderboard oficial. El autor lo posiciona explícitamente como material para investigación y experimentación controlada con formatos de prompt, puertas de evaluación y parcheado en el espacio de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal, familia Llama (30 capas, hidden 576, 9 cabezas, 3 KV heads, GQA) |
| Parametros totales | 162.826.560 (162,83 M) en float32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (configurada) |
| Tipos de cuantizacion | No disponible (el repo solo publica pesos safetensors en float32) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo único, 651 MB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal de la familia Llama con 30 capas, dimensión oculta de 576 y 9 cabezas de atención, de las cuales 3 son cabezas KV gracias al uso de Grouped Query Attention (GQA). El vocabulario es de 49.152 tokens y el contexto configurado alcanza los 8.192 tokens. El checkpoint se distribuye en float32 dentro de un único archivo safetensors de 651 MB, acompañado de `config.json`, `generation_config.json` y los ficheros de tokenizador.

El entrenamiento consistió en 3 épocas sobre el split de 35.927 filas del primer snapshot publicado del corpus Kirb Heavy Reasoning Distillation Data, con 3.369 pasos globales planificados y ejecutados sin truncamiento, 107.808 muestras vistas, tasa de aprendizaje de 2e-05, lote de 16 por dispositivo en 2 GPUs (32 efectivo) y una pérdida final de entrenamiento de 0,171451. La ejecución completa requirió 5.663 segundos en 2x Tesla T4. Cada fila del corpus es una tarea de razonamiento difícil con respuesta verificada por máquina y un campo `trace_author` que distingue trazas generadas por programa de las generadas por modelo; el autor advierte que las trazas programáticas reflejan el algoritmo del solucionador, no un estilo explicativo humano natural. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto causal en inglés con formato de razonamiento destilado.
- Razonamiento de múltiples pasos sobre tareas con respuesta verificable, según el corpus de entrenamiento.
- Mejora medida en tareas de sentido común y conocimiento general (ARC easy/challenge, HellaSwag, PIQA, Winogrande) en evaluación local pareada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-step autónomo: no disponible como capacidad declarada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.
- Aritmética estilo GSM8K: sin competencia adquirida (exactitud 0 antes y después en el harness local).

## Casos de uso

- Investigación sobre destilación de razonamiento: permite estudiar cómo un corpus sintético verificado por programa afecta a las curvas de pérdida y perplejidad de validación (de 2,145896 a 0,102805 y de 8,5497 a 1,1083 respectivamente) en un modelo de 162,83 M de parámetros.
- Experimentación controlada con formatos de prompt: su tamaño reducido y su contexto de 8.192 tokens permiten iterar rápidamente sobre plantillas de razonamiento y comparar resultados pareados con el checkpoint preentrenamiento.
- Evaluación de puertas de calidad (evaluation gates): útil para validar harnesses locales de benchmarks como ARC, HellaSwag o PIQA antes de escalar a modelos mayores, dado que el autor publica predicciones por ítem en `eval/predictions_before.jsonl` y `eval/predictions_after.jsonl`.
- Parcheado en el espacio de pesos (weight-space patching): el checkpoint sirve como banco de pruebas para técnicas de edición de pesos y análisis de interferencia entre capacidades en modelos pequeños.
- Prototipado downstream con revisión humana: adecuado para generar borradores de cadenas de razonamiento en tareas de sentido común que luego se revisan y evalúan con métricas específicas de la tarea.
- Estudio de regresiones tras destilación: el caso documentado de `piqa.acc_norm` (-0,002176) permite analizar cómo el ajuste fino sobre razonamiento puede degradar ligeramente otras capacidades.
- Docencia y divulgación: modelo lo bastante pequeño (651 MB, inferencia en T4) para demostrar en clase el ciclo completo de entrenamiento, evaluación pareada y análisis de resultados.

## Benchmarks y rendimiento

Resultados de evaluación local pareada (no protocolo oficial, `official_protocol=false`) frente al checkpoint preentrenamiento:

| Benchmark | Metrica | Antes | Despues | Delta | Resultado |
|---|---|---:|---:|---:|---|
| arc_easy | acc | 0,5762 | 0,5884 | +0,0122 | victoria |
| arc_easy | acc_norm | 0,5387 | 0,5606 | +0,0219 | victoria |
| arc_challenge | acc | 0,2790 | 0,2986 | +0,0196 | victoria |
| arc_challenge | acc_norm | 0,3020 | 0,3166 | +0,0145 | victoria |
| hellaswag | acc | 0,3470 | 0,3640 | +0,0170 | victoria |
| hellaswag | acc_norm | 0,4250 | 0,4300 | +0,0050 | victoria |
| piqa | acc | 0,6741 | 0,6757 | +0,0016 | victoria |
| piqa | acc_norm | 0,6746 | 0,6725 | -0,0022 | regresion |
| winogrande | acc | 0,5249 | 0,5280 | +0,0032 | victoria |
| winogrande | acc_norm | 0,5249 | 0,5280 | +0,0032 | victoria |
| gsm8k | acc | 0,0000 | 0,0000 | +0,0000 | sin cambio |

Split de validación reservado (split de datos, no benchmark humano):

| Metrica | Antes | Despues | Delta |
|---|---:|---:|---:|
| Pérdida de validación | 2,145896 | 0,102805 | -2,043091 |
| Perplejidad de validación | 8,5497 | 1,1083 | -7,4414 |
| Exactitud de respuesta verificable | 13/300 | 95/300 | +82 |
| Perplejidad de corpus genérico | 52,1561 | 48,5510 | -3,6051 |

Balance: 9 victorias, 1 regresión, 1 sin cambio.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 ocupan aproximadamente 651 MB; con overhead de activaciones y caché KV para 8.192 tokens, se estima un uso por debajo de 2 GB en float32 y alrededor de 0,5 GB en cuantización de 8 bits.
- GPU recomendadas: el propio autor entrenó en 2x Tesla T4, por lo que cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia; A100 y H100 no son necesarias.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o más; también en GPUs de gama baja con 4 GB.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`) y endpoints compatibles (tag `endpoints_compatible`). No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kirb-LH-Mini | 162,83 M | 8.192 | Apache 2.0 | Hugging Face (sai-org) | Checkpoint de destilación de razonamiento, evaluación local pareada |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | No se han identificado en la información proporcionada modelos de la misma categoría con datos verificables |

No se dispone de datos de benchmarks oficiales ni de modelos comparables documentados en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Las evaluaciones son mediciones locales pareadas, no puntuaciones oficiales de leaderboard; los números absolutos no son comparables con entradas publicadas.
- El checkpoint no es una mejora uniforme: `piqa.acc_norm` regresiona -0,0022.
- La exactitud en GSM8K es 0 tanto antes como después; el corpus no aportó competencia aritmética.
- El corpus de entrenamiento es sintético y verificado por programa; las trazas programáticas reflejan el algoritmo del solucionador, no un estilo humano natural.
- Solo soporta inglés según la model card.
- Uso fuera de alcance: decisiones no supervisadas de alto riesgo (médicas, legales, financieras o de seguridad crítica).
- No debe presentarse como asistente de propósito general.
- Sesgos conocidos: no documentados explícitamente en la información proporcionada; al entrenarse sobre datos sintéticos, cabe esperar sesgos derivados del generador de trazas.
- Riesgo de alucinación: no cuantificado en la información disponible; el tamaño reducido y el dominio acotado del corpus sugieren cautela en producción.
- Licencia Apache 2.0: permite uso comercial, pero el autor restringe explícitamente el uso no supervisado de alto riesgo.
- El harness de evaluación es una reimplementación local de los formatos estándar, no el protocolo oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sai-org/Kirb-LH-Mini
- Dataset de destilación: https://huggingface.co/datasets/sai-org/Kirb-Heavy-Reasoning-Distill-Data
- Informe de evaluación: `eval/report.json` dentro del repositorio del modelo
- Predicciones por ítem: `eval/predictions_before.jsonl` y `eval/predictions_after.jsonl` dentro del repositorio del modelo

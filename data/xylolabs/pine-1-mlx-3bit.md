# Xylolabs/Pine-1-MLX-3bit

## Resumen

Pine-1-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo Pine-1, un MoE de 35B parámetros totales y 3B activos desarrollado por Xylolabs a partir de Qwen4-35B-A3B. La cuantización está pensada para ejecutarse en Apple Silicon con memoria unificada, ocupando 29,56 GB en disco frente a los 36,15 GB de la versión 4 bits y los 61,15 GB de la versión 8 bits. El modelo base está afinado para razonamiento, código y coreano, procesa imágenes y dispone de ventana de contexto de 1M de tokens y una cabeza MTP nativa.

La relevancia de esta release es doble: por un lado, demuestra que un MoE de 35B puede comprimirse a 3 bits manteniendo un 90,31 % de acuerdo Top-1 con el modelo en BF16 y un KL medio de 0,04764; por otro, permite ejecutar un modelo de esa escala en equipos con 48 GB o más de memoria unificada, un segmento fuera del alcance de las cuantizaciones de 6 u 8 bits. La versión publicada incluye también los pesos de visión en BF16 y la cabeza MTP en 8 bits, aunque `mlx-lm` solo ejecuta el texto y no utiliza ninguno de los dos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), familia Qwen4 (`qwen4_moe`) |
| Parametros totales | 35B (35B-A3B según la model card) |
| Parametros activos | 3B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 3 bits (este repo); el modelo base dispone de builds MLX en 3, 4, 6 y 8 bits |
| Idiomas soportados | Coreano (entrenamiento específico) e inglés; el resto no disponible |
| Licencia | Apache-2.0 (Copyright 2026 Jiyong Youn / Xylolabs Inc.) |
| Formato de pesos | safetensors para MLX (`mlx`); incluye `model-vision.safetensors` en BF16 y `model-mtp.safetensors` en 8 bits |
| Tamano del repo | 29,6 GB |
| Libreria | mlx / mlx-lm |
| Modelo base | Xylolabs/Pine-1 (relación: quantized) |

## Arquitectura y entrenamiento

Pine-1 es un transformer con arquitectura de mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, derivado de Qwen4-35B-A3B y ajustado por Xylolabs para razonamiento, generación de código y coreano. Incorpora una cabeza MTP (multi-token prediction) nativa, que en este build se distribuye en 8 bits como archivo separado (`model-mtp.safetensors`) y no se utiliza con `mlx-lm`. La model card no especifica el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, por lo que esos datos quedan como no disponibles.

La cuantización a 3 bits es el elemento diferencial de este repo. Según la tabla de precisión publicada, frente a Pine-1 en BF16 la versión de 3 bits obtiene un KL de 0,05132 en WikiText-2, 0,02462 en chat y 0,06698 en held-out, con un KL medio de 0,04764 y un 90,31 % de acuerdo Top-1. La degradación es apreciable respecto a 4 bits (KL medio 0,01902, Top-1 93,71 %) pero se mantiene por encima del 90 % de coincidencia, lo que sitúa a esta build en el rango utilizable para inferencia en memoria reducida.

## Capacidades

- Generación de texto conversacional en modo chat, con plantilla de chat que admite control de esfuerzo de razonamiento (`reasoning_effort`: `low`, `high`, `xhigh`) y desactivación del modo pensamiento (`enable_thinking: false`).
- Razonamiento matemático y de dominio STEM: los benchmarks del modelo base cubren AIME, MATH-500, GPQA, HLE, MMLU-Pro y SuperGPQA.
- Generación y comprensión de código: LiveCodeBench v6 y HumanEval+, con soporte de instrucciones complejas (IFEval, IFBench).
- Capacidad de visión en el modelo base (pesos de imagen incluidos en el repo en BF16 como `model-vision.safetensors`), aunque `mlx-lm` no los carga y la inferencia por esa vía es solo de texto.
- Tool calling y uso de agentes: el modelo base reporta resultados en BFCL y AutomationBench.
- Capacidades multilingües centradas en coreano (CLIcK, KMMLU-Pro, KoBALT, HAE-RAE, CSAT) e inglés; el resto de idiomas no está documentado.

## Casos de uso

- Atención al cliente en coreano en turnos largos: la ventana de 1M tokens permite arrastrar historiales extensos y documentación de soporte sin truncar, y el ajuste específico en coreano reduce la mezcla de idiomas (la model card reporta 0 respuestas con chino en 200 respuestas cotidianas frente a 151 en Qwen4).
- Generación de código en producción: el modelo base obtiene 91,8 en HumanEval+ y 58,9 en LiveCodeBench v6, y admite tool calling (80,6 en BFCL) para integrarse en flujos de edición de código con acceso a herramientas.
- Razonamiento matemático asistido: 84,3 en MATH-500 y 85,6 en AIME con el modo pensamiento activado, útil para tutoría o verificación de cálculos paso a paso.
- Ejecución local en Mac con 48 GB o más de memoria unificada: al ocupar 29,56 GB en 3 bits, cabe en Mac Studio y MacBook Pro de gama alta, permitiendo trabajo con datos sensibles sin salida a la nube.
- Agentes multi-paso con herramientas: los resultados en AutomationBench (41,7 en la versión 1.0 y 53,3 en la 1.5) y BFCL lo hacen apto para orquestación de tareas con llamadas a funciones, siempre que se validen las acciones críticas.
- Clasificación y resumen de documentos largos: la ventana de 1M tokens permite procesar contratos, informes o expedientes completos en una sola pasada sin troceado agresivo.
- Prototipado de asistentes con modo pensamiento configurable: el control de `reasoning_effort` y `enable_thinking` permite ajustar latencia frente a calidad según el caso de uso.

## Benchmarks y rendimiento

Precisión de la cuantización MLX frente a Pine-1 en BF16 (evaluación en `mlx-lm`, WikiText-2, chat y held-out):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX-8bit | 61,15 GB | 0,00795 | 95,99 % | 0,00381 | 0,00854 | 0,00677 | 7/7 |
| MLX-6bit | 47,98 GB | 0,00962 | 95,75 % | 0,00480 | 0,01117 | 0,00853 | 7/7 |
| MLX-4bit | 36,15 GB | 0,02062 | 93,71 % | 0,01016 | 0,02629 | 0,01902 | 7/7 |
| MLX-3bit | 29,56 GB | 0,05132 | 90,31 % | 0,02462 | 0,06698 | 0,04764 | 7/7 |

Benchmarks del modelo base Pine-1 en BF16 (no de los archivos MLX; greedy, MTP desactivado, ejecución única salvo rango indicado en BENCHMARKS.md):

| Benchmark (%) | Pine-1 | Qwen4-35B | Solar 4.5 | Mi:dm 3.0 | EXAONE-4.5 | Kanana-2 Think |
|---|---:|---:|---:|---:|---:|---:|
| AIME 26 / GPQA | 85,6 / 84,6 | 93,3 / 85,1 | 90,0 / 86,9 | 93,3 / 80,3 | 73,3 / 78,3 | 60,0 / 61,1 |
| MATH-500 / HLE | 84,3 / 16,8 | 81,0 / 17,8 | 79,0 / 31,2 | 88,2 / 14,0 | 86,8 / 11,4 | 86,4 / 11,0 |
| MMLU-Pro / SuperGPQA | 82,6 / 61,8 | 84,6 / 66,5 | 82,7 / 59,8 | 80,4 / 59,8 | 79,2 / 53,4 | 74,8 / 49,7 |
| LCB v6 / HumanEval+ | 58,9 / 91,8 | 56,6 / 91,8 | 71,4 / 94,5 | 55,4 / 95,1 | 59,4 / 89,6 | 41,7 / 90,2 |
| IFEval EN / IFBench | 88,4 / 47,7 | 89,6 / 45,9 | 96,3 / 86,9 | 86,7 / 81,1 | 74,8 / 48,0 | 83,7 / 48,0 |
| CLIcK / KMMLU-Pro | 82,2 / 71,4 | 82,7 / 72,2 | 90,8 / 75,6 | 84,9 / 72,5 | 81,0 / 68,0 | 74,2 / 61,4 |
| KoBALT / HAE-RAE | 60,1 / 69,0 | 60,1 / 66,6 | 65,4 / 68,2 | 58,9 / 71,5 | 48,9 / 62,3 | 36,1 / - |
| AutomationBench 1.0 / BFCL | 41,7 / 80,6 | 46,7 / 77,8 | 13,3 / 75,4 | 1,7 / 65,1 | - / 78,6 | - / 80,6 |
| AutomationBench 1.5 / MMMU-Pro | 53,3 / 69,7 | 82,2 / 72,3 | - | - | - | - |

En el CSAT 2027 (preguntas de texto, sobre 352,5): Solar 327,7, Pine-1 315,5, Qwen4 304,4, Mi:dm 303,7, EXAONE 263,5 y Kanana 217,8. Los datos marcados como "-" o "…" en la tabla original no están disponibles.

## Requisitos de hardware

- Memoria unificada recomendada: 48 GB o más en Apple Silicon; el repo ocupa 29,56 GB en disco para los pesos de 3 bits.
- GPU: no aplica a este build; está destinado a Apple Silicon con MLX. Para CUDA habría que usar el modelo base en otro formato (no disponible en esta información).
- Consumo en consumer GPU: no aplica; en Mac con memoria unificada de 48 GB o superior es ejecutable. El modelo base en BF16, con 35B parámetros totales, requiere bastante más memoria.
- Despliegue: `mlx-lm` desde el pull request 2140 (ninguna release publicada conoce todavía Qwen4; la última es 0.32.2). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este repo.
- Ajustes de inferencia recomendados: modo pensamiento con temperatura 0,6 y top-p 0,95; modo sin pensamiento con 0,7 y 0,80.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Pine-1-MLX-3bit | 35B totales / 3B activos | 1M | Apache-2.0 | MLX (Apple Silicon) | Cuantización de 3 bits, 29,56 GB; 90,31 % Top-1 frente a BF16 |
| Pine-1-MLX-4bit | 35B / 3B | 1M | Apache-2.0 | MLX | 36,15 GB; 93,71 % Top-1, KL medio 0,01902 |
| Pine-1 MLX-8bit | 35B / 3B | 1M | Apache-2.0 | MLX | 61,15 GB; 95,99 % Top-1, KL medio 0,00677 |
| Qwen4-35B-A3B | 35B / 3B | 1M (según la comparativa de la model card) | no disponible en esta ficha | no disponible en esta ficha | Mejor en AIME, SuperGPQA, MMMU-Pro y AutomationBench; Pine-1 le supera en MATH-500 |
| Solar 4.5 | no disponible | no disponible | no disponible | no disponible | Mejor en IFBench, LiveCodeBench y CSAT; peor en AutomationBench |

## Limitaciones y advertencias

- La cuantización de 3 bits introduce pérdida medible: el KL medio pasa de 0,01902 (4 bits) a 0,04764 y el acuerdo Top-1 baja de 93,71 % a 90,31 %. Los benchmarks publicados corresponden al modelo en BF16, no a estos archivos MLX.
- Los pesos de visión (BF16) y la cabeza MTP (8 bits) están en el repo pero `mlx-lm` no los carga: la inferencia multimodal y la multi-token prediction no están disponibles por esa vía.
- Requiere una versión de `mlx-lm` instalada desde el pull request 2140; las releases estables no soportan Qwen4, lo que complica el despliegue reproducible en producción.
- La model card declara entrenamiento específico en coreano; el comportamiento en castellano y otros idiomas no está documentado ni evaluado.
- Riesgo de alucinación no cuantificado en la información disponible; el HLE de 16,8 % en el modelo base sugiere cautela en tareas de conocimiento avanzado.
- En tareas agénticas el modelo base queda por detrás de Qwen4 (AutomationBench 1.5: 53,3 frente a 82,2), por lo que no es recomendable para automatizaciones críticas sin validación.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar `NOTICE` por las atribuciones de copyright de Xylolabs y del modelo base.
- Solo ejecutable en Apple Silicon; no hay soporte documentado para GPUs CUDA en este repo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Pine-1-MLX-3bit
- Modelo base: https://huggingface.co/Xylolabs/Pine-1
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones hermanas: https://huggingface.co/Xylolabs/Pine-1-MLX-4bit, https://huggingface.co/Xylolabs/Pine-1-MLX-6bit, https://huggingface.co/Xylolabs/Pine-1-MLX-8bit
- Benchmarks detallados: https://huggingface.co/Xylolabs/Pine-1/blob/main/BENCHMARKS.md
- Precisión por tamaño (CSV): https://huggingface.co/Xylolabs/Pine-1-MLX-3bit/blob/main/accuracy-by-size.csv
- Pull request de mlx-lm con soporte Qwen4: https://github.com/ml-explore/mlx-lm/pull/2140
- Web del autor: https://xylolabs.com/en/
- Licencia: https://huggingface.co/Xylolabs/Pine-1-MLX-3bit/blob/main/LICENSE
- Aviso de atribución: https://huggingface.co/Xylolabs/Pine-1-MLX-3bit/blob/main/NOTICE

# shikaku2/Qwen3.8-Flash-Next-Gyro-M-GSQ-RCO-Merge

## Resumen

Qwen3.8-Flash-Next-Gyro-M-GSQ-RCO-Merge es una fusión (merge) a nivel de tensor de dos cuantizaciones GGUF publicadas del mismo modelo base, Qwen/Qwen3.8-Flash-Next: la variante Gyro-M de agentionai y la variante GSQ-RCO IQ3_XXS de ISTA-DASLab. El autor, shikaku2, empalma ambos ficheros eligiendo, para cada nombre de tensor, el que ocupa menos bytes, sin dequantizar ni recuantizar: los payloads se copian byte a byte y cada tensor conserva su dtype y su base (los expertos Gyro permanecen rotados con Hadamard; los IQ3 permanecen sin rotar). El resultado son 1224 tensores (806 procedentes de Gyro-M y 418 de ISTA IQ3_XXS) en un único fichero de 64,26 GB.

El modelo base es un MoE de Qwen con 125.743.653.760 parámetros totales según los metadatos del Hub. La relevancia de esta ficha es acotada: no es un modelo nuevo ni una cuantización nueva, sino un artefacto experimental de ingeniería de cuantización pensado para el motor Strata, que es el único que soporta el tipo de tensor TQ2_T (ggml id 144) presente en la mitad Gyro del fichero. llama.cpp mainline rechaza el fichero. El autor declara explícitamente que no existen métricas de KLD, perplejidad ni benchmarks de agentes o razonamiento para esta fusión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con expertos en base rotada Hadamard y tabla PLE; detalles de capas no disponibles |
| Parametros totales | 125.743.653.760 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mezcla por tensor: TQ2_T (ggml id 144, base Hadamard) de Gyro-M e i-quants IQ3_XXS / IQ4_NL de ISTA; 2,06 vs 2,125 bpw en 18 tensores fusionados gate/up |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license (etiqueta `license: other`) |
| Formato de pesos | GGUF (librería `gguf`), 1224 tensores, 64.256.835.424 bytes |

## Arquitectura y entrenamiento

El artefacto no aporta entrenamiento propio: es una operación de empalme sobre dos cuantizaciones del mismo modelo base Qwen3.8-Flash-Next. La arquitectura subyacente es un transformer MoE con 125,7 mil millones de parámetros totales, expertos fusionados gate/up y una tabla PLE (probablemente de n-gramas) que concentra la mayor parte del ahorro de tamaño: 50,66 GiB en Gyro-M frente a 26,82 GiB en esta fusión, al estar cuantizada como IQ4_NL tal y como la distribuye ISTA.

La innovación técnica del fichero es el criterio de selección por tensor: se compara el tamaño en bytes de cada tensor homónimo en ambos ficheros y se copia el menor, preservando su dtype y su base. Los tensores Gyro mantienen la rotación Hadamard; los IQ3 quedan en base plana. El loader de Strata honró la lista de rotación por tensor, emitiendo la especificación `0 0 1` para exactamente las 9 capas cuyos expertos provienen del lado IQ3 sin rotar. Los metadatos son idénticos byte a byte a los del fichero Gyro base salvo las tres claves `general.architecture.split.*`; `general.name` y `general.file_type` siguen describiendo el modelo base de forma deliberada. La procedencia por tensor está en `merge_report.csv` (columna 7 = fichero de origen) y la herramienta de construcción es `gguf-writer` del repositorio Llamp-Skill.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y respuesta a preguntas de opción múltiple: el autor midió ARC-Easy, ARC-Challenge, HellaSwag, WinoGrande y PIQA con puntuación por generación.
- Capacidad multilingüe: no disponible (el campo de idiomas del Hub está vacío).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el autor indica que no existen números de agentes para este fichero.
- Modo de pensamiento (etiquetas think): no disponible.
- Visión y audio: no disponible.

## Casos de uso

- Evaluación de técnicas de fusión de cuantizaciones: el fichero sirve como caso de estudio reproducible de empalme per-tensor con preservación de base (Hadamard vs. plana) y de cómo el loader debe respetar listas de rotación por tensor.
- Investigación sobre tablas PLE cuantizadas: permite comparar el impacto de una tabla PLE en IQ4_NL (26,82 GiB) frente a la variante original (50,66 GiB) en un mismo modelo y con el mismo resto de pesos.
- Despliegue en GPUs AMD de gama consumer con VRAM limitada: con 33,01 GiB de pesos residentes y caché de expertos auto-dimensionada a 6905 slots / 8,36 GiB, el autor lo cargó en una RX 9060 XT (gfx1200) de 15,9 GiB de VRAM mediante offload de expertos.
- Benchmarking de motores alternativos a llama.cpp: al requerir TQ2_T, el fichero es útil para validar implementaciones de kernels Hadamard-folded y de rutas i-quant en motores como Strata.
- Pruebas de regresión de carga y rendimiento: el protocolo standard-v1 de 22 peticiones con sanity 12/12 permite comparar decode corto (48,0 t/s), decode con prompt de 4k (42,7 t/s) y prompt de 16k (43,0 t/s) frente al fichero Gyro-M original.
- Reproducción de evaluación por generación en tareas de opción múltiple cuando no hay acceso a logits: el autor usó puntuación por generación con formato `ANSWER: <letter>` para obtener una media de 0,9300 en el conjunto MC.

## Benchmarks y rendimiento

Mediciones del autor en Strata 0.1.81-hip, AMD RX 9060 XT (gfx1200), 15,9 GiB de VRAM, motores frescos y un modelo a la vez. No hay KLD, perplejidad ni benchmarks de agentes o razonamiento.

Rendimiento (protocolo standard-v1, 22 peticiones, mediana):

| Metrica | Gyro-M | Esta fusion |
|---|---:|---:|
| Decode corto | 46,4 t/s | 48,0 t/s |
| Decode con prompt de 4k | 37,9 t/s | 42,7 t/s |
| Decode con prompt de 16k | 42,6 t/s | 43,0 t/s |
| Velocidad de prompt con 16k | 1119 t/s | 989 t/s |
| TTFT con prompt de 16k | 14,7 s | 16,6 s |

Precisión (suite MC, puntuación por generación, 100 muestras por tarea, greedy):

| Tarea | Gyro-M | Esta fusion |
|---|---:|---:|
| arc_easy | 0,990 | 0,990 |
| arc_challenge | 0,960 | 0,960 |
| hellaswag | 0,840 | 0,790 |
| winogrande | 0,910 | 0,920 |
| piqa | 0,990 | 0,990 |
| Media | 0,9380 | 0,9300 |

Con n=100 por tarea, 1σ ≈ 0,037, por lo que la diferencia de −0,008 en la media se considera paridad dentro del ruido, con una posible ligera pérdida en HellaSwag. En sondas de continuación greedy frente a Gyro-M, 4 de 8 respuestas fueron idénticas byte a byte y el resto divergió tras 9-13 palabras, todas correctas.

## Requisitos de hardware

- Pesos residentes: 33,01 GiB (payload de 59,83 GiB menos la tabla PLE); el fichero completo ocupa 64,26 GB.
- VRAM para inferencia completa en GPU: no disponible; el autor empleó offload de expertos con caché de 6905 slots / 8,36 GiB en una GPU de 15,9 GiB.
- GPU recomendadas: no disponible. El autor solo validó en AMD RX 9060 XT (gfx1200); los kernels de expertos con Hadamard están validados upstream en gfx1151/gfx1201.
- Cabe en GPU consumer: sí, con offload de expertos, al menos en AMD RX 9060 XT de 15,9 GiB; el comportamiento en otras consumer (NVIDIA incluidas) no está verificado.
- Opciones de despliegue: Strata (único motor que carga el fichero). llama.cpp mainline lo rechaza por falta de soporte de TQ2_T.
- Latencia y throughput: 48,0 t/s de decode corto, 42,7 t/s con prompt de 4k, 43,0 t/s con prompt de 16k, TTFT de 16,6 s con 16k, carga a 1,82 GiB/s (29,77 GiB cargados) y lectura directa de PLE a 37.446 filas/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta fusion (Gyro-M × GSQ-RCO IQ3_XXS) | 125,7 B totales | no disponible | Media MC 0,9300; 48,0 t/s decode corto | qwen-community-license | GGUF 64,26 GB, solo Strata |
| Qwen3.8-Flash-Next Gyro-M (agentionai) | 125,7 B totales | no disponible | Media MC 0,9380; 46,4 t/s decode corto | qwen-community-license | GGUF 91,97 GB |
| Qwen3.8-Flash-Next GSQ-RCO IQ3_XXS (ISTA-DASLab) | 125,7 B totales | no disponible | no disponible | qwen-community-license | GGUF 76,4 GB |
| Qwen/Qwen3.8-Flash-Next (base BF16) | 125,7 B totales | no disponible | no disponible (referencia para KLD, 354 GB) | qwen-community-license | Pesos completos |

## Limitaciones y advertencias

- El fichero mezcla tipos de tensor en una misma tabla: TQ2_T en base Hadamard junto a i-quants planos. llama.cpp mainline lo rechaza; solo Strata lo carga.
- No existen métricas de KLD, perplejidad ni benchmarks de agentes o razonamiento para esta fusión en ningún sitio; el autor pide explícitamente que no se citen números de terceros para este fichero.
- La evaluación de precisión se hizo por generación (formato `ANSWER: <letter>`) y no por loglikelihood, por lo que no es directamente comparable con lm-eval.
- La validación de kernels Hadamard-folded en gfx1200 es la primera evidencia end-to-end; el resto de comportamientos en gfx1200 está sin verificar.
- La ruta de la tabla PLE en IQ4_NL está validada según la documentación de Strata; en esta máquina leyó a 37k filas/s sin disparos del stall-watchdog.
- El prefill con prompts largos es un 11 % más lento que en Gyro-M, probablemente por perder el fast path de kernel de cuantización única en los expertos mixtos.
- Los metadatos `general.name` y `general.file_type` describen el modelo base, no la fusión; herramientas que dependan de esos campos pueden reportar información incorrecta.
- Licencia: sujeta a Qwen Community License por derivar de Qwen/Qwen3.8-Flash-Next; los tensores cuantizados provienen sin modificar de agentionai e ISTA-DASLab, cuyos términos aplican a esos ficheros. No se afirma licencia adicional.
- Sesgos conocidos: no disponible; no hay información sobre sesgos en la documentación proporcionada.
- Riesgo de alucinación: no disponible; no se han publicado evaluaciones específicas.
- Idiomas soportados: no disponible en los metadatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shikaku2/Qwen3.8-Flash-Next-Gyro-M-GSQ-RCO-Merge
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantización Gyro-M: https://huggingface.co/agentionai/Qwen3.8-Flash-Next-Gyro-GGUF
- Cuantización GSQ-RCO IQ3_XXS: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Motor Strata: https://github.com/eddoursul/Strata
- Herramienta gguf-writer (Llamp-Skill): https://github.com/shikaku2/Llamp-Skill

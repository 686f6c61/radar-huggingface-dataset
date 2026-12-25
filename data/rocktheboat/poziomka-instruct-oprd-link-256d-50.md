# RockTheBoat/poziomka-instruct-OPRD-Link-256d-50

## Resumen

Poziomka Run15 · OPRD-Link 256D · step 50 es un checkpoint experimental de un modelo MoE en polaco desarrollado por RockTheBoat, obtenido mediante destilación de conocimiento desde el modelo profesor Instruktor Lotnictwa 7B 2 (de cpral) usando el framework OPRD-Link. El modelo base es cpral/poziomka_instruct_eksperyment_bieg15_5214, del que hereda la arquitectura Bailing MoE, y el checkpoint representa el paso 50 de un proceso de 90 pasos que finaliza en una recuperación posterior con PowerOPD.

El problema que aborda este checkpoint no es el rendimiento final, sino el estudio de la transferencia de representaciones internas mediante regularización sobre los pesos ocultos y las deltas de capa. Se entrenó con fsdp2 sobre 12.800 respuestas generadas por el estudiante (1.837.002 tokens de respuesta), con un límite de 256 tokens por respuesta y 2048 de secuencia completa.

Su relevancia es puramente de investigación: los resultados en Łodyga (MT-Bench PL) muestran una caída severa respecto al estado previo (de 2,25 a 1,07 en promedio), con matemáticas en 0,28 y código en 0,15. Es un artefacto de diagnóstico experimental, no un modelo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bailing MoE (mixture-of-experts) |
| Parametros totales | 4,12 mil millones (4.119.797.632 según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 tokens (límite de secuencia completa durante el entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (pl) |
| Licencia | no disponible |
| Formato de pesos | safetensors (exportación en BF16 con routers en FP32) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Bailing MoE (etiqueta `bailing_moe` en el Hub) con código de modelo incluido en el repositorio (`custom_code`). La inferencia requiere activar `trust_remote_code`, por lo que se recomienda revisar el código antes de habilitarlo y fijar una revisión concreta. Los routers se mantuvieron congelados durante el destilado y se exportan en FP32, mientras que el resto de pesos se exporta en BF16 con la normalización final y la cabeza de salida congeladas.

El entrenamiento consistió en una destilación de 50 pasos con OPRD-Link desde Instruktor Lotnictwa 7B 2, usando AdamW con LR pico de 1e-05, 3 pasos de warmup, scheduler constante tras el warmup y batch global de 256. El estudiante generó 12.800 respuestas (1.837.002 tokens) durante el proceso. La pérdida combina una regularización sobre los pesos ocultos (peso 0,5), una sobre el cambio residual (peso 0,5) y un coeficiente log-norm de 0,1, con ámbitos por paso identificados por Link SHA-256 `9652dc889512f097b6c2adf88fc82113bc7727b858ca6677ecd7d53d6bbc4965`. Entre las métricas de diagnóstico, la loss bajó de 1,01428 a 0,88966, la distancia global oculta de 0,32736 a 0,27103 y la norma del gradiente de 0,24664 a 0,05727, mientras que el KL inverso por token (K1) subió de 0,66634 a 1,01108.

## Capacidades

- Generación de texto en polaco, orientada a instrucciones (formato `poziomka-instruct`).
- Capacidades multilingües: únicamente polaco según los metadatos.
- No dispone de tool calling, función calling, agentes, visión, audio ni modo de razonamiento documentado.
- La destilación pretendía transferir comportamiento del profesor, pero el autor indica que las respuestas del paso 50 son "a menudo fluidas pero genéricas y pierden las instrucciones", con matemáticas en 0,28 y código en 0,15 en Łodyga.

## Casos de uso

- Investigación sobre transferencia de representaciones: el checkpoint permite comparar distancias ocultas, normas y KL entre pasos para entender cómo evoluciona la alineación con el profesor en una arquitectura MoE.
- Diagnóstico de colapso de instrucciones: se puede usar como control negativo para medir cuándo y por qué un estudiante de destilación pierde la instrucción (media de 1,07 en Łodyga, con turno 1 en 1,31 y turno 2 en 0,84).
- Estudio de la recuperación con PowerOPD: al ser el paso previo al checkpoint de 90 pasos que alcanza 2,12, sirve como línea base para cuantificar la ganancia de la segunda fase de entrenamiento.
- Ablación de hiperparámetros de OPRD-Link: fijar la configuración de Link (oculto 0,5, residual 0,5, log-norm 0,1) y variarla para medir el efecto sobre las métricas de diagnóstico.
- Replicación de pipelines FSDP2 en MoE pequeños: el repositorio sirve como referencia de entrenamiento distribuido con 4,12 mil millones de parámetros totales y routers congelados.
- Evaluación comparativa de MoE en polaco: pese a su bajo rendimiento, permite contrastar un MoE destilado frente a modelos densos polacos de tamaño similar en tareas de seguimiento de instrucciones.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Łodyga (MT-Bench PL), media | 1,07 (0,96 / 1,10 / 1,16) |
| Łodyga, turno 1 | 1,31 |
| Łodyga, turno 2 | 0,84 |
| Łodyga, matemáticas | 0,28 |
| Łodyga, código | 0,15 |
| Referencia Run15 (checkpoint previo) | 2,25 |
| Checkpoint posterior PowerOPD (90 pasos) | 2,12 |

Métricas de destino por paso (K1, K3, KL por secuencia, tokens de respuesta medios, % de longitud alcanzada): paso 0: 0,6580 / 0,6514 / 95,80 / 145,6 / 29,1%; paso 10: 0,6682 / 0,6518 / 93,13 / 139,4 / 29,6%; paso 20: 0,7493 / 0,7478 / 105,32 / 140,6 / 31,7%; paso 30: 0,8663 / 0,8488 / 117,11 / 135,2 / 29,1%; paso 40: 0,9506 / 0,9081 / 124,57 / 131,0 / 25,1%; paso 50: 1,0497 / 1,0352 / 141,19 / 134,5 / 25,1%.

## Requisitos de hardware

- VRAM estimatoria para inferencia: no disponible en la información proporcionada; con 4,12 mil millones de parámetros en BF16 los pesos ocupan aproximadamente 8,2 GB, valor deducido del tamaño del repositorio.
- GPU recomendadas: no disponibles; por tamaño cabría en GPUs consumer con 16 GB de VRAM o más (RTX 4080, RTX 4090) en BF16, o con 12 GB en cuantizaciones de menor precisión, aunque no se documentan formatos de cuantización.
- Cabe en consumer GPU: plausible en RTX 4090 y RTX 4080 por volumen de pesos, pero no hay verificación oficial.
- Opciones de despliegue: la model card no documenta vLLM, llama.cpp, Ollama ni TGI; la inferencia requiere el código Bailing MoE incluido y `trust_remote_code`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Poziomka Run15 OPRD-Link 256D step 50 | 4,12 B (MoE) | 2.048 | Łodyga media 1,07 | no disponible | Hugging Face |
| Poziomka Run15 (base) | no disponible | no disponible | Łodyga media 2,25 | no disponible | no disponible |
| Poziomka Run15 PowerOPD a10 90 | no disponible | no disponible | Łodyga media 2,12 | no disponible | Hugging Face |
| Instruktor Lotnictwa 7B 2 | aproximadamente 7 B | no disponible | no disponible (profesor) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Es un checkpoint intermedio experimental: el propio autor recomienda usarlo solo para estudiar la transferencia de representaciones.
- Rendimiento bajo y colapso de instrucciones: media de 1,07 en Łodyga, con matemáticas en 0,28 y código en 0,15; turno 2 en 0,84.
- Alucinación y fluidez sin instrucción: el autor señala respuestas "fluidas pero genéricas" que ignoran instrucciones, lo que aumenta el riesgo de salida plausibles pero incorrectas.
- Licencia no disponible: no hay autorización explícita de uso comercial; no usar en producción sin aclaración.
- Requiere `trust_remote_code` con código personalizado Bailing MoE: revisar el código y fijar revisión antes de habilitarlo.
- Contexto limitado a 2.048 tokens, suficiente solo para conversaciones cortas.
- Idioma único (polaco), sin soporte multilingüe.
- Riesgo de sesgos: no documentado; el corpus de destilación proviene de las respuestas del estudiante y del profesor, con posible arrastre de sesgos no analizados.
- Sin métricas de throughput ni soporte de formatos de cuantización publicados, lo que dificulta una integración con motores estándar de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/poziomka-instruct-OPRD-Link-256d-50
- Modelo base: https://huggingface.co/cpral/poziomka_instruct_eksperyment_bieg15_5214
- Profesor de destilación: https://huggingface.co/cpral/instruktor-lotnictwa-7B-2-hf
- Checkpoint posterior PowerOPD: https://huggingface.co/RockTheBoat/poziomka-instruct-OPRD-Link50-PowerOPD-a10-90
- Framework OPRD-Link: https://github.com/adamo1139/OPRD-Link
- Benchmark Łodyga (MT-Bench PL): https://github.com/adamo1139/lodyga

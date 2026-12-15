# zephel01/DeepSeek-V4.1-Flash-1214-IQ2_XXS-32G96G-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-IQ2_XXS-32G96G-GGUF es una cuantización GGUF de tipo mixto del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` (MIT), publicada por el usuario zephel01. El objetivo declarado es ejecutar un modelo MoE de gran tamaño en un equipo de consumo con una GPU de 32 GB de VRAM y 96 GB de RAM, manteniendo los 384 expertos enrutados de todas las capas. El repo contiene dos variantes: `132G` (orientada a velocidad) y `139G` (orientada a calidad, con las capas 35-39 en IQ3_XXS).

La cuantización se realizó desde los pesos safetensors originales de DeepSeek, aplicando LDLQ (redondeo con realimentación de error) sobre los expertos en FP4/MXFP4 originales y una imatrix propia medida sobre 491.520 tokens de inglés, japonés y código. La tabla Engram se almacena aparte (shard 7, Q5_K) y se lee desde SSD por filas, por lo que no necesita caber en RAM.

El modelo está marcado como BETA y solo se ha medido en un único equipo (RTX 5090 de 32 GB + 121 GB de RAM). Su relevancia radica en que permite inferencia local de un MoE de ~748.000 millones de parámetros totales en hardware de consumo mediante offload a CPU y SSD, algo poco habitual en esta escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con expertos enrutados); layout `deepseek41` de llama.cpp |
| Parametros totales | 748.494.643.824 (~748,5 B) segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se menciona una prueba con prompt de 8K-9K tokens) |
| Tipos de cuantizacion | Mixta: IQ2_XXS, IQ1_S, IQ2_XS, IQ2_S, IQ3_XXS (expertos); Q8_0/Q6_K (densos); Q5_K (tabla Engram). ~1,95 bits/peso (132G) y ~2,05 bits/peso (139G) |
| Idiomas soportados | en, ja (segun metadatos y model card) |
| Licencia | MIT |
| Formato de pesos | GGUF (8 shards por carpeta, con SHA256SUMS) |

## Arquitectura y entrenamiento

El modelo base es un MoE de DeepSeek con 384 expertos enrutados por capa, expertos compartidos, routers y una tabla Engram. Esta versión no entrena nada: es exclusivamente una cuantización del checkpoint `DeepSeek-V4.1-Flash-1214`. Los expertos se cuantizaron con LDLQ (error-feedback rounding con estadísticas de entrada por experto) a partir de los pesos MXFP4 originales, y los tensores densos (atención, expertos compartidos, routers, embeddings, salida) se cuantizaron con una imatrix propia.

La asignación de tipos por capas en los expertos es: capas 0-4 en IQ1_S; 5-19 con gate/up IQ1_S y down IQ2_XXS; 20-29 con IQ2_XXS/IQ2_S; 30-37 con IQ2_XXS/IQ2_XS; y 38-39 en IQ2_XS. La variante `139G` sube las capas 35-39 a IQ3_XXS. La tabla Engram (shard 7) se reconstruyó en Q5_K desde la tabla FP8 original y se lee desde SSD por filas, lo que evita que deba residir en RAM. No hay información sobre datos de entrenamiento, RLHF/DPO ni innovaciones del modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés y japonés.
- Razonamiento y tareas de código (se reportan pruebas correctas en tareas Python).
- Tool calling / function calling: la model card verifica dos llamadas a herramientas en un mismo turno.
- Recuperación en contexto largo: prueba de "find the needle" con prompt de 8K tokens superada.
- Salida limpia en japonés sin mezcla de sistemas de escritura (verificado en 3 prompts).
- Decodificación acelerada mediante el drafter DSpark de Lucebox (4,9 GB) en el motor Abyss.
- No se mencionan capacidades de visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Asistente local en japonés e inglés: el modelo mantiene conversaciones multi-turno en ambos idiomas con salida limpia, adecuado para usuarios que necesitan privacidad y ejecución local en un PC con 32 GB de VRAM y 96 GB de RAM.
- Generación de código en estación de trabajo: las pruebas de tareas Python y de tool calling permiten integrarlo en flujos de edición de código con llamadas a herramientas, aunque con la cautela de ser una build BETA.
- Agentes con múltiples llamadas a herramientas por turno: la verificación de dos tool calls en un mismo turno lo hace apto para agentes sencillos que encadenan acciones.
- Procesamiento de documentos largos con recuperación: la prueba de needle-in-a-haystack con 8K tokens y la lectura de la tabla Engram desde SSD permiten manejar prompts extensos sin cargar toda la tabla en memoria.
- Experimentación e investigación en cuantización extrema: útil para estudiar el impacto de IQ1/IQ2 en MoE de gran escala, con métricas KL y NLL publicadas frente a otras cuantizaciones.
- Despliegue con offload CPU/SSD: escenarios donde la VRAM es limitada y se acepta menor velocidad de decodificación (35-60 tok/s en RTX 5090) a cambio de ejecutar un modelo de ~748 B de parámetros.
- Evaluación comparativa de motores: sirve como banco de pruebas para motores como Abyss o llama.cpp (aunque esta build aún no se ha ejecutado en llama.cpp según la model card).

## Benchmarks y rendimiento

Calidad medida como KL frente al modelo base (expertos MXFP4 sin cambios, mismos tensores densos y tabla Engram; log-probs de vocabulario completo, 8 secuencias retenidas de 1.023 tokens, routing exacto en Abyss):

| Variante | Expertos | KL medio | Mismo token top-1 | NLL |
|---|---:|---:|---:|---:|
| Base (referencia, MXFP4) | 268,9 GB | - | - | 2,174 |
| 139G | 139,4 GB | 0,182 | 81,1 % | 2,283 |
| 132G | 132,2 GB | 0,196 | 80,4 % | 2,295 |
| unsloth UD-IQ1_M (rev d84dcde) | 132,2 GB | 0,197 | 80,6 % | 2,301 |
| AtomicChat GSQ-RCO IQ1_M (rev 1b39521) | ~121 GB | 0,340 | 75,5 % | 2,419 |

Velocidad en RTX 5090 (32 GB, OCuLink PCIe Gen4 x4), Ryzen AI Max+ 395, 121 GB de RAM (tier 87 GB), NVMe SSD, drafter DSpark activado:

| Métrica | 132G | 139G | unsloth UD-IQ1_M |
|---|---:|---:|---:|
| Decode, respuestas cortas (tok/s) | 41-60 | 35-58 | 52 |
| Prompt de 9K tokens (tok/s) | 1.076 | 826 | 1.092 |

Pruebas de uso real (servidor Abyss, DSpark activado, temperature 1.0 / top_p 0.95): japonés natural sin mezcla de scripts, tarea Python, dos tool calls en un turno y needle-in-a-haystack con 8K de prompt, todas correctas en ambas variantes. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 32 GB (objetivo declarado). Los expertos ocupan 132,2 GB (132G) o 139,4 GB (139G) y se reparten entre GPU y RAM.
- RAM: 96 GB como mínimo del objetivo; la medición se hizo con 121 GB (tier de 87 GB).
- Almacenamiento: SSD NVMe; el shard 7 (tabla Engram, 135,2 GB) se lee por filas desde disco y no requiere caber en RAM. Tamaño total del repo: 307,9 GB.
- GPU probada: RTX 5090 de 32 GB. No hay datos de otras GPU; el autor solicita reportes.
- No cabe en GPU de consumo de 24 GB sin ampliar el offload a RAM/SSD.
- Motores de despliegue: Abyss v1.3.268 o superior (comando `./setup-deepseek.sh --model v41-1214 --download-model --dspark`); llama.cpp no probado todavía con esta build, aunque los ficheros usan su layout `deepseek41`.
- Latencia y throughput: 41-60 tok/s (132G) y 35-58 tok/s (139G) en decode con respuestas cortas; 1.076 y 826 tok/s respectivamente en prefill de 9K tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (KL vs base) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este (132G) | 748,5 B totales | no disponible | 0,196 | MIT | GGUF, 8 shards |
| Este (139G) | 748,5 B totales | no disponible | 0,182 | MIT | GGUF, 8 shards |
| unsloth UD-IQ1_M | 748,5 B totales | no disponible | 0,197 | MIT (base) | GGUF |
| AtomicChat GSQ-RCO IQ1_M | 748,5 B totales | no disponible | 0,340 | MIT (base) | GGUF |
| zephel01 1017 IQ2_XXS | 748,5 B totales | no disponible | 0,194 (132G equivalente) | MIT | GGUF |

Todas las alternativas comparadas son cuantizaciones del mismo modelo base; la diferencia está en el método de cuantización y en el equilibrio calidad/velocidad.

## Limitaciones y advertencias

- Estado BETA: solo medido en un equipo (RTX 5090 32 GB + 121 GB RAM); el rendimiento en otras configuraciones no está verificado.
- La cuantización extrema (~1,95-2,05 bits/peso) introduce pérdida de calidad medible: KL de 0,182-0,196 y ~80-81 % de coincidencia en el token top-1 frente al base.
- La build no se ha ejecutado en llama.cpp; solo está verificada en el motor Abyss.
- Idiomas limitados a inglés y japonés según metadatos; no hay evaluación en castellano.
- Longitud de contexto no especificada; las pruebas solo cubren hasta 8K-9K tokens.
- Riesgo de alucinación inherente a modelos de lenguaje; no hay evaluación específica de sesgos en la información disponible.
- Licencia MIT del modelo base, pero conviene verificar los términos de los pesos originales de DeepSeek antes de uso comercial.
- El shard 7 (135,2 GB) requiere lectura desde SSD; sin NVMe el rendimiento se degrada.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) para esta cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zephel01/DeepSeek-V4.1-Flash-1214-IQ2_XXS-32G96G-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Versión 1017: https://huggingface.co/zephel01/DeepSeek-V4.1-Flash-1017-IQ2_XXS-32G96G-GGUF
- Motor Abyss: https://github.com/zephel01/Abyss
- trench-gguf (LDLQ): https://github.com/zephel01/trench-gguf
- Formulario de reporte de benchmarks: https://github.com/zephel01/Abyss/issues/new?template=bench.md&title=Bench:+DeepSeek-V4.1-1214+LDLQ-132G+on+YOUR+GPU

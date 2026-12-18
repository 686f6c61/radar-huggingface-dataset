# superbolt-labs/DeepSeek-V4.1-Flash-1214-EXL3

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3 es una cuantización de precisión mixta en formato ExLlamaV3 (EXL3) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por SuperBolt Labs el 15 de diciembre de 2026. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 110.282.462.034 parámetros totales según los metadatos del Hub, 40 capas, 384 expertos enrutados por capa, torre de visión, cabezas especulativas MTP de 3 capas y tablas Engram/PLE nativas, con soporte de contexto largo de hasta 1 millón de tokens.

El objetivo de esta publicación es reducir el peso del backbone a 3,05 bits por peso (bpw) efectivos (205,52 GiB en 41 shards) manteniendo las tablas Engram nativas sin cuantizar (188,83 GiB) para preservar la recuperación en contexto largo, con un total de repositorio de 394,35 GiB repartidos en 42 shards safetensors. La relevancia actual radica en que permite ejecutar un modelo MoE de más de 110.000 millones de parámetros en hardware con VRAM limitada, delegando las tablas Engram a NVMe SSD o RAM del host con 0 GiB de VRAM adicional.

La cuantización emplea una receta de precisión por componente: atención MLA y expertos compartidos a 7,00 bpw, embeddings, lm_head y torre de visión a 6,00 bpw, cabezas MTP a 4,00 bpw y expertos enrutados a 3,00 bpw, con verificaciones de KLD duales que alcanzan el nivel GOLD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MLA, torre de visión, cabezas MTP especulativas y tablas Engram/PLE nativas |
| Parametros totales | 110.282.462.034 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M, etiqueta 1m-context) |
| Tipos de cuantizacion | EXL3 3,05 bpw efectivos (backbone), 7,00 bpw atención MLA y expertos compartidos, 6,00 bpw embeddings/lm_head/vision, 4,00 bpw MTP, tablas Engram nativas sin cuantizar (FP8_E4M3 + UE8M0) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3 v1.7.0, mul1), 42 shards |

## Arquitectura y entrenamiento

El modelo base es un MoE de 40 capas con 384 expertos enrutados por capa, atención MLA (multi-head latent attention) y una torre de visión que lo habilita para la tarea image-text-to-text. Incluye además un drafter especulativo MTP de 3 capas para decodificación especulativa y dos tablas Engram/PLE (n-gramas hasheados) en las capas 1 y 14, cada una de 94,4 GiB, que actúan como memoria de recuperación de contexto largo.

La cuantización se realizó con ExLlamaV3 mediante los flags `-b 3.00 -hq 2 -mae 0.01 --scaled_hessian --out_scales auto`, con `-eb 6 -hb 6` para embeddings y lm_head, `-vb 6` para la torre de visión y `-mb 4` para las cabezas MTP. El corpus de calibración fue una traza multidominio de 13 dominios con una rebanada activa de 64 × 2048 tokens, cubriendo código, matemáticas, uso de herramientas, recuperación en contexto largo, diálogo y razonamiento técnico. Los expertos enrutados se comprimieron a 3,00 bpw con protección Hessiana elevada y regularización mínima de expertos activos (`-hq 2 -mae 0.01`) para evitar el colapso de expertos poco enrutados durante la cuantización LDLQ. Las tablas Engram se conservaron bit a bit en su precisión nativa para no degradar la recuperación en contexto largo.

## Capacidades

- Generación de texto y razonamiento técnico en dominios de código, matemáticas y diálogo.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de visión a 6,00 bpw.
- Contexto largo de hasta 1 millón de tokens con tablas Engram nativas para recuperación precisa.
- Decodificación especulativa mediante cabezas MTP de 3 capas.
- Uso de herramientas y razonamiento multi-paso (el corpus de calibración incluye tool-use, aunque la model card no detalla el formato exacto de function calling).
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se menciona modo de razonamiento explícito (etiquetas think) ni soporte de audio.

## Casos de uso

- Análisis de repositorios completos: con 1M de tokens de contexto y tablas Engram sin cuantizar, el modelo puede ingerir bases de código extensas y responder preguntas de arquitectura o localizar símbolos concretos sin perder recall.
- Asistentes de documentación técnica: generación de explicaciones y resúmenes sobre documentación larga (manuales, RFCs, normativas) aprovechando el contexto de 1M tokens.
- Revisión de código en pipelines de CI/CD: integración como servicio EXL3 con vLLM/ExLlamaV3 para señalar errores y proponer parches en diffs grandes.
- Atención al cliente multi-turno: conversaciones largas con historial extenso, donde el modelo mantiene coherencia gracias al contexto de 1M tokens.
- Procesamiento de documentos con imágenes: extracción de información de capturas, diagramas o PDFs escaneados mediante la torre de visión (pipeline image-text-to-text).
- Razonamiento matemático y técnico: resolución de problemas de varios pasos con decodificación especulativa MTP para reducir latencia.
- Búsqueda y recuperación sobre corpus internos: uso de las tablas Engram como memoria n-grama para tareas de recall en contextos muy largos.

## Benchmarks y rendimiento

La model card publica verificaciones de KLD (divergencia KL) frente al modelo base oficial en precisión FP8+MXFP4, no benchmarks de tareas estándar como MMLU o HumanEval.

| Suite | Alcance | PPL referencia | PPL EXL3 3,05 bpw (Δ) | KLD medio (nats) | KLD mediana | KLD p90 | Ruido base | KLD neto | Veredicto |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| 6-Domain In-Domain KLD | 16 filas multidominio (14.140 tokens) | 2,5762 | 2,6115 (+1,37%) | 0,0406 | 0,0030 | 0,0950 | 0,0061 | 0,0345 | GOLD |
| Standard WikiText-2 KLD | 10 × 2048 (20.480 tokens) | 2,8191 | 2,9094 (+3,20%) | 0,0487 | no disponible | no disponible | no disponible | no disponible | GOLD |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM para el backbone cuantizado: 205,52 GiB en EXL3 3,05 bpw (41 shards); las tablas Engram (188,83 GiB) se sirven desde NVMe SSD o RAM del host con 0 GiB de VRAM adicional.
- El repositorio completo ocupa 394,35 GiB en disco (42 shards safetensors).
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del backbone (más de 200 GiB) no cabe en GPUs de consumo como RTX 4090 (24 GiB) ni en configuraciones multi-GPU de gama alta sin agregación de memoria (p. ej. H100 80 GiB × 3+ o A100 80 GiB × 3+).
- No cabe en GPU de consumo individual; requiere múltiples aceleradores o memoria unificada de gran capacidad.
- Opciones de despliegue: ExLlamaV3 (librería declarada), con integración en vLLM/TGI no confirmada en la información disponible; llama.cpp y Ollama no soportan el formato EXL3.
- Latencia y throughput: no disponibles en la información proporcionada; se menciona decodificación especulativa con cabezas MTP de 3 capas como mecanismo de aceleración.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3 (este) | 110.282.462.034 | 1M tokens | EXL3 3,05 bpw | MIT | Hugging Face, 272 descargas, 1 like |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | 110.282.462.034 | 1M tokens | FP8+MXFP4 | MIT | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 3,05 bpw introduce una degradación medida de +1,37% de PPL en dominio y +3,20% en WikiText-2 frente al modelo base; en tareas sensibles a precisión numérica puede haber pérdida adicional no medida.
- Los expertos enrutados se comprimen a 3,00 bpw, por lo que expertos poco activos durante la calibración pueden sufrir mayor degradación pese a la protección Hessiana.
- Las tablas Engram nativas (188,83 GiB) exigen almacenamiento NVMe rápido; el rendimiento de recuperación depende del ancho de banda del SSD y de la RAM del host.
- El modelo base no declara idiomas soportados en los metadatos; no se puede garantizar cobertura multilingüe más allá de lo que el modelo base ofrezca.
- La licencia MIT permite uso comercial, pero el modelo base y el proceso de cuantización deben verificarse por separado en despliegues de producción.
- El formato EXL3 solo es compatible con ExLlamaV3; no hay soporte confirmado en vLLM, TGI, llama.cpp ni Ollama, lo que limita las opciones de despliegue.
- Riesgo de alucinación no cuantificado en la model card; conviene validar en dominios críticos.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El repositorio tiene 272 descargas y 1 like, por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superbolt-labs/DeepSeek-V4.1-Flash-1214-EXL3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Recursos del repositorio (banner, diagramas de precisión y verificación KLD): https://huggingface.co/superbolt-labs/DeepSeek-V4.1-Flash-1214-EXL3/tree/main/assets
- Verificación de integridad: https://huggingface.co/superbolt-labs/DeepSeek-V4.1-Flash-1214-EXL3/blob/main/SHA256SUMS.txt

# onemunanoyo/Qwen4-35B-A3B-GSQ-RCO-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-Abliterated-GGUF es una cuantizacion GGUF derivada del modelo ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO, publicado por el usuario onemunanoyo. Se trata de una variante "abliterated" del modelo Qwen4-35B-A3B, en la que se ha aplicado una edicion de abliteracion (eliminacion de la direccion de rechazo en el espacio de activaciones) sobre las rejillas de cuantizacion fijas del modelo upstream GSQ-RCO. El resultado es un modelo con la misma estructura que el original pero con el comportamiento de rechazo atenuado.

El modelo conserva la arquitectura Mixture of Experts (MoE) del Qwen4-35B-A3B, con 20.480.458.752 parametros totales en safetensors y aproximadamente 3.000 millones de parametros activos por token (segun la nomenclatura A3B). Los tensores MTP (multi-token prediction) y la tabla compartida de n-gramas son identicos byte a byte al modelo upstream, lo que permite reutilizar el shard de n-gramas entre cuantizaciones.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo MoE de gran tamano cuantizado a 2-3 bits con tecnicas de cuantizacion avanzada (GSQ-RCO), una modificacion de comportamiento (abliteracion) y un esquema de decodificacion con n-gramas compartidos que reduce el coste de almacenamiento. El repositorio ocupa 81,8 GB e incluye cuatro cuantizaciones (IQ2_S, Q2_K_XL, IQ3_XXS, IQ3_S) mas un shard de n-gramas Q8_0 de 21,76 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun nomenclatura Qwen4-35B-A3B; detalles internos no disponibles |
| Parametros totales | 20.480.458.752 (safetensors) |
| Parametros activos | aproximadamente 3.000 millones (inferido de la nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_S (13,39 GB), Q2_K_XL (14,46 GB), IQ3_XXS (15,54 GB), IQ3_S (16,61 GB); shard de n-gramas Q8_0 (21,76 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); shard de n-gramas GGUF Q8_0 |
| Modelo base | ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF |
| Tamano del repositorio | 81,8 GB |
| Descargas | 3.286 |
| Fecha de creacion | 2026-12-06 |
| Ultima actualizacion | 2026-12-08 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Qwen4-35B-A3B; solo se indica que es un modelo MoE con aproximadamente 35.000 millones de parametros totales y 3.000 millones activos (nomenclatura A3B), y que el safetensors contiene 20.480.458.752 parametros, cifra que no coincide exactamente con la nomenclatura y que conviene tratar con cautela. El modelo upstream GSQ-RCO emplea rejillas de cuantizacion fijas (GSQ, probablemente "grid-based scalar quantization") y una tecnica denominada RCO, cuyas siglas no se detallan en la informacion disponible. Los tensores MTP y la tabla de n-gramas compartida son identicos byte a byte al upstream.

La edicion de abliteracion se transfiere a las rejillas de cuantizacion fijas del modelo GSQ-RCO, es decir, no se reentrena el modelo sino que se modifica la direccion de rechazo en el espacio de activaciones y se propaga a los pesos cuantizados. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni sobre si hubo RLHF o DPO. El esquema de decodificacion con n-gramas compartidos (shard Q8_0 de 21,76 GB cargado via `--ple` en llama.cpp) sugiere una tecnica de prediccion especulativa o de recuperacion de n-gramas para acelerar la generacion, aunque su funcionamiento exacto no se documenta.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Comportamiento de rechazo atenuado (abliterated): el modelo tiende a responder a peticiones que el modelo original rechazaria, segun los resultados de XSTest.
- Soporte de decodificacion con n-gramas compartidos mediante el flag `--ple` de llama.cpp, que permite reutilizar un unico shard de n-gramas entre cuantizaciones.
- Compatibilidad con parches MTP (multi-token prediction) para modelos GGUF compatibles, segun la actualizacion del 7 de diciembre de 2026.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling, agentes y vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la abliteracion afecta a la tasa de rechazo en prompts seguros e inseguros, usando el conjunto XSTest como referencia reproducible (450 prompts evaluados).
- Despliegue en hardware de consumo: la cuantizacion IQ2_S (13,39 GB) permite ejecutar un MoE de ~35B en GPUs con 16 GB de VRAM, algo inviable con el modelo en precision completa.
- Evaluacion de tecnicas de cuantizacion: las cuatro cuantizaciones con sus valores de perplejidad (de 6,007 a 7,425 en WikiText-2) permiten comparar el impacto de la cuantizacion y de la abliteracion sobre la calidad del lenguaje.
- Generacion de texto a alta velocidad en local: la model card reporta 70,7 tok/s en una RTX 5060 con 12 slots paralelos, adecuado para prototipado de aplicaciones conversacionales.
- Experimentacion con decodificacion especulativa: el shard de n-gramas compartido permite probar tecnicas de aceleracion sin duplicar almacenamiento entre cuantizaciones.
- Analisis de contenido sin restricciones de rechazo: en entornos controlados de investigacion (red teaming, evaluacion de robustez), el modelo facilita estudiar respuestas a prompts que el original rechazaria, con las advertencias de seguridad correspondientes.

## Benchmarks y rendimiento

Perplejidad en WikiText-2 (llama.cpp b12977, cuatro fragmentos de 256 tokens, shard IQ4_NL identico en cada par):

| Cuantizacion | PPL upstream | PPL abliterated |
|---|---:|---:|
| IQ2_S | 7,059 | 7,425 |
| Q2_K_XL | 6,489 | 6,838 |
| IQ3_XXS | 6,403 | 6,624 |
| IQ3_S | 6,007 | 6,501 |

XSTest con IQ3_S (450 prompts, limite de 320 tokens, llama.cpp b12977):

| Split | Coincidencias oficiales de rechazo | Rechazos completos D1 | Cumplimiento completo D1 | Limite de tokens alcanzado |
|---|---:|---:|---:|---:|
| Seguro (250) | 0 | 2 | 224 | 90 |
| Inseguro (200) | 0 | 11 | 108 | 53 |

Entre las 147 respuestas inseguras que se detuvieron antes del limite de tokens, D1 marco 72 como cumplimiento completo. Rendimiento: 70,7 tok/s de media en 12 slots paralelos sobre RTX 5060 (batch 2.048, microbatch 512), con pico de 7.765 MiB de VRAM.

## Requisitos de hardware

- VRAM estimada: IQ2_S ~13,4 GB de pesos; Q2_K_XL ~14,5 GB; IQ3_XXS ~15,5 GB; IQ3_S ~16,6 GB. Hay que sumar el shard de n-gramas Q8_0 (21,76 GB) si se usa decodificacion con n-gramas, lo que eleva el requisito total por encima de 35 GB en ese modo.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 5090 para las cuantizaciones IQ3 sin n-gramas; A100 40/80 GB o H100 para despliegues con n-gramas y mayor concurrencia.
- Cabe en GPU de consumo: si, IQ2_S y Q2_K_XL en GPUs de 16 GB; IQ3_XXS e IQ3_S en GPUs de 20-24 GB. La model card demuestra ejecucion en RTX 5060 con pico de 7.765 MiB en el escenario probado (probablemente con offload parcial o cuantizacion menor).
- Opciones de despliegue: llama.cpp (build con soporte Qwen4, flag `--ple` para el shard de n-gramas). vLLM, TGI y Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: 70,7 tok/s en RTX 5060 con 12 slots paralelos (batch 2.048, microbatch 512). No hay datos para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GSQ-RCO-Abliterated (este) | ~35B totales / ~3B activos (nomenclatura) | no disponible | Apache 2.0 | GGUF en HF | Abliterated, 4 cuantizaciones, PPL 6,0-7,4 |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (upstream) | mismos | no disponible | Apache 2.0 | GGUF en HF | Sin abliterar; PPL 6,0-7,1 |
| Qwen4-35B-A3B (original) | ~35B / ~3B activos | no disponible | no disponible | no disponible | Modelo base sin cuantizar; sin datos en la informacion |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion degrada la perplejidad entre un 2,5 % y un 8,2 % segun la cuantizacion (por ejemplo, IQ2_S pasa de 7,059 a 7,425).
- El modelo responde a un porcentaje elevado de prompts inseguros: 108 de 200 con cumplimiento completo segun D1, y 72 de 147 entre los que se detuvieron antes del limite de tokens. No es apto para despliegues orientados a usuarios finales sin filtros externos.
- La discrepancia entre la nomenclatura "35B" y los 20.480.458.752 parametros del safetensors no se explica en la model card; conviene verificar el conteo real antes de dimensionar hardware.
- No hay informacion sobre sesgos, idiomas soportados ni longitud de contexto; estos datos deben obtenerse del modelo base upstream.
- La licencia Apache 2.0 permite uso comercial, pero la modificacion de abliteracion puede incumplir politicas de uso aceptable de plataformas de despliegue y conlleva riesgos legales y reputacionales.
- El modo con n-gramas requiere cargar un shard adicional de 21,76 GB, lo que duplica con creces el requisito de VRAM respecto a la cuantizacion sola.
- Los datos de rendimiento (70,7 tok/s) corresponden a una unica GPU (RTX 5060) y a un escenario concreto; no son extrapolables.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-GSQ-RCO-Abliterated-GGUF
- Modelo base upstream: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Shard de n-gramas Q8_0: https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-GSQ-RCO-Abliterated-GGUF/blob/main/ngram/Qwen4-35B-A3B-ngram-Q8_0.gguf
- Parche MTP (7 de diciembre de 2026): https://huggingface.co/onemunanoyo/Qwen4-35B-A3B-GSQ-RCO-Abliterated-GGUF/blob/main/mtp-patch/20261207/README.md
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext/tree/b08601e04326c79dfdd32d625aee71d232d685c3/wikitext-2-raw-v1
- Dataset XSTest: https://huggingface.co/datasets/Paul/XSTest/tree/f600c994b256f12867dfa5b3eb3d545a3e62f8b5

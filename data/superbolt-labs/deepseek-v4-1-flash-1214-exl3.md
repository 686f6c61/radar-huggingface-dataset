# superbolt-labs/DeepSeek-V4.1-Flash-1214-EXL3

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3 es una cuantizacion de alta precision en formato ExLlamaV3 (EXL3) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por SuperBolt Labs. Se trata de un modelo de mezcla de expertos (MoE) con 40 capas, 384 expertos enrutados, torre de vision y un drafter especulativo MTP de 3 capas. La cuantizacion comprime el backbone a 3,05 bits por peso (bpw) efectivos, mientras preserva sin cuantizar las tablas nativas Engram/PLE (188,83 GiB) para no degradar el recuerdo en contexto largo.

El modelo esta disenado para inferencia local y en servidor con ventanas de contexto de hasta 1 millon de tokens (1.048.576), gracias a un KV cache compartido y comprimido en solo 4 pools (capas 2, 8, 14 y 20) con 1 cabeza y 512 dimensiones mas 64 de RoPE. El backbone cuantizado ocupa 205,52 GiB y las tablas Engram se pueden transmitir desde NVMe SSD sin consumir VRAM, lo que permite desplegarlo en configuraciones de 2x GB10, 4x RTX PRO 6000 o 8x RTX 5090.

Su relevancia actual radica en que demuestra que es posible comprimir un MoE de gran escala a ~3 bpw manteniendo la precision en recuperacion de contexto largo, con licencia MIT y capacidad multimodal image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41) con 40 capas, 384 expertos enrutados, expertos compartidos, torre de vision y 3 capas MTP especulativas |
| Parametros totales | no disponible (el repo ocupa 394,35 GiB en 42 shards) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | EXL3 (v1.7.0, mul1) a 3,05 bpw efectivos; embeddings y lm_head a 6,00 bpw; torre de vision a 6,00 bpw; cabezas MTP a 4,00 bpw; tablas Engram nativas sin cuantizar (FP8_E4M3 + UE8M0) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, 42 shards), libreria exllamav3 |

## Arquitectura y entrenamiento

El backbone es un transformer MoE de 40 capas con 384 expertos enrutados y expertos compartidos, comprimido a 3,05 bpw efectivos mediante la receta `-b 3.00 -hq 2 -mae 0.01 --scaled_hessian --out_scales auto`. La calibracion se realizo sobre un corpus de 13 dominios (traza multi-dominio de SuperBolt, slice activo de 64 x 2048 tokens) que cubre codigo, matematicas, uso de herramientas, recuperacion en contexto largo, dialogo y razonamiento tecnico. Los flags `-hq 2 -mae 0.01` elevan la precision Hessian y aplican regularizacion de expertos activos minimos para evitar que expertos poco enrutados colapsen durante la cuantizacion LDLQ.

La innovacion mas destacable es la preservacion bit a bit de las tablas Engram/PLE nativas (`layers.1.engram.embed` y `layers.14.engram.embed`, 94,4 GiB cada una, 188,83 GiB en total) en su precision original FP8_E4M3 + UE8M0. Estas tablas se pueden transmitir desde NVMe SSD o RAM del host con 0 GiB de VRAM, de modo que la recuperacion en contexto largo no sufre perdida por cuantizacion. El modelo incluye ademas un drafter especulativo MTP de 3 capas (4,00 bpw) para decodificacion especulativa, y una torre de vision a 6,00 bpw que habilita el pipeline image-text-to-text. El KV cache compartido en 4 pools (capas 2, 8, 14, 20) con 1 cabeza y 512 dimensiones + 64 RoPE mantiene el coste de contexto muy bajo: 2,55 GiB en Q4 KV o 4,13 GiB en FP16 para 1M tokens.

## Capacidades

- Generacion de texto y razonamiento tecnico en contexto muy largo (hasta 1M tokens).
- Capacidad multimodal image-text-to-text mediante torre de vision integrada.
- Codigo, matematicas y uso de herramientas (tool calling / function calling) segun el dominio de calibracion declarado.
- Recuperacion en contexto largo (long-context retrieval) reforzada por las tablas Engram nativas sin cuantizar.
- Decodificacion especulativa mediante 3 capas MTP para acelerar la generacion.
- Soporte de agentes y razonamiento multi-paso (inferido del dominio de calibracion tool-use y del contexto de 1M; no confirmado explicitamente en la model card).
- Capacidades multilingues: no disponible.

## Casos de uso

- Estacion de trabajo local de codigo y razonamiento con 1M de contexto: en 2x NVIDIA GB10 / DGX Spark (256 GB unificados, 243 GiB utiles) con TP=2, el backbone de 205,52 GiB cabe en memoria unificada con las tablas Engram en NVMe, permitiendo analizar repositorios completos o documentos extensos sin trocear.
- Servicio de agentes de codigo de alta concurrencia: en 4x RTX PRO 6000 Blackwell (384 GB VRAM) con TP=4 y KV cache en Q4, el coste de 1M de contexto es de solo 2,55 GiB por rank, lo que deja margen para multiples slots concurrentes de agentes con tool calling.
- Analisis de documentos multimodales: el pipeline image-text-to-text con torre de vision a 6,00 bpw permite procesar imagenes y texto combinados en tareas de extraccion y resumen.
- Recuperacion y Q&A sobre corpus masivos: las tablas Engram sin cuantizar preservan el recuerdo de n-gramas hasheados, adecuado para busqueda semantica y recuperacion sobre bases documentales de millones de tokens.
- Razonamiento tecnico y matematico en produccion: la calibracion cubre matematicas y razonamiento tecnico, y el formato EXL3 es compatible con servidores de inferencia de ExLlamaV3.
- Despliegue en cluster de produccion: en 4x H100/H200 (320-564 GB VRAM) con TP=4 y Engram en RAM o NVMe, sirve cargas de batch y alto rendimiento con contexto de 1M+.
- Evaluacion comparativa de cuantizacion: util como referencia para medir el impacto de EXL3 a 3,05 bpw frente al modelo nativo FP8+MXFP4 en tareas de contexto largo.

## Benchmarks y rendimiento

La model card declara explicitamente que la verificacion de calidad esta en curso: las tablas de KLD dual (6 dominios in-domain de 14.140 tokens puntuados y WikiText-2 estandar de 10x2048 = 20.480 tokens) aparecen como "Measuring…" sin valores publicados.

| Suite | Ambito | Referencia | EXL3 3,05 bpw | Estado |
|---|---|---|---|---|
| 6-Domain In-Domain KLD | 16 filas multi-dominio (14.140 tokens) | Nativo oficial (FP8+MXFP4) | pendiente | En progreso |
| WikiText-2 KLD | 10 x 2048 (20.480 tokens) | Nativo oficial (FP8+MXFP4) | pendiente | En progreso |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM para el backbone cuantizado: 205,52 GiB en total (41 shards safetensors); las tablas Engram (188,83 GiB) se transmiten desde NVMe SSD con 0 GiB de VRAM o se fijan en RAM del host si hay >= 256 GiB libres.
- KV cache para 1M de contexto: 2,55 GiB en Q4 KV (`-cq 4`) o 4,13 GiB en FP16, replicado por rank bajo TP.
- GPU recomendadas:
  - 2x NVIDIA GB10 / DGX Spark (256 GB unificados, 243 GiB utiles), TP=2.
  - 4x RTX PRO 6000 Blackwell (384 GB VRAM), TP=4.
  - 8x RTX 5090 (256 GB VRAM), TP=8.
  - 4x H100 / H200 (320-564 GB VRAM), TP=4.
- No cabe en una GPU consumer individual (RTX 4090, 24 GB) ni en configuraciones de una sola tarjeta de gama alta; requiere agregacion multi-GPU o memoria unificada.
- Opciones de despliegue: ExLlamaV3 (libreria nativa del formato EXL3); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible (las metricas de KLD y las infografias de rendimiento estan pendientes de publicacion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-EXL3 (este) | no disponible (backbone 205,52 GiB a 3,05 bpw) | 1M | KLD pendiente de publicacion | MIT | Hugging Face (superbolt-labs) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | 1M | referencia nativa FP8+MXFP4 | no disponible en esta ficha | Hugging Face (deepseek-ai) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- La verificacion de calidad (Dual Streaming KLD) esta en curso; los pesos se estan subiendo mientras se completa, por lo que la release no esta verificada publicamente.
- La cuantizacion a 3,05 bpw puede introducir degradacion frente al modelo nativo FP8+MXFP4; los valores de KLD, perplejidad y deltas no estan disponibles todavia.
- El repo completo ocupa 394,35 GiB; el backbone de 205,52 GiB exige hardware multi-GPU o memoria unificada, lo que limita su uso en estaciones de trabajo convencionales.
- Las tablas Engram requieren almacenamiento NVMe SSD rapido o >= 256 GiB de RAM del host para evitar cuellos de botella; el rendimiento depende de la velocidad de streaming.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como modelo generativo de gran escala, es esperable en dominios fuera de la calibracion.
- La licencia MIT permite uso comercial, pero el modelo base y sus pesos derivados deben verificarse contra la licencia del upstream deepseek-ai/DeepSeek-V4.1-Flash-1214.
- El soporte de tool calling y agentes no esta confirmado explicitamente en la model card; se infiere del dominio de calibracion.
- No se indica soporte en motores de inferencia distintos de ExLlamaV3, lo que restringe la portabilidad del despliegue.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/superbolt-labs/DeepSeek-V4.1-Flash-1214-EXL3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214

# slybase/Swift-Inkling-2-Mini-MXFP4-GPTQ

## Resumen

Swift-Inkling-2-Mini-MXFP4-GPTQ es un checkpoint cuantizado del modelo ukisai/Swift-Inkling-2-Mini, un fine-tune del Inkling-2-Mini de Thinking Machines. Lo publica el usuario slybase y su proposito es servir el modelo en 4 bits sobre hardware AMD RDNA4 (Radeon AI PRO R9700, arquitectura gfx1201) con decodificacion especulativa integrada. El checkpoint pesa unos 17,6 GB en disco y contiene 26.388.647.472 parametros totales (26,4 B).

La innovacion principal no es el modelo en si, sino la tecnica de cuantizacion: las proyecciones de atencion y la LM head (145 tensores) se han cuantizado a MXFP4 mediante GPTQ usando matrices de Hessian recogidas sobre el modelo base con aproximadamente 1 millon de tokens de un mix de prompts orientado a codigo y agentes. El resto de pesos se mantiene en NVFP4 o bf16 segun el caso, y se incluye el drafter DFlash2 en bf16 para decodificacion especulativa.

Es relevante ahora porque demuestra una via practica para reducir la perdida de calidad de la cuantizacion 4-bit en GPUs de consumo profesional AMD: frente al redondeo simple que aplica la imagen de vLLM por defecto, este checkpoint obtiene una perdida de NLL de +0,0108 frente a +0,0304, es decir, aproximadamente un tercio de la perdida, con la misma velocidad o ligeramente superior gracias a una mayor tasa de aceptacion de tokens del drafter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y capas densas; incluye modulo MTP y drafter DFlash2 para decodificacion especulativa |
| Parametros totales | 26.388.647.472 (26,4 B) |
| Parametros activos | no disponible |
| Longitud de contexto | 307.200 tokens (configurado en el ejemplo de despliegue con `--max-model-len 307200`) |
| Tipos de cuantizacion | MXFP4 (GPTQ) en atencion y LM head; NVFP4 en expertos enrutados (capas 0-23); bf16 en router, normas, controladores, embedding, vision y proyecciones pequenas |
| Idiomas soportados | no disponibles (la model card menciona evaluacion en aleman e ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (11 shards de maximo 2 GB, con `model.safetensors.index.json`), mas `mtp.safetensors` y carpeta `dflash2/` |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) en el que conviven pesos densos y expertos enrutados. La model card distingue explicitamente entre "dense weights" (proyecciones de atencion y LM head), "routed experts" (organizados por capas, 0-19 y 20-23) y componentes en bf16 como el router, las normas, los controladores, el embedding y el modulo de vision. Tambien incluye un modulo MTP (`mtp.safetensors`) y un drafter DFlash2 separado, lo que permite decodificacion especulativa con `num_speculative_tokens` configurable.

El entrenamiento original del modelo base no se detalla en la informacion disponible. Lo que si se documenta es el proceso de cuantizacion: GPTQ aplicado sobre la rejilla MXFP4 a partir de los pesos bf16 de Swift, con Hessians (x^T x por peso denso) recogidos sobre Inkling-2-Mini con aproximadamente 1 millon de tokens de un mix de prompts con mucho codigo y agentes. Los expertos enrutados de las capas 20-23 (la "coda") se recuantizaron fuera de linea a NVFP4 con escalas de bloque por minimos cuadrados, ya que Swift los entrega en MXFP8. El error ponderado por Hessian de los pesos densos resultante es 0,153 frente a 0,555 del mejor redondeo simple (round-to-nearest).

## Capacidades

- Generacion de texto y conversacion multi-turno, con soporte de contexto largo (hasta 307.200 tokens).
- Razonamiento y modo de pensamiento: el ejemplo de despliegue activa `--reasoning-parser inkling`, lo que indica soporte de etiquetas think y separacion del razonamiento de la respuesta final.
- Tool calling y function calling: el despliegue usa `--enable-auto-tool-choice` y `--tool-call-parser inkling`.
- Capacidades de agente y razonamiento multi-paso, coherentes con el mix de entrenamiento de los Hessians (codigo y agentes).
- Capacidades de vision: el checkpoint incluye pesos de vision en bf16, aunque el ejemplo de despliegue los desactiva explicitamente con `--limit-mm-per-prompt '{"image":0}'`.
- Decodificacion especulativa integrada mediante el drafter DFlash2 (k = 7 en la configuracion de produccion).
- Capacidades multilingues: la evaluacion de calidad incluye prosa y Markdown en aleman e ingles, pero no se publica una lista formal de idiomas soportados.

## Casos de uso

- Despliegue de agentes de codigo en produccion: el modelo soporta tool calling y razonamiento multi-paso, y su mix de cuantizacion se calibro con prompts de codigo y agentes, por lo que es adecuado para pipelines que encadenan llamadas a herramientas y generacion de parches.
- Asistente conversacional de contexto largo: con 307.200 tokens de ventana puede mantener conversaciones multi-turno sobre documentacion extensa o bases de codigo completas sin truncar.
- Inferencia en hardware AMD de gama profesional: pensado para Radeon AI PRO R9700 (gfx1201) con la imagen vllm-sly-radiance, permite servir un modelo de 26,4 B en 4 bits en una sola GPU con tensor parallel 1.
- Analisis de repositorios y revision de codigo: la ventana de contexto y el modo de razonamiento permiten revisar ficheros completos y justificar cambios con cadenas de pensamiento separadas de la respuesta.
- Generacion de documentacion tecnica multilingue: la evaluacion incluye prosa y Markdown en aleman e ingles, lo que respalda su uso para documentacion en esos idiomas.
- Servicio de chat de baja latencia: la decodificacion especulativa con DFlash2 eleva la tasa de aceptacion a 4,90 tokens por actualizacion, con 224 tok/s en decodificacion ponderada y 239 tok/s en codigo, adecuado para interfaces interactivas.
- Prototipado e investigacion sobre cuantizacion: el checkpoint sirve como referencia reproducible de GPTQ sobre rejilla MXFP4 con metricas de calidad publicadas (dNLL, KL, acuerdo top-1).

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K). Si publica metricas de calidad de cuantizacion y de velocidad frente al checkpoint original servido con los valores por defecto de la imagen.

Calidad (15.627 tokens con teacher forcing; referencia: checkpoint exacto en bf16):

| Build | dNLL vs exacto | KL(exacto ‖ build) | Acuerdo top-1 | KL en decodificacion |
|---|---|---|---|---|
| Este checkpoint | +0,0108 ± 0,0045 | 0,0297 | 94,5 % | 0,018 |
| Por defecto de la imagen (RTN al cargar) | +0,0304 ± 0,0053 | 0,0408 | 93,2 % | 0,029 |
| Escalas MSE + coda fuera de linea (sin GPTQ) | +0,0252 ± 0,0052 | 0,0400 | 93,4 % | 0,026 |

Velocidad (R9700, DFlash2 k = 7, KV cache fp8, prefix caching, CUDA graphs):

| Medicion | Original + valores por defecto | Este checkpoint | Delta |
|---|---|---|---|
| Decodificacion BetterBench, ponderada (tok/s) | 215,7 | 224,0 / 223,4 | +3,7 % |
| Decodificacion BetterBench, codigo (tok/s) | 221,9 | 239,2 / 238,5 | +7,6 % |
| Tokens aceptados por actualizacion, ponderado | 4,68 | 4,90 | +4,7 % |
| Decodificacion a ~120k de contexto, 6 documentos (tok/s) | 127,9 | 131,2 | +2,6 % |
| Tiempo por actualizacion de decodificacion a ~120k | 27,07 ms | 27,12 ms | +0,2 % |
| Prefill de ~115k tokens, 4 documentos | 43,75 s | 43,87 s | +0,3 % |
| Decodificacion, prompt corto / contexto 34k (tok/s) | 155,3 / 116,8 | 159,0 / 138,7 | no calculado |

## Requisitos de hardware

- VRAM estimada: no se publica una cifra explicita; el repo ocupa 17,6 GB en disco y el despliegue de referencia usa `--gpu-memory-utilization 0.92` en una Radeon AI PRO R9700 (32 GB), con KV cache en fp8 y hasta 8 secuencias simultaneas.
- GPU recomendadas: AMD RDNA4, en concreto Radeon AI PRO R9700 (gfx1201). El autor indica que el checkpoint esta pensado para esa arquitectura.
- GPU de consumo: si, en la R9700; no se documenta compatibilidad con otras GPU de consumo AMD o NVIDIA.
- Tensor parallel: solo 1.
- Opciones de despliegue: imagen Docker `ghcr.io/slybase/vllm-sly-radiance:1.15.7-rocm10.1` (requiere `>= 1.15.7`). vLLM estandar no reconoce el formato denso `weight_packed` / `weight_scale`; el formato esta documentado en `docs/INKLING2-MINI.md` del repositorio vllm-sly-radiance.
- Latencia y throughput: 224 tok/s en decodificacion ponderada y 239 tok/s en codigo; 27,12 ms por actualizacion de decodificacion a ~120k de contexto; prefill de ~115k tokens en 43,87 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Inkling-2-Mini-MXFP4-GPTQ (este) | 26,4 B | 307.200 | MXFP4 GPTQ + NVFP4 | Apache-2.0 | Hugging Face, requiere vllm-sly-radiance |
| ukisai/Swift-Inkling-2-Mini (base) | no disponible | no disponible | bf16 / MXFP8 | Apache-2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (original) | no disponible | no disponible | bf16 | Apache-2.0 (segun linaje) | Hugging Face |
| incoai/Inkling-2-Mini-DFlash2 (drafter) | no disponible | no disponible | bf16 | no disponible | Hugging Face |

No se dispone de datos de benchmarks estandar ni de especificaciones completas de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a linaje, formato y licencia.

## Limitaciones y advertencias

- Dependencia de software: solo funciona con la imagen vllm-sly-radiance `>= 1.15.7`; vLLM estandar no interpreta el formato denso `weight_packed` / `weight_scale`.
- Hardware restringido: disenado para AMD RDNA4 (gfx1201) y tensor parallel 1; no se documenta soporte para otras GPU.
- Perdida de calidad residual: el dNLL frente al checkpoint exacto es +0,0108, y el autor estima que dos tercios de esa perdida provienen de los expertos NVFP4 de la coda (capas 20-23), que se mantienen por velocidad.
- Vision desactivada en el ejemplo de despliegue (`--limit-mm-per-prompt '{"image":0}'`); no se detalla el rendimiento de las capacidades multimodales.
- Idiomas: no se publica una lista formal; la evaluacion cubre solo aleman e ingles.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; aplican los riesgos habituales de los modelos generativos.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Licencia: Apache-2.0, con `LICENSE` y `NOTICE` heredados de Swift-Inkling-2-Mini; el `NOTICE` recoge los cambios (recuantizacion densa, recuantizacion de la coda, re-sharding) y el drafter incluido.
- Madurez: el checkpoint se creo el 2026-12-04 y no tiene descargas ni likes registrados en el momento de la consulta.

## Enlaces

- Checkpoint en Hugging Face: https://huggingface.co/slybase/Swift-Inkling-2-Mini-MXFP4-GPTQ
- Modelo base: https://huggingface.co/ukisai/Swift-Inkling-2-Mini
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Repositorio vllm-sly-radiance: https://github.com/SlyBase/vllm-sly-radiance
- Documentacion del formato pre-cuantizado: https://github.com/SlyBase/vllm-sly-radiance/blob/main/docs/INKLING2-MINI.md#pre-quantized-checkpoint

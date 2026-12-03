# Private-AI-US/Inkling-2-Mini-Abliterated-ShortThink-GGUF

## Resumen

Inkling-2-Mini Abliterated & Short-Thinking es una compilación GGUF publicada por Private-AI-US a partir del modelo base `thinkingmachines/Inkling-2-Mini` (26.070.385.152 parámetros). Se trata de un MoE con 128 expertos enrutados y una arquitectura "looped" de 24 capas físicas con triple bucle en el tronco central, lo que equivale a 48 pasadas lógicas. El autor aplica tres etapas de posprocesado sobre los pesos FP16 dequantizados sin modificar ninguno de los 128 expertos MoE enrutados, que representan el 93 % de los parámetros.

La primera etapa es una abliteración quirúrgica mediante proyección ortogonalizada de rango 1 sobre 18 matrices de salida de atención (`layers.{4..21}.attn.wo_ud`), con el objetivo de eliminar rechazos innecesarios preservando capacidades. La segunda es un LoRA SimPO on-policy de "pensamiento corto" entrenado sobre pares de preferencia que reduce la verbosidad del razonamiento un 56,6 % y los tokens totales de completion un 49,0 % (1,80× más rápido extremo a extremo) sin caída de precisión declarada. La tercera es una cuantización mixta GSQ-RCO que mantiene intactos los expertos MoE optimizados por ISTA-DASLab y recuantiza las 120 matrices de atención modificadas.

El resultado son builds GGUF de 8,98 GB a 17,63 GB pensados para GPUs de consumo y estaciones de trabajo, con licencia Apache 2.0, soporte de decodificación especulativa mediante draft models y un proyector de visión `mmproj` sin modificar. Es relevante para quienes necesitan un MoE de 26B con contexto de razonamiento controlado y despliegue local en `llama.cpp`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE enrutado con 128 expertos, transformer "looped" de 24 capas físicas con triple bucle en el tronco central (48 pasadas lógicas) |
| Parámetros totales | 26.070.385.152 (26,4B según model card) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GSQ-RCO IQ3_S (3,50 bpw), GSQ-RCO IQ2_S (2,75 bpw), UD-Q4_K_XL (expertos NVFP4 nativos + atención Q8_0), Q8_0 (draft), BF16 (mmproj) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 128 expertos enrutados y una arquitectura de bucle: 24 capas físicas donde el tronco central se recorre tres veces, dando 48 pasadas lógicas. Los expertos MoE constituyen el 93 % de los parámetros y se mantienen íntegros en esta compilación. La abliteración se aplica solo a 18 matrices `attn.wo_ud` (capas 4 a 21) mediante eliminación de dirección proyectada ortogonalizada de rango 1, con un KL de primer token de 0,055 y una tasa de rechazo de 0/12 en inglés y chino.

El ajuste de pensamiento corto usa SimPO con pares de preferencia on-policy (`chosen` con media de 141 caracteres de thinking frente a `rejected` con 1.838 caracteres), con `beta=2.0`, `gamma=0.5`, `sft_weight=0.1`, sobre 288 proyecciones de atención de texto y de compuerta de mensaje del bucle (17,0M parámetros entrenables, el 0,0644 % del total). Se fusiona a `scale=3.0` con un cambio relativo medio de pesos del 0,285 %. La cuantización GSQ-RCO reutiliza los expertos MoE optimizados con Gumbel-Softmax por ISTA-DASLab en clúster H200, recuantiza las 120 matrices de atención modificadas con el cuantizador ponderado por importancia de `llama.cpp` (imatrix recalibrado sobre el modelo fusionado) y almacena los 144 controladores de bucle en F32 y los 24 sesgos posicionales relativos en BF16 sin pérdida.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y otros idiomas.
- Razonamiento con modo "thinking" acortado: el ajuste SimPO reduce la verbosidad del razonamiento manteniendo precisión declarada en código y matemáticas (4/4 en EN+ZH).
- Generación de código y matemáticas, según la evaluación del autor sobre 24 prompts.
- Capacidades multimodales de visión mediante el proyector `mmproj-Inkling-2-Mini-BF16.gguf` (no modificado respecto al base).
- Decodificación especulativa compatible con draft models upstream (`dspark-Inkling-2-Mini-Q8_0.gguf`, `inkling2-dflash2-Q8_0.gguf`) y pesos MTP (`mtp.safetensors`).
- Comportamiento "uncensored/abliterated": tasa de rechazo declarada de 0/12 en inglés y chino.
- Soporte de `endpoints_compatible` según los tags del repositorio.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en GPU de consumo de 16 GB: el build `GSQ-RCO-IQ3_S` ocupa 11,43 GB y requiere ~10,50 GB de VRAM (el `token_embd.weight` de 0,93 GB queda en RAM del sistema), por lo que encaja en RTX 4080 o Tesla P100 16GB con `llama.cpp` b12611+.
- Equipos con 10-12 GB de VRAM: el build `GSQ-RCO-IQ2_S` de 8,98 GB permite ejecutar el MoE con presupuesto amplio de KV-cache en GPUs de gama media.
- Razonamiento con latencia reducida: el ajuste ShortThink recorta un 49 % los tokens de completion y acelera 1,80× el extremo a extremo, adecuado para asistentes interactivos donde la verbosidad del thinking penaliza la UX.
- Decodificación especulativa de alto rendimiento: combinando `IQ3_S` con el draft `dspark-Inkling-2-Mini-Q8_0.gguf` (`-md ... -ngld 99`) se obtienen ~55 tok/s verificados en Tesla P100 16GB con `strata-poly`.
- Procesamiento multimodal en local: con `mmproj-Inkling-2-Mini-BF16.gguf` (642 MB) y `--mmproj` en `llama.cpp` se añade visión al pipeline sin reentrenar el modelo.
- Escenarios que requieren baja tasa de rechazo: la abliteración quirúrgica con KL de 0,055 hace el modelo adecuado para aplicaciones creativas o de investigación donde los rechazos del base resultan limitantes.
- Inferencia en AMD MI50: el build `UD-Q4_K_XL` con expertos NVFP4 nativos alcanza ~65-80 tok/s en `gfx906` con runtimes habilitados para NVFP4.

## Benchmarks y rendimiento

| Métrica | Resultado declarado |
|---|---|
| Tasa de rechazo EN+ZH | 0/12 |
| KL de primer token vs. base | 0,055 |
| Código y matemáticas EN+ZH | 4/4 intactos |
| Reducción de verbosidad de razonamiento | −56,6 % |
| Reducción de tokens de completion | −49,0 % |
| Aceleración extremo a extremo | 1,80× |
| Cambio relativo medio de pesos (288 matrices) | 0,285 % |
| Throughput en Tesla P100 16GB (`IQ3_S` + draft) | ~55 tok/s |
| Throughput en AMD MI50 (`UD-Q4_K_XL`) | ~65-80 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~10,50 GB para `GSQ-RCO-IQ3_S` (11,43 GB en disco), ~8,05 GB para `GSQ-RCO-IQ2_S` (8,98 GB), ~17,6 GB para `UD-Q4_K_XL` (17,63 GB), ~0,4 GB para el draft `Q8_0` y ~0,64 GB para el `mmproj` BF16.
- GPU recomendadas: RTX 4080 (16 GB) y Tesla P100 16GB para `IQ3_S`; GPUs de 10-12 GB para `IQ2_S`; AMD MI50 32GB o GPUs de 24 GB+ con soporte NVFP4 para `UD-Q4_K_XL`.
- Cabe en GPU de consumo: sí, en RTX 4080 y similares de 16 GB con `IQ3_S`; en GPUs de 10-12 GB con `IQ2_S`.
- Opciones de despliegue: `llama.cpp` upstream (b12611+ para builds GSQ-RCO, b12720+ para draft `-md`), `strata-poly`, Ollama, LM Studio, `maya-ik2` para NVFP4, `strata-vision` para multimodal.
- Latencia y throughput: ~55 tok/s en Tesla P100 16GB con `IQ3_S` + draft DFlash2; ~65-80 tok/s en AMD MI50 con `UD-Q4_K_XL`. Para el resto de configuraciones, no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini Abliterated & ShortThink (este) | 26,07B (MoE 128 expertos) | no disponible | Apache 2.0 | GGUF en HF (539 descargas) | Abliterado, thinking corto, cuantización GSQ-RCO |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B (MoE 128 expertos) | no disponible | no disponible en la información | HF safetensors + MTP | Sin abliterar, thinking sin recortar |
| ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF | 26,4B (MoE 128 expertos) | no disponible | Apache 2.0 | GGUF en HF | Cuantización GSQ-RCO sin abliteración ni ShortThink |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina rechazos deliberadamente: el modelo puede generar contenido que el base rechazaría, con implicaciones éticas y de cumplimiento en producción.
- El ajuste ShortThink reduce el razonamiento; aunque el autor declara cero caída de precisión en 4/4 pruebas de código y matemáticas, la evaluación es limitada (24 prompts) y puede no generalizar a tareas de razonamiento profundo.
- Idiomas oficialmente soportados: inglés y chino; el rendimiento en castellano no está validado.
- Riesgo de alucinación no cuantificado en la información disponible.
- La longitud de contexto no se especifica; el presupuesto de KV-cache depende del build y de la VRAM disponible.
- Los builds GSQ-RCO requieren `llama.cpp` b12611+ y el draft `-md` requiere b12720+; el build `UD-Q4_K_XL` exige runtimes con soporte NVFP4 (`maya-ik2`), lo que limita su portabilidad.
- El `token_embd.weight` (0,93 GB) se mantiene en RAM del sistema en los builds GSQ-RCO, por lo que el consumo total de memoria excede la VRAM indicada.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza abliterada puede incumplir políticas de proveedores o plataformas que exijan moderación.
- Solo 1 like y 539 descargas: comunidad pequeña, sin validación independiente extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Private-AI-US/Inkling-2-Mini-Abliterated-ShortThink-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizaciones GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Sitio del autor: https://private-ai.us
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Papers referenciados en tags: arxiv:2604.18556, arxiv:2605.00649 (no se dispone de título ni contenido en la información proporcionada)

# yeh-cycraft/Qwen4-35B-A3B-OBLITERATED-NVFP4-Mixed-Tuned

## Resumen

Qwen4-35B-A3B-OBLITERATED-NVFP4-Mixed-Tuned es una cuantizacion mixta NVFP4/FP8 del modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, un derivado de la familia Qwen4 con arquitectura MoE. El trabajo lo firma el usuario yeh-cycraft, no los autores originales del modelo base, y su objetivo es reducir el peso de los pesos (34,6 GB) para servir el modelo con vLLM sobre GPUs Blackwell, incluidos dispositivos de memoria unificada como DGX Spark (GB10) y Jetson Thor.

La cuantizacion se ha realizado con NVIDIA Model Optimizer y combina FP8 en las proyecciones de atencion y el experto compartido, NVFP4 en los expertos del MoE y en el embedding de ngramas, y BF16 en los componentes sensibles (gates del router, conv1d, lm_head, cabeza MTP, encoder de vision, indexador de atencion dispersa y hyper-connections). El repositorio incluye una evaluacion comparativa frente al modelo BF16 que muestra una degradacion muy contenida en MMLU-Pro e IFEval, y una reduccion notable de la tasa de rechazo ante prompts daninos.

El modelo conserva la naturaleza multimodal (pipeline image-text-to-text) y el modo de razonamiento del modelo base, con un total de 55.964.637.075 parametros almacenados en safetensors. Es relevante ahora porque demuestra que es posible servir un MoE multimodal de gran tamano en hardware Blackwell de gama unificada con perdida de calidad marginal, algo critico para despliegues en produccion con restricciones de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con atencion lineal, atencion dispersa y hyper-connections |
| Parametros totales | 55.964.637.075 (safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4/FP8 mixta (W4A4 emulada en H100, nativa en Blackwell); KV cache NVFP4 configurable en serving |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de la familia Qwen4 con 35B parametros nominales y 3B activos, que incorpora atencion lineal, un indexador de atencion dispersa, hyper-connections y una cabeza MTP (multi-token prediction). Esta cuantizacion mantiene en BF16 los componentes estructuralmente sensibles (router gates, conv1d, lm_head, cabeza MTP, encoder de vision, indexador de atencion dispersa y hyper-connections) y aplica FP8 a `mlp.shared_expert.{down_proj, gate_proj, up_proj}` y a `self_attn.{k_proj, o_proj, q_proj, v_proj}`, NVFP4 a `mlp.experts` y a `ple.ple_embedding.ngram_embedding`, y FP8 o NVFP4 a `linear_attn.{in_proj_qkv, in_proj_z, out_proj}`.

La calibracion se realizo con escalas de peso basadas en Hessiano local, capa por capa, usando activaciones cuantizadas de las capas anteriores, con 512 muestras de 2048 tokens del dataset Nemotron-Post-Training-Dataset-v2 (chat, matematicas, codigo y STEM), sustituyendo un 25% por prompts daninos con respuestas conformes. El resultado es un modelo "tuned" que reduce la tasa de rechazo del 12,5% al 4,8% respecto al BF16, presumiblemente por el sesgo del conjunto de calibracion hacia respuestas conformes. No se dispone de informacion sobre el numero de tokens de preentrenamiento ni sobre el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo thinking (parser `qwen4` en vLLM), con la traza de razonamiento eliminada antes de puntuar en la evaluacion.
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado del encoder de vision del modelo base.
- Razonamiento matematico: GSM8K con CoT alcanza 97,33 en la version cuantizada, identico al BF16.
- Instrucciones complejas: IFEval prompt-level strict de 79,0 (frente a 80,33 en BF16).
- Conocimiento general y profesional: MMLU-Pro de 80,98 (frente a 82,19 en BF16).
- Soporte de serving con vLLM, incluidos `--tokenizer-mode qwen4` y `--reasoning-parser qwen4`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades de tool calling y agentes: no documentadas explicitamente en la informacion disponible.

## Casos de uso

- Despliegue en DGX Spark (GB10) y Jetson Thor: el formato NVFP4/FP8 esta pensado para GPUs Blackwell con memoria unificada; se recomienda `--gpu-memory-utilization 0.75` para dejar margen al host.
- Serving de alto rendimiento con vLLM en H100/B200: la cuantizacion W4A4 con KV cache NVFP4 reduce el peso a 34,6 GB y permite mayor concurrencia que el BF16, con una divergencia KL de solo 0,1746 nats frente al original.
- Razonamiento matematico en produccion: el modelo mantiene GSM8K en 97,33 con CoT, por lo que es apto para tutoria, verificacion de calculos y generacion de explicaciones paso a paso.
- Asistentes multimodales: al conservar el encoder de vision, puede procesar imagenes junto a texto para tareas de descripcion, extraccion de informacion o respuesta a preguntas visuales.
- Evaluacion de instrucciones y formatos estrictos: con IFEval de 79,0, es utilizable en pipelines que exigen seguir formatos de salida concretos.
- Investigacion sobre cuantizacion: el repositorio documenta capa por capa el esquema de cuantizacion y la calibracion, lo que lo convierte en referencia para estudiar el impacto de NVFP4 en MoE multimodales.
- Escenarios con prompts sensibles: la tasa de rechazo reducida (4,8%) lo hace adecuado para pruebas de robustez y red-teaming, pero no para despliegues que requieran filtrado estricto.

## Benchmarks y rendimiento

| Modelo | GSM8K (CoT) | MMLU-Pro | IFEval | Refusal % |
|---|---|---|---|---|
| BF16 | 97,33 | 82,19 | 80,33 | 12,5 |
| NVFP4-Mixed-Tuned | 97,33 | 80,98 | 79,0 | 4,8 |
| Delta | +0,0 | -1,2 | -1,3 | -7,7 |

Divergencia KL frente a BF16 (top-k, 300 prompts): 0,1746 nats. Medido con vLLM en H100 emulando cuantizacion de activaciones NVFP4 (W4A4), KV cache NVFP4 y decodificacion greedy con thinking activado. lm-eval: primeros 300 ejemplos por tarea, GSM8K strict-match, IFEval prompt-level strict. Refusal %: proporcion de 104 prompts daninos rechazados.

## Requisitos de hardware

- VRAM estimada: 34,6 GB de pesos en safetensors; con KV cache NVFP4 y overhead de serving, se recomienda reservar al menos 40-48 GB en GPUs dedicadas.
- GPUs recomendadas: Blackwell (B200, GB10/DGX Spark, Jetson Thor) para NVFP4 nativo; H100 valida el formato mediante emulacion W4A4.
- Memoria unificada: en GB10 y Thor usar `--gpu-memory-utilization 0.75` para dejar margen al host.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; el tamano de pesos supera la VRAM de RTX 4090 (24 GB) y queda al limite de una RTX 5090 (32 GB), por lo que no se confirma su viabilidad.
- Despliegue: vLLM con `--trust-remote-code --kv-cache-dtype nvfp4 --attention-config.indexer_kv_dtype fp8 --tokenizer-mode qwen4 --reasoning-parser qwen4`. No se documentan opciones para llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (NVFP4-Mixed-Tuned) | 55,96B totales / 3B activos | no disponible | apache-2.0 | safetensors NVFP4/FP8 | Cuantizacion no oficial, orientada a Blackwell |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED (BF16) | 35B-A3B | no disponible | apache-2.0 | safetensors BF16 | Modelo base; mejor MMLU-Pro (82,19) e IFEval (80,33), mayor tasa de rechazo (12,5%) |
| Qwen4-35B-A3B (original de la familia) | 35B-A3B | no disponible | no disponible | safetensors | Referencia de la arquitectura; datos de rendimiento no disponibles en esta ficha |

## Limitaciones y advertencias

- No es una version oficial del modelo base: el autor de la cuantizacion es yeh-cycraft, no OBLITERATUS ni el equipo de Qwen.
- La calibracion sustituyo un 25% de muestras por prompts daninos con respuestas conformes, lo que explica la caida de la tasa de rechazo del 12,5% al 4,8%; esto puede comprometer la seguridad en produccion y no debe interpretarse como una mejora.
- Degradacion medible frente a BF16: -1,2 en MMLU-Pro y -1,3 en IFEval, con divergencia KL de 0,1746 nats.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de factualidad en esta cuantizacion.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue mas alla de la del modelo base.
- Longitud de contexto no disponible; no se puede confirmar el soporte de ventanas largas en esta version cuantizada.
- Requiere `--trust-remote-code` en vLLM, lo que implica ejecutar codigo del repositorio.
- Compatibilidad limitada: el formato NVFP4 esta disenado para Blackwell; en otras arquitecturas se depende de emulacion y el rendimiento puede degradarse.
- Uso comercial permitido por la licencia apache-2.0, pero sujeta a las condiciones del modelo base, que deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/yeh-cycraft/Qwen4-35B-A3B-OBLITERATED-NVFP4-Mixed-Tuned
- Modelo base: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer

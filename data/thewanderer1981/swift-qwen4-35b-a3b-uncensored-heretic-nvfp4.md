# TheWanderer1981/Swift-Qwen4-35B-A3B-Uncensored-Heretic-NVFP4

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-Heretic-NVFP4 es una cuantizacion en NVFP4 (4 bits en punto flotante con escalado por bloques) del modelo OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, realizada, verificada y empaquetada por TheWanderer1981 sobre NVIDIA DGX Spark (GB10 / SM121) con NVIDIA ModelOpt. El modelo base es un MoE de la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos por token, ademas de una tabla de n-gramas PLE (engram) de 39 GB pre-fragmentada en 128 shards safetensors para permitir streaming desde disco sin consumo de RAM.

La relevancia de esta publicacion radica en que consigue reducir el peso activo en VRAM de aproximadamente 66,4 GB en BF16 a unos 24 GB con `disk_offload`, manteniendo una fidelidad de perplejidad del 98,33% frente al original y un 100% de coincidencia semantica en una bateria de 50 tareas. Ademas, el cuantizado acelera la inferencia 2,21x (de 96,0 s a 43,5 s en la suite de 50 tareas) y alcanza 49,50 tok/s en un solo flujo con MTP, gracias a los tensor cores FP4 nativos de SM121.

Es una pieza practica para desarrolladores que necesitan ejecutar un modelo multimodal image-text-to-text con tool calling nativo y reasoning parser en hardware Blackwell de 32 GB o mas (RTX 5090 o DGX Spark), incluyendo una variante abliterated/uncensored que preserva el comportamiento de no rechazo tras la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con engram / PLE N-Gram table (39 GB) y modulo de vision; transformer con decodificacion especulativa MTP |
| Parametros totales | ~35B (segun denominacion; recuento de parametros sin verificar por el autor) |
| Parametros activos | ~3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 / FP4 con escalado por bloques (`block_size=16`), W4A4; KV cache en FP8; embeddings, LM head, gates MoE, norms y modulos de vision en BF16 |
| Idiomas soportados | no disponible (la model card no lista idiomas; el modelo base es Qwen4) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (128 shards para la tabla PLE n-gram); libreria vllm |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Qwen4 con 35B parametros totales y 3B activos, complementado con una tabla de n-gramas PLE (engram) de 39 GB, pre-fragmentada en 128 shards (`split_ngram_parts: 128`) por el cuantizador para admitir `disk_offload` sin cargar la tabla completa en RAM. Los pesos se cuantizan en NVFP4 (W4A4 FP4 con `block_size=16`) mediante NVIDIA ModelOpt, y se aplica KV cache en FP8 (`--kv-cache-dtype fp8`, `--attention-config.indexer_kv_dtype fp8`). Las capas criticas para precision (embeddings, LM head, gates MoE, norms y modulos de vision) se conservan en BF16.

El modelo base cuenta con una variante abliterated/uncensored (`Heretic`) que elimina las capas de rechazo, y soporta tool calling nativo y reasoning parser con el parser `qwen4`. En cuanto a entrenamiento, la model card no aporta datos sobre composicion del dataset, numero de tokens, ni si hubo RLHF o DPO. El cuantizado se valido con A/B contra el BF16 original (perplejidad 5,1814 frente a 5,2694 en 470 tokens; 50/50 tareas correctas en ambos; 4/4 en la comprobacion de no rechazo).

## Capacidades

- Generacion de texto multimodal (image-text-to-text): el pipeline declarado es `image-text-to-text` y se conservan modulos de vision en BF16.
- Razonamiento y pensamiento estructurado via reasoning parser `qwen4`.
- Tool calling / function calling nativo con `--enable-auto-tool-choice --tool-call-parser qwen4`.
- Razonamiento multi-paso y uso en agentes, apoyado en decodificacion especulativa MTP.
- Decodificacion especulativa MTP (`num_speculative_tokens=1` con `index_share_for_mtp_iteration`), que alcanza 49,50 tok/s en un solo flujo.
- Comportamiento uncensored/abliterated (no rechazo) verificado 4/4 tras cuantizacion.
- Capacidades en ingles/multilingues del base: no disponibles.

## Casos de uso

- Despliegue en DGX Spark o RTX 5090 para asistente multimodal local: el modelo image-text-to-text cabe en ~24 GB de VRAM con `disk_offload`, dejando margen para el KV cache FP8 y otros procesos en GPUs de 32 GB.
- Agentes con tool calling nativo: el parser `qwen4` y `--enable-auto-tool-choice` permiten integrar el modelo como backend de agentes en vLLM sin wrappers adicionales, con reasoning parser para separar traza de pensamiento de la respuesta final.
- Servicio de chat multi-turno con requisitos de latencia: los 49,50 tok/s en un solo flujo con MTP son adecuados para respuestas interactivas en un entorno local o de pequeno equipo.
- Evaluacion rapida de modelo abliterated: para investigadores que necesitan comprobar comportamiento sin rechazo en dominios sensibles, con una suite de 50 tareas que retiene el 100% de coincidencia semantica tras cuantizar.
- Prototipado de pipelines multimodal: al conservar el modulo de vision en BF16, el modelo puede procesar imagenes en tareas de descripcion, extraccion de informacion o VQA sin degradar la rama visual.
- Inferencia con presupuesto de RAM bajo: la tabla PLE n-gram de 39 GB se sirve por streaming desde disco (`--engram-config '{"disk_offload":true}'`), lo que permite desplegar en maquinas con poca RAM y disco rapido.
- Benchmark de cuantizacion NVFP4: util para comparar ModelOpt NVFP4 frente a BF16 en Blackwell, con datos publicados de perplejidad, throughput y retencion.

## Benchmarks y rendimiento

Datos A/B publicados en la model card (DGX Spark, `temperature=0.0`):

| Metrica | Original BF16 | Cuantizado NVFP4 | Retencion / Delta |
|---|---|---|---|
| Perplejidad (470 tokens) | 5,1814 | 5,2694 | 98,33% fidelidad PPL (delta +0,0880) |
| Precision suite de 50 tareas | 50/50 (100,0%) | 50/50 (100,0%) | 100,0% coincidencia semantica |
| Runtime suite 50 tareas | 96,0 s | 43,5 s | 2,21x mas rapido |
| Throughput MTP, single stream | no disponible | 49,50 tok/s | Tensor cores SM121 FP4 nativos |
| Comprobacion no rechazo/uncensored | PASS | PASS (4/4) | Alineacion abliterated preservada |
| Tool calling nativo (`qwen4`) | PASS | PASS | Verificado |
| VRAM activa (`disk_offload`) | ~66,4 GB | ~24,0 GB | -63,9% VRAM |
| Tamano en disco del checkpoint | ~111 GB | ~58 GB | -47,7% almacenamiento |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: ~24 GB con `disk_offload` (frente a ~66,4 GB en BF16).
- GPU recomendadas: NVIDIA DGX Spark (GB10 / SM121), verificada; RTX 5090 (32 GB+) esperada pero no testeada fuera de DGX Spark.
- Cabe en consumer GPU de 32 GB o mas; no hay dato de ejecucion en GPUs de 24 GB.
- Espacio en disco: ~58 GB para el checkpoint, mas la tabla PLE n-gram de 39 GB (pre-fragmentada en 128 shards safetensors); el repo ocupa 67,2 GB.
- Despliegue: vLLM es la unica opcion documentada en la model card, con `--gpu-memory-utilization 0.58`, `--kv-cache-dtype fp8`, `--trust-remote-code`, parsers `qwen4` y `--speculative-config` MTP. llama.cpp, Ollama o TGI no estan soportados documentadamente.
- Latencia y throughput: 49,50 tok/s en single stream con MTP; suite de 50 tareas en 43,5 s (frente a 96,0 s del BF16).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Uncensored-Heretic-NVFP4 (esta ficha) | ~35B totales, ~3B activos | no disponible | PPL 5,2694; 100% en suite 50 tareas; ~24 GB VRAM | Apache 2.0 | Hugging Face, vLLM |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic (base BF16) | ~35B totales, ~3B activos | no disponible | PPL 5,1814; 100% en suite 50 tareas; ~66,4 GB VRAM | Apache 2.0 | Hugging Face |
| Qwen4 base (no cuantizado, no uncensored) | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay en la informacion disponible otras alternativas cuantizadas en NVFP4 del mismo modelo o de tamano comparable con datos publicados.

## Limitaciones y advertencias

- Modelo abliterated/uncensored: suprime las capas de rechazo, por lo que no aplica filtros de seguridad en produccion y puede generar contenido sensible sin aviso.
- Cuantizado en FP4: aunque retiene 98,33% de fidelidad de perplejidad, la precision numerica es menor que BF16 y puede degradar tareas de razonamiento numerico o matematico fino, no evaluadas en la suite de 50 tareas.
- El recuento de parametros no esta verificado por el autor; no inferir VRAM ni tamano de pesos a partir de la denominacion.
- Validado unicamente en NVIDIA DGX Spark (GB10 / SM121): no hay evidencia de funcionamiento en RTX 5090 ni en otras GPUs Blackwell o anteriores.
- Requiere `--trust-remote-code` y la libreria vLLM; no hay soporte documentado en llama.cpp, Ollama o TGI.
- La longitud de contexto y los idiomas soportados no estan documentados en la model card.
- La tabla PLE n-gram de 39 GB obliga a streaming desde disco; un disco lento puede convertirse en cuello de botella de latencia.
- Licencia Apache 2.0 del checkpoint, sujeta a las condiciones del modelo base OS-Software (no se detalla si impone restricciones adicionales de uso).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheWanderer1981/Swift-Qwen4-35B-A3B-Uncensored-Heretic-NVFP4
- Modelo base: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Perfil del cuantizador: https://huggingface.co/TheWanderer1981
- Repositorio vLLM: https://github.com/vllm-project/vllm
- NVIDIA ModelOpt: https://github.com/NVIDIA/Model-Optimizer
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.

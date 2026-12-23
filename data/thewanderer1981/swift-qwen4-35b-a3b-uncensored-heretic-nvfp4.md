# TheWanderer1981/Swift-Qwen4-35B-A3B-Uncensored-Heretic-NVFP4

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-Heretic-NVFP4 es una cuantizacion en formato NVFP4 (punto flotante de 4 bits con escalado por bloques) del modelo OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, realizada por el usuario TheWanderer1981 sobre una NVIDIA DGX Spark (GB10 / Blackwell) con NVIDIA ModelOpt. El modelo base es un Qwen4 de arquitectura MoE (Mixture of Experts) con 35B de parametros totales y 3B activos, en una variante "abliterated" o "uncensored" que elimina las capas de rechazo del modelo original.

El paquete cuantizado reduce el peso activo en VRAM de aproximadamente 66,4 GB en BF16 a unos 24 GB con `disk_offload`, y el tamano total del checkpoint de unos 111 GB a unos 58 GB. Incluye una tabla PLE n-gram pre-fragmentada en 128 shards de safetensors para streaming desde disco sin consumo de RAM. El autor reporta una fidelidad de perplejidad del 98,33 % respecto al BF16 y una coincidencia semantica del 100 % en una suite de 50 tareas, con una mejora de velocidad de 2,21x.

Es relevante porque demuestra la viabilidad de ejecutar un MoE de 35B en GPUs Blackwell de 32 GB o mas (RTX 5090, DGX Spark) mediante cuantizacion FP4 nativa y offload a disco, un patron de despliegue emergente para modelos grandes en hardware de consumo o estaciones compactas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) Qwen4, transformer |
| Parametros totales | 35B (segun identificador del modelo) |
| Parametros activos | 3B (segun identificador del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4 FP4, block_size=16); embeddings, LM head, gates MoE, normas y modulos de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (128 shards para la tabla PLE n-gram) |

## Arquitectura y entrenamiento

El modelo base es un Qwen4 con arquitectura MoE de 35B de parametros totales y 3B activos, derivado de la familia Qwen4. La variante "Uncensored-Heretic" ha sido sometida a un proceso de "abliteration" (eliminacion de direcciones de rechazo en los pesos) para reducir las negativas del modelo a peticiones consideradas sensibles. El modelo incluye un modulo de vision (los modulos de vision se preservan en BF16 en la cuantizacion) y una tabla PLE n-gram ("engram") de 39 GB que actua como memoria externa de n-gramas.

La cuantizacion NVFP4 se realizo con NVIDIA ModelOpt sobre DGX Spark (GB10 / SM121), usando FP4 con escalado por bloques de tamano 16 (W4A4). La tabla PLE n-gram se pre-fragmento en 128 shards safetensors (`split_ngram_parts: 128`) para permitir streaming desde disco con `disk_offload: true`. El modelo soporta decodificacion especulativa mediante MTP (Multi-Token Prediction) con un token especulativo, y el despliegue recomendado usa vLLM con parser de tool calling y de razonamiento `qwen4`. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto en modo conversacional y de razonamiento (parser `qwen4` de razonamiento en vLLM).
- Tool calling / function calling nativo con parser `qwen4` (`--enable-auto-tool-choice --tool-call-parser qwen4`), verificado por el autor.
- Capacidades multimodales parciales: el modelo incluye modulos de vision preservados en BF16, aunque no se detalla el alcance de la vision.
- Modo "uncensored" / abliterated: el autor verifica 4/4 en pruebas de no-rechazo.
- Decodificacion especulativa MTP para acelerar la generacion.
- Memoria externa de n-gramas (engram / PLE) con offload a disco.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue en estaciones compactas Blackwell: ejecutar un MoE de 35B en DGX Spark o RTX 5090 (32 GB+) gracias a NVFP4 y offload a disco, con unos 24 GB de VRAM activa.
- Agentes con tool calling en produccion: el modelo expone tool calling nativo con parser `qwen4` en vLLM, adecuado para pipelines de agentes que necesitan invocar funciones externas.
- Razonamiento multi-paso con decodificacion especulativa: el soporte MTP permite reducir la latencia en tareas de razonamiento encadenado, con 49,50 tok/s en un solo stream sobre DGX Spark.
- Generacion de codigo y asistencia tecnica: modelo de proposito general con modo de razonamiento y tool calling, integrable en asistentes de desarrollo.
- Investigacion sobre alineacion y seguridad: la variante abliterated permite estudiar el comportamiento de modelos sin capas de rechazo en entornos controlados.
- Evaluacion de cuantizacion FP4: referencia practica para medir fidelidad de NVFP4 frente a BF16 en modelos MoE grandes (perplejidad, exactitud y velocidad).
- Procesamiento multimodal: los modulos de vision en BF16 permiten tareas de comprension de imagen, aunque el alcance no esta detallado.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (evaluacion A/B BF16 vs NVFP4, temperatura 0,0, DGX Spark):

| Metrica | BF16 original | NVFP4 cuantizado | Retencion / delta |
|---|---|---|---|
| Perplejidad (470 tokens) | 5,1814 | 5,2694 | 98,33 % fidelidad (delta +0,0880) |
| Exactitud en suite de 50 tareas | 50/50 (100,0 %) | 50/50 (100,0 %) | 100,0 % coincidencia semantica |
| Tiempo de suite de 50 tareas | 96,0 s | 43,5 s | 2,21x mas rapido |
| Throughput (MTP, un stream) | no disponible | 49,50 tok/s | Tensor Cores FP4 nativas SM121 |
| Prueba de no-rechazo | PASS | PASS (4/4) | Alineacion abliterated preservada |
| Tool calling nativo (`qwen4`) | PASS | PASS | Verificado |
| VRAM activa (`disk_offload`) | ~66,4 GB | ~24,0 GB | -63,9 % VRAM |
| Tamano total del checkpoint | ~111 GB | ~58 GB | -47,7 % almacenamiento |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~24 GB activos con `disk_offload` (frente a ~66,4 GB en BF16). El checkpoint completo ocupa ~58 GB en disco (repo de 67,2 GB).
- GPU recomendadas: NVIDIA DGX Spark (GB10 / SM121), verificado por el autor. Se espera compatibilidad con otras GPU Blackwell de 32 GB o mas (por ejemplo, RTX 5090), aunque no se ha probado fuera de DGX Spark.
- GPU de consumo: cabe en RTX 5090 (32 GB) segun el autor, aunque sin verificacion publicada.
- Despliegue: vLLM con `--engram-config '{"disk_offload":true}'`, `--kv-cache-dtype fp8`, `--attention-config.indexer_kv_dtype fp8`, `--trust-remote-code`, `--tool-call-parser qwen4`, `--reasoning-parser qwen4` y `--speculative-config '{"method":"mtp","num_speculative_tokens":1,"index_share_for_mtp_iteration":true}'`.
- Latencia y throughput: 49,50 tok/s en un solo stream con MTP sobre DGX Spark; suite de 50 tareas en 43,5 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Uncensored-Heretic-NVFP4 | 35B totales / 3B activos | no disponible | NVFP4 (W4A4) | no disponible | Cuantizado por TheWanderer1981, verificado en DGX Spark |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic (BF16) | 35B totales / 3B activos | no disponible | BF16 | no disponible | Modelo base sin cuantizar; ~66,4 GB VRAM activa, ~111 GB en disco |
| Otros Qwen4 MoE cuantizados | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de comparativas en la informacion proporcionada |

No se dispone de informacion sobre modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si se permite uso comercial. Verificar la licencia del modelo base antes de desplegar en produccion.
- Modelo "uncensored" / abliterated: las capas de rechazo han sido eliminadas, por lo que el modelo puede generar contenido sensible o inapropiado. Requiere filtros de salida en produccion.
- Riesgo de alucinacion inherente a modelos de lenguaje; no hay datos de evaluacion de veracidad.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- Longitud de contexto no disponible.
- Cuantizacion NVFP4: perdida de fidelidad de perplejidad del 1,67 % respecto a BF16; el rendimiento puede degradarse en tareas fuera de la suite de 50 tareas evaluada.
- Compatibilidad de hardware limitada a GPU Blackwell con soporte FP4 nativo; no verificado fuera de DGX Spark.
- Requiere `trust-remote-code` en vLLM y el plugin/configuracion de engram con offload a disco, lo que anade complejidad operativa.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay validacion comunitaria independiente.
- El recuento de parametros no esta verificado por la plataforma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheWanderer1981/Swift-Qwen4-35B-A3B-Uncensored-Heretic-NVFP4
- Modelo base: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Perfil del cuantizador: https://huggingface.co/TheWanderer1981

# OceanZ/Qwen4-35B-A3B-DFly2-KV

## Resumen

OceanZ/Qwen4-35B-A3B-DFly2-KV es un modelo borrador (draft model) para decodificacion especulativa, no un modelo generativo autonomo. Lo desarrolla el usuario OceanZ como un ajuste fino (cooldown + mezcla de pesos en BF16) sobre el drafter previo shisuiki/Qwen4-35B-A3B-DFly2, y esta disenado para acelerar la inferencia del modelo objetivo Qwen/Qwen4-35B-A3B-FP8. Su proposito es proponer bloques de tokens que el modelo grande verifica en paralelo, reduciendo el coste por token generado.

Tecnicamente es una red de 4 capas con 318.866.448 parametros en BF16, con block_size = 8 y gamma = 7, que reutiliza las claves y valores (KV) del modelo objetivo mediante un mecanismo de KV sharing (draft_kv_bytes_per_token = 0). Incorpora alineacion QSA (qsa_aligned = true) y toma KV post-RoPE de las capas 27, 31, 35 y 39 del modelo objetivo. El checkpoint publicado (mix_30_44) es una mezcla de 0,26 * base + 0,30 * rama fwd + 0,44 * rama sym.

Es relevante porque ilustra una linea de trabajo practica en serving de LLM: destilacion de un modelo borrador pequeno para decodificacion especulativa sobre un MoE grande (35B totales, 3B activos). El autor advierte explicitamente que este checkpoint concreto no es una mejora estricta de Pareto: mejora la aceptacion (tau@1.0) a costa de un KL ligeramente peor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model de 4 capas con block diffusion, KV sharing y QSA (alineado con el modelo objetivo) |
| Parametros totales | 318.866.448 (BF16) |
| Parametros activos | no aplica (es un drafter, no un MoE) |
| Longitud de contexto | max_model_len = 6144 (entrenamiento); max_train_len = 6120 |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, 637.739.792 B) |

Parametros adicionales relevantes: block_size = 8, gamma = 7, draft_kv_bytes_per_token = 0, capas objetivo de las que toma KV = [27, 31, 35, 39], inferencia marcada como no soportada directamente (inference: false).

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa basado en block diffusion: en lugar de predecir un unico token, propone bloques de 8 tokens que el modelo objetivo valida. La innovacion central es el KV sharing: el drafter no mantiene su propia cache KV (draft_kv_bytes_per_token = 0) y en su lugar reutiliza las claves y valores post-RoPE extraidos de las capas 27, 31, 35 y 39 de Qwen4-35B-A3B-FP8. Esto reduce drasticamente el coste de memoria del borrador. Ademas incorpora QSA (qsa_aligned = true, use_live_qsa = true, qsa_prev_anchor = true) para alinear la distribucion del borrador con la del objetivo.

El entrenamiento parte del drafter shisuiki/Qwen4-35B-A3B-DFly2 (step 874, 1.832.910.848 tokens vistos) y aplica una fase de cooldown sobre el dataset shisuiki/Qwen4-35B-A3B-Rollouts con dos ramas: fwd (KL forward) y sym (KL simetrica), 64 pasos cada una, peak_lr = 1.2e-5, min_lr = 3e-7, weight_decay = 0.0, grad_clip = 0.5, grad_accum = 16, anchors_per_seq = 64 y raw_loss_weight = 0.0. Los pesos finales se obtienen por WiSE-FT soup en BF16 con la mezcla 0,26 * base + 0,30 * fwd + 0,44 * sym (sum_delta = 0,74), conservando el 87,16 % de los elementos BF16 dentro de 1 ULP respecto al padre.

## Capacidades

- Generacion de propuestas de tokens para decodificacion especulativa sobre Qwen4-35B-A3B-FP8 (no es un modelo de chat autonomo).
- Prediccion por bloques (block_size = 8, gamma = 7) con verificacion paralela por el modelo objetivo.
- Reutilizacion de KV del modelo objetivo (cero bytes de KV propios por token).
- Soporte de cadenas de aceptacion (chain_t0) y metricas de aceptacion por temperatura (tau@1.0, tau@0.6).
- No dispone de tool calling, agentes, vision, audio ni modo thinking propios: hereda el comportamiento del modelo objetivo al que acelera.
- Capacidades multilingues: no disponibles de forma independiente.

## Casos de uso

- Aceleracion de serving de Qwen4-35B-A3B-FP8: el drafter propone bloques de 8 tokens y el modelo objetivo los valida en paralelo, reduciendo el coste por token generado en despliegues de produccion con vLLM o TGI que soporten decodificacion especulativa.
- Reduccion de latencia en asistentes conversacionales: al reutilizar la KV del objetivo (0 bytes por token), el borrador anade poca memoria y mejora el tiempo hasta el primer token en flujos multi-turno con contexto de hasta 6144 tokens.
- Serving de alto throughput en GPU con memoria limitada: al no mantener cache KV propia, el drafter es compatible con lotes mayores del modelo objetivo en la misma GPU.
- Investigacion en decodificacion especulativa: el checkpoint y el fichero soup64_summary.json sirven como referencia reproducible de barridos de mezcla (13 brazos) y evaluacion de aceptacion en 64 secuencias no vistas.
- Experimentacion con KV sharing entre modelos: util para estudiar como varian la aceptacion y el KL al inyectar KV post-RoPE de capas concretas del objetivo.
- Base para futuros ajustes finos del drafter: el autor indica que para una mejora estricta de serving (524k) sobre Qwen4-35B-A3B-FP8 debe usarse OceanZ/Qwen4-35B-A3B-DFlash2 en lugar de este checkpoint.

## Benchmarks y rendimiento

Evaluacion offline teacher-forced sobre 64 secuencias no vistas (1.536 bloques, 512 inicios de cadena) del fichero train-00019-of-00020.parquet. Comparativa base frente al checkpoint publicado mix_30_44:

| Metrica | base | mix_30_44 | Delta |
|---|---:|---:|---:|
| kl (menor es mejor) | 1,13248 | 1,14030 | +0,00782 |
| tau@1.0 (mayor es mejor) | 3,6807 | 3,6897 | +0,0090 |
| tau@0.6 (mayor es mejor) | 3,8584 | 3,8551 | -0,0033 |
| acc (mayor es mejor) | 0,65290 | 0,65225 | -0,00065 |
| chain_t0 (mayor es mejor) | 3,9277 | 3,9277 | 0,0000 |
| chain_t0 QSA | 3,7843 | 3,7966 | +0,0123 |
| tau@1.0 corto | 4,3788 | 4,3985 | +0,0197 |
| tau@1.0 QSA | 3,5027 | 3,5090 | +0,0063 |

El autor declara explicitamente pareto_win = false para este checkpoint. Los extremos del barrido (fwd_0.74 con kl = 1,12818 y sym_0.74 con tau@1.0 = 3,7375) muestran el compromiso entre ambas metricas.

## Requisitos de hardware

- VRAM para inferencia: el checkpoint pesa 637,7 MB en BF16; al no mantener cache KV propia (draft_kv_bytes_per_token = 0), el consumo adicional sobre el modelo objetivo es minimo (del orden de menos de 1 GB).
- GPU: debe ejecutarse junto a Qwen4-35B-A3B-FP8 (35B totales, 3B activos), por lo que se recomienda A100 80 GB, H100 80 GB o configuraciones multi-GPU para el modelo objetivo; el drafter en si cabe en cualquier GPU consumer moderna.
- GPU consumer: el drafter cabe en RTX 4090, RTX 3090 o incluso GPUs de 8 GB, pero el modelo objetivo requiere cuantizacion o descarga de capas para caber en consumer.
- Despliegue: la model card marca inference: false, por lo que no se ofrece pipeline listo; requiere integracion con un motor de decodificacion especulativa (vLLM, TGI u otro con soporte de drafter) y el modelo objetivo Qwen4-35B-A3B-FP8.
- Latencia y throughput: no disponibles de forma directa; el autor menciona una mejora verificada de 524k en el checkpoint hermano DFlash2, no en este.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Estado |
|---|---:|---|---|---|---|
| OceanZ/Qwen4-35B-A3B-DFly2-KV (este) | 318,9 M | 6144 | Drafter con KV sharing | Apache 2.0 | Publicado, pareto_win = false |
| OceanZ/Qwen4-35B-A3B-DFlash2 | no disponible | no disponible | Drafter con mejora estricta de serving (524k) | Apache 2.0 | Recomendado por el autor |
| shisuiki/Qwen4-35B-A3B-DFly2 | no disponible | no disponible | Drafter padre (step 874) | no disponible | Base del ajuste |
| Qwen/Qwen4-35B-A3B-FP8 | 35B totales / 3B activos | no disponible | Modelo objetivo MoE | Apache 2.0 | Modelo de produccion |

## Limitaciones y advertencias

- No es un modelo generativo autonomo: inference: false y sin pipeline de texto; solo funciona como borrador acoplado a Qwen4-35B-A3B-FP8.
- El autor declara pareto_win = false: mejora la aceptacion a T = 1.0 pero empeora el KL global (+0,00782) y ligeramente la precision de token (-0,00065). No es una mejora estricta en todas las metricas.
- La evaluacion es offline teacher-forced sobre 64 secuencias; no se reportan latencias ni throughput reales de serving para este checkpoint.
- Limitado a contextos de hasta 6144 tokens (max_model_len); fuera de ese rango el comportamiento no esta validado.
- Idiomas soportados no disponibles de forma independiente; depende del modelo objetivo.
- Riesgo de alucinacion: no aplica directamente al drafter (el objetivo verifica), pero una mala aceptacion puede degradar la calidad efectiva del objetivo si la verificacion no es estricta.
- Licencia Apache 2.0 permite uso comercial, pero debe respetarse tambien la licencia y condiciones del modelo objetivo Qwen4-35B-A3B-FP8 y del drafter padre.
- Para produccion con requisito estricto de mejora de serving, el autor recomienda usar OceanZ/Qwen4-35B-A3B-DFlash2 en lugar de este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/OceanZ/Qwen4-35B-A3B-DFly2-KV
- Checkpoint hermano recomendado: https://huggingface.co/OceanZ/Qwen4-35B-A3B-DFlash2
- Drafter padre: https://huggingface.co/shisuiki/Qwen4-35B-A3B-DFly2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Dataset de rollouts: https://huggingface.co/datasets/shisuiki/Qwen4-35B-A3B-Rollouts

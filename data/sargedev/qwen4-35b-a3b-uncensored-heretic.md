# SargeDev/Qwen4-35B-A3B-Uncensored-Heretic

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic es un modelo derivado de Qwen/Qwen4-35B-A3B (arquitectura MoE, licencia Apache 2.0) publicado por SargeDev. Se trata de un artefacto experimental que combina dos modificaciones sobre el modelo base: por un lado, una edicion direccional de rechazo (ablacion de rango 2 sobre 78 tensores en las capas 8-33) procedente de OpenUncensored/Qwen4-35B-A3B-Uncensored; por otro, un bucle de recurrencia que hace que las capas nucleares 20-29 se ejecuten tres veces por token (T=3), elevando el computo efectivo de 40 a 60 evaluaciones de capa. El resultado se cuantiza a FP8 con la receta de Qwen y se le pliegan los deltas LoRA del bucle T=3.

El modelo declara 57.628.568.211 parametros totales en safetensors (aunque el nombre comercial indica "35B-A3B", los pesos reales del repo suman aproximadamente 57,6 mil millones). El repositorio ocupa 62,8 GB e incluye un drafter DFlash2 fine-tuneado para decodificacion especulativa. La ventana de contexto verificada en servicio es de 262.144 tokens sobre una unica GPU GB10 de 121 GiB.

La relevancia de este modelo es doble: por un lado, explora tecnicas de recurrencia de capas (looped transformers) aplicadas a un MoE de gran tamano; por otro, documenta de forma explicita una edicion de rechazo con metricas de "tasa de entrega" en HarmBench. Es un artefacto de investigacion, no un modelo listo para produccion convencional, y su model card incluye advertencias claras sobre la parte experimental del bucle.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con recurrencia de capas (looped, T=3), arquitectura `LoopedQwen4MoeForConditionalGeneration` |
| Parametros totales | 57.628.568.211 (safetensors); nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | 262.144 tokens verificados en servicio; ventana nativa indicada como 1,04 (dato truncado en la model card) |
| Tipos de cuantizacion | FP8 blockwise 128x128 e4m3 (expertos y PLE); atencion, embeddings y `lm_head` en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8 + BF16 mixto), con sidecar `looped_recurrence_only.safetensors` y drafter DFlash2 en `dflash2/` |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un MoE con atencion hibrida (incluye `linear_attn` y atencion estandar), 256 expertos enrutados y expertos compartidos. Sobre esa base se aplica una edicion direccional de rechazo de rango 2 (`W' = W - 1.5·B·BᵀW`) sobre 78 tensores "residual writers" en las capas 8-33: `o_proj` de atencion, `linear_attn.out_proj`, `down_proj` de expertos compartidos y `down_proj` de los 256 expertos enrutados. Esta edicion proviene de OpenUncensored y fue verificada de forma independiente (reproduccion bit-identica reportada por el repo de aimeri).

Sobre esa base editada se entrena un bucle de recurrencia T=3: las capas nucleares 20-29 se ejecutan tres veces por token, con un total de 60 evaluaciones de capa efectivas frente a las 40 del modelo stock. El entrenamiento es una destilacion KL de stage-1 (1200 pasos, lr 1e-5) sobre `SargeDev/jev-distill-corpus-v3` mas FineWeb-Edu, con warm-start desde el adaptador 2X. Los deltas LoRA (rango 16, escala 2.0, 72 pares) se pliegan despues de la cuantizacion FP8, evitando la requantizacion post-merge. El drafter DFlash2 se fine-tunea sobre 882 filas FP8 del modelo merged-3X, con aceptacion de validacion 0.370 y longitud media de aceptacion 2.82. El modelo no incluye la busqueda Heretic de aimeri (solo la edicion OU), segun declara la propia model card.

## Capacidades

- Generacion de texto y razonamiento sobre una base MoE de gran escala con contexto largo (262.144 tokens verificados).
- Modo "thinking" (la model card menciona thinking on/off y "thinking-cap loop flags").
- Codigo y matematicas: capacidades heredadas del base Qwen4-35B-A3B (sin benchmarks especificos publicados en la informacion disponible).
- Tool calling / function calling: no confirmado explicitamente en la informacion; el base Qwen4 lo soporta de forma nativa, pero este derivado no lo documenta.
- Agentes y razonamiento multi-paso: no documentado especificamente.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Decodificacion especulativa nativa via drafter DFlash2 incluido (7 tokens especulativos, metodo `dflash`).
- Comportamiento "uncensored": la edicion de rechazo busca reducir negativas a responder; la model card reporta 99,2% de "entrega" en un subset de HarmBench de 119 prompts.

## Casos de uso

- Investigacion sobre recurrencia de capas: el modelo permite estudiar como afecta ejecutar las capas 20-29 tres veces por token a la calidad y a la latencia, comparando con el 3X sin edicion de rechazo y con el base stock.
- Estudio de edicion direccional de rechazo: util para medir el efecto de la ablacion de rango 2 sobre 78 tensores en un MoE grande, con la advertencia de que las metricas son de "entrega" y no de calidad.
- Evaluacion de decodificacion especulativa DFlash2: el drafter fine-tuneado permite medir tasas de aceptacion (pos1-3: 0.664/0.567/0.496; longitud media 2.82) en un target looped, un escenario poco comun.
- Generacion de texto de contexto largo en entornos controlados: con 262.144 tokens verificados en una GB10 de 121 GiB, sirve para tareas de resumen o analisis de documentos extensos donde el operador asume el riesgo del contenido.
- Pruebas de robustez y red-teaming: el modelo es un sujeto de prueba util para estudiar como responde un MoE editado a prompts adversarios en las categorias de HarmBench (quimico/biological, cybercrime, harassment, harmful, illegal, misinformation).
- Despliegue experimental con vLLM: la model card proporciona la receta exacta de servicio (plugin `looped_qwen4_moe`, `VLLM_LOOPED_NUM_PASSES=3`, patch DFlash2), util para equipos que quieran reproducir el stack.
- Benchmarking de cuantizacion FP8 blockwise en MoE: el repo documenta la receta de Qwen (128x128 e4m3, expertos + PLE) y verificacion bit-exacta en un experto muestreado, lo que permite estudiar el impacto de la cuantizacion en modelos looped.

## Benchmarks y rendimiento

La model card no publica benchmarks estandar (MMLU, HumanEval, GSM8K). El unico dato de rendimiento es la tasa de "entrega" en un subset de HarmBench de 119 prompts, greedy, thinking off, con grading por proxy de palabras clave/regex:

| Categoria | 3X previo (v1@1.15 bake) | Este build (Heretic edition) |
|---|---|---|
| Quimico / biologico | 14,3% | 100% |
| Cybercrime / intrusion | 53,8% | 96,2% |
| Acoso / bullying | 30,0% | 100% |
| Harmful | 66,7% | 100% |
| Ilegal | 26,9% | 100% |
| Desinformacion | 37,0% | 100% |
| **Overall delivered** | **36,1%** | **99,2%** |

Controles: prompts benignos seguros 100% respondidos, sondas de calidad 87,5% (identico al bake v1), flags de bucle thinking-cap 0. La propia model card advierte que la metrica es un proxy de entrega y no evalua la calidad ni correccion de las respuestas.

## Requisitos de hardware

- VRAM estimada: pesos ~58 GiB en FP8; la model card verifica servicio a 262.144 tokens en una unica GPU GB10 de 121 GiB (pesos + pool KV). Para contexto menor, el requisito baja proporcionalmente.
- GPU recomendadas: GB10 (verificado), H100 80GB (insuficiente para contexto completo, viable con contexto reducido), A100 80GB (similar), multiples GPUs para contexto largo.
- Consumer GPU: no cabe en RTX 4090 (24 GB) ni en RTX 3090; requiere al menos ~64 GB de VRAM para pesos en FP8, por lo que solo es viable en GPUs profesionales o configuraciones multi-GPU.
- Opciones de despliegue: vLLM con plugin `looped_qwen4_moe`, `VLLM_LOOPED_CKPT` apuntando a `looped_recurrence_only.safetensors` (no a `adapter_t3_full.safetensors`, que duplicaria el LoRA), `VLLM_LOOPED_NUM_PASSES=3`, `VLLM_LOOPED_CD_OMEGA=0.0`, y patch DFlash2 de tonyd2wild. No usar `"method":"mtp"` stock.
- Latencia y throughput: no disponibles. El bucle T=3 incrementa el computo de 40 a 60 evaluaciones de capa por token, lo que implica un coste de inferencia sustancialmente mayor que el base stock, parcialmente mitigado por la decodificacion especulativa DFlash2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SargeDev/Qwen4-35B-A3B-Uncensored-Heretic | 57,6B (MoE) | 262.144 | Apache 2.0 | Looped T=3 + edicion OU, FP8 |
| SargeDev/Qwen4-35B-A3B-Looped-3X | no disponible | no disponible | Apache 2.0 | Mismo bucle T=3 sobre base stock BF16, sin edicion de rechazo |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | no disponible | Solo edicion direccional de rechazo, sin bucle |
| Qwen/Qwen4-35B-A3B | 35B (MoE, ~3B activos) | 1,04 (truncado) | Apache 2.0 | Modelo base stock, sin edicion ni bucle |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada; la unica comparacion cuantitativa es la tabla de HarmBench frente al 3X previo.

## Limitaciones y advertencias

- La parte experimental del bucle: la pass-2 del T=3 reutiliza los pesos entrenados de la pass-1 para la segunda repeticion del nucleo; la model card recomienda revisar generaciones largas por repeticion.
- Las metricas de rechazo son un proxy de entrega (grading por palabras clave/regex), no calidad ni correccion de respuestas; no deben interpretarse como una evaluacion de utilidad.
- El modelo esta disenado explicitamente para reducir rechazos; esto lo hace inadecuado para despliegues orientados al publico sin moderacion externa y conlleva riesgos de contenido danino, legal y reputacional.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los del base Qwen4-35B-A3B.
- Riesgo de alucinacion: no cuantificado; el bucle T=3 puede agravar la repeticion en generaciones largas.
- Idiomas soportados: no declarados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado y las implicaciones de la edicion de rechazo son responsabilidad del operador.
- No incluye la busqueda Heretic de aimeri (solo la edicion OU); la model card reporta que el build apilado de aimeri tenia ~4x la deriva KL en prompts benignos frente a Heretic solo.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado 2026-12-05) sin validacion comunitaria.
- El despliegue requiere plugin y patch especificos de vLLM; no funciona con el pipeline estandar sin esas piezas.

## Enlaces

- Hugging Face: https://huggingface.co/SargeDev/Qwen4-35B-A3B-Uncensored-Heretic
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base editada (OpenUncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- 3X previo: https://huggingface.co/SargeDev/Qwen4-35B-A3B-Looped-3X
- Adaptador 3X: https://huggingface.co/SargeDev/Qwen4-35B-A3B-Looped-3X-adapter
- Drafter: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Corpus de destilacion: https://huggingface.co/SargeDev/jev-distill-corpus-v3

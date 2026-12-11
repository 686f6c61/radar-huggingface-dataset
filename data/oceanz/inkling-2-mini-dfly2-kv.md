# OceanZ/Inkling-2-Mini-DFly2-KV

## Resumen

Inkling-2-Mini-DFly2-KV es un modelo borrador (draft model) para decodificacion especulativa, no un modelo generativo autonomo. Lo publica el usuario OceanZ en Hugging Face como un fine-tune de `shisuiki/Inkling-2-Mini-DFly2`, que a su vez deriva de `thinkingmachines/Inkling-2-Mini`. Su funcion es proponer bloques de tokens candidatos que el modelo objetivo (Inkling-2-Mini) verifica en paralelo, acelerando la inferencia sin alterar la distribucion de salida del modelo grande.

Tecnicamente es un borrador de difusion por bloques (block diffusion) con `block_size = 8`, tres capas y 320.368.336 parametros en BF16 (640.744.240 bytes). No tiene tablas de embedding ni de LM-head propias: reutiliza las del modelo objetivo y toma las claves y valores (KV) de las capas 20, 23 y 22 del mismo, lo que se conoce como KV sharing o KV tapping y reduce drasticamente el coste del borrador.

La relevancia de esta publicacion es metodologica: documenta una receta de cooldown con divergencia KL forward y simetrica, y un merge tipo model soup en BF16 con pesos `0.26 * base + 0.44 * fwd + 0.30 * sym`, evaluado sobre 64 secuencias no vistas. El resultado es una mejora marginal pero verificable de la tasa de aceptacion de bloques (`tau@1.0` de 3,5395 a 3,5507) manteniendo la divergencia KL practicamente igual, con el 86,70 % de los elementos BF16 a menos de 1 ULP del modelo padre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de difusion por bloques (block diffusion), 3 capas, sin embedding ni LM-head propios, con KV tapping del modelo objetivo |
| Parametros totales | 320.368.336 (BF16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | `max_model_len = 8192` en entrenamiento |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 640.744.240 B) |

## Arquitectura y entrenamiento

El modelo es un borrador de difusion por bloques de tres capas (`I2MDFly2DraftModel`) con `block_size = 8`. En lugar de generar tokens de uno en uno, propone un bloque de 8 tokens candidatos que el modelo objetivo valida de forma paralela; la decodificacion especulativa acepta el prefijo correcto y descarta el resto. El borrador no dispone de embedding ni de LM-head propios: comparte las del modelo objetivo y extrae claves y valores de las capas 20, 23 y 22 de Inkling-2-Mini (KV tapping), lo que explica su tamano reducido y su bajo coste de memoria.

El entrenamiento parte del drafter `shisuiki/Inkling-2-Mini-DFly2` (paso 956, 2.004.877.312 tokens vistos) y aplica un cooldown sobre el dataset `hedgedhog/Inkling-2-Mini-OnPolicy-500M` con `max_model_len = 8192`, `grad_accum = 16`, `anchors_per_seq = 128`, `peak_lr = 1.2e-5`, `min_lr = 3e-7`, `weight_decay = 0.0` y `grad_clip = 0.5`. Se generan dos ramas: una con KL forward (41 pasos) y otra con KL simetrica (44 pasos). Ambas se fusionan con el modelo base en BF16 mediante un soup ponderado `0.26 * base + 0.44 * fwd + 0.30 * sym` (`sum_delta = 0.74`), seleccionado entre 13 combinaciones evaluadas sobre un conjunto estrictamente reservado.

## Capacidades

- Generacion de tokens candidatos por bloques de 8 para decodificacion especulativa sobre Inkling-2-Mini.
- Reutilizacion de KV del modelo objetivo (capas 20, 23 y 22), lo que evita mantener una cache KV propia.
- Sin embedding ni LM-head propios: depende del tokenizer y de la cabeza del modelo objetivo.
- No es un modelo conversacional autonomo: no genera texto final por si mismo.
- No soporta tool calling, function calling ni razonamiento multi-paso de forma nativa.
- No dispone de modo thinking, vision ni audio.
- Capacidades multilingues: no documentadas (heredadas del modelo objetivo, sin evaluacion especifica).

## Casos de uso

- Aceleracion de inferencia de Inkling-2-Mini en produccion: el borrador propone bloques de 8 tokens que el modelo objetivo verifica en paralelo, reduciendo el numero de pasos de decodificacion secuencial. La mejora de `tau@1.0` de 3,5395 a 3,5507 implica un ligero aumento de tokens aceptados por paso.
- Despliegue en servidores con vLLM: la model card cita `embed_mode = vllm_embed_input_ids`, lo que indica integracion con el hook de embeddings de vLLM para compartir la tabla del modelo objetivo.
- Reduccion de coste en GPUs con poca VRAM libre: al no tener embedding ni LM-head y reutilizar KV del objetivo, el borrador anade solo 320 M de parametros BF16 (unos 0,64 GB) al presupuesto de memoria.
- Serving de baja latencia en batch pequeno: la decodificacion especulativa es mas rentable cuando la GPU esta infrautilizada por el modelo grande; este borrador encaja en ese regimen.
- Investigacion sobre difusion por bloques: el repositorio incluye `soup64_summary.json` con el barrido completo de 13 combinaciones, util como referencia reproducible para estudiar merges de borradores.
- Experimentacion con cooldown KL forward vs simetrica: las dos ramas publicadas y sus metricas permiten analizar el compromiso entre divergencia KL y tasa de aceptacion.
- Fine-tuning posterior de borradores: al estar bajo Apache 2.0 y ser un fine-tune de un drafter publico, sirve como punto de partida para ajustar borradores a otros modelos objetivo de la familia Inkling-2.

## Benchmarks y rendimiento

Evaluacion offline teacher-forced sobre 64 secuencias no vistas (`train-00007-of-00008.parquet`), 1.536 bloques y 512 inicios de cadena. La metrica `tau` es el numero medio de tokens aceptados por paso; `kl` es la divergencia respecto al modelo objetivo; `acc` es la precision por token.

| Metrica | Base (`shisuiki/Inkling-2-Mini-DFly2`) | `mix_44_30` (publicado) | Delta |
|---|---:|---:|---:|
| `kl` (menor es mejor) | 1,21916 | 1,21784 | -0,00132 |
| `tau@1.0` (mayor es mejor) | 3,5395 | 3,5507 | +0,0112 |
| `tau@1.0` corto | 3,9333 | 3,9465 | +0,0128 |
| `tau@1.0` largo | 3,3605 | 3,3708 | +0,0103 |
| `tau@0.6` | 3,6793 | 3,6866 | +0,0073 |
| `chain_t0` | 3,8203 | 3,8340 | +0,0137 |
| `acc` | 0,62333 | 0,62305 | -0,00028 |

Barrido completo de las 13 combinaciones evaluadas:

| Candidato | `a_fwd` | `b_sym` | `le1` (≤1 ULP) | `kl` | `tau@1.0` | `tau@0.6` | `acc` | `chain_t0` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `base` | 0,00 | 0,00 | 1,0000 | 1,21916 | 3,5395 | 3,6793 | 0,62333 | 3,8203 |
| `fwd_0.74` | 0,74 | 0,00 | 0,8521 | 1,20044 | 3,4370 | 3,6494 | 0,62286 | 3,8359 |
| `fwd_1.00` | 1,00 | 0,00 | 0,7622 | 1,20141 | 3,4104 | 3,6388 | 0,62202 | 3,8086 |
| `sym_0.74` | 0,00 | 0,74 | 0,8433 | 1,31508 | 3,6228 | 3,6969 | 0,62407 | 3,7891 |
| `sym_1.00` | 0,00 | 1,00 | 0,7485 | 1,34744 | 3,6269 | 3,6948 | 0,62193 | 3,7832 |
| `mix_50_24` | 0,50 | 0,24 | 0,8626 | 1,20919 | 3,5235 | 3,6788 | 0,62398 | 3,8125 |
| `mix_44_30` | 0,44 | 0,30 | 0,8670 | 1,21784 | 3,5507 | 3,6866 | 0,62305 | 3,8340 |
| `mix_37_37` | 0,37 | 0,37 | 0,8779 | 1,22150 | 3,5579 | 3,6879 | 0,62360 | 3,8340 |
| `mix_30_44` | 0,30 | 0,44 | 0,8641 | 1,22689 | 3,5678 | 3,6904 | 0,62398 | 3,8340 |
| `mix_24_50` | 0,24 | 0,50 | 0,8569 | 1,25090 | 3,5932 | 3,6962 | 0,62305 | 3,8145 |
| `mix_60_40` | 0,60 | 0,40 | 0,8164 | 1,21216 | 3,5166 | 3,6751 | 0,62333 | 3,8418 |
| `mix_50_50` | 0,50 | 0,50 | 0,8155 | 1,23848 | 3,5686 | 3,6897 | 0,62305 | 3,8242 |
| `mix_40_60` | 0,40 | 0,60 | 0,8115 | 1,27775 | 3,6026 | 3,6957 | 0,62416 | 3,8164 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte que el rendimiento end-to-end en tokens por segundo depende del hook y del kernel de `DFly2-KV` en el motor de serving y del tamano de batch.

## Requisitos de hardware

- VRAM del borrador: unos 0,64 GB en BF16 (320 M de parametros). Hay que sumar la cache KV compartida del modelo objetivo, que el borrador no replica.
- VRAM total: la del modelo objetivo Inkling-2-Mini mas 0,64 GB. El borrador no anade tabla de embedding ni LM-head significativas.
- GPU recomendadas: cualquier GPU que ya sirva Inkling-2-Mini, incluidas A100 y H100 en entornos de produccion. Al ser un anadido pequeno, no impone requisitos propios de memoria.
- GPU de consumo: tecnicamente cabe en RTX 4090 y similares, pero el limite real es si el modelo objetivo cabe en esa GPU.
- Despliegue: transformers como libreria base; la model card cita vLLM con `embed_mode = vllm_embed_input_ids`. Requiere un hook o kernel de `DFly2-KV` para la decodificacion especulativa. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles como cifras absolutas. La mejora medida es de aceptacion de bloques (`tau@1.0` de 3,5395 a 3,5507), no de tokens por segundo. El autor indica que el tok/s depende de la implementacion del runtime y del batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Estado |
|---|---:|---|---|---|---|
| OceanZ/Inkling-2-Mini-DFly2-KV | 320 M (borrador) | 8192 | Borrador especulativo con KV tapping | Apache 2.0 | Publicado, 0 descargas |
| shisuiki/Inkling-2-Mini-DFly2 | no disponible | 8192 | Borrador especulativo base | no disponible | Publicado (modelo padre) |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | Modelo objetivo generativo | no disponible | Publicado (modelo objetivo) |
| hedgedhog/Inkling-2-Mini-OnPolicy-500M | no aplica | no aplica | Dataset de entrenamiento (500 M tokens) | no disponible | Publicado |

La comparacion con otros borradores especulativos de la literatura (EAGLE, Medusa, Lookahead) no esta disponible en la informacion proporcionada. La ventaja documentada de este modelo frente a su padre es el `pareto_win` en el conjunto de evaluacion reservado: mejora `tau@1.0`, `tau@0.6` y `chain_t0` con una variacion de `kl` de -0,00132 y una perdida de `acc` de 0,00028.

## Limitaciones y advertencias

- No es un modelo generativo autonomo: sin el modelo objetivo Inkling-2-Mini no produce texto util. La model card marca `inference: false`.
- Dependencia fuerte del runtime: requiere un hook o kernel de `DFly2-KV` y del modo `vllm_embed_input_ids`. Sin esa integracion no funciona la decodificacion especulativa.
- Dependencia de las capas 20, 23 y 22 del objetivo: si se cambia la version o el checkpoint de Inkling-2-Mini, el KV tapping deja de ser valido. La model card fija el SHA del objetivo (`fcd43a42...`).
- Mejora marginal: `tau@1.0` sube un 0,32 % relativo y `acc` baja ligeramente. No es una optimizacion de gran impacto.
- Sesgos conocidos: no documentados. Al heredar el comportamiento del modelo objetivo, puede reproducir sus sesgos, pero no hay evaluacion especifica.
- Riesgo de alucinacion: el borrador no genera contenido final; el riesgo recae en el modelo objetivo. La verificacion del objetivo limita que los tokens rechazados lleguen al usuario.
- Idiomas: no disponibles. No hay evaluacion multilingue del borrador.
- Licencia Apache 2.0: permite uso comercial, pero el modelo objetivo y el drafter padre tienen licencias no detalladas en esta informacion; conviene verificarlas antes de produccion.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, creado el 2026-12-10. No hay evidencia de uso en produccion ni de validacion externa.
- Evaluacion limitada: 64 secuencias y 1.536 bloques. El propio autor senala que el tok/s end-to-end no esta medido.

## Enlaces

- Hugging Face: https://huggingface.co/OceanZ/Inkling-2-Mini-DFly2-KV
- Modelo padre (drafter): https://huggingface.co/shisuiki/Inkling-2-Mini-DFly2
- Modelo objetivo: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/hedgedhog/Inkling-2-Mini-OnPolicy-500M
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.

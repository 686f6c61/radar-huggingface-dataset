# Theunixroot/Qwen3-0.6B-Base-GatedDeltaProduct-100-v2

## Resumen

Qwen3-0.6B-Base-GatedDeltaProduct-100-v2 es un modelo de generacion de texto de 655.458.976 parametros publicado por Theunixroot, derivado mediante fine-tuning del checkpoint Qwen/Qwen3-0.6B-Base. Su rasgo diferencial es que sustituye todas las capas de atencion softmax por 28 capas de Gated DeltaProduct (GDP), una atencion lineal de estado recurrente que ofrece un coste subcuadratico en secuencia. Frente a variantes previas del mismo autor (gdn_100, pr_100), el estado recurrente se mantiene constante en 14,0 MiB (FP32) con independencia de la longitud, lo que elimina el crecimiento de la cache KV.

El modelo esta pensado para investigacion y despliegue en entornos de recursos limitados (edge AI), no como sustituto directo de un modelo de proposito general. Con 40 millones de tokens de entrenamiento de destilacion (KL sobre la base + entropia cruzada), mejora la perplejidad held-out de 94,7 a 21,16 y alcanza el mejor resultado de State Tracking entre las variantes convertidas por el autor (0,2917 global; 0,3438 en swaps s4). En una GTX 1050 de 2 GB ejecuta secuencias de 64K tokens con 543,6 MiB de pico y 4,89 tok/s de decodificacion.

La relevancia actual reside en que sirve como banco de pruebas reproducible de arquitecturas lineales puras: confirma que, sin capas softmax, el seguimiento de estado y las tareas de recuperacion tipo Passkey/NIAH quedan acotados por la capacidad del estado recurrente, mientras que la prefill escala hasta 60.537 tok/s en 32K sobre H100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer lineal: 28/28 capas Gated DeltaProduct (GDP), 0 capas softmax |
| Parametros totales | 655.458.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K evaluados en H100; 64K ejecutados en GTX 1050 2 GB (entrenamiento 8K -> 16K) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; estado recurrente en float32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo sustituye por completo la atencion softmax por capas Gated DeltaProduct con `n_h=2`, `allow_neg_eigval=True`, `gdp_beta_scale=1.5` y `1 - beta in (-0.5, 1)`. El incremento de parametros respecto a gdn_100 (+58.949.856, +9,88 %) proviene de proyecciones adicionales `k_proj_2`, `v_proj_2` y `b_proj_2` en las 28 capas. El estado recurrente es fijo a cualquier longitud: tensor `[B, 8, 128, 128]`, 0,50 MiB por capa, 14,0 MiB totales en FP32 (7,0 MiB si se usara BF16). Mantener el estado en FP32 evita la acumulacion de errores de redondeo que en BF16 erosiona margenes estrechos en secuencias largas. La cota teorica de DeltaProduct (arXiv:2502.10297, v5) para problemas de palabras de grupos exige 4 capas, 3 de ellas con `n_h >= 2`, lo que el autor cita como referencia.

El entrenamiento consumio 40.009.728 tokens (1.221 pasos de 32.768 tokens, shards 0-7 de longcrawl64, `seed=0`) con objetivo KL(base) + entropia cruzada, ventana de 8K a 16K desde el paso 977, `lr=3e-4` y `lr_gate=3e-3` en `a_proj`, `A_log` y `dt_bias`. En el paso 1200 las compuertas presentaban `alpha_mean=0.8671`, `beta1_mean=0.5503` (25,43 % > 1,0) y `beta2_mean=0.0488` (0,32 % > 1,0). El coste en H100 (Scaleway, 0,047775 EUR/min) fue de 6,62 EUR con 1,2926 GPU-h de entrenamiento.

## Capacidades

- Generacion de texto autoregresiva en ingles (los idiomas no se detallan en la ficha).
- Inferencia subcuadratica con estado recurrente constante: el coste de memoria no crece con la longitud de secuencia.
- Contexto largo: ventanas de 64K y 128K evaluadas.
- Seguimiento de estado en tareas sinteticas de registros y permutaciones (State Tracking: 0,2917 global, 0,3438 en s4).
- Razonamiento aritmetico basico muy limitado (GSM8K 0 % estricto, 1 % flexible en 100 preguntas).
- No dispone de tool calling, function calling, modo thinking, vision ni audio.
- No integra agentes multi-paso; el objetivo es investigacion de arquitecturas lineales.

## Casos de uso

- Investigacion de atencion lineal: banco de pruebas reproducible para comparar GDP puro frente a GDN, PR y variantes hibridas 3:1 bajo el mismo protocolo de entrenamiento y evaluacion.
- Despliegue en GPUs domesticas antiguas: en una GTX 1050 de 2 GB procesa 64K tokens con 543,6 MiB de pico y 4,89 tok/s de decodificacion, util para validar el comportamiento de la arquitectura en hardware real.
- Experiencias sobre memoria recurrente: analisis de cuantos bits y cuanta dimension de estado (`n_h`, `d_state`) hacen falta para tareas de seguimiento de estado, gracias a la cache fija de 14 MiB.
- Evaluacion de rendimiento de kernels: el autor documenta que `fla-core 0.6.1` llama 476 veces a `chunk_gated_delta_product_fwd_kernel_h_blockdim64` en 32K + 16 pasos de decode, por lo que este checkpoint sirve para perfilar kernels `fused_recurrent` en `T=1`.
- Prototipado de modelos de contexto largo en dispositivos embebidos donde no caben caches KV de cientos de MiB.
- Docencia sobre arquitecturas recurrentes y sus limites de capacidad frente a la atencion cuadratica.

## Benchmarks y rendimiento

| Metrica | gdp_100_v2 | gdn_100 | gdn_hybrid_3_1 | gdp_hybrid_3to1_v2 | base (Qwen3-0.6B) |
| --- | ---: | ---: | ---: | ---: | ---: |
| PPL held-out init -> final | 94,7 -> 21,16 | 108,1 -> 24,08 | 88,6 -> 12,77 | 76,4 -> 12,47 | no disponible |
| PPL eval 1K / 8K / 16K / 32K | 32,42 / 27,08 / 27,46 / 29,60 | 34,67 / 29,35 / 30,13 / 32,50 | 27,05 / 19,83 / 18,84 / 19,78 | 26,36 / 19,34 / 18,32 / 19,24 | 16,95 / 12,01 / 11,15 / 11,40 |
| Passkey mean / 32K | 1,7 % / 0,0 % | 1,7 % / 6,7 % | 93,3 % / 73,3 % | 86,7 % / 53,3 % | 100 % / 100 % |
| NIAH mean / 32K | 0,0 % / 0,0 % | 0,0 % / 0,0 % | 90,0 % / 66,7 % | 93,3 % / 73,3 % | 100 % / 100 % |
| HellaSwag (acc_norm) | 33,9 % | 33,2 % | 34,7 % | 35,3 % | 53,7 % |
| ARC-Easy (acc) | 47,9 % | 48,1 % | 47,7 % | 48,4 % | 65,5 % |
| PIQA (acc_norm) | 61,0 % | 61,2 % | 61,1 % | 61,2 % | 69,9 % |
| GSM8K 100 (strict / flex) | 0 % / 1 % | 0 % / 3 % | 0 % / 0 % | 0 % / 3 % | 52 % / 52 % |
| State Tracking overall (N=192) | 0,2917 | 0,1979 | 0,2552 | 0,2396 | 0,2969 |
| ST s3 / s4 / reg (N=64 c/u) | 0,2812 / 0,3438 / 0,2500 | 0,2188 / 0,2031 / 0,1719 | 0,2656 / 0,2656 / 0,2344 | 0,2188 / 0,1875 / 0,3125 | 0,2188 / 0,2656 / 0,4062 |
| H100 decode 32K / 128K (tok/s) | 20,5 / 21,1 | 39,6 / 39,6 | 42,4 / 41,4 | 24,5 / 23,6 | 56,2 / 31,6 |
| H100 prefill 32K / 128K (tok/s) | 60.537 / 60.810 | 79.117 / 78.663 | 66.330 / 35.421 | 53.825 / 30.925 | 41.894 / 13.046 |
| H100 cache 128K (MiB) | 14,0 | 14,0 | 3.595,4 | 3.595,4 | 14.339,5 |
| GTX 1050 2 GB (max L / peak MiB) | 65.536 / 543,6 | 65.536 / 489,3 | 16.384 / 1.003,0 | 16.384 / 1.024,2 | 4.096 / 922,6 |
| GTX 1050 decode max L (tok/s) | 4,89 | 3,15 | 0,84 | 3,93 | 0,83 |

State Tracking (`state_tracking_v1`, `seed=42`, `do_sample=False`, `parse_error_rate=0,000`): gdp_100_v2 obtiene el maximo absoluto en `s4_swaps` (0,3438) y el global de 0,2917 entre los modelos convertidos, por debajo solo del base original (0,2969).

## Requisitos de hardware

- VRAM en FP16/BF16: aproximadamente 1,3 GB de pesos (repo de 1,3 GB) mas 14,0 MiB de estado recurrente en FP32; la cache no crece con el contexto. El pico medido en GTX 1050 2 GB es de 543,6 MiB a 64K con cuantizacion, frente a 922,6 MiB del base a 4K.
- GPU recomendadas: H100/80G para entrenamiento y para medir prefill alto (60,5K tok/s en 32K); A100 o L40S validas para inferencia de gran lote.
- Consumer GPU: cabe con holgura en una GTX 1050 de 2 GB a 64K (4,89 tok/s de decodificacion), por debajo del requisito de las variantes hibridas (16K maximo y 1.024 MiB de pico).
- Despliegue: transformers con `custom_code` y el paquete `fla-core` (version 0.6.1 usada en los benchmarks). vLLM, llama.cpp, Ollama y TGI no estan documentados como soportados.
- Latencia y throughput: en H100, decode de 20,5 tok/s a 32K y 21,1 tok/s a 128K; prefill de 60.537 tok/s a 32K y 60.810 tok/s a 128K. En GTX 1050, prefill de 546,4 tok/s a 64K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL held-out | State Tracking | Licencia | Notas |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| gdp_100_v2 (este) | 655.458.976 | 128K | 21,16 | 0,2917 | Apache 2.0 | 28/28 capas GDP, estado 14,0 MiB |
| gdn_100 | 596.509.120 | 128K | 24,08 | 0,1979 | Apache 2.0 | GDN puro, +40 % decode en H100 |
| gdn_hybrid_3_1 | no disponible | 128K | 12,77 | 0,2552 | Apache 2.0 | Hibrido 3:1 con softmax; NIAH 90 % |
| Qwen3-0.6B-Base | no disponible | no disponible | no disponible | 0,2969 | Apache 2.0 | Modelo base; Passkey/NIAH 100 % |

La comparativa muestra el compromiso: el hibrido gdn_hybrid_3_1 reduce la PPL a 12,77 y recupera 90 % en NIAH, pero su cache a 128K sube a 3.595,4 MiB; el GDP puro sacrifica recuperacion exacta a cambio de estado fijo de 14,0 MiB.

## Limitaciones y advertencias

- Capacidad de estado acotada: Passkey 1,7 % y NIAH 0,0 % de media (0,0 % a 32K), muy lejos del 100 % del modelo base. No es apto para tareas de recuperacion de agujas en contexto largo.
- Razonamiento y conocimiento limitados: GSM8K 0 % estricto, HellaSwag 33,9 %, ARC-Easy 47,9 %, PIQA 61,0 %, todos por debajo del base (52 %, 53,7 %, 65,5 %, 69,9 %).
- Cuello de botella de decodificacion en H100: `fla-core 0.6.1` carece de ruta `fused_recurrent` para `T=1` en `route_a`; la traza `nsys` registra 476 invocaciones de `chunk_gated_delta_product_fwd_kernel_h_blockdim64` y 67,185 ms/tok (14,9 tok/s). La latencia depende de una implementacion de kernel no optimizada.
- Sesgos: no se documentan evaluaciones de sesgo ni de toxicidad; el entrenamiento se hizo sobre longcrawl64, por lo que hereda los sesgos de datos web.
- Alucinacion: con 21,16 de PPL held-out y GSM8K 0 %, el riesgo de respuestas incorrectas es alto en tareas de conocimiento y facticas.
- Idiomas: no se declara el conjunto soportado; el entrenamiento indica corpus en ingles.
- Licencia Apache 2.0: permite uso comercial, pero la implementacion requiere `fla-core` y `custom_code` de transformers, no soportados por los servidores estandar.
- Estado en FP32: si se degrada a BF16 se reduce a 7,0 MiB, pero la ficha advierte de acumulacion de errores de redondeo que erosiona margenes estrechos.
- Cero descargas y cero likes en el Hub en la fecha de creacion: no existe validacion externa del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Theunixroot/Qwen3-0.6B-Base-GatedDeltaProduct-100-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Paper de DeltaProduct: https://arxiv.org/abs/2502.10297
- Repositorio de kernels: no disponible en la informacion proporcionada (se cita `fla-core 0.6.1` sin URL)
- Blog o demo: no disponible

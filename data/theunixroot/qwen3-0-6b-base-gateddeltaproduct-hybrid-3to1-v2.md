# Theunixroot/Qwen3-0.6B-Base-GatedDeltaProduct-Hybrid-3to1-v2

## Resumen

Qwen3-0.6B-Base-GatedDeltaProduct-Hybrid-3to1-v2 es un experimento de investigación publicado por el usuario Theunixroot que transforma el modelo base Qwen/Qwen3-0.6B-Base en una arquitectura híbrida de atención. En concreto, sustituye 21 de las 28 capas del transformer original por capas Gated DeltaProduct (una variante de atención lineal subcuadrática, `n_h=2`, `gdp_beta_scale=1.5`) y mantiene 7 capas de atención softmax completa en las posiciones [3, 7, 11, 15, 19, 23, 27], lo que da una proporción híbrida 3:1.

El objetivo declarado es explorar si un híbrido con estado recurrente acotado puede conservar el rendimiento del base a la vez que reduce el coste de memoria en contextos largos: a 128K la caché total del híbrido se cifra en 3.595,4 MiB (KV BF16 de las 7 capas softmax más estado recurrente FP32 de las 21 capas GDP). La versión v2 corrige problemas detectados en la v1 (saturación de `gdp_beta_scale` a 2.0, deriva de `b_proj` con `lr_gate=3e-3` y estado recurrente en BF16), bajando `gdp_beta_scale` a 1.5, sacando `b_proj_1/2` del grupo de learning rate alto y forzando `cache_state_dtype: float32`.

El modelo tiene 640.606.712 parámetros (un +7,41 % respecto al híbrido GDN de referencia) y se distribuye con licencia Apache 2.0. Es relevante ahora como banco de pruebas reproducible de arquitecturas híbridas lineales/softmax a escala pequeña, con protocolo de entrenamiento, ablaciones y evaluaciones de contexto largo documentadas de forma inusualmente detallada para un modelo de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 21/28 capas Gated DeltaProduct (atención lineal subcuadrática, `n_h=2`, `allow_neg_eigval=True`, `gdp_beta_scale=1.5`) + 7/28 capas de atención softmax completa en [3, 7, 11, 15, 19, 23, 27] |
| Parametros totales | 640.606.712 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; evaluado hasta 32K (PPL, Passkey, NIAH) y caché calculada a 128K |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no publica recetas de cuantización) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`, con `custom_code`; requiere código propio para las capas GDP) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B-Base y reemplaza la mayoría de sus capas de atención por capas Gated DeltaProduct, una atención lineal con estado recurrente matricial de dimensión `[B, 8, 128, 128]` por capa (0,50 MiB/capa en FP32, 10,5 MiB totales para las 21 capas). Las 7 capas softmax restantes actúan como anclas de atención exacta. El autor cita como referencia teórica el artículo arXiv:2502.10297 (DeltaProduct, v5), señalando que para problemas de palabras de grupos no abelianos se requieren 4 capas, 3 de ellas con `n_h ≥ 2`, y no una sola.

El entrenamiento se realizó con un presupuesto de 40.009.728 tokens (1.221 pasos × 32.768 tokens/paso) sobre los shards 0–7 de `longcrawl64`, con `seed=0`, objetivo `KL(base)+CE`, cambio de secuencia de 8K a 16K en el paso 977, `lr=3e-4` general y `lr_gate=3e-3` restringido a `a_proj`, `A_log` y `dt_bias`. Respecto a la v1 se aplicaron tres correcciones: `gdp_beta_scale` de 2.0 a 1.5 (evitando la saturación observada en las capas 5, 17, 18 y 20–26), `b_proj_1/2` fuera del grupo `lr_gate` (de 3e-3 a 3e-4, 172.200 parámetros) y estado recurrente en `torch.float32`, aceptado directamente por `fla-core 0.6.1` (`route_a`, verificado en `check_gdp_kernel.json`). El coste de entrenamiento en una H100-1-80G de Scaleway se cifra en unos 6,42 € (76,07 minutos de GPU, 1,2672 GPU-h).

## Capacidades

- Generación de texto autoregresiva en inglés (el base Qwen3-0.6B-Base es un modelo base, sin ajuste de instrucciones).
- Razonamiento básico y tareas de conocimiento general a escala 0.6B, con resultados modestos (ver benchmarks).
- Evaluación de recuperación de información en contexto largo: Passkey y NIAH hasta 32K.
- Capacidad de procesar secuencias de hasta 16K–32K con caché acotada gracias a las capas GDP.
- Soporte de tool calling / function calling: no disponible (modelo base, sin post-entrenamiento de instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades especiales: no dispone de modo thinking, visión ni audio; es un modelo de investigación de arquitectura.

## Casos de uso

- Investigación en arquitecturas híbridas de atención: sirve como punto de partida reproducible para estudiar el equilibrio entre capas lineales (GDP) y capas softmax, con una configuración 3:1 y métricas de estado recurrente (`alpha_mean`, `beta1`, `beta2`) documentadas.
- Experimentos de contexto largo con memoria acotada: la caché de 3.595,4 MiB a 128K permite comparar costes de memoria frente a un transformer puro en pruebas de Passkey y NIAH a 16K–32K.
- Ablaciones de hiperparámetros de compuertas: el historial v1 → v2 (escala beta, learning rate de `b_proj`, precisión del estado) documenta qué cambia al modificar cada componente y sirve como guía para réplicas.
- Destilación desde el modelo base: el objetivo `KL(base)+CE` con 40M tokens sobre `longcrawl64` es un protocolo replicable para destilar Qwen3-0.6B-Base en arquitecturas alternativas.
- Evaluación de kernels y precisión numérica: el caso de estado FP32 frente a BF16 (donde `d=1.0` acertaba en CPU FP32 y fallaba 0/3 en BF16) es un caso de estudio para validar implementaciones de atención lineal en GPU.
- Docencia y prototipado de modelos pequeños: con 640M parámetros y licencia Apache 2.0, es adecuado para laboratorios que quieran inspeccionar capas GDP sin costes de entrenamiento elevados (unos 6,4 € en H100).

## Benchmarks y rendimiento

Resultados publicados en la model card (comparativa unificada; se muestran las columnas base, GDN híbrido y GDP híbrido v2):

| Metrica | base | gdn_hybrid_3_1 | gdp_hybrid_3to1_v2 |
|---|---:|---:|---:|
| PPL held-out (final) | no disponible | 12,77 | 12,47 |
| PPL eval 1K / 8K / 16K / 32K | 16,95 / 12,01 / 11,15 / 11,40 | 27,05 / 19,83 / 18,84 / 19,78 | 26,36 / 19,34 / 18,32 / 19,24 |
| Passkey mean / 32K | 100,0 % / 100,0 % | 93,3 % / 73,3 % | 86,7 % / 53,3 % |
| NIAH mean / 32K | 100,0 % / 100,0 % | 90,0 % / 66,7 % | 93,3 % / 73,3 % |
| HellaSwag (acc_norm) | 53,7 % | 34,7 % | 35,3 % |
| ARC-Easy (acc) | 65,5 % | 47,7 % | 48,4 % |
| PIQA (acc_norm) | 69,9 % | 61,1 % | 61,2 % |
| GSM8K 100 (strict / flex) | 52 % / 52 % | 0 % / 0 % | 0 % / 3 % |

Notas del autor: en 32K con N=15 por tarea, las diferencias puntuales frente a `gdn_hybrid_3_1` no son estadísticamente significativas (Passkey 8/15 frente a 11/15, p=0,45; NIAH 11/15 frente a 10/15, p=1,0). La mejora v1 → v2 a 32K se reporta como 5/30 → 19/30 (Fisher exact, p=0,00048). El registro de `State Tracking overall (N=192)` aparece truncado en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: el repositorio ocupa 1,3 GB en safetensors (pesos en BF16/FP32, no especificado); en BF16 los pesos rondan 1,28 GB, por lo que cabe holgadamente en GPUs de 4–8 GB.
- Estado recurrente: 10,5 MiB en FP32 para las 21 capas GDP (0,50 MiB/capa); 5,25 MiB en BF16, aunque el autor recomienda FP32.
- Caché a 128K: 3.595,4 MiB totales (3.584,0 MiB de KV BF16 en las 7 capas softmax + 10,5 MiB de estado FP32 + ~0,9 MiB de sobrecarga).
- GPU recomendadas: cualquier GPU consumer con ≥4 GB (RTX 3060, RTX 4060, RTX 4090) es suficiente para el tamaño del modelo; para contextos de 128K se necesita VRAM adicional para la caché KV de las capas softmax.
- Despliegue: `transformers` con `custom_code` (dependencia de `fla-core 0.6.1` para los kernels GDP). No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Coste de entrenamiento de referencia: ~6,42 € en H100-1-80G de Scaleway (1,2672 GPU-h).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Passkey 32K | NIAH 32K | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Qwen3-0.6B-Base (base) | ~596M | no disponible | 100,0 % | 100,0 % | Apache 2.0 | Hugging Face |
| gdn_hybrid_3_1 | 596.394.320 | evaluado a 32K | 73,3 % | 66,7 % | Apache 2.0 | Colección del mismo autor |
| gdp_hybrid_3to1 (v1) | no disponible | evaluado a 32K | 20,0 % | 13,3 % | Apache 2.0 | Colección del mismo autor |
| gdp_hybrid_3to1_v2 (este) | 640.606.712 | evaluado a 32K | 53,3 % | 73,3 % | Apache 2.0 | Hugging Face |

Frente al base, el híbrido pierde capacidad en tareas downstream (HellaSwag 35,3 % frente a 53,7 %; ARC-Easy 48,4 % frente a 65,5 %; GSM8K flex 3 % frente a 52 %) y en recuperación a 32K, pero reduce la caché a 128K a 3.595,4 MiB. Frente a `gdn_hybrid_3_1`, mantiene la misma caché total a 128K y mejora NIAH a 32K (73,3 % frente a 66,7 %) a costa de Passkey (53,3 % frente a 73,3 %), sin diferencias significativas.

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones: no sigue instrucciones ni soporta tool calling de forma fiable.
- Caída fuerte de rendimiento en tareas downstream respecto al base Qwen3-0.6B-Base (HellaSwag −18,4 puntos, ARC-Easy −17,1 puntos, GSM8K −49 puntos en strict).
- Precipicio de contexto largo: Passkey a 32K cae al 53,3 % y NIAH al 73,3 %, muy lejos del 100 % del base.
- Sensibilidad numérica del estado recurrente: en BF16 el autor reporta fallos de recuperación (0/3 en `d=1.0`) que en FP32 sí aciertan; usar FP32 es obligatorio para reproducir los resultados.
- Sesgos conocidos: no disponibles (el autor no documenta análisis de sesgo).
- Riesgo de alucinación: no evaluado; al ser un modelo base de 0.6B, el riesgo en generación abierta es alto.
- Idiomas: no declarados; el entrenamiento usa `longcrawl64`, presumiblemente inglés.
- Licencia Apache 2.0: permite uso comercial, pero el modelo depende de `fla-core` y de código `custom_code`, cuya licencia y estabilidad deben verificarse antes de producción.
- Advertencia de producción: es un artefacto de investigación con 0 descargas y 0 likes; no hay garantía de mantenimiento ni de compatibilidad con versiones futuras de `transformers`.

## Enlaces

- Hugging Face: https://huggingface.co/Theunixroot/Qwen3-0.6B-Base-GatedDeltaProduct-Hybrid-3to1-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Artículo de referencia DeltaProduct: https://arxiv.org/abs/2502.10297

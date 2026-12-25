# superbolt-labs/Muse-Glimmer-1.5-30B-EXL3

## Resumen

Muse-Glimmer-1.5-30B-EXL3 es una cuantizacion EXL3-SC (SuperBolt) del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B` de Meta, publicada por SuperBolt Labs bajo licencia Apache 2.0. El modelo original es un image-text-to-text de 30B de parametros orientado a generacion conversacional con capacidad de vision; esta version lo comprime con cuantizacion de 4 bits (rama `main`, 4.00 bpw) mediante optimizacion calibrada por sensibilidad KL, manteniendo embeddings, `lm_head` y vision tower en 6 bits. El resultado ocupa 12,67 GiB de VRAM en pesos, frente a los 49,38 GiB del BF16 de referencia, lo que permite ejecutarlo en GPU consumer de 16 GiB.

La relevancia practica es la reduccion de requisitos de hardware sin degradacion severa de calidad: la cuantizacion `main` reporta una perplejidad de 1,4990 frente a 1,4879 del BF16, un KLD medio de 0,01058 nats y un 96,42% de coincidencia Top-1, con 83,8 tok/s de decodificacion en una RTX 5090 a 4K de contexto. La familia ofrece cinco ramas de cuantizacion (de 2,50 a 5,00 bpw) que cubren desde 8,28 GiB hasta 15,60 GiB de pesos, permitiendo ajustar el compromiso calidad/memoria segun el despliegue.

El repositorio tiene 44 descargas y 0 likes en el momento de la consulta (actualizado el 24 de diciembre de 2026), un tamano total de 74,1 GB que incluye todas las ramas, y esta pensado para servirse con ExLlamaV3/TabbyAPI, un plugin de vLLM o SGLang con extensión EXL3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 8.038.018.048 (pesos del modelo base en metadatos del Hub; la denominacion comercial indica 30B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la model card reporta pruebas de decodificacion a 4K y 32K) |
| Tipos de cuantizacion | EXL3-SC: 4 bits (rama `main`, 4.00 bpw), mas ramas 5.00, 3.50, 3.00 y 2.50 bpw; embeddings, `lm_head` y vision tower en 6 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria exllamav3, formato EXL3) |

## Arquitectura y entrenamiento

La model card no proporciona la arquitectura interna del modelo base `meta-models/Muse-Glimmer-1.5-30B`, por lo que se limita a clasificarlo por su pipeline tag como image-text-to-text: un modelo multimodal que acepta texto e imagen y genera texto, con uso conversacional. Tampoco se detallan datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO ni innovaciones de atencion).

La informacion tecnica disponible se centra en el proceso de cuantizacion. SuperBolt Labs aplica EXL3-SC, una cuantizacion EXL3 asignada mediante sensibilidad KL por tensor con forma LDLQ (`sc_trace` → `sc_measure --shaped` → `sc_optimize --alpha 2.0`), con embeddings, `lm_head` y vision tower a 6 bits. La verificacion de calidad se hace mediante KLD y coincidencia Top-1 frente a la referencia BF16, y se publica una matriz de rendimiento medido en RTX 5090 para cada anchura de cuantizacion.

## Capacidades

- Generacion de texto conversacional multirrollo (pipeline `image-text-to-text`, tag `conversational`).
- Comprension de imagenes y texto conjunto; el vision tower se conserva en 6 bits para preservar la calidad visual.
- Servible mediante ExLlamaV3/TabbyAPI, vLLM (plugin `yeasah/vllm-exl3-plugin`, NVIDIA sm_80+) y SGLang (`sybil-solutions/trellis-serve`, backend `sglang-exl3`), incluyendo soporte de KV cache en fp8.
- Ajuste fino del compromiso calidad/memoria mediante seleccion de rama (`5.00bpw` a `2.50bpw`).
- No se documentan tool calling, function calling, modo agente, capacidades matematicas o de codigo especificas en la informacion disponible.

## Casos de uso

- Despliegue multimodal en GPU consumer de 16 GiB: la rama `main` (12,67 GiB de pesos) permite servir inferencia image-text-to-text en tarjetas como RTX 4090/5090 con KV cache en fp8, algo inviable con el BF16 de 49,38 GiB.
- Atencion al cliente con imagenes adjuntas: el modelo acepta entradas de imagen y texto; puede gestionar conversaciones con capturas de producto o tickets, aunque la longitud de contexto del modelo base no esta documentada.
- Servicios de vision por lotes con presupuesto de memoria: la rama `3.00bpw` (9,74 GiB) o `2.50bpw` (8,28 GiB) permite ejecutar varias instancias en una misma GPU de 24 GiB con perdida controlada (Top-1 93,61% y 90,59% respectivamente).
- Prototipado rapido en portatiles o GPUs de 12 GiB: las ramas `2.50bpw` y `3.00bpw` estan marcadas para GPU minima de 12 GiB, lo que facilita desarrollo local sin hardware de datacenter.
- Investigacion sobre cuantizacion: la matriz publicada de KLD, Top-1% y throughput a 4K/32K permite estudiar el trade-off calidad/memoria de EXL3-SC frente a BF16 de forma reproducible.
- Servido de alta concurrencia con vLLM o SGLang: ambos backends tienen integracion EXL3 documentada, con KV cache fp8 y soporte de NVIDIA sm_80+, adecuado para APIs internas de inferencia multimodal.

## Benchmarks y rendimiento

La model card publica metricas de calidad frente a la referencia BF16 (49,38 GiB de VRAM, PPL 1,4879, ruido KLD 0,00021 / Top-1 99,57%) y throughput de decodificacion medido en RTX 5090:

| Rama | VRAM en pesos | PPL | KLD medio (nats) | Top-1% | RTX 5090 4K / 32K | GPU minima |
|---|---:|---:|---:|---:|---:|---|
| `5.00bpw` | 15,60 GiB | 1,4931 | 0,00359 | 97,75% | 73,7 / 72,6 tok/s | 24–32 GiB |
| `main` (4.00bpw_sc) | 12,67 GiB | 1,4990 | 0,01058 | 96,42% | 83,8 / 81,0 tok/s | 16 GiB |
| `3.50bpw` | 11,20 GiB | 1,5120 | 0,01925 | 95,22% | 85,2 / 83,0 tok/s | 16 GiB |
| `3.00bpw` | 9,74 GiB | 1,5395 | 0,03630 | 93,61% | 93,3 / 91,4 tok/s | 12 GiB |
| `2.50bpw` | 8,28 GiB | 1,6046 | 0,07559 | 90,59% | 97,1 / 93,0 tok/s | 12 GiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM de pesos por rama: de 8,28 GiB (`2.50bpw`) a 15,60 GiB (`5.00bpw`); la rama por defecto `main` necesita 12,67 GiB.
- GPU minima indicada por el autor: 16 GiB para `4.00bpw_sc` y `3.50bpw`; 12 GiB para `3.00bpw` y `2.50bpw`; 24–32 GiB para `5.00bpw`.
- Cabe en GPU consumer: si, desde GPU de 12 GiB (`2.50bpw`/`3.00bpw`) y de 16 GiB (`main`/`3.50bpw`); la cuantizacion BF16 de referencia (49,38 GiB) no es viable en consumer.
- Backends de despliegue: ExLlamaV3/TabbyAPI (nativo), vLLM con `yeasah/vllm-exl3-plugin` (NVIDIA sm_80+), SGLang con `sglang-exl3` (`sybil-solutions/trellis-serve`) y KV cache en fp8/fp8_e4m3.
- Throughput medido en RTX 5090: 73,7–97,1 tok/s a 4K y 72,6–93,0 tok/s a 32K segun rama; la rama `main` rinde 83,8 tok/s a 4K y 81,0 tok/s a 32K.
- Latencia estimada: no disponible para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-EXL3 (4.00bpw, `main`) | 8.038.018.048 (pesos) | No disponible | KLD 0,01058, Top-1 96,42%, PPL 1,4990 | Apache 2.0 | Hugging Face, EXL3 |
| Muse-Glimmer-1.5-30B-EXL3 (5.00bpw) | 8.038.018.048 (pesos) | No disponible | KLD 0,00359, Top-1 97,75%, PPL 1,4931 | Apache 2.0 | Hugging Face, EXL3 |
| `meta-models/Muse-Glimmer-1.5-30B` (BF16) | No disponible | No disponible | PPL 1,4879 (referencia) | Apache 2.0 | Hugging Face |

No se dispone en la informacion proporcionada de otros modelos comparables de la misma categoria; las tres filas anteriores corresponden al mismo modelo base en distintas cuantizaciones.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, idiomas soportados ni comportamiento ante contextos largos mas alla de pruebas de throughput a 32K.
- Riesgo de alucinacion: no se reportan tasas de alucinacion; al tratarse de una cuantizacion de 4 bits (o inferiores) la divergencia frente a BF16 crece con la compresion (KLD 0,01058 en `main`, 0,07559 en `2.50bpw`).
- Discrepancia de nombre y metadatos: la denominacion comercial indica 30B, pero los metadatos del Hub registran 8.038.018.048 parametros de pesos; conviene verificar el tamano real del modelo base antes de planificar hardware.
- La cuantizacion `5.00bpw` no cabe en GPU de 16 GiB y requiere 24–32 GiB.
- El repositorio es una cuantizacion de terceros (`superbolt-labs`), no publicada por el autor original; los datos de calidad proceden del propio cuantizador.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; la model card acredita a Meta y a ExLlamaV3.
- El modelo base y la cuantizacion tienen bajo trafico en el Hub (44 descargas, 0 likes), por lo que la validacion comunitaria es escasa.
- Compatibilidad limitada a backends EXL3 (ExLlamaV3, plugins de vLLM y SGLang); no se documenta soporte para llama.cpp, Ollama o TGI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superbolt-labs/Muse-Glimmer-1.5-30B-EXL3
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion de la familia: https://huggingface.co/collections/superbolt-labs/muse-glimmer-15-30b-6b26c85c95e8b631cc36c6eb
- Recetas de despliegue: https://github.com/superbolt-labs/recipes/tree/main/models/meta/muse-glimmer-1.5-30b
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- SuperBolt Labs en Hugging Face: https://huggingface.co/superbolt-labs

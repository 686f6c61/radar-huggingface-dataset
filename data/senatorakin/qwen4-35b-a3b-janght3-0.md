# Senatorakin/Qwen4-35B-A3B-JANGHT3.0

## Resumen

Qwen4-35B-A3B-JANGHT3.0 es una cuantizacion mixta de tipo JANGHT del modelo Qwen4-35B-A3B, desarrollada por el usuario Senatorakin para su ejecucion en Apple Silicon mediante el runtime Osaurus. El modelo base es un Mixture-of-Experts (MoE) hibrido Gated DeltaNet + QSA con capacidad de vision y lenguaje, 40 capas, 256 expertos enrutados con top-8 mas un experto compartido, y una tabla n-gram PLE/Engram de 20.500 millones de parametros residente en SSD. Esta version cuantizada reduce el peso del modelo a 2,961 bits por peso (bpw) en el conjunto del modelo, manteniendo la torre de vision intacta en BF16 bit-exacta.

La propuesta principal de esta ficha es permitir ejecutar un modelo multimodal de gran contexto (1 millon de tokens) en equipos Apple Silicon de 16 GB o 24 GB de RAM unificada, gracias a una estrategia de offload selectivo: el nucleo del modelo y la vision ocupan 12,72 GiB en RAM unificada, mientras que la tabla Engram/PLE (11,92 GiB) permanece en SSD y se lee bajo demanda mediante `pread`. El bundle completo en disco es de 25,64 GiB.

La relevancia actual radica en que demuestra una via practica para llevar modelos MoE multimodales de escala media a hardware de consumo con memoria unificada, manteniendo un 87,56% de acuerdo top-1 y una divergencia KL mediana de 0,02337 frente al modelo BF16 original en 90.600 posiciones de validacion. Incluye ademas decodificacion especulativa nativa (MTP con cabeza de propuesta calibrada a 4 bits) y un drafter DFlash2 empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido Gated DeltaNet + QSA block-sparse, con torre de vision; transformer multimodal |
| Parametros totales | 26.863.948.691 (segun safetensors); el modelo base declara 35B nominales |
| Parametros activos | 256 expertos enrutados top-8 + experto compartido (numero exacto de activos no disponible) |
| Longitud de contexto | 1.000.000 tokens (contexto nativo de 1M) |
| Tipos de cuantizacion | JANGHT mixto: 2,961 bpw global, 2,209 bpw expertos enrutados, tronco no-experto a 8 bits (group_size=64) via GPTQ Hessiano completo, tabla PLE en q4/g32, vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx), shards alineados a 4 KiB, con subdirectorios `dflash2/` y `mtp_draft/` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture-of-Experts hibrido que combina capas Gated DeltaNet con atencion QSA block-sparse en 40 capas. Incorpora 256 expertos enrutados con activacion top-8 mas un experto compartido, y una tabla n-gram PLE/Engram de 20.500 millones de parametros que actua como memoria asociativa. La torre de vision (`visual.*`) procesa entradas image-text-to-text. El modelo soporta de forma nativa Multi-Token Prediction (MTP) con una cabeza de propuesta calibrada a 4 bits, y decodificacion especulativa mediante el drafter RadixArk DFlash2 (`block_size=8`, `target_layer_ids=[19,23,27,31,35]`).

Esta version cuantizada aplica una mezcla de Hadamard-128 trellis y codebook odd-cubic Hadamard-32 para los expertos. El tronco no-experto (proyecciones de atencion/GDN/QSA, expertos compartidos, proyecciones PLE, `embed_tokens` y `lm_head`) se cuantiza a 8 bits con GPTQ Hessiano completo; los routers, `in_proj_a`/`in_proj_b`, convoluciones cortas, `A_log`, `dt_bias`, RMSNorms y todos los pesos de vision permanecen en BF16/FP32 sin tocar. La tabla Engram/PLE se aisla en shards `q4/g32` alineados a 4 KiB y se transmite desde SSD bajo demanda. No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo variable: modos `off`, `low`, `high` y `xhigh`, mas `preserve_thinking`.
- Capacidad multimodal image-text-to-text con torre de vision BF16 bit-exacta (333/333 tensores verificados).
- Generacion de codigo y tareas de ciberseguridad (dominios evaluados en la validacion).
- Tool calling / function calling con `tool_parser="qwen"` y XML.
- Razonamiento agentico multi-paso (dominio `agentic` evaluado).
- Contexto largo nativo de 1M tokens con atencion QSA block-sparse.
- Decodificacion especulativa nativa via MTP (aceptacion depth-1 del 71,28% con cabeza q8) y drafter DFlash2 empaquetado.
- Parser de razonamiento `reasoning_parser="qwen3"`.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codigo en local sobre Mac: el modelo puede generar y revisar codigo en un equipo Apple Silicon de 16-24 GB, aprovechando el contexto de 1M tokens para cargar repositorios completos y el tool calling para invocar linters o tests.
- Analisis de documentos largos con imagenes: gracias al contexto de 1M tokens y a la torre de vision, se pueden procesar informes extensos con figuras y tablas en una sola pasada sin truncar.
- Agentes autonomos multi-paso: el modo agentico y el soporte de tool calling con parser `qwen` permiten construir bucles de razonamiento y ejecucion de herramientas en local, con esfuerzo de razonamiento ajustable segun la tarea.
- Atencion al cliente con contexto largo: la ventana de 1M tokens permite mantener historiales de conversacion muy extensos y adjuntar capturas o documentos, manteniendo el modelo en RAM unificada.
- Prototipado de investigacion en Apple Silicon: la fidelidad medida (87,56% top-1, KL mediana 0,02337) permite experimentar con un MoE multimodal sin acceso a GPUs de datacenter.
- Generacion asistida con decodificacion especulativa: el MTP nativo y el drafter DFlash2 reducen la latencia en tareas de generacion larga, util para resumen o redaccion interactiva.
- Analisis de ciberseguridad: el dominio `cyber` esta cubierto en la validacion, por lo que puede emplearse para revision de configuraciones y analisis de trazas en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de fidelidad frente al modelo BF16 original:

| Metrica | Valor |
|---|---|
| Acuerdo top-1 global | 87,56% |
| KL mediana global | 0,02337 |
| KL media global | 0,18443 |
| Delta NLL medio | +0,08913 |
| Posiciones evaluadas | 90.600 (112 secuencias disjuntas) |

| Dominio | Posiciones | KL mediana | Top-1 |
|---|---:|---:|---:|
| agentic | 6.587 | 0,01591 | 90,57% |
| coding | 35.853 | 0,02807 | 88,12% |
| cyber | 11.757 | 0,04179 | 85,42% |
| longctx | 15.216 | 0,06563 | 81,53% |
| reasoning | 20.855 | 0,00131 | 91,24% |
| vision | 332 | 0,01628 | 87,35% |

## Requisitos de hardware

- RAM unificada estimada: 12,72 GiB para el nucleo y la vision (13,46 GiB con el drafter DFlash2 activado), mas KV cache.
- La tabla Engram/PLE (11,92 GiB) permanece en SSD y no se carga en RAM; se lee bajo demanda via `pread`.
- Espacio en disco / descarga total: 25,64 GiB.
- Hardware objetivo: Apple Silicon con 16 GB o 24 GB+ de RAM unificada (recomendado por el autor).
- No esta pensado para GPUs NVIDIA/AMD: la libreria es MLX y el runtime es Osaurus v1.0.17 o superior.
- Despliegue: exclusivamente mediante Osaurus (runtime propietario del ecosistema); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-JANGHT3.0 | 26,86B (safetensors) | 1M | apache-2.0 | MLX / Osaurus, Apple Silicon | Cuantizacion JANGHT, offload PLE a SSD |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales | 1M | apache-2.0 | Hugging Face, BF16 | Modelo original de referencia |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de comparacion en la informacion |

## Limitaciones y advertencias

- Cuantizacion agresiva: 2,961 bpw global y 2,209 bpw en expertos implican perdida de fidelidad (87,56% top-1, no equivalence exacta con BF16). El dominio `longctx` es el mas degradado (81,53% top-1, KL mediana 0,06563).
- Dependencia de SSD: la tabla Engram/PLE se lee bajo demanda; un SSD lento o con poca velocidad de lectura puede degradar la latencia de forma notable.
- Dependencia de runtime: requiere Osaurus v1.0.17 o superior y MLX; no es portable a otros motores de inferencia sin conversion.
- Repositorio sin descargas ni likes en el momento de la consulta; autor individual, no organizacion oficial de Qwen.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen4-35B-A3B y del drafter RadixArk DFlash2 empaquetado.
- El modelo declara 35B nominales pero los safetensors suman 26,86B; la discrepancia se explica por la tabla PLE de 20,5B parametros y el conteo nominal del modelo base, pero conviene tenerlo en cuenta al planificar memoria.

## Enlaces

- Hugging Face: https://huggingface.co/Senatorakin/Qwen4-35B-A3B-JANGHT3.0
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Osaurus: https://osaurus.ai
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2

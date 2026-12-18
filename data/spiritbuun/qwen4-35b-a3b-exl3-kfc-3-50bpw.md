# spiritbuun/Qwen4-35B-A3B-EXL3-KFC-3.50bpw

## Resumen
Qwen4-35B-A3B-EXL3-KFC-3.50bpw es una cuantizacion EXL3 de alta fidelidad del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario spiritbuun. El checkpoint aplica la tecnica EXL3-KFC (Kronecker-Fisher Calibrated EXL3), que combina BlockLDLQ bidireccional con asignacion fraccional de bits por experto (K en {2.0, 2.5, 3.0, 3.5, 4.0, 5.0}), calibracion logit-KL sin coste en disco (`svh`) y una cabeza especulativa MTP destilada on-policy de 254 MiB.

El modelo base es un transformer MoE de Qwen con 35B de parametros totales y 3B activos (segun la nomenclatura A3B), disenado para generacion de texto conversacional. La cuantizacion a 3.50 bits por peso reduce el peso en disco a 18,15 GB y el uso de VRAM en GPU a 14,86 GiB para el decodificador de texto, manteniendo una tabla PLE `ng8` sin perdida de 20,80 GB en RAM del host. Segun el autor, domina la frontera de Pareto frente a cuantizaciones EXL3, EXLR8, REXL3, FITQ y TQ, con una KLD mediana de 0,009935 en la evaluacion held-out `sealed_v3_140`.

Es relevante porque permite ejecutar un modelo MoE de 35B en GPUs de 16 GB de VRAM con perdida de calidad medible y baja, algo que las cuantizaciones GGUF Q4 estandar no logran con el mismo presupuesto de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) |
| Parametros totales | 35B (segun nomenclatura del modelo base) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 con asignacion fraccional por experto (K en {2.0, 2.5, 3.0, 3.5, 4.0, 5.0}), media de 3.50 bpw; `lm_head` en K=8; `embed_tokens` y vision encoder en BF16; PLE en `ng8` sin perdida |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 `mul1` trellis), libreria exllamav3 |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE) de 35B parametros totales y 3B activos, orientado a generacion de texto conversacional. Incluye un encoder de vision (`model.visual`) y una tabla PLE (probablemente positional/learned embedding) `ng8` de 20,80 GB que se mantiene en RAM del host y no consume VRAM. La cuantizacion EXL3-KFC aplica BlockLDLQ bidireccional basado en Kronecker-Fisher, con asignacion de bits fraccional por experto (incluyendo valores medios como 2.5 y 3.5) y calibracion logit-KL sin bytes adicionales en disco.

La innovacion tecnica principal es la cabeza MTP (multi-token prediction) destilada on-policy (`c93e56`) de 254 MiB, que actua como borrador para decodificacion especulativa en motores compatibles como `buun-llama-cpp` o `llamAmpere`. El checkpoint usa tensores EXL3 `mul1` estandar con `K` mixto por experto, lo que exige motores que soporten `MultiLinear` con despacho `K` mixto en `BlockSparseMLP`. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en el modelo base.

## Capacidades
- Generacion de texto conversacional multi-turno.
- Razonamiento y matematiicas (heredadas del modelo base, sin datos especificos de benchmarks en la informacion disponible).
- Generacion de codigo (heredada del modelo base).
- Capacidades de vision mediante el encoder `model.visual` en BF16.
- Decodificacion especulativa mediante cabeza MTP destilada on-policy (254 MiB).
- Soporte de cuantizacion mixta por experto con valores fraccionales (2.5, 3.5 bits).
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso
- Despliegue en GPU de 16 GB: el checkpoint ocupa 14,86 GiB de VRAM para el decodificador de texto, por lo que cabe en GPUs consumer como RTX 4080/4090 o RTX 5080 con cuantizacion EXL3, manteniendo la tabla PLE en RAM del host.
- Servicio conversacional de baja latencia: la cabeza MTP destilada permite decodificacion especulativa en `buun-llama-cpp`, reduciendo la latencia por token en comparacion con decodificacion autoregresiva estandar.
- Evaluacion de cuantizaciones: sirve como referencia para comparar fidelidad de cuantizacion EXL3-KFC frente a GGUF Q4 (UD-Q4_K_M, UD-Q4_K_XL) con 6,3-7,3 GiB menos de VRAM segun el autor.
- Aplicaciones con vision: el encoder `model.visual` en BF16 permite tareas de comprension de imagenes y texto multimodal, aunque sin datos especificos de rendimiento.
- Investigacion en tecnicas de cuantizacion: el checkpoint documenta una metodologia reproducible (Kronecker-Fisher BlockLDLQ, calibracion logit-KL, asignacion fraccional por experto) util para replicar o extender el metodo.
- Inferencia en entornos con RAM de host amplia: la tabla PLE `ng8` de 20,80 GB en RAM del host permite mantener calidad sin coste de VRAM, adecuado para servidores con 32 GB o mas de RAM.
- Prototipado de agentes y pipelines de generacion: integrable via `llama-server` de `buun-llama-cpp` con API compatible con OpenAI en el puerto 8080.

## Benchmarks y rendimiento
Datos de la evaluacion held-out `sealed_v3_140` (140 documentos x 2.048 tokens = 286.580 tokens, 7 dominios) proporcionados por el autor:

| Metrica | EXL3-KFC-3.50bpw | EXLR8-4.00 | FITQ-4.00 (aktor) | TurboDerp-4.17 |
|---|---|---|---|---|
| VRAM GPU (GiB) | 14,86 | 17,46 | 16,54 | 17,50 |
| KLD mediana | 0,009935 | 0,010372 | 0,011141 | 0,011315 |
| KLD media | 0,03819 | no disponible | no disponible | 0,03948 |
| Flips `p>=0.90` | 0,065% | 0,062% | 0,095% | no disponible |

Comparativas adicionales del autor:
- EXL3-KFC-3.50 (14,86 GiB) supera a EXLR8-4.00 (17,46 GiB, -2,60 GiB) en KLD mediana y empata en flips `p>=0.90`.
- EXL3-KFC-3.50 supera a FITQ-4.00 (16,54 GiB, -1,68 GiB) en todas las metricas.
- EXL3-KFC-3.50 supera a TurboDerp-4.17 (17,50 GiB, -2,64 GiB) en KLD mediana y media.
- EXL3-KFC-3.00 (12,72 GiB) iguala a UD-IQ4_XS (18,22 GiB, -5,50 GiB) segun el autor.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: 14,86 GiB para el decodificador de texto (40 capas + `lm_head`); 16,88 GiB incluyendo `embed_tokens` BF16, vision encoder BF16 y cabeza MTP de 254 MiB.
- RAM del host: aproximadamente 21 GiB para la tabla PLE `ng8` (`ngram_embedding.safetensors`).
- Almacenamiento: 18,15 GB de pesos; 38,95 GB incluyendo la tabla PLE.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 5080 (16 GB), A100 (40/80 GB), H100 (80 GB). Cabe en consumer GPU de 16 GB o mas.
- Opciones de despliegue: `buun-llama-cpp` (recomendado, con MTP especulativo), `llamAmpere`, `REXL3`. Stock ExLlamaV3 v1.7.4 soporta Qwen4-35B-A3B, `ng8` PLE, MTP y pesos `mul1` fraccionales, pero requiere despacho `MultiLinear` con `K` mixto en `BlockSparseMLP` para cargar estos checkpoints a velocidad completa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | VRAM GPU (GiB) | KLD mediana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EXL3-KFC-3.50bpw (este) | 35B MoE (3B activos) | 14,86 | 0,009935 | Apache 2.0 | Hugging Face |
| EXLR8-4.00 (kindlingai) | 35B MoE | 17,46 | 0,010372 | no disponible | Hugging Face |
| FITQ-4.00 (aktor) | 35B MoE | 16,54 | 0,011141 | no disponible | Hugging Face |
| TurboDerp-4.17 | 35B MoE | 17,50 | 0,011315 | no disponible | Hugging Face |
| UD-IQ4_XS (Unsloth) | 35B MoE | 18,22 | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias
- Compatibilidad restringida: requiere motores EXL3 que soporten `K` mixto por experto y expertos MoE con bits fraccionales (2.5/3.5). Stock ExLlamaV3 v1.7.4 necesita parche en `BlockSparseMLP` para despacho `MultiLinear` con `K` mixto.
- Dependencia de RAM del host: la tabla PLE `ng8` de 20,80 GB debe residir en RAM del host; entornos con menos de ~21 GiB de RAM libre no podran cargar el modelo correctamente.
- Riesgo de alucinacion: no se han publicado datos especificos de tasas de alucinacion para esta cuantizacion.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Longitud de contexto: no disponible en la informacion proporcionada.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero las cuantizaciones derivadas deben respetar la licencia del modelo base Qwen/Qwen4-35B-A3B (Apache 2.0).
- El checkpoint es una cuantizacion de terceros (spiritbuun), no oficial de Qwen; la calidad depende de la metodologia EXL3-KFC y de la calibracion, sin garantia de soporte oficial.
- El recuento de parametros no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.

## Enlaces
- Hugging Face: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-3.50bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tier 3.00 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-3.00bpw
- Tier 3.25 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-3.25bpw
- Motor buun-llama-cpp: https://github.com/spiritbuun/buun-llama-cpp
- Motor llamAmpere: https://github.com/JakeATX/llamAmpere
- Motor REXL3: https://github.com/REXL3/REXL3

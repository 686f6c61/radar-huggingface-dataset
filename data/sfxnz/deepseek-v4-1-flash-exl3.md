# sfxnz/DeepSeek-V4.1-Flash-EXL3

## Resumen

DeepSeek-V4.1-Flash-EXL3 es un pack cuantizado en formato EXL3 (ExLlamaV3) del modelo base deepseek-ai/DeepSeek-V4.1-Flash, publicado por el usuario sfxnz. Se trata de una arquitectura MoE (mixture of experts) con 46.080 tensores de expertos enrutados, reencodificados a 2,0 bpw con codebook MCG y, en la revision por defecto, optimizados mediante Viterbi tail-biting y refit de escalas.

El pack existe para permitir servir el modelo en 2x NVIDIA DGX Spark (GB10) con tensor-parallel 2: los pesos nativos MXFP4/MXFP8 ocupan unos 511 GB y no caben en la memoria unificada de 2x Spark, mientras que este pack ocupa unos 357 GB (333 GiB) en disco. La revision pin `2.0bpw-mcg-viterbi-lmhead-mxfp8` reduce el error relativo medio de los expertos de 0,378 a 0,262 respecto a la revision previa.

Es relevante ahora porque demuestra una via practica de despliegue local de un modelo MoE de gran tamano en hardware consumer de gama alta (DGX Spark), con metricas de decode y TTFT publicadas y recetas reproducibles en GitHub. El pack esta superado para nuevos despliegues por sfxnz/DeepSeek-V4.1-Flash-1214-EXL3 (2,78 bpw per-expert mixed-K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) del modelo base DeepSeek-V4.1-Flash; cuantizacion EXL3 (`quant_method=exl3`), codebook MCG K=2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el pack indica 46.080 tensores de expertos enrutados, no parametros activos) |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card menciona 64K cold prefill en el pack 1214) |
| Tipos de cuantizacion | EXL3 2,0 bpw MCG en expertos enrutados; lm_head en MXFP8; resto de tensores en dtypes originales |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos de DeepSeek); `vllm-exl3` es AGPL-3.0 |
| Formato de pesos | safetensors (48 shards: `model-00001-of-00048.safetensors` a `model-00048-of-00048.safetensors`), tamano aproximado 357 GB (333 GiB) |

## Arquitectura y entrenamiento

El pack deriva del commit `dba1be0a40aa45a94ad051997016db3960a90277` de deepseek-ai/DeepSeek-V4.1-Flash. Es una arquitectura MoE cuyos 46.080 tensores de expertos enrutados se reencodifican desde la fuente MXFP4 a EXL3 2,0 bpw con codebook MCG, formato K=2. En la revision por defecto `2.0bpw-mcg-viterbi-lmhead-mxfp8` se aplica re-encoding Viterbi tail-biting con exllamav3 1.5.1 mas `refit_scales`; el lm_head se codifica en MXFP8 y el resto de tensores conserva sus dtypes originales. Las tablas Engram permanecen en NVMe en tiempo de servicio.

No se dispone de informacion sobre datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada. La model card compara la revision Viterbi contra `2.0bpw-mcg-lmhead-mxfp8` mediante NLL teacher-forced sobre 40 pasajes fijos (0,139 frente a 0,243 nats/token, un 42% menor, con 39 de 40 pasajes mejorados), GSM8K-100 (97/97 frente a 95/94), MMLU 4x57 (206/204 frente a 196/198) y tool-call exact args (88/88 frente a 84/88).

## Capacidades

- Generacion de texto autoregresiva y modo thinking (la model card menciona "DSpark-3" con capturas cudagraph emparejadas).
- Vision activada en la configuracion de los benchmarks ("vision on").
- Tool calling / function calling con argumentos exactos (medido: 88/88 en la comparativa interna).
- Razonamiento matematico (evaluado con GSM8K-100).
- Soporte de contexto largo: el pack 1214 reporta 5.000 tok/s en prefill frio de 64K, aunque el contexto maximo de este pack no se especifica.
- Capacidades multilingues: no disponible.
- Despliegue en vLLM con backend `vllm-exl3` y tensor-parallel 2.

## Casos de uso

- Servicio local de inferencia en 2x DGX Spark: el pack esta construido para que el modelo quepa en la memoria unificada de dos GB10, con receta reproducible (`run.sh`/`stop.sh`) y metricas de decode y TTFT publicadas.
- Generacion de prosa en streaming con una sola peticion: 50,41 tok/s mediana por stream y TTFT p50 de 0,23 s en la fase prose con concurrencia 1, adecuado para asistentes interactivos locales.
- Carga batch o estructurada con concurrencia 2: 156,29 tok/s agregados y TTFT p50 de 0,23 s en fase structured, util para pipelines de generacion de JSON, extraccion de campos o formularios.
- Automatizacion con tool calling: el modelo alcanza 88/88 en argumentos exactos de llamadas a herramientas, lo que permite integraciones fiable con APIs y agentes locales.
- Razonamiento matematico asistido: GSM8K-100 97/97 permite usarlo en cuadernos de resolucion paso a paso y verificacion de problemas aritmeticos.
- Clusters domesticos con telemetria: mediante los repos spark-recipes y sparkline se puede comparar el rendimiento de 1 y 2 DGX Spark antes de desplegar en produccion local.

## Benchmarks y rendimiento

Resultados publicados en la model card para la revision `2.0bpw-mcg-viterbi-lmhead-mxfp8` en 2x DGX Spark (round 36, decode greedy en streaming, 200 tokens de finalizacion, pool de 9 ejecuciones por configuracion):

| Fase | Concurrencia | Decode tok/s (mediana por stream) | Agregado tok/s | TTFT p50 |
|---|---:|---:|---:|---:|
| prose | 1 | 50,41 | 50,39 | 0,23 s |
| prose | 2 | 41,57 | 81,02 | 0,25 s |
| structured | 1 | 84,20 | 84,18 | 0,21 s |
| structured | 2 | 78,17 | 156,29 | 0,23 s |
| lail_prose | 1 | 42,58 | 42,58 | 0,32 s |

Comparativa interna de cuantizacion (Viterbi frente a revision anterior):

| Metrica | 2.0bpw-mcg-viterbi-lmhead-mxfp8 | 2.0bpw-mcg-lmhead-mxfp8 |
|---|---:|---:|
| NLL teacher-forced (40 pasajes) | 0,139 nats/token | 0,243 nats/token |
| GSM8K-100 | 97/97 | 95/94 |
| MMLU 4x57 | 206/204 | 196/198 |
| Tool-call exact args | 88/88 | 84/88 |
| Error relativo medio (expertos) | 0,262 | 0,378 |

El pack 1214 (sucesor) reporta 58,61 tok/s en prosa C1 y 5.000 tok/s en prefill frio de 64K.

## Requisitos de hardware

- 2x NVIDIA DGX Spark (GB10) con tensor-parallel 2 es el objetivo de diseno: el pack ocupa 357 GB (333 GiB) en disco y los pesos nativos MXFP4/MXFP8 (511 GB) no caben en 2x Spark UMA.
- Pool de KV de 8 GiB en la configuracion de benchmarks; las tablas Engram se sirven desde NVMe.
- No cabe en GPU consumer estandar (RTX 4090, etc.) dado el tamano del modelo.
- Opciones de despliegue: vLLM con `vllm-exl3` (AGPL-3.0) mediante la receta sfxnz/DeepSeek-V4.1-Flash-EXL3-vLLM-2x-DGX-Spark; llama.cpp, Ollama y TGI no estan contemplados en la informacion proporcionada.
- Descarga con Hugging Face xet activado (no definir `HF_HUB_DISABLE_XET`); los dos shards Engram pesan unos 95 GiB cada uno.
- Latencia y throughput: TTFT p50 entre 0,21 y 0,32 s; decode entre 41,57 y 84,20 tok/s por stream segun fase y concurrencia; agregado hasta 156,29 tok/s con concurrencia 2 en structured.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sfxnz/DeepSeek-V4.1-Flash-EXL3 (este pack, 2,0 bpw) | no disponible | no disponible | 50,41 tok/s prosa C1; GSM8K-100 97/97 | MIT (pesos), AGPL-3.0 (vllm-exl3) | Hugging Face |
| sfxnz/DeepSeek-V4.1-Flash-1214-EXL3 (2,78 bpw mixed-K) | no disponible | no disponible | 58,61 tok/s prosa C1; 5.000 tok/s prefill 64K | MIT | Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash (nativo MXFP4/MXFP8) | no disponible | no disponible | no disponible | MIT | Hugging Face; ~511 GB, no cabe en 2x Spark UMA |
| sfxnz/GLM-5.3-Flash-EXL3-4bpw | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El pack esta superado para nuevos despliegues por sfxnz/DeepSeek-V4.1-Flash-1214-EXL3; usarlo solo por compatibilidad o reproducibilidad de benchmarks.
- La cuantizacion a 2,0 bpw introduce error de cuantizacion (error relativo medio 0,262 en expertos); no se recomienda subir bits sin calibrar ni cambiar K=2 (la model card indica perdidas con MUL1 + p2b `cb=2`: 23,52 frente a 27,98 en decode de prosa).
- `vllm-exl3` es AGPL-3.0, lo que puede condicionar el uso comercial del stack de servido aunque los pesos sean MIT.
- Las tablas Engram requieren NVMe en tiempo de servicio, lo que anade requisitos de almacenamiento y latencia.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni contexto maximo en la informacion proporcionada.
- Los benchmarks publicados son mediciones del autor en configuracion concreta (DSpark-3, vision on, 8 GiB KV pool); los numeros pueden variar en otros entornos.
- La descarga requiere xet habilitado y tolerancia a fallos de red con shards Engram de ~95 GiB.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/sfxnz/DeepSeek-V4.1-Flash-EXL3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Receta vLLM 2x DGX Spark: https://github.com/sfxnz/DeepSeek-V4.1-Flash-EXL3-vLLM-2x-DGX-Spark
- Todas las recetas: https://github.com/sfxnz/spark-recipes
- Telemetria de cluster: https://github.com/sfxnz/sparkline
- Coleccion de packs EXL3 2x DGX Spark: https://huggingface.co/collections/sfxnz/2-dgx-spark-exl3-packs-6b266bba41fe0c498ab002dd
- Pack sucesor: https://huggingface.co/sfxnz/DeepSeek-V4.1-Flash-1214-EXL3
- Otros packs: https://huggingface.co/sfxnz/DeepSeek-V4.1-Flash-1017-EXL3 y https://huggingface.co/sfxnz/GLM-5.3-Flash-EXL3-4bpw
- DGX Spark Fit Explorer: https://huggingface.co/spaces/sfxnz/dgx-spark-fit-explorer
- X del autor: https://x.com/sfxnz

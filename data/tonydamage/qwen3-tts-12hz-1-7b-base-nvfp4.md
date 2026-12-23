# tonydamage/Qwen3-TTS-12Hz-1.7B-Base-NVFP4

## Resumen

Qwen3-TTS-12Hz-1.7B-Base-NVFP4 es una version cuantizada en NVFP4 (weight-only) del modelo de sintesis de voz Qwen3-TTS-12Hz-1.7B-Base, desarrollado por el equipo Qwen y cuantizado por el usuario tonydamage. Se trata de un modelo text-to-speech de 1,7B parametros orientado a clonacion de voz (voice cloning via in-context learning, icl) con soporte multilingue y una tasa de muestreo de tokens de 12 Hz.

La cuantizacion se ha realizado con llm-compressor y compressed-tensors en formato `nvfp4-pack-quantized`: pesos en FP4 con bloques de 16, escalas de bloque en FP8-E4M3 y escala global en FP32, manteniendo las activaciones en 16 bits (A16). Segun las mediciones del autor, reduce el checkpoint de 3,59 GiB a 1,71 GiB (-52,4%) y acelera la sintesis alrededor de un 35% (RTF p50 de 0,478 a 0,312) con calidad comparable a BF16 en la mayoria de idiomas.

Su relevancia radica en que permite desplegar un TTS de clonacion de voz de 1,7B en hardware con memoria limitada y con menor latencia de primer audio (0,684 s frente a 1,011 s en BF16), a costa de ciertos modos de fallo documentados en japones, ruso y portugues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS basado en Qwen3-TTS (decodificador autorregresivo "talker" con code predictor y speech tokenizer/codec a 12 Hz) |
| Parametros totales | 1,7B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 weight-only (A16): pesos FP4, bloque 16, escalas FP8-E4M3 + escala global FP32; capas criticas mantenidas en BF16 |
| Idiomas soportados | Multilingue; evaluados en la model card: ingles, espanol, italiano, chino, coreano, aleman, japones, ruso y portugues |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (compressed-tensors, `nvfp4-pack-quantized`) |

## Arquitectura y entrenamiento

El modelo base Qwen3-TTS-12Hz-1.7B-Base es un sistema de sintesis de voz de Qwen (referencia arXiv:2601.15621) con un decodificador autorregresivo denominado "talker" de 28 capas (`talker.model.layers.0-27`), un `code_predictor`, un `codec_head`, una proyeccion de texto (`text_projection`), un `lm_head` y un codificador de hablante convolucional. La senal de audio se representa mediante un speech tokenizer/codec a 12 Hz, con un presupuesto de codec de 15,4 s.

La cuantizacion afecta a 196 capas lineales del decodificador talker (q/k/v/o-proj y gate/up/down-proj). Se mantienen en BF16 el `code_predictor`, el `codec_head`, la proyeccion de texto, el `lm_head`, el codificador de hablante, los embeddings y las normalizaciones, de modo que la ruta de clonacion de voz no se modifica. No se emplearon datos de calibracion (oneshot weight-only). El codec `speech_tokenizer/` no esta cuantizado y es necesario en tiempo de ejecucion. La herramienta utilizada fue llm-compressor 0.11.0 con compressed-tensors 0.16.0, transformers 4.57.3, qwen-tts 0.1.1 y torch 2.14.0+cu130. No se dispone de informacion sobre el dataset de entrenamiento original del modelo base ni sobre si se aplico RLHF o DPO.

## Capacidades

- Sintesis de voz (text-to-speech) multilingue a partir de texto.
- Clonacion de voz mediante audio de referencia (icl, in-context learning).
- Generacion en streaming con baja latencia de primer audio (0,684 s p50 medidos).
- Soporte de voces personalizadas registradas en el servidor (`/v1/audio/voices`); las voces con nombre no registradas se derivan a `task_type='CustomVoice'`, que los checkpoints Base rechazan.
- Integracion con transformers y con vLLM-Omni (v0.34.0, kernel Marlin NVFP4).
- No se documentan capacidades de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- Clonacion de voz para doblaje y audiolibros: el modelo acepta audio de referencia y sintetiza nuevas locuciones con la voz clonada; la cuantizacion reduce el checkpoint a 1,71 GiB, lo que facilita servir varias voces en una misma GPU.
- Asistentes de voz en tiempo real: la latencia de primer audio de 0,684 s p50 y el streaming permiten respuestas habladas con baja espera en aplicaciones conversacionales.
- Generacion de narraciones multilingues: con calidad comparable a BF16 en ingles, espanol, italiano, chino, coreano y aleman, es adecuado para contenidos en esos idiomas; para japones conviene usar el modelo BF16 o anadir reintentos.
- Servicio de TTS en produccion con vLLM-Omni: el `quantization_config` en `config.json` se detecta automaticamente y el kernel Marlin NVFP4 permite desplegar con menor huella de memoria (2,23 GiB de pesos del talker frente a 4,13 GiB en BF16).
- Prototipado en hardware con VRAM limitada: al reducir el checkpoint un 52,4%, es viable ejecutar el modelo en GPUs de gama media o en nodos compartidos.
- Evaluacion y benchmarking de cuantizacion: el modelo sirve como referencia para medir el impacto de NVFP4 en calidad TTS mediante Qwen3-ASR CER sobre corpus multilingues.

## Benchmarks y rendimiento

Mediciones del autor en NVIDIA DGX Spark (GB10, sm_121a) con vLLM-Omni v0.34.0:

| Metrica | BF16 | NVFP4A16 |
|---|---|---|
| Checkpoint en disco | 3,59 GiB | 1,71 GiB (-52,4%) |
| Memoria de pesos del talker al cargar | 4,13 GiB | 2,23 GiB (-46%) |
| RTF p50 (100 prompts x 2 rondas) | 0,478 | 0,312 (-35%) |
| Latencia de primer audio p50 (stream) | 1,011 s | 0,684 s (-32%) |

Calidad medida con Qwen3-ASR CER sobre un corpus multilingue de 100 prompts:

| Idioma | Resultado |
|---|---|
| Ingles, espanol, italiano, chino, coreano, aleman | Comparable o mejor que BF16 (zh CER 0,004 en ambos; es 0,077 -> 0,018) |
| Japones | ~15% de muestras icl colapsan a otro idioma (ja -> es/cs) |
| Ruso / portugues | Apariciones esporadicas del mismo modo de fallo |
| Ingles | Generacion desbocada ocasional hasta el limite de 15,4 s del codec |

Las mediciones se tomaron en una GPU compartida con carga externa; los deltas A/B dentro de la misma ejecucion se consideran validos.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 1,71 GiB en disco y los pesos del talker 2,23 GiB al cargar; hay que sumar el codec sin cuantizar, el codificador de hablante y las activaciones en 16 bits. No se proporciona una cifra total de VRAM.
- GPU recomendadas: el autor ha probado en NVIDIA DGX Spark (GB10, sm_121a) con kernel Marlin NVFP4; no se documentan pruebas en otras GPU.
- Compatibilidad con GPU de consumo: no disponible; el kernel Marlin NVFP4 requiere soporte de CUDA y no hay datos sobre RTX 4090 u otras.
- Despliegue: vLLM-Omni v0.34.0 (probado), transformers 4.57.3 con qwen-tts 0.1.1. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF p50 de 0,312 y primer audio a 0,684 s p50 en GB10 con vLLM-Omni.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-1.7B-Base-NVFP4 (este) | 1,7B | no disponible | RTF 0,312; primer audio 0,684 s; checkpoint 1,71 GiB | Apache-2.0 | Hugging Face |
| Qwen3-TTS-12Hz-1.7B-Base (BF16) | 1,7B | no disponible | RTF 0,478; primer audio 1,011 s; checkpoint 3,59 GiB | Apache-2.0 | Hugging Face |
| Otros modelos TTS de ~1-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Japones: aproximadamente el 15% de las muestras icl colapsan en habla foneticamente plausible pero en el idioma equivocado (ja -> es/cs); BF16 emite japones correcto en los mismos prompts.
- Ruso y portugues: apariciones esporadicas del mismo modo de fallo.
- Ingles: generacion desbocada ocasional que alcanza el limite de 15,4 s del codec (reproducible con prompts como "The library stays open until midnight during the final exam week.").
- Es un checkpoint Base: la clonacion de voz requiere audio de referencia; las voces con nombre no registradas devuelven HTTP 400 en `task_type='CustomVoice'`, por lo que hay que registrarlas antes en `/v1/audio/voices`.
- El codec `speech_tokenizer/` no esta cuantizado y debe incluirse en el despliegue.
- Las mediciones de rendimiento se tomaron en una GPU compartida con carga externa, por lo que los valores absolutos pueden variar.
- No se dispone de informacion sobre sesgos, alucinaciones en texto o restricciones adicionales de la licencia Apache-2.0.
- El recuento de parametros de 1,7B procede del nombre del modelo y no ha sido verificado.

## Enlaces

- Hugging Face: https://huggingface.co/tonydamage/Qwen3-TTS-12Hz-1.7B-Base-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base
- Paper de Qwen3-TTS: https://arxiv.org/abs/2601.15621
- Receta de cuantizacion: `recipe.yaml` en el repositorio del modelo

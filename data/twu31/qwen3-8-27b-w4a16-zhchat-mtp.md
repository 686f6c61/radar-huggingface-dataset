# Twu31/Qwen3.8-27B-W4A16-ZhChat-MTP

## Resumen

Qwen3.8-27B-W4A16-ZhChat-MTP es una cuantizacion W4A16 (pesos en INT4, activaciones en BF16) del modelo multimodal Qwen3.8-27B de Qwen, publicada por el usuario Twu31. El checkpoint esta empaquetado con `compressed-tensors`, tiene el repo bautizado historicamente como AWQ (aunque la rama `main` usa AutoRound con grupo simetrico de tamano 128) y anade una cabeza MTP (multi-token prediction) en BF16 para decodificacion especulativa de baja latencia, ademas de una torre de vision que permanece en BF16 y una cabeza de salida INT8.

El modelo resuelve el problema de desplegar un modelo de 27B multimodal en una sola GPU manteniendo latencia util en trafico mixto (respuestas largas intercaladas con rafagas de preguntas cortas), mediante combinacion de cuantizacion de 4 bits, MTP integrado y, opcionalmente, un borrador DFlash2 en INT4. Es relevante porque los autores publican configuraciones medidas con vLLM 0.36 sobre una RTX 6000 Ada de 48 GB: 171,6 tok/s en stream unico de 512 tokens y una reduccion del P95 de finalizacion de respuestas cortas del 14,4% frente a la configuracion fija K7 al pausar propuestas de borrador a partir de seis peticiones encoladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torre de vision; detalles internos del backbone no disponibles |
| Parametros totales | No disponible (la ID indica 27B, pero el recuento de parametros sin verificar del repo no permite inferir tamano de pesos) |
| Parametros activos | No aplica (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible de forma oficial; la configuracion de referencia usa `--max-model-len 12288` |
| Tipos de cuantizacion | W4A16 simetrica INT4 con grupo 128 (AutoRound en `main`); ramas separadas AWQ y GPTQ con llmcompressor; cabeza de salida INT8; torre de vision en BF16 |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con Marlin y vLLM |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del base Qwen/Qwen3.8-27B, con relacion declarada `base_model_relation: quantized`. El checkpoint `main` se genero con AutoRound (W4A16, grupo simetrico 128) y se serializa con el formato `compressed-tensors`; el repositorio incluye ademas ramas con AWQ y GPTQ producidas con llmcompressor. La cabeza de salida se mantiene en INT8 y la torre de vision en BF16, de modo que la inferencia activa kernels Marlin para las capas lineales cuantizadas sin degradar la parte multimodal.

La innovacion principal de esta variante es la decodificacion especulativa en dos niveles: una cabeza MTP integrada en BF16 (modo MTP-2, sin borrador externo) y un borrador opcional DFlash2 en INT4 publicado en otro repositorio. Sobre vLLM 0.36.0rc1 con CUDA graphs se aplica una planificacion dinamica de borradores por tamano de lote (7 tokens especulativos con 1-5 peticiones, pausa de propuestas con 6-8), que reduce la latencia de cola de las respuestas cortas sin penalizar el throughput agregado. No se dispone de datos sobre el corpus de entrenamiento, el numero de tokens visto, ni sobre si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Comprension de imagenes y texto (pipeline `image-text-to-text`).
- Razonamiento con modo de pensamiento conmutable mediante `chat_template_kwargs.enable_thinking`, con parser de razonamiento `qwen3` en vLLM.
- Decodificacion especulativa con MTP integrado o con borrador DFlash2 externo, incluyendo verificacion adaptativa configurable.
- Servido de baja latencia en vLLM con prefix caching, CUDA graphs y kernels Marlin.
- No se documenta soporte explicito de tool calling, function calling, agentes autonomos ni audio en la informacion disponible.

## Casos de uso

- Atencion a usuarios con mezcla de respuestas largas y consultas cortas: la configuracion "pause at 6" reduce el P95 de finalizacion de respuestas cortas de 513,48 a 438,39 ms con ocho peticiones activas, manteniendo un throughput agregado de 4,976 peticiones/s.
- Asistentes multimodales en intranet: la torre de vision en BF16 permite procesar imagenes y responder preguntas sobre ellas sin reentrenar, con descarga de 18,2 GB (INT4) apta para una GPU de 48 GB.
- Generacion de codigo asistida de baja latencia: el stream unico de 512 tokens alcanza 171,64 tok/s con DFlash2 dinamico, adecuado para autocompletado interactivo en IDE.
- Pipelines de documentacion tecnica en chino e ingles: soporte nativo de ambos idiomas y ventana de trabajo de 12 288 tokens en la configuracion de referencia.
- Prototipos de agentes conversacionales con contexto largo: prefix caching y KV cache de 9 GiB permiten reutilizar prefijos comunes entre peticiones.
- Servicio en una sola GPU compartida: con `--max-num-seqs 8` y 92% de utilizacion de VRAM el modelo convive con otras cargas sin salir de memoria.
- Evaluacion de tecnicas de decodificacion especulativa en investigacion: el repositorio expone configuraciones comparadas (K7 fijo frente a pausa en 2 y en 6) y scripts de reproduccion.

## Benchmarks y rendimiento

| Configuracion vLLM | Stream unico, 512 tokens (tok/s) | TTFT P95 trafico mixto | Finalizacion P95 respuestas cortas | Peticiones/s agregadas |
|---|---:|---:|---:|---:|
| K7 fijo | 171,73 | 243,86 ms | 509,59 ms | 5,008 |
| Pausa en 2 | 171,73 | 242,58 ms | 437,30 ms | 4,764 |
| Pausa en 6 | 171,64 | 244,97 ms | 436,16 ms | 4,976 |

Medido en una RTX 6000 Ada de 48 GB con 9 GiB asignados a KV cache, vLLM 0.36.0rc1, `temperature=0` y modo de pensamiento desactivado. Bajo carga de ocho peticiones activas, el P95 de finalizacion de respuestas cortas bajó de 513,48 a 438,39 ms. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Checkpoint `main` de 18,2 GB en INT4 (tamano de repo 68,2 GB por ramas adicionales); la VRAM de inferencia debida a pesos cuantizados ronda esos 18 GB mas KV cache y activaciones, aunque no se especifica cifra exacta.
- Configuracion validada: una RTX 6000 Ada de 48 GB, con 9 GiB de KV cache, `--gpu-memory-utilization 0.92` y limite de 8 secuencias concurrentes.
- Cabe en GPU de consumo de 24 GB solo en el caso teorico de reducir contexto y concurrencia; el autor no publica mediciones en consumer GPU, por lo que esa afirmacion no esta verificada.
- Despliegue: vLLM 0.29 o superior (verificado en 0.36.0rc1 con compilacion `FULL_AND_PIECEWISE`), kernels Marlin, `--attention-backend FLASH_ATTN`, `--safetensors-load-strategy lazy` y prefix caching.
- Borrador opcional: repositorio DFlash2 en INT4 con revision fijada; la propuesta de tokens especulativos se controla con `num_speculative_tokens_per_batch_size`.
- Latencia y throughput medidos: 171,64 tok/s en stream unico de 512 tokens; TTFT P95 de 244,97 ms y finalizacion P95 de 436,16 ms en trafico mixto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-W4A16-ZhChat-MTP | 27B (segun ID) | 12 288 tokens usados en config | 171,64 tok/s en stream unico 512 tokens | Apache 2.0 | Hugging Face, vLLM |
| Qwen/Qwen3.8-27B (base sin cuantizar) | 27B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-AWQ-INT4-MTP-LowLatency (rama awq-llmcompressor) | 27B | 12 288 tokens usados en config | No disponible | Apache 2.0 | Hugging Face, misma familia |
| Qwen3.8-27B (rama gptq-llmcompressor) | 27B | 12 288 tokens usados en config | No disponible | Apache 2.0 | Hugging Face, misma familia |
| Qwen3.8-27B-DFlash2-INT8-LowLatency | Borrador | No disponible | No disponible como modelo autonomo | Apache 2.0 | Hugging Face |

No hay datos de otros modelos comparables de terceros en la informacion disponible.

## Limitaciones y advertencias

- El nombre del repositorio conserva "AWQ" pero la rama `main` usa AutoRound; mezclar ramas o asumir el algoritmo por el nombre puede provocar configuraciones erroneas.
- La model card original esta integrada en el repo con nombre `DFlash2-INT8` para el borrador, aunque la revision usada es INT4: hay que fijar las revisiones exactas para reproducir las cifras.
- Los ratios especulativos y las cifras de latencia corresponden a un unico hardware (RTX 6000 Ada 48 GB) y a vLLM 0.36.0rc1; no hay garantia de extrapolacion a otras GPU o versiones.
- El texto generado puede variar al cambiar el batching; las metricas de calidad se limitaron a 48 comprobaciones de respuestas cortas.
- Soporte de idiomas limitado a ingles y chino; no se declara ni evalua comportamiento en castellano.
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de veracidad ni de sesgos.
- Licencia Apache 2.0 permite uso comercial, pero el cumplimiento depende de la licencia heredada del modelo base Qwen/Qwen3.8-27B, cuyo archivo de licencia se enlaza externamente.
- El recuento de parametros sin verificar de Hugging Face no debe usarse para deducir tamano de pesos ni requisitos de VRAM.
- No se documenta soporte de tool calling ni de agentes; no asumirlo en produccion sin validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Twu31/Qwen3.8-27B-W4A16-ZhChat-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Repositorio companion citado en la model card: https://huggingface.co/Twu31/Qwen3.8-27B-AWQ-INT4-MTP-LowLatency
- Rama AWQ: https://huggingface.co/Twu31/Qwen3.8-27B-AWQ-INT4-MTP-LowLatency/tree/awq-llmcompressor
- Rama GPTQ: https://huggingface.co/Twu31/Qwen3.8-27B-AWQ-INT4-MTP-LowLatency/tree/gptq-llmcompressor
- Borrador DFlash2 INT4: https://huggingface.co/Twu31/Qwen3.8-27B-DFlash2-INT8-LowLatency/tree/int4
- Version de vLLM usada en las mediciones: https://github.com/vllm-project/vllm/tree/628f5ce85be7dcb296b5d41c1b665ebff0ddea93

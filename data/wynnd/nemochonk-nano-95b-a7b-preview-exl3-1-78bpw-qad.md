# WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-1.78bpw-QAD

## Resumen

NemoChonk-Nano-95B-A7B-Preview-exl3-1.78bpw-QAD es una cuantizacion experimental en formato EXL3 (ExLlamaV3) del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, un MoE hibrido de 95,2B parametros totales y 6,7B activos. La cuantizacion la firma el usuario WynnD y aplica un esquema agresivo de 1,78 bits por peso (bpw) combinado con destilacion QAD (Quantization-Aware Distillation) en dos oleadas, con el objetivo declarado de ejecutar el modelo completo de 40 capas en los 24 GiB de VRAM de una unica RTX 3090 o RTX 4090 manteniendo contexto de 256K a 512K tokens, vision Pixtral y decodificacion especulativa MTP-3.

El interes practico de esta ficha radica en que demuestra que un MoE de casi 100B puede caber en una GPU de consumo mediante recetas de cuantizacion por componente (4,0 bpw en atencion y expertos compartidos, 1,5-2,0 bpw en expertos enrutados) y tecnicas de offload selectivo a RAM del sistema. El autor reporta velocidades de 95-108 tok/s en una RTX 3090 con contexto de 256K-512K, lo que lo convierte en una referencia util para quienes quieren servir modelos grandes en hardware de gama alta de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido (transformer con atencion DSA y capas recurrentes GDP) |
| Parametros totales | 95,2B (modelo base) |
| Parametros activos | 6,7B (modelo base) |
| Longitud de contexto | 256K-512K tokens en configuracion RTX 3090/4090 segun el autor |
| Tipos de cuantizacion | EXL3 1,78 bpw efectivo (receta mixta por componente: 4,0 / 3,5 / 2,0 / 1,5 bpw) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un MoE hibrido de 40 capas con 95,2B parametros totales y 6,7B activos, que combina 8 capas de atencion DSA con 32 capas recurrentes GDP y 28 capas MoE con expertos enrutados. La cuantizacion se realizo con ExLlamaV3 v1.7.5 en modo PTQ usando codebook `mul1`, Hessianos ponderados por afinidad de expertos (`-mae 0.01`) y receta asimetrica, seguida de una fase de QAD en dos oleadas solo sobre escalas. El profesor para la destilacion fue la version nativa MXFP4 del modelo (mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF).

La receta de bits por componente es deliberadamente heterogenea: atencion, capas recurrentes, FFN denso y expertos compartidos a 4,0 bpw; `lm_head` a 3,5 bpw; expertos enrutados `w2` a 2,0 bpw (y 1,5 bpw en seis capas del tronco medio, L17-20 y L22-23); `w1` de todos los expertos enrutados a 1,5 bpw. La cabeza de decodificacion especulativa MTP-3 se preserva a 2,0 bpw (0,81 GiB) y la torre de vision Pixtral a 6,0 bpw (1,19 GiB). Los embeddings se transmiten desde la cache de paginas del sistema operativo (`EXL3_EMBED_STREAM=1`), de modo que no ocupan VRAM.

## Capacidades

- Generacion de texto conversacional multi-turno con ventanas de contexto de 256K a 512K tokens.
- Razonamiento y generacion de codigo, con la QAD aplicada especificamente para reducir la divergencia KL en dominio `code` (el autor reporta -47,80% frente a la version sin destilar).
- Capacidades multimodales de imagen a texto mediante la torre de vision Pixtral preservada a 6,0 bpw.
- Decodificacion especulativa MTP-3 (cabeza de prediccion multi-token) para acelerar la generacion.
- Soporte multilingue en 10 idiomas: ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso y chino.
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base (no detalladas en la model card de la cuantizacion).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para esta cuantizacion.

## Casos de uso

- Asistente de codigo local en una RTX 3090: el modelo mantiene 256K-512K tokens de contexto y genera a 95-108 tok/s, permitiendo indexar repositorios completos y mantener conversaciones largas sobre el codigo sin salir de la GPU.
- Analisis de documentos extensos con vision: la torre Pixtral permite procesar imagenes y PDFs escaneados junto a texto, util para extraccion de informacion en flujos de trabajo con contexto muy largo.
- Atencion al cliente automatizada multilingue: cubre 10 idiomas y contextos de cientos de miles de tokens, adecuado para historiales de conversacion largos y bases de conocimiento inyectadas.
- Agentes autonomos con razonamiento multi-paso: la combinacion de MoE con 6,7B activos y decodificacion especulativa MTP-3 reduce la latencia por paso, lo que hace viable bucles de agente en hardware de consumo.
- Servicio de generacion en estaciones de trabajo con una sola GPU: al caber en 24 GiB, permite desplegar un modelo de casi 100B sin infraestructura de centro de datos.
- Prototipado e investigacion de tecnicas de cuantizacion: la receta por componente y los datos de QAD publicados sirven como referencia reproducible para experimentos con EXL3.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad en una RTX 3090 (24 GiB, Ryzen 7 5800X, 60 GiB DDR4) con exllamav3 1.7.5:

| Configuracion | Contexto | MTP-3 | VRAM en nvidia-smi | Tiempo de carga | Velocidad de codigo |
|---|---:|---|---:|---:|---:|
| 100% VRAM + GPU MTP-3 | 256K | GPU | 23,19 GiB | 9,8 s | 107,9 tok/s |
| 100% VRAM principal + CPU MTP-3 | 512K | CPU (0,75 GiB RAM) | 22,95 GiB | 12,4 s | 95,9 tok/s |
| 100% VRAM sin MTP-3 | 512K | Desactivado | 22,76 GiB | 9,1 s | 95,0 tok/s |

En calidad, el autor reporta divergencia KL en dominio `code` de 0,057037 nats (Top-1 92,52%) frente a 0,109258 nats de la version sin QAD y 0,061493 nats (Top-1 92,18%) de la cuantizacion `sc_2.12bpw` sin destilar. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: aproximadamente 22,6 GiB en disco y 22,76-23,19 GiB en GPU segun configuracion, disenado para caber en 24 GiB.
- GPU recomendadas: NVIDIA RTX 3090 (sm_86) y RTX 4090 (sm_89); el autor indica compatibilidad con Ampere (sm_86) hasta Blackwell (sm_120).
- Cabe en GPU de consumo: si, en RTX 3090 o RTX 4090 de 24 GiB.
- Despliegue: exclusivamente mediante exllamav3 >= 1.7.5 (no hay versiones GGUF ni llama.cpp publicadas para esta cuantizacion).
- Ajustes recomendados para 24 GiB: `device="cuda:0"` directo en `model.load()`, `EXL3_VISION_PINNED=1`, `EXL3_EMBED_STREAM=1`, `EXL3_SPARSE_KV_SYSMEM=1`, `EXL3_QSA_HOT_TOKENS=0` y `draft_moe_cpu_offload=1` para 512K.
- Latencia y throughput: 95-108 tok/s en generacion de codigo segun las mediciones del autor; tiempos de carga de 9-12 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-exl3-1.78bpw-QAD | 95,2B totales / 6,7B activos | 256K-512K | mistral-5-ecosystem-open-weight-license | EXL3 (safetensors) | Cuantizacion QAD para 24 GiB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / 6,7B activos | no disponible | mistral-5-ecosystem-open-weight-license | safetensors | Modelo base sin cuantizar |
| turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3 (sc_2.12bpw) | 95,2B totales / 6,7B activos | no disponible | mistral-5-ecosystem-open-weight-license | EXL3 | Cuantizacion de 2,12 bpw sin QAD; el autor reporta peor KL en codigo y ~2,9 GiB mas de VRAM |
| mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF | 95,2B totales / 6,7B activos | no disponible | mistral-5-ecosystem-open-weight-license | safetensors (MXFP4) | Version nativa MXFP4 usada como profesor |

## Limitaciones y advertencias

- Cuantizacion muy agresiva (1,78 bpw efectivo): aunque la QAD mitiga la perdida en codigo, es esperable degradacion en otras tareas frente al modelo base en precision completa; no hay evaluaciones publicadas fuera del dominio `code`.
- Requiere exllamav3 >= 1.7.5 y, segun la model card, fijar `tokenizers<1.0`; no es compatible con llama.cpp, Ollama ni vLLM.
- La licencia mistral-5-ecosystem-open-weight-license impone condiciones adicionales al uso comercial; es necesario revisar el archivo LICENSE.md antes de desplegar en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, y la fecha de creacion es posterior a la fecha de consulta habitual; conviene verificar la reproducibilidad de los datos publicados por el autor.
- El offload de la cabeza MTP-3 a CPU y el streaming de embeddings dependen de variables de entorno especificas; una configuracion incorrecta puede provocar OOM en GPUs de 24 GiB.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada para esta cuantizacion; se heredan los del modelo base.
- La torre de vision se mantiene en RAM fijada del host, lo que exige memoria del sistema suficiente (el autor uso 60 GiB DDR4).

## Enlaces

- Hugging Face: https://huggingface.co/WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-1.78bpw-QAD
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Profesor MXFP4: https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF
- Cuantizacion de referencia sc_2.12bpw: https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3
- Perfil del autor: https://huggingface.co/WynnD

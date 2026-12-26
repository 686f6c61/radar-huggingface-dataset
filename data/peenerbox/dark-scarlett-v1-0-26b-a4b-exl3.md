# peenerbox/Dark-Scarlett-v1.0-26B-A4B-exl3

## Resumen

Dark-Scarlett-v1.0-26B-A4B-exl3 es una cuantizacion EXL3 de precision mixta del modelo ReadyArt/Dark-Scarlett-v1.0-26B-A4B, un finetune orientado a roleplay (RP) sin censura construido sobre la arquitectura Gemma-4 26B-A4B, un transformer de mezcla de expertos (MoE) con 30 capas y 128 expertos enrutados. El modelo original resuelve la generacion de texto conversacional de larga duracion con alta fidelidad de prosa y vision integrada; la version de peenerbox adapta ese modelo para ejecutarse en una unica GPU Intel Arc Pro B70 de 32 GB con el servidor xe-serve v0.19.0 y ExLlamaV3.

La relevancia de esta cuantizacion reside en su receta de precision mixta: las capas de atencion y MLP compartidos se mantienen a 8 bits, el `lm_head` a 8 bits, los 128 expertos enrutados a 6 bits y la torre de vision y los embeddings en BF16 sin cuantizar, alcanzando 6,13 bits por peso efectivos (6,6533 bpw efectivos segun el informe de inspeccion). Segun los datos del autor, con esta configuracion cabe el contexto nativo completo de 256K tokens en una sola GPU (25,95 GiB de VRAM) con KV cache BF16 sin perdida, a unas 78-86 tok/s de decodificacion.

La ficha se centra en la cuantizacion publicada por peenerbox (48 descargas, 0 likes, repo de 23,9 GB), con licencia Apache 2.0 y etiquetado como no apto para todas las audiencias por su contenido NSFW.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma-4 MoE (transformer de mezcla de expertos, 30 capas, 128 expertos enrutados) |
| Parametros totales | 26B en el modelo base; 11.907.969.358 parametros en los pesos publicados en el Hub |
| Parametros activos | A4B (aproximadamente 4B activos, segun la nomenclatura del modelo base) |
| Longitud de contexto | 262.144 tokens (256K nativos) |
| Tipos de cuantizacion | EXL3 con receta mixta: atencion y MLP compartidos a 8,0 bpw, `lm_head` a 8 bits, expertos enrutados a 6 bits, torre de vision y embeddings en BF16; 6,13 bpw efectivos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3, version 1.7.4; libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un transformer de arquitectura Gemma-4 en configuracion MoE (26B-A4B), con 30 capas de atencion y 128 expertos enrutados mas MLP compartidos. La cuantizacion EXL3 de peenerbox se genero con exllamav3 v1.7.4 y las opciones `-hb 8 -vb 16 -eb 16 -cb mul1 -cr 125 -cc 4096`: un "spine" de 8 bits para todas las capas `self_attn` y `mlp` (unos 1,35 GiB), `lm_head` a 8 bits (unos 0,69 GiB) y los expertos enrutados a 6 bits. La torre de vision se mantiene en BF16 sin cuantizar y `embed_tokens` en BF16, alojado en RAM del host por xe-serve. El informe de inspeccion del autor detalla 718 tensores BF16 (2,4432 GiB), 11.726 tensores EXL3 (19,7170 GiB) y 30 tensores FP16 (0,0201 GiB), con un total de 22,1804 GiB y 6,6533 bpw efectivos.

No se dispone de detalles sobre el dataset de entrenamiento, el numero de tokens, la composicion del conjunto de datos ni si se emplearon tecnicas como RLHF o DPO en el finetune de roleplay original. Tampoco se documentan innovaciones tecnicas adicionales del modelo base mas alla de la cuantizacion EXL3 y del soporte opcional de decodificacion especulativa con un asistente MTP (`gemma-4-26B-A4B-it-assistant`), que el autor desaconseja por su baja tasa de aceptacion (16,0 %) y el mayor uso de VRAM.

## Capacidades

- Generacion de texto conversacional de larga duracion, optimizada para roleplay y continuidad narrativa.
- Razonamiento de multiples turnos con contextos de hasta 256K tokens.
- Comprension de imagenes y entrada imagen-texto (pipeline `image-text-to-text`), con torre de vision en BF16.
- Finetune sin censura (uncensored) orientado a prosa y personajes, con contenido NSFW permitido por el autor.
- Sampler de RP recomendado: `temp=1.0`, `top_p=0.92`, `min_p=0.0`, `top_k=64`, sin penalizacion de frecuencia ni de presencia.
- Soporte de servidor OpenAI-compatible mediante xe-serve v0.19.0+ y ExLlamaV3.
- Decodificacion especulativa opcional con modelo asistente MTP (no recomendada en esta cuantizacion por rendimiento).
- Capacidades de tool calling, function calling, codigo o matematicas: no disponible en la informacion proporcionada.

## Casos de uso

- Roleplay multisesion con memoria de larga duracion: con 256K tokens de contexto en KV BF16, el modelo mantiene el historial completo de una partida sin truncar y puede retomar tramas tras miles de turnos.
- Generacion de ficcion interactiva y novelas colaborativas: el finetune de prosa y el sampler calibrado (temp 1,0, top-p 0,92) producen continuaciones coherentes en sesiones nocturnas sin penalizaciones que degraden el estilo.
- Personajes conversacionales con memoria visual: la torre de vision BF16 permite describir imagenes de escena, personajes o fichas de rol y mantenerlas en el contexto de la conversacion.
- Evaluacion de finetunes de roleplay en hardware de consumo: una sola Intel Arc Pro B70 (32 GB) sirve el modelo completo con 256K de contexto, util para investigadores que quieran probar tecnicas de prompting RP sin infraestructura cloud.
- Despliegue local de asistente narrativo en LAN: xe-serve v0.19.0 expone una API compatible con OpenAI en el puerto 8000, integrable con clientes de chat y frontends de roleplay.
- Comparativa de cuantizaciones: el prefill de 3.616 tok/s con cache de prefijo de tier 2 para prompts de 5.000 tokens permite procesar docs largos en 1,44 s, util para comparar fidelidad de 6 bits frente a 8 bits.
- Investigacion sobre cuantizacion mixta en MoE: la receta 8-6-16 (atencion, expertos, vision) y su informe `xe-serve inspect` sirven de referencia reproducible para estudios de precision por tipo de tensor.

## Benchmarks y rendimiento

Segun los datos verificados por el autor en 1x Intel Arc Pro B70 32 GB, xe-serve v0.19.0, Ryzen 7 3700X y 80 GB DDR4-3200:

| Contexto (--max-seq) | KV cache | Prompt | VRAM asignada | Prefill | Decodificacion |
|---:|---|---:|---:|---:|---:|
| 128K | bf16 | 110 tok | 23,26 GiB / 31,25 GiB | 1.333 tok/s | 85,70 tok/s |
| 256K | bf16 | 5.202 tok | 25,95 GiB / 31,25 GiB | 3.616 tok/s (1,44 s TTFT) | 77,7-86,2 tok/s |
| 256K | bf16 | 110 tok | 27,32 GiB / 31,25 GiB | 1.391 tok/s | 77,83 tok/s (16,0 % aceptacion con MTP) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 19,74 GiB de pesos en VRAM segun el autor; carga total entre 23,26 GiB (128K) y 25,95 GiB (256K con prompt de 5K).
- GPU recomendada: Intel Arc Pro B70 de 32 GB (verificada por el autor); el proceso de conversion se reproducia en NVIDIA RTX PRO 6000 de 96 GB.
- GPU de consumo: cabe en GPUs de 32 GB o mas; no se confirma su ajuste en GPUs de 24 GB (VRAM insuficiente para contexto completo de 256K).
- Opciones de despliegue: xe-serve v0.19.0+ (recomendado, API compatible OpenAI en puerto 8000) y ExLlamaV3 (libreria exllamav3). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 85,70 tok/s en 128K con prompt corto; 77,7-86,2 tok/s en 256K con prompt de 5K; TTFT de 1,44 s; carga en frio de unos 6 s.
- Notas: `embed_tokens` BF16 se aloja en RAM del host; `--no-vision` reduce el uso de VRAM; el modelo MTP no se recomienda.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Dark-Scarlett-v1.0-26B-A4B-exl3 (esta cuantizacion) | 26B-A4B (11,9B en pesos publicados) | 256K | Apache 2.0 | Hugging Face, EXL3/exllamav3 |
| ReadyArt/Dark-Scarlett-v1.0-26B-A4B | 26B-A4B (pesos BF16 en el repo del autor, no detallado) | No disponible | No disponible | Hugging Face |
| google/gemma-4-26B-A4B-it-assistant | 26B-A4B | No disponible | No disponible | Modelo asistente MTP usado como referencia |
| Otras cuantizaciones del mismo base | 26B-A4B | 256K | Apache 2.0 (herencia del base) | No disponible |

No se dispone de datos de benchmark ni de comparativas verificadas frente a cuantizaciones alternativas (GGUF, AWQ, GPTQ) del mismo modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo base es un finetune de roleplay sin censura, por lo que puede reproducir sesgos y contenido no apto para todas las audiencias; el repositorio esta etiquetado como `not-for-all-audiences`.
- Riesgo de alucinacion: modelo de 26B-A4B orientado a prosa; no se han publicado evaluaciones de factualidad.
- Limitaciones de contexto o idioma: el soporte de idiomas no esta documentado; la receta de cuantizacion puede introducir degradaciones en contextos muy largos no verificados mas alla de los 5K tokens de prompt.
- Restricciones de licencia: Apache 2.0 en la cuantizacion, pero depende de las condiciones del modelo base ReadyArt (no documentadas aqui); verificar la licencia del base antes de uso comercial.
- Caveats de produccion: la cuantizacion EXL3 v1.7.4 exige xe-serve v0.19.0+ o exllamav3; no hay soporte documentado de vLLM/llama.cpp/Ollama; el MTP asistente solo acepta el 16,0 % y consume 1,37 GiB extra de VRAM; el modelo requiere ~23-26 GiB de VRAM, fuera del alcance de GPUs de 24 GB en contexto completo.
- Contenido NSFW: no apto para usuarios menores ni para despliegues sin filtrado adicional.

## Enlaces

- Hugging Face: https://huggingface.co/peenerbox/Dark-Scarlett-v1.0-26B-A4B-exl3
- Modelo base: https://huggingface.co/ReadyArt/Dark-Scarlett-v1.0-26B-A4B
- Biblioteca: exllamav3 (exllamav3 v1.7.4, formato EXL3 1.7.4)
- Informe de inspeccion y comandos de reproduccion: disponibles en la model card del repositorio de Hugging Face
- Papers, blogs y demos adicionales: no disponibles en la informacion proporcionada

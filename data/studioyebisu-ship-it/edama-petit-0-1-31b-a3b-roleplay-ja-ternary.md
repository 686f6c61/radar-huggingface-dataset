# StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-ternary

## Resumen

edama-petit-0.1-31b-a3b-roleplay-ja-ternary es una version cuantizada de forma estricta a 3 valores (-1, 0, +1) del modelo de rol en japones edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja, publicado por StudioYebisu-ship-it. El modelo esta especializado en generacion de texto conversacional y roleplay en japones (con soporte de ingles), y su proposito principal es ofrecer un modelo de 31.000 millones de parametros en un formato ternario de 2 bits que quepa en una GPU T4 gratuita de Google Colab.

La relevancia practica reside en su tecnica de compresion: Sequential Block-64 Ternary GPTQ combinado con autodestilacion KL Top-128 generada por el propio modelo profesor en BF16, sin datos externos. Segun la model card, las 23 capas MoE caben simultaneamente en 15,0 GiB de VRAM, con un pico reservado de 11,885 GiB durante la inferencia y el aprendizaje LoRA.

El modelo incorpora componentes de arquitectura hibrida del tipo nemotron_h (Mamba-2 y MoE), un sistema de memoria externa denominado Engram (con parches editables via EngramEdit) y soporte para adaptadores LoRA de personajes, lo que permite cambiar语调, primera persona y estilo de habla sin reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida nemotron_h: Mamba-2 + MoE (23 capas MoE), con expertos compartidos, atencion y normalizacion |
| Parametros totales | No disponible de forma verificada (el ID del modelo indica 31b-a3b, es decir, 31.000 millones totales y 3.000 millones activos; el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible de forma verificada (el ID sugiere 3b activos; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria estricta (-1, 0, +1) en 2 bits; identificadores q2_0 y 2bit; el modelo incluye una referencia a Q8_0 como formato de comparacion |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (3 shards, tamanio de repo 13,1 GB) |
| Version de revision | v2 (Block-64 GPTQ + autodistilacion KL), fecha de actualizacion 2026-12-24 |
| Modelo base | StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja |
| Libreria de inferencia | transformers (con modulo edama_ft incluido en el repositorio, subdirectorio kit) |
| Motores de despliegue indicados | Edama Studio (motor hibrido propio, GitHub), llama-server / llama-perplexity (llama.cpp), Google Colab |

## Arquitectura y entrenamiento

La arquitectura es hibrida del tipo nemotron_h: combina capas Mamba-2 (modelo de espacio de estado lineal) con capas de mezcla de expertos (MoE) en un total de 23 capas MoE, junto con expertos compartidos, modulos de atencion y capas de normalizacion. El modelo fue cuantizado de forma estricta a tres valores (-1, 0, +1) utilizando Sequential Block-64 Ternary GPTQ.

El proceso v2 se distingue del v1 (PTQ de una sola pasada) por aplicar autodistilacion KL Top-128 con el modelo profesor en BF16, sin datos externos: el profesor genero 352 conversaciones para entrenamiento y 32 para evaluacion. Durante la destilacion se congelaron el enrutador MoE y las proyecciones Mamba-2, y se destilaron escalas de grupo de 64, expertos compartidos, atencion y normalizacion. Segun la model card, este procedimiento reduce la divergencia KL con el profesor de 0,2620 a 0,0722 (-72,44 %) y eleva la coincidencia Top-1 con el profesor de 71,41 % a 83,90 % (+12,49 puntos porcentuales). La coincidencia Top-5 pasa de 94,85 % a 99,23 %.

Ademas de la cuantizacion, el sistema incluye un mecanismo de memoria externa llamado Engram, con soporte para parches de lore editables (EngramEdit) y para adaptadores LoRA de personaje con ciclo de repeticion (looped LoRA, con valor por defecto de 3 bucles en modelos ternarios estrictos).

## Capacidades

- Generacion de texto conversacional en japones e ingles, orientada a roleplay y chat de personaje.
- Mantenimiento de identidad de personaje: primera persona, tones de habla, dialectos (la model card menciona la preservacion del dialecto de Kansai), interlocucion entre tres partes.
- Soporte de system prompt para definir personalidad, relacion y estilo basico.
- Memoria externa Engram con edicion de lore mediante JSON (EngramEdit): nombres propios, posesiones, configuraciones.
- Adaptadores LoRA de personaje personalizados (recomendado r=32; generacion aproximada de 90 MB por adaptador).
- Capacidad de LoRA learning con bucle repetido (looped LoRA, por defecto 3 bucles).
- Inferencia hibrida GPU/CPU: capas no expertas en GPU y expertos ternarios en CPU mediante kernels C++17/Rust AVX2+FMA.
- Soporte de decodificacion con repeticion penalty (en la prueba documentada se usa repetition_penalty=1.06).
- Razonamiento de multiples turnos en conversacion (la prueba documentada cubre 4 turnos en roleplay).
- No consta soporte de tool calling, function calling, vision, audio ni agentes multi-paso en la informacion proporcionada.

## Casos de uso

- Chat de personaje en japones en local: el modelo mantiene primera persona y tono a lo largo de conversaciones de varios turnos, y permite insertar configuraciones de personaje con solo un system prompt (0 MB de sobrecoste), sin depender de APIs externas.
- Prototipado de personajes originales con bajo presupuesto: con los guiones AI_AGENT_HOWTO_JA.md y CHARACTER_GUIDE_JA.md se generan datasets de tono de habla (30 a 200 conversaciones) y un LoRA de ~90 MB, mas un parche de memoria Engram para fijar nombres y configuraciones.
- Inferencia en Google Colab gratuita con T4: las 23 capas MoE caben en 15,0 GiB de VRAM (pico reservado 11,885 GiB en inferencia y LoRA; 14,582 GiB en calibracion EngramEdit), lo cual permite experimentar con un modelo de 31b en un entorno sin gasto.
- Ejecucion hibrida en hardware modesto: con el motor Edama Studio en modo --vram-budget-gib 7.3 se obtienen 4/23 capas en GPU y 19/23 en CPU-SIMD, con un roleplay de 4 turnos funcional a 9,26–14,07 tok/s y TTFT de 1,81–1,95 s.
- Evaluacion de una tecnica de compresion: investigadores pueden usar el repositorio para reproducir la comparativa entre Q8_0, PTQ de una pasada y Block-64 GPTQ con autodistilacion KL, midiendo la coincidencia Top-1/Top-5 con el profesor.
- Despliegue de chat de personaje para un usuario unico o grupo pequeno: los datos de target de la model card (23/23 capas en 15 GiB) permiten levantar un servicio local con llama-server o con Edama Studio sin necesitar GPUs de datacenter.
- Adaptacion a dominios de rol especificos (avadavia, simulacion interactiva de personajes japoneses) mediante la combinacion de LoRA de tono y parches Engram sin reentrenar el modelo base.

## Benchmarks y rendimiento

Los datos disponibles son medidas de la propia model card frente al modelo profesor BF16 (autodistilacion) y frente a Q8_0 (referencia). No se han publicado resultados de benchmarks generales estandar (MMLU, HumanEval, GSM8K u otros) en la informacion proporcionada.

| Metrica | Q8_0 (referencia) | v1 (PTQ en una pasada) | v2 (Block-64 GPTQ + autodistilacion KL) |
|---|---:|---:|---:|
| Divergencia KL con el profesor (32 conversaciones, 1.933,7 tokens; menor es mejor) | no disponible | 0,2620 | **0,0722** (-72,44 %; Stage 2 GPTQ: 0,1001) |
| Coincidencia Top-1 con el profesor | no disponible | 71,41 % | **83,90 %** (+12,49 pp; Stage 2 GPTQ: 80,91 %) |
| Coincidencia Top-5 con el profesor | no disponible | 94,85 % | **99,23 %** (+4,38 pp) |
| PPL de 8 escenas no vistas de roleplay (llama-perplexity, -c 512) | 3,7076 ± 0,3686 | 4,2691 ± 0,4284 | **4,1591 ± 0,4067** (-0,1100) |
| Pruebas de estres en japones (10 escenarios, llama-server) | 10/10 | 10/10 | **10/10** |

Notas: los intervalos de confianza de PPL de v1 y v2 se solapan parcialmente. La model card senalab que, bajo la restriccion de 2 bits estrictos, la preservacion del dialecto de Kansai y el reparto de turno entre tres interlocutores pueden ser mas suaves que con Q8_0.

## Requisitos de hardware

- VRAM estimada segun la model card: 11,885 GiB de pico reservado en inferencia y LoRA (las 23 capas MoE en diseno de GPU unica); 14,582 GiB para calibracion EngramEdit; presupuesto objetivo de 15,0 GiB de VRAM (parametro vram_budget_gib=15.0).
- Modo con presupuesto de 8,0 GiB: configuracion --vram-budget-gib 7.3 con 4/23 capas en GPU y 19/23 en CPU-SIMD; pico de VRAM de 5,201 GiB en dialogo y 6,307 GiB con EngramEdit aplicado.
- GPU compatibles: las pruebas documentadas usan Google Colab T4 (16 GiB) y el autor recomienda el motor Edama Studio con backend CUDA (uv pip install --torch-backend=cu128 en Windows). No hay datos especificos de A100, H100 o RTX 4090 en la model card.
- Cabe en GPU consumer: T4 (si, con las 23 capas a 15 GiB); no se indica el resultado en RTX 4090 ni en otras GPUs consumer.
- Opciones de despliegue: Edama Studio (motor hibrido propio, Apache-2.0, commit 765570b o posterior); llama-server y llama-perplexity para las pruebas y medicion; Google Colab con el notebook incluido; transformers con el paquete edama_ft del repo (subdirectorio kit); build de kernels AVX2+FMA y Rust thread pool en CPU.
- Rendimiento medido en modo hibrido con presupuesto de 8 GiB: 9,26–14,07 tok/s de decodificacion en turnos calido; TTFT 1,81–1,95 s.
- Tamanio de repo: 13,1 GB (pesos safetensors en 3 shards); adaptadores LoRA de ~90 MB (r=32); parche Engram ~560 MB.
- Dependencias: build-essential y python3-dev en Ubuntu/WSL2; CPU con AVX2 y FMA para el camino CPU.

## Comparativa con modelos similares

No se dispone de datos objetivos de modelos comparables en la informacion proporcionada. La unica referencia interna es la propia familia edama-petit y sus variantes de cuantizacion:

| Modelo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| edama-petit-0.1-31b-a3b-roleplay-ja-ternary (v2) | 31b total / 3b activos (segun ID, no verificado) | no disponible | 10/10 pruebas de estres; PPL 4,1591; KL 0,0722 con el profesor | Apache-2.0 |
| edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja (base 16 bits) | 31b / 3b (segun ID) | no disponible | no disponible | Apache-2.0 |
| Variante Q8_0 de referencia | no disponible | no disponible | PPL 3,7076 | no disponible |
| Modelos competidores del segmento roleplay japones | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Alucinacion: no hay datos de evaluacion en la model card; como modelo conversacional de rol, es esperable que invente detalles fuera del contexto, especialmente cuando no esta respaldado por un parche Engram.
- Dialectos y matices: bajo la restriccion de 2 bits estrictos, la model card reconoce que la preservacion del dialecto de Kansai y la interlocucion entre tres personajes pueden ser mas suaves que con Q8_0.
- Calidad frente a cuantizacion: la PPL es 4,1591 frente a 3,7076 con Q8_0, y los intervalos de confianza de v1 y v2 se solapan; la mejora por destilacion KL no equivale a la calidad en precision completa.
- Idiomas: solo ja y en; no consta soporte para castellano ni otros idiomas.
- Personaje: el modelo base y el adaptador edama-rp-engram no contienen personalidad de ningun personaje; sin un system prompt, un parche Engram o un LoRA, el estilo de habla puede derivar en conversaciones largas. La model card recomienda generar un dataset de tono de habla de 30 a 200 conversaciones para fijar primera persona y estilo.
- Sobreajuste en EngramEdit: si se incrementan los pasos de edicion sin verificacion de parafrasis (eval_paraphrases), se produce repeticion al final de las respuestas; se recomienda usar pasos de 10 a 20.
- Repeticion: en los ejemplos documentados se usa repetition_penalty=1.06 para evitar la repeticion de frases concretas.
- Licencia: Apache-2.0 permite uso comercial, pero el aviso debe conservarse y no se han verificado restricciones adicionales en la model card.
- Hardware: el modo con presupuesto de 8 GiB requiere compilar kernels nativos (C++17 y Rust, AVX2+FMA) y tiene una latencia TTFT cercana a 2 s; no se ha verificado el rendimiento en GPUs distintas de T4.
- El identificador del repositorio indica 31b-a3b, pero el recuento de parametros no esta verificado; las estimaciones de VRAM no deben derivarse solo del nombre.

## Enlaces

- Hugging Face: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-ternary
- Modelo base: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja
- Repositorio Edama Studio: https://github.com/yebisu0529-ship-it/edama-studio
- Notebook de Google Colab: https://colab.research.google.com/huggingface/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-ternary/blob/main/colab/edama_quantized_colab_ja.ipynb
- Guia de personajes (CHARACTER_GUIDE_JA.md): https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-ternary/blob/main/CHARACTER_GUIDE_JA.md
- Guia para agentes de IA (AI_AGENT_HOWTO_JA.md): https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-ternary/blob/main/AI_AGENT_HOWTO_JA.md

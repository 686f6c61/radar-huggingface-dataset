# StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-gguf

## Resumen

`edama-petit-0.1-31b-a3b-roleplay-ja-gguf` es un paquete de cuantizaciones GGUF del modelo `StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja`, publicado por el usuario `StudioYebisu-ship-it`. Se trata de un modelo de generacion de texto especializado en roleplay y chat de personajes en japones (con soporte secundario de ingles), orientado a que el usuario inyecte la personalidad mediante prompt de sistema (`-sys`) en lugar de fijarla en los pesos.

El modelo tiene 31.224.242.496 parametros totales con arquitectura `nemotron_h_moe` (hibrida Mamba/MoE), lo que indica aproximadamente 3B de parametros activos por token segun el sufijo `a3b`, y una longitud de contexto declarada de 262.144 tokens. El paquete incluye cinco variantes de cuantizacion (Q8_0, MXFP4_MOE, Q4_0 y dos generaciones de una version ternaria estricta `TQ2_0-Ternary`), desde 30,9 GiB hasta 9,55 GiB, lo que permite ejecutarlo en GPUs de consumo como una T4 de Colab.

Su relevancia practica esta en la combinacion de contexto muy largo, un modo ternario estricto de ~2,6 bits por peso con auditoria de codigos verificada y un ecosistema de herramientas propio (Edama Studio) para inferencia hibrida CPU/GPU con presupuestos de VRAM ajustados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `nemotron_h_moe` (hibrida Mamba / MoE), verificado en metadatos GGUF |
| Parametros totales | 31.224.242.496 |
| Parametros activos | no disponible (el sufijo `a3b` sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q8_0, MXFP4_MOE, Q4_0 (con Q4_1 en `blk.1` y `blk.3`), TQ2_0-Ternary (v1 y v2) |
| Idiomas soportados | ja, en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (401 tensores, tipo `GGML_TYPE_Q2_0`, type 42, para la variante ternaria) |

Detalles adicionales verificados en metadatos: tokenizer `gpt2` con pre-tokenizador `starcoder`, `bos_token_id = 0`, `eos_token_id = 65001` (`<|im_end|>`), `padding_token_id = 1`. En la variante ternaria, las capas no expertas (Attention, SSM, Shared Expert, Embedding, Output) se mantienen en Q8_0 y los Norm y Router en F32.

## Arquitectura y entrenamiento

La arquitectura es `nemotron_h_moe`, una combinacion de capas Mamba (SSM) y capas MoE con atencion, tal como declaran las etiquetas y los metadatos del GGUF. `hidden_size = 2688` y `moe_intermediate_size = 1856`, dimensiones que no son multiplos de 256, por lo que las cuantizaciones estandar por bloques de 256 (`TQ1_0`, `TQ2_0`, `Q*_K`, `IQ*`) caen en un fallback silencioso dentro de `llama.cpp`. El autor resuelve esto empleando un formato de bloque de 64 (`GGML_TYPE_Q2_0`, type 42, `llama_ftype=41`) en el que todas las dimensiones son divisibles.

La variante ternaria v2 se obtuvo mediante GPTQ ternario secuencial por bloques de 64 (`{-1, 0, +1}`) seguido de una destilacion por KL self-distillation Top-128 con datos auto-generados por el modelo profesor BF16, sin uso de datos externos. La auditoria sobre los 29.374.808.064 elementos de expertos enrutados reporta 8.028.699.042 con codigo `-1` (27,332 %), 13.330.506.290 con codigo `0` (45,381 %), 8.015.602.732 con codigo `+1` (27,287 %) y 0 codigos ilegales (`+2`). No se indica en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en japones (foco principal) e ingles.
- Roleplay y chat de personajes: la personalidad no esta fijada en los pesos y se define mediante prompt de sistema (`-sys`) en `llama.cpp`, LM Studio o KoboldCpp.
- Contexto de 262.144 tokens, util para conversaciones multi-turno largas y fijacion de rasgos de personaje en hilos extensos.
- Personalizacion en tres niveles: prompt de sistema (0 min), memoria externa `EngramEdit` en formato JSON (minutos) y LoRA de personaje entrenada sobre el kit PyTorch (10-30 min).
- Compatibilidad con el formato de produccion `apache-2.0` y endpoint-compatible segun las etiquetas del Hub.
- Cuantizacion extrema (2,627 bits por peso) con decodificacion hibrida CPU/GPU mediante el motor Edama Studio.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Chat de personajes en japones sobre Colab gratuito: la variante `TQ2_0-Ternary` (9,55 GiB) cabe en una T4 de 15 GiB y permite cargar un personaje con `-sys` sin entrenamiento adicional, con un coste de inferencia muy bajo en memoria.
- Personajes persistentes con memoria externa: mediante `EngramEdit` en formato JSON se pueden inyectar nombres propios, objetos y tics de habla sin tocar los pesos, adecuado para personajes curados con fichas estructuradas.
- Sistemas de chat multicanal con contexto extenso: los 262.144 tokens de ventana permiten mantener historiales largos y notas de ambientacion sin truncar, en servicios de conversacion tematica o juegos de texto.
- Prototipado de personajes para videojuegos o novelas visuales: el modelo responde con estilo conversacional y permite iterar sobre el prompt de sistema o generar una LoRA especifica con el kit PyTorch cuando se necesita consistencia en el habla.
- Inferencia con presupuesto estricto de VRAM: con Edama Studio (`--vram-budget-gib 7.3`) solo se residente en GPU ~3,46 GiB (capas no expertas) y los expertos ternarios se calculan en CPU con kernels AVX2+FMA, lo que documenta picos de 5,201 GiB de VRAM y 6,307 GiB tras `EngramEdit`.
- Evaluacion comparativa de tecnicas de cuantizacion extrema: el paquete ofrece variantes Q8_0 (8,507 bpw), MXFP4_MOE (4,508 bpw), Q4_0 (4,551 bpw) y ternaria (2,627 bpw) con perplejidad medida en un conjunto comun de 8 escenas de roleplay, lo que permite reproducir el escalado de calidad frente a compresion.

## Benchmarks y rendimiento

| Variante | Tamano (GiB) | bpw | Formato expertos | PPL 8 escenas (`-c 512`) |
|---|---:|---:|---|---:|
| Q8_0 | 30,924 | 8,507 | Q8_0 (46) | 3,7076 ± 0,3686 |
| MXFP4_MOE | 16,391 | 4,508 | MXFP4 (46) | 1,2394 ± 0,02591 |
| Q4_0 | 16,546 | 4,551 | Q4_0 (44), Q4_1 (2) | 1,2567 ± 0,02786 |
| TQ2_0-Ternary v1 (PTQ, sustituida) | 9,551 | 2,627 | Strict Q2_0 `{-1,0,+1}` (46) | 4,2691 ± 0,4284 |
| TQ2_0-Ternary v2 (destilada) | 9,551 | 2,627 | Strict Q2_0 `{-1,0,+1}` (46) | 4,1591 ± 0,4067 |

Mejora documentada de v2 frente a v1:

| Metrica | v1 (PTQ directo) | v2 (Block-64 GPTQ + KL) |
|---|---:|---:|
| KL de logits del profesor (32 conversaciones, 1.933,7 tokens) | 0,2620 | 0,0722 (-72,44 %) |
| Coincidencia Top-1 con el profesor | 71,41 % | 83,90 % (+12,49 pp) |
| Coincidencia Top-5 con el profesor | 94,85 % | 99,23 % (+4,38 pp) |
| Superacion de 10 escenarios de estres en japones (`llama-server`) | 10/10 | 10/10 |

Notas del autor: los intervalos de error de la PPL en 8 escenas se solapan parcialmente entre v1 y v2. No se publican MMLU, HumanEval, GSM8K ni resultados en benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Variante `TQ2_0-Ternary`: archivo de 9,55 GiB, ejecutable en Colab Free T4 (15 GiB) con `-ngl 99`.
- Variantes `MXFP4_MOE` y `Q4_0`: archivos de 16,391 y 16,546 GiB; requieren GPU de 24 GiB (por ejemplo A10G, L4 o RTX 3090/4090) para cargar completamente en VRAM.
- Variante `Q8_0`: 30,924 GiB; necesita 32 GiB de VRAM o mas (A100 40 GB, H100, o particion completa de una GPU de 48 GB).
- Modo hibrido con Edama Studio: solo las capas no expertas (~3,46 GiB) residen en GPU; con `--vram-budget-gib 7.3` el autor mide un pico de 5,201 GiB en conversacion y 6,307 GiB tras `EngramEdit`. Requiere AVX2+FMA en CPU (x86 moderno).
- Throughput medido en ese modo hibrido: 9,26-14,07 tok/s en decodificacion de un token en fase caliente.
- Opciones de despliegue mencionadas: `llama.cpp`, LM Studio, KoboldCpp y el motor propio Edama Studio (GitHub, Apache-2.0). No se mencionan vLLM, TGI ni Ollama.
- Instalacion de Edama Studio: `sudo apt-get update && sudo apt-get install -y build-essential python3-dev` en Ubuntu/WSL2; `uv pip install --torch-backend=cu128 -e .` en Windows.
- Descarga: `huggingface-cli download` con `--force-download`; ejecucion con `llama-cli -m ... -ngl 99 -c 4096 --temp 0.7`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| edama-petit-0.1-31b-a3b-roleplay-ja-gguf | 31,22 B totales, ~3 B activos (sufijo `a3b`) | 262.144 | Apache-2.0 | Hugging Face, 6.025 descargas |
| edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja (base) | 31,22 B | no disponible | Apache-2.0 | Hugging Face, misma casa |
| Modelo nemotron-h MoE original (base arquitectonico) | no disponible | no disponible | no disponible | no disponible |
| Alternativas de roleplay en japones de 7B-14B | no disponible | no disponible | no disponible | no disponible |

No hay en la informacion disponible datos de modelos comparables concretos ni resultados de benchmarks cruzados.

## Limitaciones y advertencias

- No se documentan sesgos conocidos; el entrenamiento del modelo base y la composicion de datos no se detallan.
- Riesgo de alucinacion propio de un modelo generativo sin datos de evaluacion de factualidad; el foco declarado es roleplay, no conocimiento factual.
- Idiomas: solo ja y en; no se garantiza calidad en castellano ni otras lenguas.
- En la variante ternaria v2, el autor advierte que persisten perdidas de matiz en expresiones finas (mantenimiento de dialectos como kansai-ben o transiciones entre tres interlocutores) respecto a Q8_0.
- Los intervalos de perplejidad de v1 y v2 se solapan; la mejora de calidad en tareas abiertas no esta garantizada fuera de los escenarios evaluados.
- Las cuantizaciones estandar por bloques de 256 (`Q*_K`, `IQ*`, `TQ1_0`, `TQ2_0` clasico) aplican fallback silencioso sobre esta arquitectura: hay que usar las variantes provistas o formatos con bloques divisibles.
- La licencia Apache-2.0 permite uso comercial, pero no se aportan clausulas adicionales sobre el contenido del modelo base ni sobre derechos de personajes generados.
- Requisito especifico del motor hibrido Edama Studio: Python 3-dev y compiladores en Ubuntu/WSL2, o backend CUDA 12.8 en Windows; no es un despliegue de un clic.
- Se recomienda `www` con `765570b` o version posterior del repositorio Edama Studio, segun indica el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-gguf
- Modelo base (kit LoRA de personaje): https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-character-lora-kit-ja
- Repositorio Edama Studio: https://github.com/yebisu0529-ship-it/edama-studio
- Notebook de cuadernizacion en Colab: https://colab.research.google.com/huggingface/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-gguf/blob/main/colab/edama_quantized_colab_ja.ipynb
- Guia de personaje: `CHARACTER_GUIDE_JA.md` (en el repositorio del modelo)
- Guia para agentes de IA: `AI_AGENT_HOWTO_JA.md` (en el repositorio del modelo)

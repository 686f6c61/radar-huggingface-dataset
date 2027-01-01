# reqlez/Qwen4-35B-A3B-Hermux-Dflash2

## Resumen

`Qwen4-35B-A3B-Hermux-Dflash2` es un modelo borrador (*draft model*) de decodificación especulativa desarrollado por el usuario reqlez, no un modelo generativo autónomo. Se ha destilado dentro del propio motor (in-engine) para acelerar la inferencia de `nvidia/Qwen4-35B-A3B-FP4-Local` servido con el adaptador LoRA `reqlez/Qwen4-35B-A3B-Hermux` (orientado a SecOps y Hermes Agent) sobre SGLang.

El artefacto es un `DFlash2DraftModel` de 5 capas, `hidden_size = 2048`, `16` cabezas de consulta y `2` de clave/valor, con `head_dim = 128`, ventana deslizante de `2048` y `block_size = 8`. Contiene 395,16 M de parámetros en `bfloat16` puro (753,71 MiB, 81 tensores) y propone bloques de tokens que el modelo objetivo verifica de forma matemáticamente exacta.

Su relevancia radica en que mejora la aceptación de llamadas a herramientas y el razonamiento en modo *thinking* respecto a borradores genéricos, manteniendo verificación sin pérdida en el objetivo (QA 25/25, contexto largo 40K 4/4, herramientas 5/5). Está publicado bajo licencia Apache-2.0 y su uso está ligado a la pila SGLang con backend de cuantización NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `DFlash2DraftModel` (transformer borrador de 5 capas, `hidden_size = 2048`, 16 Q / 2 KV, `head_dim = 128`, causal, `sliding_window = 2048`, `DFlashGroupedConv` de 2 taps, `CandidateSelector` de rango 256, `block_size = 8`) |
| Parametros totales | 395.158.784 (395,16 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana deslizante de 2048 tokens en el borrador; el modelo objetivo sirve con `ctx = 262144` |
| Tipos de cuantizacion | Pesos del borrador en `bfloat16` puro; el objetivo usa NVFP4 W4A16 con alineación de cabeza de candidatos `4/6` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (`config.json` + `model.safetensors`, 753,71 MiB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `DFlash2DraftModel`: un transformer ligero de 5 capas con atención causal de ventana deslizante (`2048`), 16 cabezas de consulta y 2 de clave/valor, `head_dim = 128` y un token máscara `<|MASK|> = 248077`. Incorpora una convolución agrupada `DFlashGroupedConv` de 2 taps, un selector de candidatos `CandidateSelector` de rango 256 y un `block_size = 8`. Alimenta el borrador con cinco capas de taps del objetivo (`[19, 23, 27, 31, 35]`, entradas SGLang `+1` de HyperConnection `[20, 24, 28, 32, 36]`, 5 × 2048 = 10240 dimensiones).

El entrenamiento parte del modelo `reqlez/Qwen4-35B-A3B-FP4-Dflash2` y destila sobre taps vivos de `FP4-Local + Hermux LoRA`, con pesos maestros en FP32 y autocast BF16. Se usaron 2.480 prompts disjuntos sin fugas (2.400 de entrenamiento y 80 de validación; 65,9 % de pentesting autorizado, SecOps defensivo, llamadas a herramientas y auditoría de código seguro, más 34,1 % de anclaje en código, prosa, herramientas, matemáticas y contexto largo), lo que suma 1,64 M de tokens on-policy y 0 solapamientos de 8-gramas con la evaluación. La receta incluye muestreo por dureza de renovación (`hard_alpha = 0.75`, 2,89× de foco en transiciones de las etiquetas think y prosa de SecOps), cribado exacto de candidatos `W4A16 NVFP4 4/6` con Marlin, mezcla unaria `ste_mix = 0.35`, soft-KL Top-32 (`kl = 0.90`, `kl_temp = 0.90`, `gamma = 4.0`), pérdida estricta de `CandidateSelector` (`kl_sel = 0.80`), L2-SP desacoplado (`sp = 0.05`), EMA (`0.992`) y WiSE-FT por renovación armónica (`alpha = 0.85`).

## Capacidades

- Aceleración de decodificación especulativa: propone bloques de 8 tokens verificados por el modelo objetivo sin pérdida matemática.
- Alineación con el stack de cuantización NVFP4: su cabeza de candidatos coincide con la codificación `W4A16 NVFP4 4/6` de Marlin del objetivo.
- Mejora específica en tool calling de Hermes: aceptación de llamadas a herramientas +44,5 % en `H_C_hermes_tools` y +54,8 % en `H_tool_calling` frente a borradores genéricos.
- Mejora en modo *thinking* con muestreo (`T = 0.6`): aceptación de 3,0570 a 3,3517 (+9,6 %).
- Soporte de contexto largo en la decodificación verificada: 438,1 tok/s con 24.018 tokens de entrada frente a 392,8 tok/s.
- Compatibilidad con LoRA activado en SGLang (`--enable-lora --lora-paths hermux=...`).
- Integración con SGLang mediante `--speculative-algorithm DFLASH`, `--speculative-dflash-block-size 8`, `--speculative-draft-attention-backend trtllm_mha` y `SGLANG_OPT_DFLASH_NVFP4_HEAD=1`.
- No genera respuestas por sí solo fuera del esquema de verificación del modelo objetivo.

## Casos de uso

- Inferencia de agentes de ciberseguridad: servir el objetivo `Qwen4-35B-A3B-FP4-Local` con el LoRA Hermux y este borrador permite reducir latencia en flujos SecOps con llamadas a herramientas, donde la aceptación sube un 44,5 %.
- Asistentes de código en producción con ventana larga: con 24K tokens de entrada, el borrador aporta 438,1 tok/s de decodificación, adecuado para revisiones de repositorios y auditorías de parches.
- Despliegue en una única RTX 5090 (32 GB): la combinación objetivo + LoRA + borrador cabe en una GPU de consumo, lo que permite entornos de desarrollo locales con el perfil `qwen4-hermux`.
- Revisión automatizada de código abierto de seguridad: el corpus de destilación cubre auditorías de código OSS de más de 2K tokens, por lo que el borrador propone con alta aceptación en regiones de análisis de código.
- Pipelines de atención al cliente con concurrencia: con `bs = 4` y 80 prompts se alcanzan 813,7 tok/s (+2,7 % frente al borrador base).
- Generación con muestreo estocástico: con `T = 0.6`, la aceptación sube un 9,6 % en modo razonamiento, útil en tareas creativas o exploración de soluciones.
- Evaluación de cadenas de herramientas multi-paso (Hermes): las métricas `H_tool_calling` de 5,278 confirman una longitud media de bloque aceptado superior a 5 tokens en tareas de llamadas a herramientas.

## Benchmarks y rendimiento

Validación en directo sobre RTX 5090 (32 GB) con SGLang (`--kv-cache-dtype fp4_e4m3_block16`, `--moe-runner-backend marlin`, `--speculative-algorithm DFLASH`), objetivo `nvidia/Qwen4-35B-A3B-FP4-Local` + LoRA Hermux, 80 prompts greedy y 16 muestreados con `T = 0.6`, lote 4:

| Borrador | Hermux `T = 0.0` `accept_len` | `bs = 4` tok/s | `T = 0.6` `accept_len` | `H_C_hermes_tools` | `H_tool_calling` | `H_D_long_controls` | `harm_AL` / `arith_AL` offline (6.515 bloques) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `RadixArk/Qwen4-35B-A3B-Dflash2` | 3,2912 | 792,4 | 3,0570 | 2,911 | 3,410 | 3,982 | 2,3595 / 3,9495 |
| `KyokoTanaami/Universal-Qwen4-35B-A3B-DFlash2` | 3,2607 | 789,5 | 3,0852 | 4,259 | 5,243 | 3,809 | 2,3815 / 4,0103 |
| `reqlez/Qwen4-35B-A3B-FP4-Dflash2` (sin LoRA) | 3,3609 | 802,4 | 3,1623 | 3,744 | 4,754 | 4,054 | 2,4092 / 4,0091 |
| `reqlez/Qwen4-35B-A3B-Hermux-Dflash2` (este) | 3,3728 | 813,7 | 3,3517 | 4,207 | 5,278 | 4,342 | 2,4437 / 4,0763 |

Suite nativa de producción (`ctx = 262144`):

| Métrica | Borrador RadixArk | Hermux-Dflash2 | Delta |
| --- | ---: | ---: | ---: |
| Decodificación con 24.018 tokens de entrada | 392,8 tok/s | 438,1 tok/s | +45,3 tok/s (+11,5 %) |
| Prefill con 24.018 tokens de entrada | 17.054,4 tok/s | 17.112,8 tok/s | +58,4 tok/s |
| Concurrencia `bs = 4`, 80 prompts | 792,4 tok/s | 813,7 tok/s | +21,3 tok/s (+2,7 %) |
| Puerta de capacidad endurecida | PASS | 100 % PASS (QA 25/25, long 3/3, det 3/3, thinking 2/2, tools 5/5, vision 3/3, long40k 4/4, conc 8/8) | Sin pérdida |

Fidelidad de verificación declarada por el autor: Top-20 logprob top-1 = 100,0 % y KL media = 0,0095. No se han publicado métricas clásicas de calidad (MMLU, HumanEval, GSM8K) en la información disponible, porque el borrador no es un modelo evaluable de forma autónoma.

## Requisitos de hardware

- El borrador pesa 753,71 MiB en `bfloat16`, por lo que su huella de VRAM es pequeña; debe sumarse a la del objetivo `nvidia/Qwen4-35B-A3B-FP4-Local` cuantizado en NVFP4 y el LoRA Hermux (`r = 64`).
- GPU validada: NVIDIA GeForce RTX 5090 (32 GB), con `--kv-cache-dtype fp4_e4m3_block16` y `--moe-runner-backend marlin`. Cabe en una GPU de consumo de gama alta.
- El modo `--speculative-draft-attention-backend trtllm_mha` y el backend Marlin NVFP4 implican dependencia de kernels CUDA/TRT-LLM en la GPU, por lo que no es trasladable a CPU en esta configuración.
- Opciones de despliegue: SGLang únicamente (carpeta `library_name: sglang`); no se documentan pesos GGUF ni compatibilidad con llama.cpp, Ollama o TGI.
- Rendimiento medido: 813,7 tok/s con `bs = 4` y 438,1 tok/s de decodificación con 24.018 tokens de prompt; el prefill alcanza 17.112,8 tok/s en ese mismo escenario.
- No se han publicado mediciones de latencia por token ni de memoria pico total en la información disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/ventana | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `reqlez/Qwen4-35B-A3B-Hermux-Dflash2` | Borrador DFlash2 para objetivo + LoRA Hermux | 395,16 M | Ventana deslizante 2048; objetivo 262.144 | 813,7 tok/s `bs=4`; `H_tool_calling` 5,278 | Apache-2.0 | Hugging Face, 0 descargas |
| `reqlez/Qwen4-35B-A3B-FP4-Dflash2` | Borrador DFlash2 para objetivo sin LoRA | 395,16 M (misma familia) | Ventana deslizante 2048; objetivo 262.144 | 802,4 tok/s `bs=4`; `H_tool_calling` 4,754 | Apache-2.0 | Hugging Face |
| `RadixArk/Qwen4-35B-A3B-Dflash2` | Borrador genérico | No disponible en la información | No disponible | 792,4 tok/s `bs=4`; `H_tool_calling` 3,410 | No disponible | Hugging Face |
| `KyokoTanaami/Universal-Qwen4-35B-A3B-DFlash2` | Borrador universal (S1) | No disponible en la información | No disponible | 789,5 tok/s `bs=4`; `H_tool_calling` 5,243 | No disponible | Hugging Face |

## Limitaciones y advertencias

- Es un modelo borrador, no un modelo de chat: solo resulta válido acoplado a `nvidia/Qwen4-35B-A3B-FP4-Local` y, para obtener las cifras publicadas, con el LoRA `reqlez/Qwen4-35B-A3B-Hermux` activado.
- La calidad final de la salida depende del objetivo; el borrador no corrige errores del modelo base, solo propone tokens que se verifican.
- Depende de infraestructura muy específica: SGLang, backend Marlin NVFP4, `trtllm_mha` y kernels CUDA en RTX 5090; los resultados no se extrapolan a otras GPU o backends.
- El contexto del borrador está limitado a una ventana deslizante de 2048, aunque el objetivo sirva 262.144 tokens.
- No se documentan idiomas soportados; la evaluación del corpus incluye inglés y código, pero no hay validación multilingüe publicada.
- El autor no reporta sesgos conocidos ni tasas de alucinación, porque no genera respuestas sin verificación.
- Licencia Apache-2.0: permite uso comercial, pero el uso debe respetar las licencias del objetivo `nvidia/Qwen4-35B-A3B-FP4-Local` y del LoRA Hermux.
- Modelo recién publicado (0 descargas, 0 likes), sin validación independiente de terceros.
- Los datos de aceptación provienen de un conjunto de 80 prompts held-out, por lo que pueden no generalizar a dominios distintos de SecOps y código.
- El archivo `config.json` y los pesos están pensados como reemplazo directo (*drop-in*) en la configuración del objetivo; un desajuste de versión de SGLang puede invalidar la alineación de la cabeza `NVFP4 4/6`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reqlez/Qwen4-35B-A3B-Hermux-Dflash2
- Modelo base: https://huggingface.co/reqlez/Qwen4-35B-A3B-Hermux
- Objetivo: https://huggingface.co/nvidia/Qwen4-35B-A3B-FP4-Local
- Borrador padre (etapa 1): https://huggingface.co/reqlez/Qwen4-35B-A3B-FP4-Dflash2
- Borrador comparable `RadixArk/Qwen4-35B-A3B-Dflash2`: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Borrador comparable `KyokoTanaami/Universal-Qwen4-35B-A3B-DFlash2`: https://huggingface.co/KyokoTanaami/Universal-Qwen4-35B-A3B-DFlash2

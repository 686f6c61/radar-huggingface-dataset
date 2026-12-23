# scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8-v2

## Resumen

`Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8-v2` es un modelo borrador (draft model) especializado en decodificacion especulativa, publicado por el usuario `scoltzero` en Hugging Face. No es un modelo de lenguaje autonomo: se ejecuta junto al modelo objetivo `Qwen4-35B-A3B-MIVFP4e` dentro del runtime `ninfer-metal`, orientado a Apple Silicon (Metal 4, M5, NAX). Su funcion es proponer tokens candidatos que el modelo objetivo verifica, acelerando la generacion sin alterar la distribucion de salida del modelo objetivo.

La variante `v2` corresponde a un checkpoint destilado de forma auto-supervisada (self-distilled) a partir de `scoltzero/Qwen4-35B-A3B-DFlash2-v2`, entrenado sobre unas 30.000 trayectorias nativas de razonamiento (etiquetas think), codigo y llamadas a herramientas generadas por el propio Qwen4-35B-A3B-MIVFP4e. El artefacto esta empaquetado en formato `.miv` v2.1 con cuantizacion Q8 (8,5 bits efectivos por peso, SQNR agregado de 45,188 dB) y ocupa aproximadamente 524 MiB.

Su relevancia es acotada pero tecnica: mejora la longitud de aceptacion en cargas de razonamiento con `enable_thinking=true` y lote `B=1` frente a la variante `v1`, mientras que `v1` sigue siendo superior en codigo, matematicas, decodificacion determinista `T=0` y concurrencia `B>=2`. El autor recomienda descargar ambas variantes y usar la politica `auto`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador DFlash2 sobre transformer con 5 capas GQA causales; contrato SpecForge con `block_size = 8`, `sliding_window = 2048` |
| Parametros totales | no disponible (el repo pesa 0,5 GB y el contenedor `.miv` 549.538.304 bytes, pero no se declara el numero de parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens en la configuracion de ejemplo del runtime (`--max-context 262144`); ventana deslizante del borrador de 2.048 |
| Tipos de cuantizacion | Q8 en contenedor `.miv` v2.1 (`oq_affine_q8_g64_bf16_v1` pre-tiled en `oq_nax_lane_g64_v2` + `direct_bf16_v1`); 8,5 bits efectivos por peso; SQNR agregado 45,188 dB; `fwht64_objects = 0`; `spinquant_r1_applied = false` |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; las trazas de entrenamiento incluyen al menos ingles y chino, segun los benchmarks `zh_think`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.miv` v2.1 (NAX pre-tiled Q8), libreria `ninfer-metal`; maestros BF16 disponibles en los repos base |

## Arquitectura y entrenamiento

El borrador emplea una arquitectura DFlash2 con 5 capas GQA causales (`is_causal = true`), `block_size = 8` y `sliding_window = 2048`. Lee caracteristicas de capas intermedias del modelo objetivo en `target_layer_ids = [19, 23, 27, 31, 35]` (correspondientes a las capas post-PLE `attn_hc_read` [20, 24, 28, 32, 36] en la nomenclatura de SpecForge), con un selector de rango 256 y `selector_top_k = 16`. Los embeddings de entrada (`embed_tokens`) y la cabeza de salida (`lm_head`) del modelo objetivo se mantienen congelados.

El entrenamiento parte de `RadixArk/Qwen4-35B-A3B-Dflash2`, pasa por `incoai/Qwen4-35B-A3B-DFlash2` y llega al maestro BF16 `scoltzero/Qwen4-35B-A3B-DFlash2-v2`, afinado sobre aproximadamente 30.000 trayectorias nativas con etiquetas think, codigo y tool calls generadas por el modelo objetivo. El empaquetado Q8 es sin perdida declarada (`SQNR = 45.188 dB`, `0 FWHT64`). El contrato de decodificacion especulativa incluye arboles híbridos de 16 filas y `DraftAhead`, con verificacion que mantiene `KL == 0` y `Passkey 9/9` respecto al modelo objetivo.

## Capacidades

- Decodificacion especulativa de tokens en bloque (`block_size = 8`) para el modelo objetivo Qwen4-35B-A3B-MIVFP4e.
- Especializacion en trayectorias de razonamiento con etiquetas think (`enable_thinking=true`), donde supera a `v1` en longitud de aceptacion.
- Soporte de flujos de tool calling y agentes: el benchmark `W3` (Claude Code Tool Flow) registra 11/11 con 11,35 s y una tasa de acierto del 90,9 % (p50 169,6 ms).
- Integracion con politica dual `--draft-policy auto`, que alterna entre `v1` y `v2` segun la carga.
- No genera texto de forma autonoma; no es un modelo de chat ni de instrucciones.
- No dispone de vision, audio ni capacidades multimodales declaradas.

## Casos de uso

- Aceleracion de razonamiento interactivo en local: con `enable_thinking=true` y un unico usuario (`B=1`), seleccionar `v2` eleva la longitud de aceptacion a 3,0274 frente a 2,9008 de `v1` (+4,4 %) y anade entre 8,7 y 11,6 tok/s en razonamiento extendido.
- Asistentes de codigo en Apple Silicon: desplegado con `ninfer-metal-serve` sobre un Mac con M5 Ultra, el par objetivo+borrador sirve peticiones de generacion de codigo con prefill de 4K a 12.251 tok/s y contexto de hasta 262.144 tokens.
- Flujos agente con llamadas a herramientas: el borrador mantiene 11/11 en el flujo de tool calls de Claude Code con latencia p50 de 169,6 ms, adecuado para pipelines de agentes que encadenan decenas de pasos.
- Servicio concurrente de baja escala: con `B=4` y la politica `auto` (que deriva a `v1`), el sistema alcanza 572,60 tok/s con longitud de aceptacion 2,6357, util para equipos pequenos que comparten un unico Mac de 256 GiB.
- Evaluacion de tecnicas de decodificacion especulativa: el artefacto sirve como referencia reproducible para investigar destilacion auto-supervisada de borradores y su efecto en la longitud de aceptacion por tipo de carga.
- Despliegue de bajo consumo en memoria unificada: el borrador ocupa 524 MiB y el residente total se mantiene entre 41,1 y 47,2 GiB en flujo unico, lo que permite ejecutar el par completo en un solo equipo sin GPU dedicada.
- Validacion de integridad de inferencia: al mantener `KL == 0` y `Passkey 9/9`, es adecuado para entornos donde se exige que la aceleracion no altere la distribucion del modelo objetivo.

## Benchmarks y rendimiento

Resultados verificados en Apple M5 Ultra (80-GPU, 256 GiB UMA) con `Qwen4-35B-A3B-MIVFP4e` y KV `affine4_g128`:

| Metrica | `v2` (este repo) | `v1` (`incoai-Q8`) | Notas |
|---|---:|---:|---|
| `W2_SEEDED` AL (Thinking) | 3,0274 | 2,9008 | Gana `v2` (+4,4 %) |
| `w2_extra` razonamiento extendido | 290,9 / 288,3 tok/s | 281,7 / 276,7 tok/s | Gana `v2` (+8,7 a +11,6 tok/s) |
| `W1_SEEDED` AL (codigo/matematicas) | 4,3718 | 4,5823 | Gana `v1` (+4,8 %) |
| `W3` tool flow | 11,35 s (11/11) | 11,30 s (11/11) | Empate |
| `W4` `T=0` AL (3 rondas) | 4,4435 (466,6 tok/s) | 6,1021 (587,5 tok/s) | Gana `v1` (+37,3 % AL) |
| `Conc B=4` (mediana 3 rondas) | 547,15 tok/s (AL 2,5436) | 572,60 tok/s (AL 2,6357) | Gana `v1` (+4,7 %) |
| Integridad sin perdida | Passkey 9/9, KL == 0 | Passkey 9/9, KL == 0 | `2x Cold T=0` bit-identico por borrador |
| Prefill 4K / 64K / 256K | 12.251 / 11.105 / 10.151 tok/s | — | Mismo stack de prefill del objetivo |
| UMA residente / pico | 41,1-47,2 GiB flujo unico | pico `B=4` 52,04 GiB | Slab KV dinamico Stage 6D |

Ganancias de aceptacion sin varianza en trayectorias fijas frente a `incoai-Q8`: `Val150 th_AL` 5,0388 a 5,0987; `ValLong60 th_AL` 4,8891 a 5,0102 (+0,1211); `ValLong60 code_t00` 5,1828 a 5,2375; `w1_rust AL_t00` 4,167 a 4,350; `w2_raft` 3,293 a 3,446; `zh_think` 2,383 a 2,450.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de calidad del modelo objetivo en la informacion disponible.

## Requisitos de hardware

- El borrador ocupa 524 MiB (549.538.304 bytes); el residente total del par objetivo+borrador es de 41,1 a 47,2 GiB en flujo unico y 52,04 GiB de pico con `B=4`.
- Hardware verificado: Apple M5 Ultra con 256 GiB de memoria unificada (configuracion de 80 nucleos GPU). Requiere Metal 4 y NAX.
- No hay datos de ejecucion en GPU NVIDIA (A100, H100, RTX 4090) ni en consumer GPU de escritorio: el contenedor `.miv` y la libreria `ninfer-metal` son especificos de Apple Silicon.
- Despliegue mediante `ninfer-metal-serve` o `MIV.app`, con `--spec-backend dflash2`, `--kv-dtype affine4_g128` y `--max-context 262144`.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI, segun la informacion disponible.
- Throughput medido: 466,6 tok/s en `W4` `T=0` (3 rondas) y 547,15 tok/s con `B=4`; prefill de 12.251 tok/s a 4K y 10.151 tok/s a 256K.

## Comparativa con modelos similares

| Modelo | Rol | Tamano | Contexto | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8-v2` (este) | Borrador DFlash2 Q8, self-distilled | 524 MiB | 262.144 (objetivo) | Mejor en `B=1` thinking (+4,4 % AL) | Apache 2.0 | Hugging Face, runtime `ninfer-metal` |
| `scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8-v1` | Borrador DFlash2 Q8, fuente `incoai` | no disponible | 262.144 (objetivo) | Mejor en codigo/matematicas (+4,8 % AL), `T=0` (+37,3 % AL) y `B=4` (+4,7 % tok/s) | Apache 2.0 | Hugging Face |
| `scoltzero/Qwen4-35B-A3B-DFlash2-v2` | Maestro BF16 del que deriva este Q8 | no disponible | no disponible | Referencia sin cuantizar | no disponible | Hugging Face |
| `incoai/Qwen4-35B-A3B-DFlash2` | Borrador BF16 fuente de `v1` | no disponible | no disponible | Base de comparacion de `v1` | no disponible | Hugging Face |
| `RadixArk/Qwen4-35B-A3B-Dflash2` | Borrador BF16 upstream | no disponible | no disponible | Punto de partida de la cadena de fine-tuning | no disponible | Hugging Face |

No se dispone de comparativas con borradores de otros ecosistemas (por ejemplo, EAGLE o Medusa en vLLM) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo `Qwen4-35B-A3B-MIVFP4e` y el runtime `ninfer-metal`, el artefacto no es utilizable.
- Dependencia fuerte de plataforma: solo Apple Silicon con Metal 4 y NAX; no hay soporte documentado para CUDA ni para otros backends.
- La identidad bit a bit en `2x Cold T=0` solo se garantiza dentro del mismo borrador; entre `v1` y `v2` el orden de reduccion en BF16 puede variar en empates cercanos.
- `v2` rinde peor que `v1` en codigo y matematicas (-4,8 % AL), en decodificacion determinista `T=0` (-37,3 % AL) y en concurrencia `B=4` (-4,7 % tok/s); usar solo `v2` degrada esas cargas.
- La ganancia de aceptacion depende del ancho del arbol especulativo `W` y de la politica de borrador; los numeros publicados corresponden a una configuracion concreta de M5 Ultra.
- No se declara lista de idiomas soportados; el soporte multilingue del par depende del modelo objetivo.
- No hay benchmarks de calidad (MMLU, HumanEval, GSM8K) del modelo objetivo en la informacion disponible, por lo que no se puede evaluar su precision intrinseca a partir de esta ficha.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones de los repos base (`RadixArk`, `incoai`) no se detallan en la informacion disponible y conviene verificarlas antes de produccion.
- El modelo tiene 153 descargas y 0 likes en el momento de la consulta: ecosistema muy reducido y poca validacion externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8-v2
- Modelo objetivo: https://huggingface.co/scoltzero/Qwen4-35B-A3B-MIVFP4e
- Variante `v1`: https://huggingface.co/scoltzero/Qwen4-35B-A3B-MIVFP4e-DFlash2-Q8-v1
- Maestro BF16 `v2`: https://huggingface.co/scoltzero/Qwen4-35B-A3B-DFlash2-v2
- Fuente `incoai`: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Upstream `RadixArk`: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime `ninfer-metal`: https://github.com/scoltzero/ninfer-metal

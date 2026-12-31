# reqlez/Qwen4-35B-A3B-FP4-Dflash2

## Resumen

`reqlez/Qwen4-35B-A3B-FP4-Dflash2` no es un modelo generativo completo, sino un modelo borrador (draft model) para decodificacion especulativa de tipo DFlash2, destilado especificamente para acelerar la inferencia de `nvidia/Qwen4-35B-A3B-FP4-Local` (la variante NVFP4 de `Qwen/Qwen4-35B-A3B`) en el motor SGLang. Lo publica el usuario `reqlez` en Hugging Face bajo licencia Apache 2.0, con 0,8 GB de repositorio y 395.158.784 parametros en `bfloat16` puro, repartidos en 81 tensores.

Su funcion es proponer bloques de tokens candidatos que el modelo objetivo verifica de forma matematicamente sin perdidas, de modo que las distribuciones de salida y los resultados de capacidades del modelo objetivo no cambian. Segun la model card, el borrador se distila sobre 2.480 trayectorias reales (1,78 millones de tokens on-policy) que cubren codigo polyglot, prosa tecnica multi-turno, function calling estilo Hermes/JSON, razonamiento STEM y auditoria de codigo y documentos de mas de 2K tokens de contexto.

Es relevante porque aborda un cuello de botella practico: reducir la latencia real (wall-clock) de servir un modelo MoE grande cuantizado a NVFP4 en una GPU de consumo como la RTX 5090, mediante muestreo de bloques por dureza basado en teoria de renovacion y alineacion bit-exacta de la cabeza candidata con el kernel Marlin de SGLang. La model card reporta mejoras de +0,107 a +0,208 en longitud de aceptacion y hasta +39,3 tok/s en concurrencia `bs = 4` frente al drafter de referencia `RadixArk/Qwen4-35B-A3B-Dflash2`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `DFlash2DraftModel`: 5 capas, `hidden_size = 2048`, 16 cabezas Q / 2 KV, `head_dim = 128`, `is_causal = true`, `sliding_window = 2048`, conv agrupada `DFlashGroupedConv` de 2 taps, `CandidateSelector` de rango 256, `block_size = 8`, token `\u003c|MASK|>` con id 248077 |
| Parametros totales | 395.158.784 (395,16 M) |
| Parametros activos | No aplica (el borrador no es MoE; el modelo objetivo `Qwen4-35B-A3B` si es MoE con 35B totales y 3B activos segun su nomenclatura) |
| Longitud de contexto | No especificada de forma independiente; la ventana deslizante del borrador es de 2048 tokens y se ha validado con prompts de hasta 24.018 tokens y pruebas de 40K sobre el modelo objetivo |
| Tipos de cuantizacion | El artefacto se distribuye en `bfloat16` puro (753,71 MiB); el modelo objetivo utiliza NVFP4 (`W4A16 NVFP4 4/6`) y la cache KV `fp4_e4m3_block16` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (`model.safetensors` + `config.json`), libreria `sglang` |

## Arquitectura y entrenamiento

El borrador implementa `DFlash2DraftModel`, una red de 5 capas con atencion causal de 16 cabezas de consulta y 2 de clave/valor, dimension de cabeza 128, ventana deslizante de 2048 y una convolucion agrupada de 2 taps (`DFlashGroupedConv`). Se alimenta de los taps de las capas `[19, 23, 27, 31, 35]` del modelo objetivo (en SGLang, entradas `HyperConnection` +1 en `[20, 24, 28, 32, 36]`, total 5 x 2048 = 10240 valores). Un `CandidateSelector` de rango 256 predice bloques de 8 tokens mediante el token especial `\u003c|MASK|>` (id 248077). El checkpoint padre es `incoai/Qwen4-35B-A3B-DFlash2`, derivado a su vez de `RadixArk/Qwen4-35B-A3B-Dflash2`.

La destilacion usa pesos maestros en FP32 con autocast BF16 y un muestreo de bloques por dureza basado en teoria de renovacion (`hard_alpha = 0.75`), con un enfoque 2,89x mayor en transiciones de alta entropia (cambios entre etiquetas think y prosa) que dominan la latencia armónica. La alineacion con la cabeza candidata se hace de forma bit-exacta respecto al kernel `W4A16 NVFP4 4/6` de SGLang (`SGLANG_OPT_DFLASH_NVFP4_HEAD=1`, cribado Marlin con re-escoro denso BF16 Top-32), e incluye un blend de cabeza unaria `ste_mix = 0.35`. Las perdidas son Top-32 soft-KL (`kl = 0.90`, `kl_temp = 0.90`, `gamma = 4.0`), perdida `CandidateSelector` con candidatos cubiertos estrictamente (`kl_sel = 0.80`) y regularizacion L2-SP desacoplada (`sp = 0.05`) con EMA (`0.992`). La seleccion de cuenca se hace con WiSE-FT de renovacion armonica. El corpus consta de 2.480 prompts sin fuga (2.400 entrenamiento / 80 validacion): 48,0 % codigo polyglot y OSS de mas de 2K tokens, 26,2 % prosa multi-turno y larga, 16,1 % tool calling y 9,7 % matematicas, con 1,78 M de tokens on-policy y 0 solapamientos de 8-gramas con evaluacion.

## Capacidades

- Decodificacion especulativa de bloques de 8 tokens para el modelo objetivo `nvidia/Qwen4-35B-A3B-FP4-Local` en SGLang (`--speculative-algorithm DFLASH`, `--speculative-dflash-block-size 8`).
- Verificacion sin perdidas: la model card indica que las distribuciones y los benchmarks de capacidades del objetivo se mantienen identicos (`QA 25/25`, `long-context 40K 4/4`, `tools 5/5`, `vision 3/3`, `determinism 3/3`).
- Destilado para trayectorias de programacion polyglot, prosa tecnica multi-turno, function calling Hermes/JSON, razonamiento STEM y auditoria de codigo y documentos de contexto largo (> 2K).
- Soporte de backend de atencion `trtllm_mha` para el borrador y alineacion con `--moe-runner-backend marlin`.
- Compatibilidad directa con `Qwen/Qwen4-35B-A3B` segun la model card.
- Capacidades de vision, thinking y tool calling mencionadas en el harness de evaluacion se refieren al modelo objetivo verificado con este borrador, no a una capacidad generativa autonoma del borrador.
- Capacidades multilingues: no disponible (idiomas no listados).

## Casos de uso

- Servicio de inferencia de baja latencia en una sola GPU de consumo: desplegar `Qwen4-35B-A3B-FP4-Local` en una RTX 5090 (32 GB) con este borrador para reducir el tiempo por token en decodificacion; la model card reporta 519,3 tok/s en `bs = 1` frente a 517,1 tok/s del drafter de referencia, con TTFT de 65,6 ms.
- Batching concurrente en produccion: atender varias sesiones simultaneas (`bs = 4`) aprovechando la mejora reportada de +39,3 tok/s (851,1 tok/s agregados, 212,8 tok/s por flujo frente a 811,8 del drafter base).
- Asistentes de programacion sobre repositorios: la dieta de destilacion tiene un 48 % de codigo polyglot y OSS de mas de 2K tokens, lo que aumenta la aceptacion en generacion y edicion de codigo (puntuacion `S_long_context_code` de 3,678 frente a 3,357 del drafter de referencia).
- Agents con function calling y JSON estructurado: la puntuacion `S_tool_calling` reportada es 4,723 frente a 3,965 del drafter base, lo que reduce latencia en flujos de agentes con muchas llamadas a herramientas.
- Auditoria de documentos y codigo de contexto largo: con prompts de hasta 24.018 tokens la decodificacion alcanza 450,4 tok/s y el prefill 18.156,8 tok/s, con una puerta de calidad `long40k 4/4`.
- Chat multi-turno con razonamiento intermedio: el muestreo por dureza concentra el esfuerzo en las transiciones de prosa y de etiquetas think, que son las que dominan la latencia percibida (`S_general_multiturn` de 2,767 frente a 2,633).
- Entornos con requisitos de determinismo: la model card reporta paridad en modo `det = true` (303,0 tok/s con 7,79 ms por paso frente a 306,6 tok/s del drafter base), lo que permite usar decodificacion especulativa en pipelines que exigen salidas reproducibles.
- Despliegue junto al LoRA `reqlez/Qwen4-35B-A3B-Hermux`: existe un borrador companion especifico para ese caso (`reqlez/Qwen4-35B-A3B-Hermux-Dflash2`) en lugar de este checkpoint.

## Benchmarks y rendimiento

Validacion held-out en RTX 5090 (32 GB) con SGLang: 80 prompts greedies y 16 con muestreo `T = 0.6`, `bs = 4`.

| Drafter | `accept_len` stock `T = 0.0` | tok/s stock `bs = 4` | `accept_len` `T = 0.6` | `S_general_multiturn` (prosa) | `S_tool_calling` | `S_long_context_code` | `harm_AL` / `arith_AL` offline (6.946 bloques) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `RadixArk/Qwen4-35B-A3B-Dflash2` | 3,6538 | 866,4 | 3,5267 | 2,633 | 3,965 | 3,357 | 2,5775 / 4,3861 |
| `KyokoTanaami/Universal-Qwen4-35B-A3B-DFlash2` (S1) | 3,6839 | 877,1 | 3,7099 | 2,634 | 4,598 | 3,466 | 2,6107 / 4,4439 |
| `reqlez/Qwen4-35B-A3B-FP4-Dflash2` (este) | 3,7605 (+0,107) | 885,4 (+19,0) | 3,7348 (+0,208) | 2,767 (+0,134) | 4,723 (+0,758) | 3,678 (+0,321) | 2,6603 / 4,4741 |

Suite nativa de produccion (`hermux bench` y `hermux eval --long`, perfil `qwen4`/`dflash2`, `ctx = 262144`):

| Metrica | Drafter stock `RadixArk` | Este drafter | Delta |
|---|---:|---:|---:|
| Corto `bs = 1` (mediana de 3 prompts x 3 pasadas) | 517,1 tok/s (66,4 ms TTFT) | 519,3 tok/s (65,6 ms TTFT) | +2,2 tok/s |
| Concurrente `bs = 4` (3 pasadas, 256 tok por flujo) | 811,8 tok/s (203,0 por flujo) | 851,1 tok/s (212,8 por flujo) | +39,3 tok/s (+4,8 %) |
| Decodificacion en contexto largo (24.018 tokens de prompt) | 445,5 tok/s | 450,4 tok/s | +4,9 tok/s (+1,1 %) |
| Prefill en contexto largo (24.018 tokens de prompt) | 17.907,0 tok/s | 18.156,8 tok/s | +249,8 tok/s |
| Canary determinista (`M <= 8`, `det = true`) | 306,6 tok/s (7,77 ms/paso) | 303,0 tok/s (7,79 ms/paso) | Paridad |
| Puerta de capacidades endurecida (`hermux eval --long`) | PASS | 100 % PASS (`QA 25/25`, `long 3/3`, `det 3/3`, `thinking 2/2`, `tools 5/5`, `vision 3/3`, `long40k 4/4`, `conc 8/8`) | Sin perdidas |

## Requisitos de hardware

- VRAM del borrador: 753,71 MiB en BF16 (repo de 0,8 GB). En la practica es una carga residual sobre el modelo objetivo.
- El modelo objetivo `nvidia/Qwen4-35B-A3B-FP4-Local` en NVFP4 se sirvio en una unica RTX 5090 de 32 GB con `--kv-cache-dtype fp4_e4m3_block16` y `--moe-runner-backend marlin`; la model card no publica requisitos de VRAM para A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, la configuracion reportada es una RTX 5090 (32 GB). No hay datos para GPU con menos VRAM.
- Opciones de despliegue: SGLang, con los flags `--speculative-algorithm DFLASH`, `--speculative-dflash-block-size 8`, `--speculative-draft-attention-backend trtllm_mha`, `--kv-cache-dtype fp4_e4m3_block16`, `--moe-runner-backend marlin` y la variable `SGLANG_OPT_DFLASH_NVFP4_HEAD=1`. La model card no menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento estimado: 519,3 tok/s en `bs = 1`, 851,1 tok/s agregados en `bs = 4`, 450,4 tok/s en decodificacion con 24.018 tokens de prompt y 303,0 tok/s en modo determinista (datos de la model card).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (accept_len `T = 0.0` / tok/s `bs = 4`) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| `reqlez/Qwen4-35B-A3B-FP4-Dflash2` | Drafter DFlash2 para `Qwen4-35B-A3B` NVFP4 | 395,16 M (BF16) | Ventana deslizante 2048 en el borrador; objetivo validado hasta 40K | 3,7605 / 885,4 | Apache 2.0 | Hugging Face, libreria `sglang` |
| `RadixArk/Qwen4-35B-A3B-Dflash2` | Drafter DFlash2 de referencia | No disponible | No disponible | 3,6538 / 866,4 | No disponible en la informacion | Hugging Face |
| `KyokoTanaami/Universal-Qwen4-35B-A3B-DFlash2` (S1) | Drafter DFlash2 universal | No disponible | No disponible | 3,6839 / 877,1 | No disponible en la informacion | Hugging Face |
| `incoai/Qwen4-35B-A3B-DFlash2` | Checkpoint padre del borrador | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como borrador especulativo emparejado con `nvidia/Qwen4-35B-A3B-FP4-Local` (o el equivalente `Qwen/Qwen4-35B-A3B`) dentro de SGLang. No debe usarse para generacion independiente.
- Dependencia fuerte del kernel y del backend: la alineacion es bit-exacta con `W4A16 NVFP4 4/6` y Marlin mediante `SGLANG_OPT_DFLASH_NVFP4_HEAD=1`; fuera de esa configuracion las ventajas reportadas pueden no mantenerse.
- Los benchmarks se han medido unicamente en una RTX 5090 con SGLang; no hay datos de generalizacion a otras GPU, versiones de SGLang u otros motores.
- La ventana deslizante del borrador es de 2048 tokens; en contextos muy largos la aceptacion depende de la captura de los taps del objetivo y de la calidad de las representaciones que le llegan.
- La evaluacion de capacidades (`vision 3/3`, `tools 5/5`, `thinking 2/2`, `conc 8/8`) es una puerta pequeña de `hermux eval --long`, no un conjunto de benchmarks estandar publicos; no hay datos de MMLU, HumanEval, GSM8K ni similares.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue del borrador mas alla de la del corpus de destilacion (mayoritariamente codigo y prosa tecnica en ingles, segun la descripcion).
- Riesgo de alucinacion: la verificacion especulativa es sin perdidas en teoria, pero cualquier desviacion en la implementacion del kernel o en la alineacion de candidatos invalidaria esa garantia; conviene validar la calidad en el entorno de despliegue concreto.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-31: es un artefacto muy reciente sin validacion independiente de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo objetivo y el checkpoint padre tienen sus propias condiciones que deben revisarse por separado.
- Para el LoRA `reqlez/Qwen4-35B-A3B-Hermux` la model card indica explicitamente usar el borrador companion `reqlez/Qwen4-35B-A3B-Hermux-Dflash2`, no este.

## Enlaces

- Modelo: https://huggingface.co/reqlez/Qwen4-35B-A3B-FP4-Dflash2
- Modelo objetivo: https://huggingface.co/nvidia/Qwen4-35B-A3B-FP4-Local
- Modelo objetivo (origen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint padre: https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2
- Checkpoint abuelo: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Drafter comparado S1: https://huggingface.co/KyokoTanaami/Universal-Qwen4-35B-A3B-DFlash2
- LoRA companion: https://huggingface.co/reqlez/Qwen4-35B-A3B-Hermux
- Borrador para el LoRA: https://huggingface.co/reqlez/Qwen4-35B-A3B-Hermux-Dflash2

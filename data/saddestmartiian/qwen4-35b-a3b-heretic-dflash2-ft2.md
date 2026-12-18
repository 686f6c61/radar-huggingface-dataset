# saddestmartiian/Qwen4-35B-A3B-Heretic-DFlash2-ft2

## Resumen

Qwen4-35B-A3B-Heretic-DFlash2-ft2 es un modelo borrador (drafter) de decodificacion especulativa basado en DFlash 2, desarrollado por el usuario saddestmartiian como fine-tuning de auto-destilacion sobre trazas de razonamiento del modelo cuantizado Qwen4-35B-A3B-Heretic-GPTQ-NVFP4. No es un modelo generativo autonomo: su funcion es proponer tokens candidatos que el modelo objetivo verifica mediante muestreo de rechazo exacto de Leviathan, de modo que la distribucion de salida final del modelo objetivo permanece sin perdidas (100% lossless, con 24/24 salidas identicas en modo greedy).

El modelo se distribuye en dos formatos: un checkpoint estandar de Hugging Face (`model.safetensors` en BF16, 754 MiB, con `DFlash2DraftModel`, 5 capas causales SWA GQA de ancho W=2048 y 81 tensores BF16) y una seccion externa lista para usar con el motor de inferencia basalt (`dflash2-heretic-ft2.section`, 524 MiB) que se carga sin repackear el archivo `.basalt` de 34 GB del modelo objetivo. Su relevancia radica en que acelera la decodificacion del modelo objetivo en GPUs de consumo (probado en 1x RTX 5090 de 32 GB) con cero sobrecoste de VRAM y sin degradar la calidad.

El modelo fue entrenado con 1,21 millones de tokens de finalizacion y 1,50 millones de filas de taps, con `draw_temp=1.0` y KL unaria con decaimiento por slot para preservar la amplitud del selector de los 16 candidatos principales. Los experimentos de escalado posteriores (FT3 y FT4) confirmaron que FT2 ya alcanza el techo de capacidad del borrador de 5 capas y W=2048, por lo que sigue siendo la version recomendada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel: 5 capas causales SWA (sliding window attention) GQA, ancho W=2048, con capas auxiliares del objetivo [19, 23, 27, 31, 35] |
| Parametros totales | 395.158.784 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE; es un borrador denso de decodificacion especulativa) |
| Longitud de contexto | no disponible de forma explicita en la model card; el modelo objetivo soporta hasta 1.048.576 tokens con `--kv nvfp4`, y el borrador se ha validado en profundidades de hasta 1.032K tokens |
| Tipos de cuantizacion | BF16 (checkpoint de Hugging Face); la seccion externa para basalt se carga como seccion DFlash 2 y el modelo objetivo usa GPTQ-NVFP4 con KV en int8 o nvfp4 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, 754 MiB) y seccion `.section` para basalt (524 MiB) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa DFlash 2 con 5 capas causales de atencion de ventana deslizante (SWA) con GQA y ancho de ventana W=2048, que consume representaciones de capas auxiliares del modelo objetivo (capas 19, 23, 27, 31 y 35) para predecir tokens candidatos. Se entreno mediante auto-destilacion sobre trazas de razonamiento (thinking traces) del modelo Qwen4-35B-A3B-Heretic-GPTQ-NVFP4, con 1,21 millones de tokens de finalizacion y 1,50 millones de filas de taps, a `draw_temp=1.0` y con una funcion de perdida KL unaria con decaimiento por slot disenada para preservar la amplitud del selector de los 16 candidatos principales.

La verificacion de los candidatos propuestos se realiza mediante muestreo de rechazo exacto de Leviathan (integrado en basalt PR #1842), lo que garantiza que la distribucion de salida del modelo objetivo no se altera (24/24 salidas identicas en modo greedy). El modelo se ha validado con el motor basalt v0.7.2 en una RTX 5090 de 32 GB, con soporte de CUDA graph por lotes para DFlash 2 (PR #1843) y carga de la seccion externa via `--exp df2_section=PATH` (PR #1844, abierto en el momento de la publicacion).

## Capacidades

- Decodificacion especulativa de tokens para el modelo objetivo Qwen4-35B-A3B-Heretic-GPTQ-NVFP4: propone multiples tokens candidatos por paso que el modelo objetivo verifica en paralelo.
- Verificacion sin perdidas: el muestreo de rechazo de Leviathan garantiza que la distribucion final coincide exactamente con la del modelo objetivo (24/24 salidas identicas en greedy).
- Aceleracion de inferencia con cero sobrecoste de VRAM y de tiempo de ida y vuelta respecto al DFlash 2 estandar.
- Soporte de contexto largo: validado con pruebas de agujas (needles) en 512K y 1.008K tokens con 6/6 aciertos.
- Compatibilidad con modo thinking y no-thinking del modelo objetivo (se han medido tasas de decodificacion en ambos modos).
- Integracion con el motor basalt (v0.7.2+) mediante la seccion externa `.section`.
- No es un modelo de proposito general: no genera texto de forma autonoma, no soporta tool calling ni agentes por si mismo, y no tiene capacidades multilingues propias documentadas.

## Casos de uso

- Aceleracion de servidores de inferencia con basalt: cargar la seccion `dflash2-heretic-ft2.section` junto al modelo objetivo Qwen4-35B-A3B-Heretic-GPTQ-NVFP4 para reducir la latencia de decodificacion en produccion sin alterar la calidad de las respuestas.
- Despliegue en GPU de consumo: en una RTX 5090 de 32 GB se alcanzan 508 t/s de decodificacion a 1K de contexto y 317 t/s a 1M de contexto con KV en nvfp4, lo que permite servir el modelo objetivo en hardware de gama alta para consumidores.
- Procesamiento de documentos largos con contexto de 1M tokens: el borrador mantiene 3/3 aciertos en pruebas de agujas a 512K y 1.008K tokens, adecuado para resumen y extraccion sobre documentos extensos.
- Servicio concurrente multiusuario: con 64 peticiones simultaneas se alcanzan 3.291 t/s en modo no-thinking y 3.176 t/s en modo thinking con 29,9 GiB de VRAM pico, util para APIs de chat con alta concurrencia.
- Evaluacion comparativa de borradores especulativos: sirve como referencia para medir la ganancia de calidad frente al DFlash 2 estandar (elevacion emparejada de +0,118 ± 0,033 acc/rd en 216 peticiones emparejadas, 3,6 sigma).
- Investigacion sobre decodificacion especulativa sin perdidas: el modelo permite reproducir experimentos de auto-destilacion de borradores y de muestreo de rechazo de Leviathan sobre un objetivo cuantizado en GPTQ-NVFP4.

## Benchmarks y rendimiento

Resultados verificados con basalt v0.7.2 en 1x RTX 5090 32 GB, Windows 11, con `--ple-io ram --vision dynamic`:

| Metrica | Resultado |
|---|---|
| Pantalla de calidad (114 items: MMLU-Pro 42, IFEval 60, LiveCodeBench v6 12) | 92/114 (81%): 34/42 MMLU-Pro, 51/60 IFEval, 7/12 LCB v6; referencia oficial Qwen4-35B-A3B: 84/114 (73,7%) |
| Elevacion emparejada sobre DFlash 2 estandar (216 peticiones, 3,6 sigma) | +0,118 ± 0,033 acc/rd (+3,8%); deriva de control 0,000 |
| basalt-bench -r 3 | pp16k 37.450±482; pp32k 35.553±351; pp64k 34.441±256; tg struct 1.263±0; tg prose 461±17 |
| Agujas en contexto largo (1M, `--kv nvfp4`) | 6/6 PASS (512K 3/3 + 1.008K 3/3), 29,5 GiB de VRAM pico |

Barrido de profundidad (1K a 1M, reps=3, t=1.0, Thinking ON, expertos 100% residentes en GPU):

| Profundidad | KV | Cold PP (t/s) | Cold TTFT | Warm TTFT | Decode Med (t/s) | Decode Max (t/s) | ms/rd | Agujas |
|---:|---|---:|---:|---:|---:|---:|---:|---|
| 1K | int8 | 7.548 | 130 ms | 3,8 ms | 508,4 | 601,2 | 4,45 | — |
| 32K | int8 | 37.128 | 0,88 s | 4,2 ms | 469,7 | 495,3 | 4,55 | — |
| 64K | int8 | 35.993 | 1,82 s | 3,8 ms | 433,5 | 455,4 | 4,54 | — |
| 128K | int8 | 35.373 | 3,70 s | 4,4 ms | 463,9 | 485,8 | 4,78 | — |
| 256K | int8 | 33.398 | 7,72 s | 4,5 ms | 429,6 | 489,2 | 4,78 | — |
| 512K | int8 | 28.776 | 17,79 s | 4,8 ms | 369,0 | 413,8 | 5,04 | — |
| 256K | nvfp4 | 35.805 | 7,20 s | 9,8 ms | 408,4 | 416,2 | 4,96 | — |
| 512K | nvfp4 | 31.431 | 16,29 s | 4,9 ms | 391,9 | 406,5 | 5,20 | 3/3 PASS |
| 1M (1.032K) | nvfp4 | 24.243 | 42,57 s | 6,2 ms | 317,5 | 335,5 | 6,20 | 3/3 PASS |

Concurrencia (c = 1 a 64, `--kv int8 --vision dynamic`, 1x RTX 5090 32 GB):

| Concurrencia | Non-Think media / pico (t/s) | Non-Think por flujo | Thinking media / pico (t/s) | Thinking por flujo | VRAM pico |
|---:|---:|---:|---:|---:|---:|
| 1 | 680,2 / 717,0 | 681,9 t/s | 545,7 / 567,4 | 546,0 t/s | 24,2 GiB |
| 4 | 1.215,6 / 1.217,3 | 365,8 t/s | 1.012,8 / 1.033,4 | 287,9 t/s | 25,3 GiB |
| 8 | 1.603,9 / 1.843,7 | 250,5 t/s | 1.407,4 / 1.433,3 | 200,3 t/s | 26,7 GiB |
| 16 | 2.014,4 / 2.145,1 | 165,0 t/s | 1.946,1 / 1.960,2 | 140,9 t/s | 26,9 GiB |
| 32 | 2.479,8 / 2.480,2 | 105,9 t/s | 2.414,4 / 2.418,2 | 90,1 t/s | 26,9 GiB |
| 48 | 2.825,2 / 2.865,7 | 79,9 t/s | 2.821,8 / 2.875,7 | 68,1 t/s | 30,0 GiB |
| 64 | 3.291,4 / 3.316,6 | 69,1 t/s | 3.175,7 / 3.188,4 | 58,6 t/s | 29,9 GiB |

## Requisitos de hardware

- VRAM del modelo objetivo: el archivo `.basalt` completo ocupa 34 GB; con `--kv int8` y `--ple-io ram` el pico medido es de 24,2 a 30,0 GiB segun la concurrencia. Con `--kv nvfp4 --max-context 1048576` el pico es de 29,5 GiB para contexto de 1M.
- GPU recomendadas: 1x RTX 5090 de 32 GB (configuracion validada). No se han publicado resultados en A100, H100 u otras GPUs.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB (probado). No hay datos para GPUs con menos de 32 GB.
- Opciones de despliegue: basalt v0.7.2+ con `basalt serve` y la seccion externa `--exp df2_section=PATH`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tablas de benchmarks; a 1K de contexto y concurrencia 1 se alcanzan 508,4 t/s de decodificacion (pico 601,2 t/s) y 7.548 t/s de prefill; a 1M de contexto y KV nvfp4 se obtienen 317,5 t/s de decodificacion y 42,57 s de TTFT en frio.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-DFlash2-ft2 | Borrador DFlash 2 (5 capas SWA GQA, W=2048) | 395,2 M | Validado hasta 1.032K tokens | 92/114 (81%) en pantalla de calidad; +0,118 acc/rd sobre DFlash 2 estandar | Apache-2.0 | Hugging Face (saddestmartiian) |
| DFlash 2 estandar | Borrador DFlash 2 | no disponible | no disponible | Referencia base; el modelo evaluado lo supera en +0,118 acc/rd | no disponible | Incluido en basalt |
| Qwen/Qwen4-35B-A3B (objetivo) | Modelo generativo MoE | 35B totales / 3B activos (segun nombre) | Hasta 1.048.576 tokens con KV nvfp4 | 84/114 (73,7%) en la misma pantalla de calidad | Apache-2.0 | Hugging Face (Qwen) |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo Qwen4-35B-A3B-Heretic-GPTQ-NVFP4 y el motor basalt v0.7.2+ para funcionar; no puede usarse con vLLM, llama.cpp, Ollama ni TGI segun la documentacion disponible.
- La carga de la seccion externa depende de la PR #1844 de basalt, que estaba abierta (no fusionada) en el momento de la publicacion; sin ella no se puede usar `--exp df2_section=PATH`.
- El checkpoint de Hugging Face (`model.safetensors`) es un borrador DFlash2DraftModel, no un modelo de chat; la model card indica `inference: false` en los metadatos.
- Techo de capacidad confirmado: los experimentos FT3 y FT4 no mejoraron a FT2 (FT3: geomean emparejado 0,9947 ± 0,0069; FT4: retenido 2,9411 frente a 2,9418 de FT3), por lo que no cabe esperar mejoras adicionales escalando este borrador.
- Los datos de rendimiento provienen de una unica configuracion (1x RTX 5090 32 GB, Windows 11); no hay mediciones en otras GPUs ni sistemas operativos.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion especificos; al ser un borrador sin perdidas, la calidad final depende del modelo objetivo.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B y el cuantizado Heretic-GPTQ-NVFP4 tienen sus propias condiciones que deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saddestmartiian/Qwen4-35B-A3B-Heretic-DFlash2-ft2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio basalt: https://github.com/jesdga95/basalt
- PR #1842 (muestreo de rechazo exacto de Leviathan): https://github.com/jesdga95/basalt/pull/1842
- PR #1843 (CUDA graph por lotes para DFlash 2): https://github.com/jesdga95/basalt/pull/1843
- PR #1844 (carga de seccion externa `--exp df2_section=PATH`): https://github.com/jesdga95/basalt/pull/1844
- PR #2118 (`Dflash2Drafter::load` `gqa_warmup()`): https://github.com/jesdga95/basalt/pull/2118

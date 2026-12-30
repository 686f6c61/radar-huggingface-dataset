# rufinonewton/hy4.1-flash-iq3r-s-v4-bf16ple-radiance

## Resumen

`rufinonewton/hy4.1-flash-iq3r-s-v4-bf16ple-radiance` es una cuantizacion IQ3R-S-V4 de aproximadamente 3,32 bits por peso (bpw) en los expertos enrutados del modelo multimodal MoE `tencent/Hy4.1-flash`, publicada por el usuario `rufinonewton` para el motor de inferencia Radiance. El objetivo es reducir el peso no-Engram de 94,1 GiB a 70,3 GiB manteniendo intacta la tabla BF16 Engram/PLE de 118,02 GiB, lo que permite ejecutar el modelo en equipos de 48 GiB de VRAM (por ejemplo, dos RX 7900 XTX) con decodificacion especulativa DFly2.1.

La cuantizacion emplea GPTQ con TCQ de 16 niveles, codigos MAD, transformada FWHT-128 y una asignacion de bits por capas: `u4` en las capas mas sensibles de `ffn_gate_up_exps` y `ffn_down_exps`, y `u3` en el resto. El tronco, los expertos compartidos, la torre de vision, KV, indexador y salida se mantienen en `i8 g128 fwht128` o BF16.

Es relevante porque demuestra que es posible cuantizar agresivamente un MoE multimodal de gran tamano conservando una fidelidad alta (KLD medio de 0,0738 y 91,80% de acuerdo top-1 frente a la variante IQ4R-V4) y con ganancias de velocidad de entre el 49% y el 93% en un solo flujo, lo que acerca estos modelos a hardware de consumo de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) del modelo base `tencent/Hy4.1-flash`, con tabla Engram/PLE y draft DFly2.1 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Probado hasta 1M de contexto en la configuracion de referencia (según benchmarks de prefill hasta 64K) |
| Tipos de cuantizacion | IQ3R-S-V4: ~3,32 bpw en expertos enrutados (GPTQ + TCQ16 + MAD + FWHT128; `u3`/`u4`), `i8 g128 fwht128` en tronco y expertos compartidos, BF16 en Engram/PLE (118,02 GiB), blk.0, KV, indexador, salida y vision; `i8` en el drafter DFly2.1 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (licencia "other", fichero `LICENSE` del modelo base) |
| Formato de pesos | Contenedor Radiance `.rad` (`hy4.1-flash-iq3r-s-v4-bf16ple-df21.rad`), receta `.recipe` |

## Arquitectura y entrenamiento

Se trata de una cuantizacion, no de un modelo entrenado desde cero. El modelo subyacente, `tencent/Hy4.1-flash`, tiene arquitectura MoE multimodal segun las etiquetas del repositorio (`moe`, `image-text-to-text`); la model card no detalla el numero de capas, expertos ni tokens de entrenamiento. El proceso de cuantizacion se apoya en hessianos de calibracion del dataset `gostar77/hy4.1-flash-iq4r-v4-calibration` (`grams-full-v2`, 5,01 millones de tokens).

La innovacion principal es la preservacion literal de la tabla Engram/PLE en BF16 (118,02 GiB), servida fuera de VRAM desde NVMe mediante `O_DIRECT` e `io_uring`, mientras se aplica GPTQ con TCQ de 16 niveles y transformada FWHT-128 sobre las 41 capas de expertos enrutados. La asignacion de bits es heterogenea: `u4` en capas tardias sensibles de `ffn_gate_up_exps` (`blk.30..39, 41`), `u3` en `blk.1..29, 40`; en `ffn_down_exps`, `u4` en capas tempranas (`blk.1..4`) y tardias (`blk.27..39`), `u3` en `blk.5..26, 40, 41`. El tronco, vision, KV, indexador y salida se heredan verbatim de `gostar77/hy4.1-flash-iq4r-v4-bf16ple-radiance`, junto con el drafter DFly2.1 (`i8`) para decodificacion especulativa (`DFly2.1 ns=2`).

## Capacidades

- Generacion de texto multimodal (image-text-to-text) heredada del modelo base `tencent/Hy4.1-flash`.
- Razonamiento multi-turno y tareas de razonamiento matematico (dominio evaluado `math_reasoning`).
- Generacion y edicion de codigo en varios lenguajes (dominios evaluados: `code_cpp`, `code_py`, `code_hip`).
- Procesamiento de documentos largos (`long_doc`) y tareas de documentacion (`docs`), con contexto evaluado hasta 1M de tokens.
- Formateo estructurado (`json`), edicion de ficheros (`file_edit`) y resumen (`summarization`), segun los benchmarks de velocidad.
- Decodificacion especulativa DFly2.1 con drafter `i8` integrado en el motor Radiance.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local sobre GPUs de 48 GiB: la cuantizacion `~3,32 bpw` con `u4` en capas sensibles mantiene 93,94% de acuerdo top-1 en Python y 95,79% en C++, lo que permite autocompletado y edicion en un rig de dos RX 7900 XTX.
- Razonamiento en modo memoria (contexto largo): el contexto probado de 1M y el prefill de 2,47-2,52 k tok/s hasta 64K son adecuados para analisis de documentacion extensa o repositorios completos.
- Procesamiento de documentos con imagenes (OCR + analisis): al ser un modelo `image-text-to-text` con la torre de vision intacta en BF16, se puede usar para extraccion estructurada de informes, facturas o capturas junto a salida JSON.
- Edicion automatica de ficheros y generacion de parches: el dominio `file_edit` alcanza 71,3 tok/s en un flujo, lo que permite ciclos interactivos de edicion en IDE.
- Generacion de JSON estructurado para integraciones API: el dominio `json` corre a 73,3 tok/s, adecuado para backends que requieren respuestas validas en esquema.
- Resumen de codigo o documentacion en pipelines internos: 70,7 tok/s en `summarization` permite procesar lotes de informes o changelogs.
- Despliegue concurrente para dos usuarios: la concurrencia 2 alcanza 99,2-107,0 tok/s agregados (49,6-53,4 por flujo), viable para pequenos equipos con un servidor local.

## Benchmarks y rendimiento

### Fidelidad frente a IQ4R-V4 (21.958 posiciones, 12 documentos, top-512)

| Dominio | Posiciones | KLD medio | KLD mediano | Acuerdo top-1 | Ratio PPL |
|---:|---:|---:|---:|---:|---:|
| Todos (12 docs) | 21.958 | 0,0738 | 0,0104 | 91,80% | 0,993x (7,152 vs 7,200) |
| `code_cpp` | 5.036 | 0,0773 | 0,0001 | 95,79% | 1,070x |
| `code_py` | 1.419 | 0,0269 | 0,0019 | 93,94% | 1,014x |
| `long_doc` | 5.004 | 0,0318 | 0,0114 | 92,69% | 1,002x |
| `code_hip` | 2.809 | 0,0546 | 0,0264 | 90,46% | 0,995x |
| `docs` | 6.837 | 0,0853 | 0,0251 | 88,88% | 0,968x |
| `math_reasoning` | 853 | 0,3473 | 0,0087 | 87,22% | 0,718x |

### Velocidad en 2 x RX 7900 XTX (48 GiB VRAM, PCIe 3.0 x16, EPYC 7302, 1M ctx)

| Benchmark | IQ4R-V4 (94,1 GiB) | IQ3R-S-V4 (70,3 GiB) | Ganancia |
|---|---:|---:|---:|
| `code` (1 flujo) | 45,7 tok/s | 68,0 (66,0-80,3) tok/s (31,0 ms/step) | +49% a +75% |
| `reasoning` (1 flujo) | 44,8 tok/s | 72,4 (69,7-86,4) tok/s (30,2 ms/step) | +62% a +93% |
| `json` / `file_edit` / `summarization` | ~44-46 tok/s | 73,3 / 71,3 / 70,7 tok/s | +55% a +65% |
| Concurrencia 2 (agregado) | 55,3-58,7 tok/s | 99,2-107,0 tok/s (49,6-53,4 por flujo) | +79% a +85% |
| Prefill 4K / 16K / 64K | 1.515 / 2.340 / 2.325 tok/s | 2.265 / 2.520 / 2.470 tok/s | +50% @ 4K |
| Decode post-16K / post-64K | 34,3 / 30,5 tok/s | 50,4-53,6 / 46,6-50,3 tok/s | +52% a +58% |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 70,3 GiB de pesos no-Engram, de los cuales se comparten GPU y estado KV; la configuracion de referencia utiliza 48 GiB de VRAM (dos GPU de 24 GiB) y sirve el Engram de 118,02 GiB desde NVMe por `O_DIRECT` + `io_uring`.
- GPU recomendadas: 2 x RX 7900 XTX (24 GiB cada una, total 48 GiB) con PCIe 3.0 x16; en el ecosistema NVIDIA, probablemente 2 x 24 GiB o mas, aunque no se declaran configuraciones NVIDIA en la informacion disponible.
- GPU de consumo: requiere dos GPU de 24 GiB; no cabe en una GPU consumer de 24 GiB una vez agregados pesos no-Engram, KV y margen de ejecucion.
- Almacenamiento: contenedor `.rad` de 188,46 GiB (188,33 GiB de pesos), con la tabla Engram servida desde NVMe, por lo que se recomienda NVMe con soporte de `O_DIRECT` e `io_uring`.
- Despliegue: motor Radiance (`radiance --diagnose`), con flags `tp: 2`, `tp-wire: exact`, `kv-cache-dtype: i8`, `RADIANCE_HY4_ENGRAM_EPS=f32`, `RADIANCE_CPU_TAIL=1 SHARE=75 THREADS=8`, `DFly2.1 ns=2`. Otras opciones (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput: 30,2-31,0 ms/step en un flujo; 68,0-73,3 tok/s en codigo/razonamiento; 99,2-107,0 tok/s agregados en concurrencia 2; prefill 2,47-2,52 k tok/s en 16K-64K.

## Comparativa con modelos similares

| Modelo | Peso no-Engram | Bits expertos | Acuerdo top-1 (media) | Velocidad `code` 1 flujo | Velocidad `reasoning` 1 flujo | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| IQ3R-S-V4 (este) | 70,3 GiB | ~3,32 bpw | 91,80% | 68,0 tok/s | 72,4 tok/s | tencent-hy-license | Hugging Face (0 descargas, 0 likes) |
| `gostar77/hy4.1-flash-iq4r-v4-bf16ple-radiance` | 94,1 GiB | mayor (IQ4R) | referencia | 45,7 tok/s | 44,8 tok/s | tencent-hy-license | Hugging Face |
| `tencent/Hy4.1-flash` (BF16 original) | no disponible | BF16 | no disponible | no disponible | no disponible | tencent-hy-license | Hugging Face |

No se han identificado en la informacion disponible otros modelos comparables directos (mismo tamano o misma tarea) fuera de la familia `Hy4.1-flash`.

## Limitaciones y advertencias

- La cuantizacion produce perdida medible de fidelidad: KLD medio de 0,0738 y 8,20% de desacuerdo top-1 frente a IQ4R-V4; en `math_reasoning` el KLD medio sube a 0,3473 y el ratio de PPL baja a 0,718x, lo que indica comportamiento sospechoso en razonamiento matematico que conviene validar por caso.
- El acuerdo top-1 en `docs` es del 88,88% y en `math_reasoning` del 87,22%, por debajo del 90% que se obtiene en codigo.
- Riesgo de alucinacion y sesgos: no documentados en la model card; se heredan del modelo base `tencent/Hy4.1-flash` y no se han evaluado de forma independiente en esta cuantizacion.
- Idiomas soportados: no disponibles; no se han publicado evaluaciones multilingues.
- Contexto: los benchmarks de velocidad se han medido hasta 64K de prefill, aunque la configuracion de referencia menciona 1M de contexto; no hay datos de calidad (KLD) a contextos largos.
- Licencia `tencent-hy-license` (etiquetada como "other"): las condiciones de uso comercial deben verificarse en el fichero `LICENSE` del modelo base; no se detallan en la informacion disponible.
- Dependencia de infraestructura: requiere el motor Radiance (codeberg.org/StillDeadcode/radiance) y un NVMe con `O_DIRECT`/`io_uring` para la tabla Engram de 118,02 GiB; no hay soporte declarado para vLLM, llama.cpp u Ollama.
- Repositorio muy reciente (creado el 2026-12-30) con 0 descargas y 0 likes; no existe validacion comunitaria independiente.
- El contenedor ocupa 188,46 GiB en disco, lo que limita su despliegue en equipos con almacenamiento reducido.
- Herramientas de calibracion y tronco reutilizados de `gostar77`; conviene verificar coherencia de versiones entre receta, calibracion y motor.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/rufinonewton/hy4.1-flash-iq3r-s-v4-bf16ple-radiance
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Dataset de calibracion: https://huggingface.co/datasets/gostar77/hy4.1-flash-iq4r-v4-calibration
- Variante IQ4R-V4 de `gostar77`: https://huggingface.co/gostar77/hy4.1-flash-iq4r-v4-bf16ple-radiance
- Motor y cuantizador Radiance: https://codeberg.org/StillDeadcode/radiance

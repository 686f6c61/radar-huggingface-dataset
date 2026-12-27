# yunsooJ/DeepSeek-V4.1-Flash-1214-GSQ-RCO-QB2

## Resumen

DeepSeek-V4.1-Flash-1214-GSQ-RCO-QB2 es un paquete de contenedor `tt-model` (v6.2, esquema 5.1, tipo `http-server`) publicado por el usuario `yunsooJ` que sirve el modelo DeepSeek-V4.1-Flash-1214 (748,5B parámetros, cuantización GSQ-RCO `IQ1_M` en 5 shards más Engram `IQ4_NL`, un drafter DSpark-3 `MXFP4` y un codificador de visión `mmproj-Q8_0`) sobre hardware Tenstorrent QuietBox 2 con 4 ASIC Blackhole P300c. El modelo base es `ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF`, de licencia MIT.

El repositorio no contiene los pesos: es un contenedor autónomo de 0,2 GB que descarga los ficheros GGUF desde Hugging Face durante el primer arranque y compila un empaquetado de pesos TP=4 en GDDR6 de unos 123 GiB en un volumen persistente `/weight-cache`. Su relevancia reside en que demuestra inferencia de un modelo de 748,5B parámetros con contexto de hasta 1M de tokens sobre una plataforma no-GPU (RISC-V/Tensix), con decodificación de 116,20 tok/s de media y 150,86 tok/s de pico, y prefill frío sin pérdida por encima de 1.050 tok/s.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MoE, atención dispersa en chip (Zero-PCIe On-Chip Sparse Attention Chain), más drafter DSpark-3 y codificador de visión mmproj |
| Parametros totales | 748,5B (modelo DeepSeek-V4.1-Flash-1214 servido) |
| Parametros activos | No cuantificado en la información; el runtime usa `--experts 6` y `topk=512` |
| Longitud de contexto | Hasta 1M de tokens (1.047.792 tokens medidos en prefill; 1.048.400 en modo M11 Fast) |
| Tipos de cuantizacion | GSQ-RCO `IQ1_M` (5 shards, ~114,2 GiB), Engram `IQ4_NL` (103 GiB), DSpark-3 `MXFP4` (8,0 GiB), `mmproj-Q8_0` (494 MiB); empaquetado final GDDR6 de ~123 GiB |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (contenedor); modelo base MIT; firmware blackhole RISC-V/Tensix Apache-2.0; Strata MIT |
| Formato de pesos | GGUF (shards IQ1_M, IQ4_NL, MXFP4, mmproj Q8_0) más `chat_template.jinja`; distribuidos como empaquetado TP=4 en GDDR6 |
| Tamano del repositorio | 0,2 GB (sin pesos) |
| Pipeline | text-generation |
| Hardware objetivo | Tenstorrent QuietBox 2 (2x P300c, 4 ASIC Blackhole, 480 tiles Tensix, 2.400 núcleos RISC-V, 128 GiB GDDR6) |

## Arquitectura y entrenamiento

La arquitectura del modelo servido combina un transformer MoE (DeepSeek-V4.1-Flash-1214, 748,5B parámetros) con atención dispersa en chip, un codificador de visión (`mmproj-Q8_0`) y un drafter DSpark-3 cuantizado en `MXFP4` para decodificación especulativa. El runtime es un motor bare-metal sobre RISC-V/Tensix para Blackhole (`bh-gsq-tp4` M12 v4.2) integrado con Strata y con paralelismo tensorial simétrico TP=4 en una GPU virtual. La atención dispersa combina `wq_b`, `SPARSE_ATTN` (SFPU hardware O_ACC y solapamiento BFP8_KV asíncrono) y `wo_chain` en el chip, con `cos=0,9999974` y 13,56 ms por capa (3,05x frente a la versión separada).

No se detallan en la información disponible los datos de entrenamiento (número de tokens, composición del dataset ni si se aplicó RLHF o DPO), dado que este repositorio es un empaquetado de inferencia sobre un modelo base de terceros. El runtime incluye mecanismos propios de rendimiento: prefill frío sin pérdida con `--prefill-chunk 32768`, prefill opcional M11 Fast, y planificador multi-usuario preventivo SmartQueue de 4 carriles (P0/P1/P2/P3) con DRR por usuario, `kv_only=1` y caché de slots `FastSlotBuf` de 80 GiB y 64 slots.

## Capacidades

- Generación de texto autoregresiva con arquitectura MoE de 748,5B parámetros y 6 expertos activos por token (`e=6`, `topk=512`).
- Contexto largo de hasta 1M de tokens, validado con pruebas de aguja (100 % en needles PASS en el barrido 1K-1M).
- Capacidades de visión mediante el codificador `mmproj-Q8_0` (TTFT de 1,80 s, 143,66 tok/s post-texto en modo visión CPU sin VRAM).
- Decodificación especulativa mediante el drafter DSpark-3 `MXFP4`.
- Servicio HTTP compatible por API, con cabeceras `X-Strata-User`, campo OpenAI `user` y `client IP` para identificación de usuario.
- Planificación multi-usuario preventiva con prioridades P0-P3, asignación DRR por usuario, heartbeats SSE `: queued` y `fast_lcp` como caché de prefijo incremental.
- Evaluación de coherencia y estado en el runtime: validación de aguja Needles, canarios de error en 0/480 tiles y comprobaciones de frecuencia (frecuencias del orden de 5.813 a 9.643 Hz en tests de estrés).

## Casos de uso

- Atención al cliente con contexto largo: el modelo puede gestionar conversaciones con hasta 1M de tokens de historial o documentación adjunta, con TTFT en caliente de 129 ms (dT=4) y 554 ms (dT=31) medidos en el entorno de referencia.
- Procesamiento de documentos extensos: análisis de informes de varios cientos de miles de tokens mediante prefill frío sin pérdida a ~1.000 tok/s (256K en 247 s, 512K en 519 s).
- Servidores multi-usuario: el planificador SmartQueue de 4 carriles con prioridades y DRR permite atender cargas mixtas; en el test S4a de 4 operaciones concurrentes el orden de finalización fue P0 10,48 s, P1-B 14,05 s, P1-A 17,58 s y P2 51,68 s sin errores.
- Visión aplicada sin GPU dedicada: el codificador `mmproj-Q8_0` opera en CPU con 0 VRAM y un TTFT de 1,80 s, lo que permite clasificación o descripción de imágenes en despliegues donde la GDDR6 está reservada a los expertos.
- Experimentación en hardware no-GPU: investigadores con QuietBox 2 o Blackhole pueden reproducir inferencia de un modelo de 748,5B cuantizado a `IQ1_M`, una vía alternativa frente a clústeres de GPU.
- Caché de prefijo y restauración de estado para tutores o asistentes con plantillas largas: la restauración de un slot de RAM de 0,98 GB tarda 0,0 s y un warm hit de `fast_lcp` se mide en 116 ms (99,93 % de acierto).
- Evaluación de la plataforma Tenstorrent: el paquete sirve como caso de referencia para medir prefill y decodificación en Blackhole con 98,2 % de utilización en prefill de 1M.

## Benchmarks y rendimiento

Los datos disponibles corresponden a mediciones del propio contenedor, no a benchmarks estándar publicados para el modelo DeepSeek-V4.1-Flash-1214:

| Metrica | Valor |
|---|---|
| Decodificacion (`core7 e=6`) | 116,20 tok/s de media / 150,86 tok/s de pico (7/7 PASS) |
| Prefill frio sin perdida, 1K | 2,43 s (421 tok/s) |
| Prefill frio sin perdida, 4K | 6,37 s (643 tok/s) |
| Prefill frio sin perdida, 16K | 17,46 s (938 tok/s) |
| Prefill frio sin perdida, 64K | 61,99 s (1.057 tok/s) |
| Prefill frio sin perdida, 256K | 247,11 s (1.061 tok/s) |
| Prefill frio sin perdida, 512K | 518,96 s (1.010 tok/s) |
| Prefill frio sin perdida, 1M (1.047.792 t) | 1.121,67 s (18m 42s, 934 tok/s, 98,2 % utilizacion Blackhole) |
| Prefill frio opcional M11 Fast, 64K | 54,12 s (1.211 tok/s) |
| Prefill frio opcional M11 Fast, 256K | 215,74 s (1.215 tok/s) |
| Prefill frio opcional M11 Fast, 1M (1.048.400 t) | 953,70 s (15m 54s, 1.099 tok/s) |
| TTFT en caliente a 1M | 129 ms (dT=4), 554 ms (dT=31), 4,12 s (dT=499) |
| Restauracion de slot de 0,98 GB | save 0,1 s, restore 0,0 s, TTFT 599 ms (4/4 needles PASS) |
| Vision CPU (0 VRAM) | TTFT 1,80 s, 143,66 tok/s post-texto |
| SmartQueue S2 (preempcion P0) | TTFT 12,28 s, 31,12 s por delante de 45K P2 |
| SmartQueue S3 (`fast_lcp` warm hit) | 116 ms, 99,93 % de acierto |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información proporcionada.

## Requisitos de hardware

- Diseñado para Tenstorrent QuietBox 2 con 2x P300c (4 ASIC Blackhole, 480 tiles Tensix, 2.400 núcleos RISC-V y 128 GiB GDDR6).
- Los pesos requieren ~123 GiB de empaquetado GDDR6 en el modo TP=4, con 100 % de residencia de expertos en GDDR6 y 0 CPU expert lane según el autor.
- Opcionalmente se usa un volumen `/weight-cache` persistente para la construcción inicial (~6 min) y recargas en caliente (~25 s).
- Ficheros a descargar en el primer arranque: `IQ1_M` 5 shards (~114,2 GiB), Engram `IQ4_NL` 103 GiB, `dspark-MXFP4` 8,0 GiB, `mmproj-Q8_0` 494 MiB.
- No se documenta ejecución en GPU consumer (RTX 4090, etc.) ni en A100/H100; el runtime es específico de Blackhole RISC-V/Tensix.
- CPU recomendada por el autor: afinidad `GOMP_CPU_AFFINITY=0-7` y fijado disjunto de workers `[pipe=11, red=12, p1=13, p2=14, p3=15]`, con `BH_PF_OMP_THREADS=0`.
- Opciones de despliegue: contenedor `tt-model` v6.2 con motor `bh-gsq-tp4` M12 v4.2 y Strata (`niko1221/strata@715c2c3`).
- Latencia y throughput: prefill de 934-1.215 tok/s dependiendo de longitud y modo; decodificación 116,20 tok/s de media y 150,86 tok/s de pico; TTFT en caliente de 129-599 ms según escenario.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros modelos de la misma categoría (MoE de centenares de miles de millones de parámetros) ni datos de referencia de DeepSeek-V4.1-Flash-1214 que permitan construir una tabla fiable.

## Limitaciones y advertencias

- Los pesos no están incluidos en el repositorio; la descarga inicial asciende a más de 225 GiB de GGUF (114,2 GiB de shards `IQ1_M`, 103 GiB de Engram `IQ4_NL`, 8 GiB de drafter y 494 MiB de mmproj) y el empaquetado GDDR6 ocupa ~123 GiB.
- El paquete está acoplado al hardware Tenstorrent QuietBox 2 con ASIC Blackhole; no hay indicación de portabilidad a GPU NVIDIA o AMD.
- Los propios datos de rendimiento son mediciones autoinformadas por el autor del contenedor, no verificadas por terceros.
- La cuantización `IQ1_M` en el modelo principal es extremadamente agresiva y puede degradar la calidad respecto a pesos sin cuantizar; no se aportan métricas de calidad (perplejidad, MMLU, HumanEval) en la información disponible.
- No se especifican idiomas soportados ni sesgos conocidos.
- El modelo base está bajo licencia MIT y el contenedor bajo Apache-2.0; no se indican restricciones adicionales de uso comercial en la información disponible.
- El repositorio no tiene descargas ni likes y su fecha de creación es muy reciente (2026-12-24), por lo que no hay validación de la comunidad.
- El contexto de 1M de tokens solo se valida con pruebas de aguja del propio autor; el comportamiento real en tareas de razonamiento de largo alcance no está medido.

## Enlaces

- [Repositorio Hugging Face: yunsooJ/DeepSeek-V4.1-Flash-1214-GSQ-RCO-QB2](https://huggingface.co/yunsooJ/DeepSeek-V4.1-Flash-1214-GSQ-RCO-QB2)
- [Modelo base: ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF](https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF)
- [Strata (repositorio referenciado): niko1221/strata@715c2c3](https://github.com/niko1221/strata)

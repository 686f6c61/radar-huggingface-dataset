# off-engineering/Qwen4-35B-A3B-shifter-gfx11

## Resumen

Qwen4-35B-A3B-shifter-gfx11 es una build cuantizada y calibrada del modelo MoE Qwen/Qwen4-35B-A3B, publicada por off-engineering. Emplea el formato EXL3 con overlays específicos (LUT3-G64 para decodificación densa, routers destilados top-6/z8 y un proyector multimodal mmproj en BF16) y está pensada exclusivamente para el motor noguerol/shifter-gfx11, un fork puro de Vulkan derivado de busterwood/shifter-780m.

El checkpoint ocupa 12,88 GiB en safetensors (12,72 GiB residentes en motor) en un esquema Q2-PRO de 2,0 bits por peso: expertos repartidos en 12 capas a 3,0 bpw, 16 a 2,5 bpw y 12 a 2,0 bpw, con una media de 2,50 bpw; el resto de componentes (dense/shared, cabeza, MTP, visión y embeddings) va entre 4 y 7 bpw. El objetivo es ejecutar un MoE de 40 capas, 256 expertos top-8, vocabulario de 248.320 tokens y 1 MTP layer en APUs AMD RDNA3/RDNA3.5 (gfx1150 y gfx1151) con VRAM unificada de 16 a 32 GB.

Su relevancia radica en que demuestra inferencia agéntica con contexto de hasta 4×192K en 32 GB, decodificación especulativa exacta mediante el drafter mtp3-q2pro-ft y valores medidos de 64,6 tok/s (HX 370 a 35 W) y 117,6 tok/s (Strix Halo a 80 W) en decodificación de un solo slot. Sin embargo, el checkpoint no es portable: solo shifter-gfx11 puede cargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4): 40 capas, hidden 2048, 16 cabezas de atencion / 2 KV, head dim 256, 256 expertos top-8, experto compartido de 512, 1 capa MTP |
| Parametros totales | 35B (segun el identificador del modelo; alcance sin verificar en la model card) |
| Parametros activos | A3B (segun el identificador del modelo; alcance sin verificar) |
| Longitud de contexto | Hasta 262.144 tokens en configuracion servida; medido 4×192K concurrentes en 24 GB cap-sim y en Strix Halo de 26 GiB; 1M en 24 GB cap-sim |
| Tipos de cuantizacion | EXL3 Q2-PRO 2,0 bpw (media 2,50 bpw en expertos); Q4 KV/QSA; INT4 HC; INT8 vision bajo demanda; GGUF (mmproj BF16 y engram ngram Q8_0) |
| Idiomas soportados | Ingles y castellano (en, es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards + mtp3.safetensors), binarios LUT3/router, GGUF (mmproj), exl3 |

## Arquitectura y entrenamiento

El modelo base es un MoE tipo Qwen4 con 40 capas, dimension oculta de 2048, 16 cabezas de atencion y 2 cabezas KV con dimension de cabeza 256, 256 expertos con enrutamiento top-8, experto compartido de 512 y un vocabulario de 248.320 tokens. Incluye una capa MTP (multi-token prediction) que actúa como drafter para verificación especulativa exacta con el fichero mtp3.safetensors.

No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset ni si hubo RLHF o DPO). La build de off-engineering es una cuantización calibrada con EXL3 y overlays: routers destilados top-6/z8, LUT3-G64 para decodificación densa, KV/QSA en Q4, caché compartida por bloques de 4096 tokens, snapshots V2 y hasta 4 slots activos. El runtime permite activar QWEN4_QSA_WINDOW=1 para una ganancia de prefill del 1,7 % a 130K y exige HX_HEAD_CASCADE=0; se descartaron tras filtros de calidad chunk=4096, HX_PREFILL_TOPK=6 y HX_QSA_TOPP=64.

## Capacidades

- Generación de texto en inglés y castellano, con modo sin etiquetas think mediante --no-thinking.
- Razonamiento agéntico multi-turno: 22/22 en la evaluación agéntica en ambos equipos de referencia.
- Decodificación especulativa exacta con la capa MTP y drafter mtp3-q2pro-ft.
- Procesamiento multimodal: vision INT8 bajo demanda a través del proyector mmproj-Qwen4-35B-A3B-BF16.gguf.
- Contexto largo: atençao QSA con top-128, KV en Q4 (7.040 B/token, 256K ≈ 1,72 GiB) y hasta 4 slots concurrentes.
- Soporte de memorias/sesiones con snapshots V2 y compactación bg_mask.
- Uso de engramas N-gram como GGUF externo (Qwen4-35B-A3B-ngram-Q8_0.gguf).
- Capacidad de copia y formatos estructurados verificada: 45/45 en formatos y 5/5 en sesiones.
- Recuperación de agujas en 32–260K con paridad respecto al modelo en Strix Halo.

## Casos de uso

- Atención al cliente multi-turno en local: con contextos de hasta 262K y una caché de 7.040 B/token, el modelo mantiene conversaciones largas en un único equipo de 32 GB sin servidor en la nube.
- Agentes autónomos en APU: la evaluación agéntica de 22/22 y el soporte de hasta 4 slots permiten ejecutar varios agentes en paralelo sobre una APU HX 370 o Strix Halo.
- Análisis de documentos extensos (libros, expedientes, código): con 4×192K concurrentes caben cuatro documentos largos a la vez en 26 GiB de presupuesto en Strix Halo.
- Copia y transformación de formatos: la puntuación de 45/45 en formatos y las tasas de copia de 104,5 tok/s en HX 370 lo hacen útil para tareas de reescritura estructurada.
- Asistente de código con ventana grande: los 64,6 tok/s en decodificación de código en HX 370 a 35 W ofrecen capacidad de autocompletado y generación de fragmentos en un portátil.
- Despliegue de visión bajo demanda: el proyector mmproj en BF16 con activación INT8 on-demand permite tareas de VQA o descripción de imágenes sin cargar permanentemente el peso de visión.
- Laboratorio de investigación sobre cuantización EXL3: los overlays LUT3, routers destilados y QSA permiten reproducir mediciones y fórmulas en un entorno controlado.

## Benchmarks y rendimiento

| Metrica | HX 370 / 890M · 35 W · 32 GB | Strix Halo / 8060S · 80 W · 26 GiB | Referencia model card |
|---|---:|---:|---|
| Decode 1 slot — codigo / prosa / copia | 64,6 / 55,3 / 104,5 tok/s | 117,6 / 99,5 / 187,7 tok/s | — |
| Prefill frio — 4K / 16K / 32K | 975 / 1.062 / 1.061 tok/s | 2.241 / 2.412 / 2.413 tok/s | — |
| Prefill largo — 130K / 192K | no disponible | 2.301 / 2.209 tok/s | — |
| Decode agregado multi-slot — B=2 / 3 / 4 | 63,7 / 79,6 / 90,2 tok/s | 96,7 / 129,1 / 149,4 tok/s | — |
| Verificacion especulativa @100 % — B2K2 / B2K3 / B4K1 | 101,9 / 108,3 / 110,9 tok/s | 188,5 / 216,0 / 206,8 tok/s | — |
| 4×192K concurrentes | no disponible | 4/4, 451,3 s, pico 18,38 GiB | — |
| MMLU | 232/300 (77,3 %) segun banner | paridad en misma muestra | 77,3 % MMLU (banner) |
| GSM8K | 97/100 (97,0 %) | no disponible | 97,0 % GSM8K (banner) |
| Agentico | 22/22 | no disponible | 22/22 (tabla) |
| Agujas 32–260K | no disponible | paridad | — |
| Formatos / sesiones | no disponible | 45/45 / 5/5 | — |

La model card advierte de que la muestra es pequeña y que la paridad está dentro del ruido, no siendo una declaración amplia de calidad.

## Requisitos de hardware

- Presupuesto residente en motor: 12,72 GiB; solo expertos MoE 9,66 GiB; arenas 11,07 GiB. El repositorio completo ocupa 30,8 GB, pero la descarga de ejecución usa q2pro-2bpw/.
- Equipos verificados: Ryzen AI 9 HX 370 / Radeon 890M (gfx1150), 32 GB, 35 W; Ryzen AI Max+ 395 / Radeon 8060S (gfx1151), presupuesto de 26 GiB, 80 W.
- Perfiles simulados (hardware real pendiente): 16 GB (con UMA 512 MB, cap 12–13 GiB, hasta 1×175K) y 24 GB (cap 20 GiB + heap unificado RADV, hasta 1×1M o 4×192K); Radeon 780M (gfx1103) pendiente.
- No cabe en GPU consumer convencional con VRAM dedicada: el runtime depende de memoria unificada APU con RADV y del motor shifter-gfx11; no hay datos para RTX 4090, A100 ni H100.
- Opciones de despliegue: exclusivamente serve.py de noguerol/shifter-gfx11 (Vulkan); llama.cpp no puede cargar el checkpoint y ExLlamaV3 no usa los caminos LUT3/router/KV-Q4 del fork.
- Latencia y throughput: según la tabla de benchmarks, 64,6 tok/s de decode de código y 975–1.062 tok/s de prefill en HX 370; 117,6 tok/s y 2.241–2.413 tok/s en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-shifter-gfx11 | 35B (no verificado), A3B MoE | 262K servido; 4×192K en 26 GiB | MMLU 77,3 %, GSM8K 97,0 %; 64,6–117,6 tok/s decode | Apache 2.0 | HF, solo shifter-gfx11 |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE | no disponible | no disponible | Apache 2.0 (según base) | HF, arquitectura Qwen4 |
| Qwen4-35B-A3B-GSQ-RCO-GGUF (ISTA-DASLab) | 35B MoE cuantizado | no disponible | no disponible | no disponible | HF, para llama.cpp/GGUF |
| Versión BF16/alta precisión del base | 35B MoE | no disponible | no disponible | Apache 2.0 | no disponible en la informacion |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al ser una cuantización extrema (media 2,50 bpw) cabe esperar degradación en tareas sensibles a precisión numérica.
- Riesgo de alucinación: la model card indica que la muestra de calidad es pequeña (232/300 en MMLU) y que la paridad está dentro del ruido; no respalda una declaración amplia de calidad.
- Contexto e idioma: solo inglés y castellano; el contexto máximo medido a 192K depende de perfiles concretos (26 GiB); el prefill a 128K en 16 GB es aproximadamente 2× más lento con chunk128.
- Licencia: Apache 2.0 en la model card; no se detallan restricciones específicas para uso comercial.
- Producción: HX_HEAD_CASCADE debe permanecer a 0 (valor 1 corrompe rutas/XML); chunk=4096, HX_PREFILL_TOPK=6 y HX_QSA_TOPP=64 fueron rechazados; el checkpoint exige shifter-gfx11 y no es portable a llama.cpp ni a ExLlamaV3.
- Hardware: los perfiles de 16 GB y 24 GB son simulados y el soporte de Radeon 780M está pendiente de verificación real.
- El banner cita 64,6 tok/s y 1.061 tok/s de prefill a 35 W y 4×192K en 32 GB, datos que en la tabla de mediciones aparecen bajo Strix Halo o cap-sim; conviene contrastar con evals/README.md.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/off-engineering/Qwen4-35B-A3B-shifter-gfx11
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio shifter-gfx11: https://github.com/noguerol/shifter-gfx11
- Fork de origen shifter-780m: https://github.com/busterwood/shifter-780m
- Evaluaciones: https://huggingface.co/off-engineering/Qwen4-35B-A3B-shifter-gfx11/blob/main/evals/README.md
- Benchmarks del motor: https://github.com/noguerol/shifter-gfx11/blob/main/docs/BENCHMARKS.md
- Soporte: https://github.com/noguerol/shifter-gfx11/blob/main/docs/SUPPORT.md
- GGUF de engramas: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF

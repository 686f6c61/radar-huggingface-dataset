# Soulfate24/Ornith-1.5-9B-MTP-DFlash-Paretrix-GGUF

## Resumen

Ornith-1.5-9B-MTP-DFlash-Paretrix-GGUF es una coleccion de cuantizaciones GGUF del modelo base ornith-ai/Ornith-1.5-9B (8.953.803.264 parametros totales, unos 9B), publicada por el usuario Soulfate24 dentro de su suite Paretrix Quantization Suite. No es un modelo nuevo: es una redistribucion optimizada del modelo original en formato llama.cpp, acompanada de modulos de decodificacion especulativa (un draft DFlash oficial y un draft MTP "lite32K") y de una escalera de "rungs" de cuantizacion calibrados empiricamente con metricas de perplejidad (PPL), divergencia KL (KLD) y coincidencia top-p frente a la referencia Q8_0.

El interes practico reside en que ofrece una gradacion fina de tamanos (desde 9.086 MiB en Q8_0 hasta 3.804 MiB en Femto-21pc) con curvas de degradacion medidas, de modo que el usuario puede elegir el punto de la frontera de Pareto que mejor se ajuste a su VRAM disponible. Ademas, los modulos de speculative decoding permiten acelerar la inferencia entre 1,7x y 2,6x segun configuracion, con un consumo adicional de VRAM muy contenido (unos 280 MiB de VRAM para el draft MTP lite32K, con su embedding en memoria de host).

La ficha se centra en la informacion disponible en la model card y en los metadatos del Hub; los datos sobre arquitectura interna, datos de entrenamiento o benchmarks academicos del modelo base no estan publicados en la informacion proporcionada y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer de 9B; la cuantizacion no altera la arquitectura) |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; las pruebas de velocidad se realizaron con prefijo de 16.000 tokens (`-c 16384`) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx (stock) y rungs Paretrix: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc; modulos draft en Paretrix-Balanced y BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); repo con libreria transformers declarada y tamano total de 333,0 GB |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base ornith-ai/Ornith-1.5-9B ni su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO). Lo que si se documenta es la tecnica de cuantizacion aplicada: Paretrix, una suite de cuantizacion "activation-aware" para GGUF que planifica cada rung para que no exista una mejor relacion calidad/tamano entre las opciones medidas, evaluando con PPL, KLD, RMS delta-p y coincidencia top-p sobre un regimen de evaluacion de contexto 4096 x 7. El resultado es una escalera de 8 rungs Paretrix mas las cuantizaciones stock de llama.cpp, con la regla de seleccion "mod 3 ladder" que marca con estrella el rung recomendado (Mini-30pc, 5.277 MiB).

El componente diferencial son los modulos de speculative decoding incluidos. Por un lado, el DFlash draft oficial de ornith-ai (858 MiB en Paretrix-Balanced), que acelera el objetivo con KV q8_0 (101,0 t/s, x2,19) o KV q5_1 (98,5 t/s, x2,60). Por otro, el MTP lite32K, un draft independiente que recorta la cabeza de vocabulario a los 32.768 tokens mas generados mediante una tabla `d2t` (PR #29143 de llama.cpp, build b13009+), reduciendo la lectura por paso de draft de 248K a 32K filas y logrando 79,9 t/s (x2,15) frente a 62,8 t/s (x1,70) del MTP fusionado. La version MTP recomienda KV cache q5_1 y draft cache q8_0, y no debe combinarse simultaneamente con un draft DFlash o DSpark.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Decodificacion especulativa mediante draft DFlash o MTP, con aceleracion medida de hasta x2,60.
- Capacidad multimodal: el tag `vision` aparece en los metadatos del repo, aunque la model card no detalla el uso de vision.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con llama.cpp / llama-server.
- Soporte de cuantizacion selectiva por capas y modulos (imatrix, hybrid-quantization, pareto, rco).
- No se documentan en la informacion disponible capacidades de tool calling, agentes, modo thinking ni multilingues especificas.

## Casos de uso

- Despliegue en GPU de consumo: con Mini-30pc (5.277 MiB) o Nano-27pc (4.793 MiB) el modelo cabe en una RTX 4060 de 8 GB junto con el draft MTP lite32K (unos 280 MiB de VRAM adicionales), tal como se valido en las mediciones del autor.
- Servicio de chat de baja latencia: usar Nano-27pc con DFlash draft y KV q5_1 para obtener 98,5 t/s (x2,60) en un prefijo de 16K tokens, adecuado para asistentes interactivos con contexto largo.
- Inferencia en servidor con maxima fidelidad: Q8_0 (9.086 MiB, PPL 8,9612, delta +0,0426, KLD 0,0109) o Fidelity-48pc (8.212 MiB) para tareas donde la degradacion de calidad no es aceptable, como generacion de codigo o resumenes tecnicos.
- Entornos con VRAM muy limitada: Femto-21pc (3.804 MiB) o Pico-24pc (4.306 MiB) permiten ejecutar el modelo en GPUs de 6 GB, asumiendo mayor KLD (0,1809 y 0,1213 respectivamente).
- Evaluacion comparativa de cuantizaciones: la escalera Paretrix con metricas PPL/KLD/top-p permite reproducir estudios de degradacion por cuantizacion en pipelines de investigacion.
- Integracion en pipelines CI/CD de llama.cpp: los modulos MTP lite32K y DFlash permiten configurar llama-server con `--spec-type draft-mtp` o `--spec-type draft-dflash` y `--spec-draft-n-max 5` para acelerar pruebas de regresion de prompts.

## Benchmarks y rendimiento

Metricas de cuantizacion publicadas por el autor (PPL, delta PPL, KLD, RMS delta-p y top-p):

| Modelo | MiB | PPL | Delta PPL | KLD | RMS delta-p | Top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 9086 | 8,9612 | +0,0426 | 0,0109 | 2,77% | 97,8% |
| Fidelity-48pc | 8212 | 8,9772 | +0,0585 | 0,0115 | 2,67% | 97,4% |
| Precision-42pc | 7224 | 9,0196 | +0,1010 | 0,0151 | 3,23% | 96,4% |
| Q6_K-imx (stock) | 7018 | 8,6603 | -0,2584 | 0,0271 | 4,02% | 95,6% |
| Quality-36pc | 6255 | 8,8420 | -0,0766 | 0,0252 | 3,76% | 95,0% |
| Q5_K_M-imx (stock) | 6194 | 8,7361 | -0,1825 | 0,0308 | 4,00% | 94,7% |
| Compact-33pc | 5766 | 8,7798 | -0,1389 | 0,0348 | 4,85% | 93,5% |
| Mini-30pc (recomendado) | 5277 | 8,8869 | -0,0318 | 0,0464 | 5,45% | 92,1% |
| IQ4_XS-imx (stock) | 5016 | 9,2510 | +0,3324 | 0,0705 | 6,74% | 91,0% |
| Nano-27pc | 4793 | 8,9736 | +0,0549 | 0,0606 | 6,47% | 90,6% |
| Pico-24pc | 4306 | 8,6405 | -0,2782 | 0,1213 | 8,76% | 86,9% |
| IQ3_M-imx (stock) | 4262 | 8,9775 | +0,0588 | 0,1724 | 10,73% | 84,9% |
| Femto-21pc | 3804 | 9,1593 | +0,2406 | 0,1809 | 10,99% | 82,9% |

Rendimiento de decodificacion especulativa (RTX 4060 8 GB, build 13024, prefijo 16.000 tokens, `--spec-draft-n-max 5`, media de dos barridos):

| Objetivo | Draft | Modulo | KV | Velocidad |
|---|---|---|---:|---|
| Nano-27pc | DFlash oficial | 858 MiB | q8_0 | 101,0 t/s (x2,19) |
| Nano-27pc | DFlash oficial | 858 MiB | q5_1 | 98,5 t/s (x2,60) |
| Quality-36pc | MTP fusionado | 171 MiB | q8_0 | 62,8 t/s (x1,70) |
| Quality-36pc | mtp-lite32K | 1072 MiB | q8_0 | 79,9 t/s (x2,15) |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3.804 MiB (Femto-21pc) y 9.086 MiB (Q8_0) solo para los pesos; anadir el KV cache segun contexto y tipo (q8_0 o q5_1).
- GPU recomendadas: el autor valida en RTX 4060 8 GB; configuraciones mayores (RTX 4090, A100, H100) son aplicables pero no se han medido en la informacion disponible.
- Cabe en GPU de consumo: si, desde 4 GB con Femto-21pc hasta 8 GB con Mini-30pc o Nano-27pc mas draft.
- Opciones de despliegue: llama.cpp / llama-server (build b13009+ para el MTP lite32K; b13024 con PR #31372 para DFlash); el repo declara compatibilidad con endpoints.
- Latencia y throughput: hasta 101,0 t/s con DFlash y KV q8_0, y 79,9 t/s con MTP lite32K en RTX 4060 8 GB.
- El draft mtp-lite32K pesa 1.072 MiB, pero su embedding (796 MiB) reside en memoria de host, por lo que ocupa unos 280 MiB de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-MTP-DFlash-Paretrix-GGUF (este) | 8,95B | no disponible | PPL 8,64-9,25 segun rung; hasta 101 t/s con draft | MIT | GGUF en Hugging Face |
| ornith-ai/Ornith-1.5-9B (base) | 8,95B | no disponible | referencia sin cuantizar | MIT | Hugging Face |
| ornith-ai/Ornith-1.5-9B-DFlash (draft) | no disponible | no disponible | draft de 858 MiB, x2,19-x2,60 | MIT | Hugging Face |
| Cuantizaciones stock llama.cpp (Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx) | 8,95B | no disponible | PPL 8,66-9,25 | MIT | incluidas en este repo |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos, idiomas soportados ni datos de entrenamiento del modelo base; no es posible evaluar riesgos de sesgo con la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; las metricas publicadas son de perplejidad y divergencia KL, no de factualidad.
- Limitaciones de contexto: la longitud de contexto oficial no se indica; las mediciones se hicieron con `-c 16384`, por lo que no hay garantia de comportamiento mas alla de ese prefijo.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; el enlace de licencia apunta al modelo base.
- Caveats de produccion: la version MTP no debe ejecutarse simultaneamente con un draft DFlash o DSpark; el MTP lite32K requiere llama.cpp b13009 o superior (builds anteriores rechazan su cabeza de 32K); el DFlash requiere build 13024 con PR #31372.
- La seleccion de rung implica un compromiso medido: Femto-21pc y Pico-24pc presentan KLD de 0,1809 y 0,1213, muy superiores a los 0,0109 de Q8_0.
- El repo ocupa 333,0 GB en total, por lo que descargar todas las variantes es costoso en disco.
- El tag `vision` esta presente pero sin documentacion de uso; no asumir capacidades multimodales en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/Ornith-1.5-9B-MTP-DFlash-Paretrix-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Draft DFlash: https://huggingface.co/ornith-ai/Ornith-1.5-9B-DFlash
- Licencia: https://huggingface.co/ornith-ai/Ornith-1.5-9B/blob/main/LICENSE
- Paretrix Quantization Suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp: https://github.com/ggml-org/llama.cpp

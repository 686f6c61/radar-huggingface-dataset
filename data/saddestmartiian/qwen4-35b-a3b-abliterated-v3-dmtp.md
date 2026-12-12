# saddestmartiian/Qwen4-35B-A3B-Abliterated-v3-dmtp

## Resumen

Qwen4-35B-A3B-Abliterated-v3-dmtp es un artefacto de decodificación especulativa (drafter) publicado por el usuario saddestmartiian sobre el modelo objetivo satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated-v3. No es un modelo de lenguaje completo e independiente: es un par de pesos auxiliares (un drafter DMTP de 5 capas y una superposición MTP-T1 nativa de 857M parámetros) diseñados para acelerar la inferencia del modelo base mediante decodificación especulativa con rechazo exacto, que el autor describe como sin pérdida respecto a la distribución del modelo objetivo.

El repositorio declara 358.857.216 parámetros en safetensors (el drafter), pero los pesos MTP adicionales se distribuyen en un segundo fichero de 1,6 GiB con tensores BF16 densos y de expertos enrutados. Está pensado para el motor qwengine del mismo autor y depende de una pila de PRs upstream para funcionar. La licencia es Apache 2.0.

Su relevancia es práctica: documenta con mediciones en una RTX 5090 (sm_120a) el rendimiento de la decodificación especulativa sobre un Qwen4 de 35B totales y 3B activos (MoE) en contextos de hasta 1M tokens, con métricas de KLD, aceptación y throughput. Es material de interés para quien despliegue el modelo base con qwengine y quiera exprimir velocidad sin degradar la distribución de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter DMTP de 5 capas + superposición MTP-T1 nativa (29 tensores densos + 256 tensores de expertos enrutados en BF16) sobre un modelo base MoE Qwen4-35B-A3B |
| Parametros totales | 358.857.216 (safetensors del drafter); superposición MTP-T1 de 857M parámetros adicionales |
| Parametros activos | No disponible (el modelo base es A3B, ~3B activos; el drafter no es MoE) |
| Longitud de contexto | Hasta 1M tokens verificados en pruebas (entrenamiento hasta 100K; benchmarks hasta 1M con k4v4) |
| Tipos de cuantizacion | KV k8v8 y k4v4; INT8 A8W8 denso con H64; PLE INT4; FP8 para DMTP; NVFP4 en el modelo base |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors, 685 MiB; Qwen4-35B-A3B-v3-mtp-t1-unfrozen-big.safetensors, 1,6 GiB) |

## Arquitectura y entrenamiento

El componente principal es un drafter DMTP (Dynamic Multi-Token Prediction) de 5 capas que se acopla a una superposición MTP-T1 nativa del modelo base, descongelada y reentrenada. La superposición contiene 29 tensores densos y 256 tensores de expertos enrutados en BF16, lo que la vincula a la estructura MoE del Qwen4-35B-A3B. El drafter se entrena por autodestilación sin pérdida contra el modelo objetivo, de modo que la decodificación especulativa con muestreo de rechazo exacto reproduce la distribución del target.

El entrenamiento de la versión v2 (Scaled Release) usó 3,08M tokens nuevos de trayectorias «thinking» de Abliterated v3 (1.855 secuencias, 8,01M tokens totales, contextos de hasta 100K). La superposición MTP-T1 se entrenó 4.500 pasos (anchors=144, grad_accum=2, lr=1,5e-5 en densos y 5e-6 en expertos enrutados, refuerzo de contexto largo de 2,5x); el drafter DMTP se coadaptó 8.000 pasos (lr=1,5e-5 coseno, anchors=128, refuerzo 2,0x) contra el nuevo hmtp.bin NVFP4 y taps ocultos exactos. El autor documenta un plateau de capacidad: el escalado posterior Round 2B no mejora la aceptación (alpha[0]=0,7864 frente a 0,7873; e_accept=2,4851 frente a 2,4883 sobre 8.479 bloques retenidos), lo que sitúa a esta versión en el techo de la arquitectura 1-shot MTP-T1 + DMTP de 5 capas.

## Capacidades

- Aceleración de decodificación especulativa sin pérdida sobre el modelo objetivo Qwen4-35B-A3B-NVFP4-Abliterated-v3, con rechazo exacto.
- Generación de borradores multi-token (hasta 6 slots verificados) con tasas de aceptación medidas (e_accept de 2,8750 a 2,8899 en la versión v2).
- Soporte de contextos largos: validado con pruebas de agujas (needles) a 1M tokens, 3 de 3 correctas con k4v4.
- Compatibilidad con modos de cuantización mixta del motor: KV k8v8 y k4v4, INT8 A8W8 denso con H64, PLE INT4 y FP8 para el drafter.
- Integración con el modo de bucle (loop-depth 2 y 3) del motor qwengine, que mejora la calidad a costa de throughput.
- No incorpora por sí mismo capacidades de visión, audio, tool calling ni agentes: estas dependen del modelo base, sobre el que esta ficha no aporta datos.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue de inferencia de alta velocidad del Qwen4-35B-A3B: el drafter permite alcanzar medianas de 840,6 tok/s en contexto de 1K y 521,5 tok/s a 128K en una RTX 5090, adecuado para servicios interactivos con muchos usuarios concurrentes.
- Procesamiento de documentos largos: con contexto de hasta 1M tokens y needles 3/3 a esa profundidad, sirve para resumir o consultar corpus extensos (expedientes, bases de código, informes) en una sola pasada.
- Evaluación de pipelines de decodificación especulativa: el repositorio incluye matrices controladas de MMLU-Pro, IFEval y LiveCodeBench que permiten reproducir y comparar configuraciones de cuantización y bucle.
- Investigación sobre MTP y drafters: los checkpoints v1 y v2 permiten estudiar el efecto del escalado en la aceptación y confirmar el plateau de capacidad documentado.
- Generación de código asistida: el modelo base con thinking mode y este drafter alcanzan 8/12 en LiveCodeBench v6 en la pantalla de calidad, útil para autocompletado y generación en IDE con latencia baja.
- Razonamiento con contexto largo en producción: el modo loop-depth 2 eleva la calidad a 91/114 en la pantalla agregada, adecuado para tareas de razonamiento multi-paso donde prima la precisión sobre el throughput.
- Reproducción de benchmarks de KV: las configuraciones k8v8 y k4v4 con KLD de 0,0257-0,0286 y 0,0367 respectivamente permiten validar políticas de cuantización de caché en despliegues reales.

## Benchmarks y rendimiento

Resultados publicados por el autor en RTX 5090 (sm_120a, qwengine, QWENGINE_PLE_INT4=1):

| Prueba | Configuracion | Resultado |
|---|---|---|
| KLD Wikitext-2 16K | k8v8 INT8 A8W8 + PLE_INT4 | 0,0257-0,0286 (FP8 stock: 0,0320) |
| KLD Wikitext-2 16K | k4v4 | 0,0367 (FP8 stock k4v4: 0,0405) |
| MMLU-Pro 2x2 (42 items) | v2 MTP-big + DMTP-big | 604,0 tok/s med (35/42) |
| Pantalla 114 items, loop OFF | v2 scaled | 86/114 (35/42 MMLU, 43/60 IFEval, 8/12 LCB) |
| Pantalla 114 items, loop-depth 2 | Looped-Qwen4 | 91/114 (79,8%) |
| Pantalla 114 items, loop-depth 3 | Looped-Qwen4 | 88/114 (77,2%) |
| Needles 1M k4v4 | QWENGINE_DMTP_FP8=1 | 3/3 PASS (30,8 GiB VRAM pico) |

Barrido de profundidad (t=1.0, top_p=0.95, top_k=20, thinking ON, loop OFF):

| Profundidad | KV | Prefill frio (t/s) | TTFT frio | TTFT caliente | Decode med (t/s) | Decode max (t/s) |
|---:|---|---:|---:|---:|---:|---:|
| 1K | k8v8 | 23.178 | 42 ms | — | 840,6 | 931,9 |
| 32K | k8v8 | 27.094 | 1,21 s | 152 ms | 538,3 | 635,6 |
| 64K | k8v8 | 28.278 | 2,32 s | 155 ms | 766,5 | 797,1 |
| 128K | k8v8 | 27.843 | 4,70 s | 164 ms | 521,5 | 597,2 |
| 256K | k8v8 | 26.908 | 9,59 s | 162 ms | 572,0 | 743,8 |
| 512K | k4v4 | 23.593 | 22,04 s | 219 ms | 583,6 | 666,7 |
| 1M | k4v4 | 16.219-19.300 | 51,9-61,6 s | 56-61 ms | 333,2 | 366,9 |

## Requisitos de hardware

- VRAM: 30,8 GiB de pico documentados en la prueba de needles a 1M con k4v4 y FP8 para DMTP; el modelo base NVFP4 más el drafter requieren una GPU de gran capacidad.
- GPU recomendada: RTX 5090 (sm_120a), la única plataforma con benchmarks verificados en el repositorio. No hay datos para A100, H100 ni otras GPU.
- GPU de consumo: cabe en una RTX 5090 con las configuraciones documentadas; no se aportan datos para GPUs de menor VRAM.
- Despliegue: motor qwengine (qwengine-serve) con variables QWENGINE_DENSE_INT8, QWENGINE_DENSE_INT8_H64, QWENGINE_PLE_INT4, QWENGINE_DRAFT_SHAPE, QWENGINE_SPEC_CONF y QWENGINE_MTP_OVERRIDE. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput: hasta 931,9 tok/s de pico en 1K y 333,2 tok/s de mediana a 1M; prefill de hasta 35,8K t/s con pp4096 y las PRs #16 y #19.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-v3-dmtp | 358,9M (drafter) + 857M (MTP-T1) | hasta 1M | Decodificación especulativa sin pérdida | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-NVFP4-Abliterated-v3 | 35B totales, 3B activos (MoE) | hasta 1M | Modelo objetivo cuantizado NVFP4 | No disponible | Hugging Face |
| Piggy12/Qwen4-35B-A3B-dmtp | No disponible | No disponible | Drafter DMTP previo | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparables con otros drafters o modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo base satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated-v3 y el motor qwengine para funcionar.
- Depende de una pila de PRs upstream (#4, #6-#16, #19) que pueden no estar fusionadas en la rama principal de qwengine.
- Los benchmarks proceden de una única plataforma (RTX 5090, sm_120a); el rendimiento en otras GPU no está verificado.
- El autor documenta un plateau de capacidad: escalados posteriores no mejoran la aceptación, lo que limita las expectativas de mejora futura de esta arquitectura.
- El modelo base está etiquetado como «Abliterated», lo que implica que se ha eliminado el comportamiento de rechazo; esto conlleva riesgos de contenido inapropiado y requiere filtros externos en producción.
- Los idiomas soportados no están documentados; no se puede garantizar calidad multilingüe.
- Riesgo de alucinación y sesgos del modelo base: no evaluados en esta información.
- Las pruebas de calidad se basan en muestras pequeñas (42, 60 y 12 ítems por benchmark), con intervalos de confianza amplios.
- La licencia Apache 2.0 se declara para el repositorio del drafter; conviene verificar la licencia del modelo base antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/saddestmartiian/Qwen4-35B-A3B-Abliterated-v3-dmtp
- Modelo base: https://huggingface.co/satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated-v3
- Modelo base previo: https://huggingface.co/Piggy12/Qwen4-35B-A3B-dmtp
- Motor qwengine: https://github.com/satellitedown/qwengine

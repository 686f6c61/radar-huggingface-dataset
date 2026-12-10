# ziouf/Qwen4-35B-A3B-Custom-Loom

## Resumen

Qwen4-35B-A3B-Custom-Loom es una tarjeta de despliegue (Loom card) publicada por el usuario ziouf que porta el modelo Qwen4-35B-A3B, un transformer MoE híbrido con atención GDN y QSA de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos, al runtime Loom. No redistribuye los pesos: incluye los programas, la configuración y los punteros a los pesos GGUF en cuantización Q4_K_M alojados en el repositorio base loom-fun/Qwen4-35B-A3B-GGUF.

El interés de esta ficha no está en el modelo lingüístico en sí, sino en las optimizaciones de inferencia que aplica sobre el puerto upstream: cache compacta QSA, ajustes de MoE, GDN y decodificación especulativa multi-token (MTP). Según las mediciones del autor en un AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) y 122,7 GB de RAM, la tarjeta sostiene la ventana nativa completa de 1.048.576 tokens y mejora de forma notable el decode en contexto largo frente al puerto upstream.

Es relevante ahora porque demuestra que un MoE de 35B en Q4_K_M puede servirse con contexto de un millón de tokens en hardware de consumo de gama alta con memoria unificada, manteniendo entre 33 y 98 tok/s de decode según la profundidad del contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida con atención GDN + QSA (transformer con capas de atención lineal GDN y atención QSA) |
| Parametros totales | 35B |
| Parametros activos | ~3B |
| Longitud de contexto | 1.048.576 tokens (ventana nativa) |
| Tipos de cuantizacion | Q4_K_M (GGUF); splits internos q4_k/q6_k en el decode de MoE |
| Idiomas soportados | en, fr (declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (referenciados, no incluidos en este repositorio); configuración en model.json.lock |
| Runtime | Loom (librería loom, loom/hrx v0.3.0) |
| Servidor de referencia | lemonade-server 2026.50.7 |
| Modelo base | loom-fun/Qwen4-35B-A3B-GGUF |
| Pool KV | 1.310.720 posiciones compartidas entre 4 filas de batch (~327k por stream) |

## Arquitectura y entrenamiento

La model card describe el modelo subyacente como un MoE híbrido de 35B parámetros con unos 3B activos que combina capas de atención GDN (atención lineal con estado recurrente) y capas de atención QSA. Esta combinación es la que permite sostener un contexto de 1.048.576 tokens sin que el coste de atención crezca de forma cuadrática en toda la red. La tarjeta aplica además decodificación especulativa multi-token (MTP) con profundidad de borrador 3, lo que se traduce en tasas de aceptación de entre 0,47 y 0,61 a lo largo de todo el barrido de contexto.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. La tarjeta tampoco documenta el proceso de entrenamiento: su aportación es exclusivamente de inferencia. Las optimizaciones aplicadas incluyen GEMM_XPAD=64 sobre las GEMM m256, ajustes de MoE (MOE_F16_CHAIN, MOE_ROUTE_GEMM, MOE_WS128, MOE_ROUTE_OVERLAP=2, MOE_DD con splits gu:q4_k,dn:q6_k,dn:q4_k), ajustes de GDN (GDN_CHUNK11, GDN_AB_LIVE, GDN_REC_QK, GDN_FOLD, GDN_LAZY_FOLD, GDN_FOLD_U=2), optimizaciones de hyper-connections y RoPE (HC_PF_REBUILD, HC_PF_MIXTAIL, HC_PF_MIX128, HC_PF_DTILE, HC_POST_SKIP, HC_DECODE_FUSED=3, ROPE_SPREAD=3, ROPE_QG_DEC) y de QSA (QSA_SPLIT_SELECT, QSA_PROJ_TILE64, QSA_CHUNK_LISTED, QSA_GEMV_U=8, QSA_ATTEND_KVONCE, QSA_COMPACT_CACHE con cache del indexador en planos compactos).

## Capacidades

- Generación de texto conversacional en inglés y francés.
- Razonamiento con modo thinking activable o desactivable mediante chat_template_kwargs.enable_thinking y ajuste de esfuerzo con reasoning_effort.
- Procesamiento de contexto muy largo: la ventana nativa de 1.048.576 tokens se sirve completa, con una petición de 1.047.921 tokens completada en 773 segundos.
- Capacidades de código: los escenarios de coding de lemonade bench (code-short, code-explain, code-debug) alcanzan entre 103 y 114 tok/s de decode.
- Decodificación especulativa MTP integrada en el runtime, con aceptación estable en todo el rango de contexto.
- Preset de sampling por defecto orientado a evitar bucles de razonamiento (temperatura 0,6, top_p 0,95, top_k 20, penalizaciones ligeras).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Análisis de repositorios y bases de código completas: con un millón de tokens de contexto se puede cargar un proyecto entero y hacer preguntas transversales sobre él sin trocear; los escenarios de coding del banco de pruebas muestran 103-114 tok/s de decode a 4k, suficiente para uso interactivo.
- Revisión de documentación técnica extensa: contratos, normativas o manuales de cientos de miles de tokens pueden procesarse en una sola petición; el prefill se mantiene por encima de 2.300 tok/s hasta 128k y en 1.356 tok/s en la ventana completa.
- Asistentes conversacionales de contexto largo: el pool KV de 1.310.720 posiciones repartido en 4 filas permite cuatro streams concurrentes de ~327k tokens cada uno, útil para sesiones de chat persistentes con historial muy extenso.
- Procesamiento por lotes de documentos largos en hardware de consumo: con 122,7 GB de RAM unificada y Q4_K_M, el modelo cabe en una estación AMD Ryzen AI Max+ 395 sin GPU dedicada, lo que abarata el despliegue on-premise.
- Generación y depuración de código en pipelines internos: los escenarios code-debug y code-explain muestran latencias de primera respuesta de ~2,1 s y decode superior a 100 tok/s, adecuadas para herramientas de asistencia en IDE.
- Investigación sobre inferencia eficiente: la tarjeta sirve como referencia reproducible de optimizaciones QSA, GDN y MoE sobre un runtime concreto, con cifras de prefill, decode y aceptación MTP publicadas para cada profundidad de contexto.
- Evaluación comparativa de puertos de inferencia: al publicar el barrido completo frente al puerto upstream (rev 807a999) en la misma máquina, permite medir el impacto de cada optimización de forma aislada.

## Benchmarks y rendimiento

Barrido de contexto completo en AMD Ryzen AI Max+ 395 / Radeon 8060S (gfx1151), 122,7 GB RAM, lemonade-server 2026.50.7, loom/hrx v0.3.0. Una petición en streaming por tamaño, 128 tokens greedy tras un documento real, thinking desactivado, preset propio de la tarjeta:

| Contexto (tokens) | Prefill (tok/s) | TTFT | Decode (tok/s) | Aceptación MTP |
|---|---|---|---|---|
| 1.140 | 2.809 | 0,4 s | 96,8 | 0,493 |
| 2.217 | 3.259 | 0,7 s | 96,9 | 0,520 |
| 4.291 | 3.172 | 1,4 s | 98,8 | 0,534 |
| 8.193 | 3.410 | 2,4 s | 90,7 | 0,474 |
| 16.627 | 3.197 | 5,2 s | 92,5 | 0,487 |
| 33.421 | 3.046 | 11,0 s | 90,2 | 0,471 |
| 68.549 | 2.756 | 24,9 s | 98,1 | 0,576 |
| 136.888 | 2.383 | 57,4 s | 85,9 | 0,517 |
| 273.289 | 2.029 | 134,7 s | 64,2 | 0,487 |
| 546.687 | 1.663 | 328,7 s | 49,0 | 0,587 |
| 819.743 | 1.451 | 565,0 s | 36,0 | 0,534 |
| 1.047.921 | 1.356 | 772,7 s | 33,5 | 0,612 |

Comparativa con el puerto upstream (loom-fun, rev 807a999), misma máquina, mismos prompts, 85 GB de serve elástico, 128 tokens greedy, mediana de 2 ejecuciones:

| Contexto (tokens) | Prefill upstream → esta tarjeta | Decode upstream → esta tarjeta | Aceptación MTP |
|---|---|---|---|
| 4.281 | 3.305 → 3.113 (−6%) | 90,7 → 93,2 (+3%) | 0,520 → 0,485 |
| 33.412 | 3.126 → 3.042 (−3%) | 97,4 → 90,1 (−8%) | 0,681 → 0,472 |
| 68.540 | 2.822 → 2.751 (−3%) | 64,8 → 92,4 (+43%) | 0,525 → 0,526 |
| 136.881 | 2.383 → 2.368 (−1%) | 43,7 → 88,7 (+103%) | 0,582 → 0,526 |

Resultados de lemonade bench (--scenarios coding long-context --runs 2 --warmup 1):

| Escenario | Categoría | Contexto | Input | Decode (tok/s) | Prefill (tok/s) | TTFT | RAM |
|---|---|---|---|---|---|---|---|
| code-short | coding | 4k | 48 tok | 109,8 | 23,6 | 2,0 s | 43,6 GB |
| code-explain | coding | 4k | 195 tok | 114,4 | 94,1 | 2,1 s | 43,8 GB |
| code-debug | coding | 4k | 364 tok | 103,6 | 169,9 | 2,1 s | 44,0 GB |
| context-4k | long-context | 4k | 3.222 tok | 86,8 | 1.089,6 | 3,0 s | 47,3 GB |
| context-multi-turn | long-context | 4k | 2.282 tok | 97,8 | 798,1 | 2,9 s | 47,7 GB |
| context-32k | long-context | 32k | 24.802 tok | 101,2 | 2.383,2 | 10,4 s | 48,6 GB |
| context-64k | long-context | 64k | 49.567 tok | 93,8 | 2.432,3 | 20,4 s | 49,4 GB |
| context-128k | long-context | 128k | 99.097 tok | 95,5 | 2.270,7 | 43,6 s | 51,0 GB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el modelo en Q4_K_M ocupa aproximadamente 43,6-51 GB de RAM durante los escenarios medidos (crece con el contexto: 43,6 GB a 4k, 51,0 GB a 128k). El serve elástico de referencia se configura con 85 GB.
- GPU recomendadas: el autor mide sobre AMD Ryzen AI Max+ 395 con Radeon 8060S (gfx1151) y 122,7 GB de RAM unificada. No se documentan mediciones en A100, H100 ni RTX 4090.
- Cabe en hardware de consumo de gama alta con memoria unificada; no se confirma su encaje en GPUs de consumo con VRAM discreta de 24 GB en la configuración probada.
- Opciones de despliegue: Loom (loom/hrx v0.3.0) sobre lemonade-server 2026.50.7. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: TTFT de 0,4 s a 1k y 772,7 s en la ventana completa; decode de 98,8 tok/s a 4k y 33,5 tok/s a 1.047k; prefill máximo de 3.410 tok/s en torno a 8k.
- El pool KV de 1.310.720 posiciones se comparte entre 4 filas de batch, de modo que cuatro streams concurrentes disponen de ~327k tokens de contexto cada uno.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Custom-Loom (esta tarjeta) | 35B | ~3B | 1.048.576 | Apache 2.0 | Loom + punteros GGUF Q4_K_M | Hugging Face (527 descargas) |
| loom-fun/Qwen4-35B-A3B-GGUF (upstream) | 35B | ~3B | 1.048.576 | Apache 2.0 (según modelo base) | GGUF | Hugging Face |
| Qwen4-35B-A3B (modelo original) | 35B | ~3B | 1.048.576 | Apache 2.0 (según model card) | no disponible en esta información | no disponible en esta información |

La comparativa de rendimiento entre esta tarjeta y el puerto upstream está en la sección de benchmarks: la mejora se concentra en el decode de contexto largo (+43% a 64k, +103% a 128k) a costa de un 1-6% menos de prefill. No se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La tarjeta no incluye los pesos: solo contiene programas, configuración y punteros a loom-fun/Qwen4-35B-A3B-GGUF. Sin acceso a ese repositorio la tarjeta no es funcional.
- El runtime es específico (Loom sobre lemonade-server); no se documenta compatibilidad con otros motores de inferencia, lo que limita la portabilidad.
- El decode greedy es propenso a bucles de razonamiento según el autor; el preset por defecto usa temperatura 0,6, top_p 0,95 y top_k 20. Reproducir las mediciones exige fijar temperatura 0.
- El rendimiento medido corresponde a una única plataforma (Ryzen AI Max+ 395, gfx1151); no hay datos en GPUs NVIDIA ni en otras configuraciones.
- Idiomas declarados limitados a inglés y francés; no se documenta soporte de castellano.
- No se han publicado evaluaciones de calidad (benchmarks académicos) ni análisis de sesgos o tasas de alucinación en la información disponible.
- Los escenarios de una sola ejecución por encima de 64k no tienen mediana de 3 ejecuciones, por lo que su variabilidad es mayor.
- El TTFT de los escenarios cortos de lemonade bench incluye la recarga del modelo entre ejecuciones y no es representativo del prefill real.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los pesos GGUF referenciados antes de desplegar en producción.

## Enlaces

- Tarjeta en Hugging Face: https://huggingface.co/ziouf/Qwen4-35B-A3B-Custom-Loom
- Repositorio del modelo base (pesos GGUF): https://huggingface.co/loom-fun/Qwen4-35B-A3B-GGUF
- Repositorio del runtime Loom: https://github.com/loom-fun

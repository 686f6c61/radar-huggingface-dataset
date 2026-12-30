# WynnD/Qwen3.8-Flash-Next-exl3-2.00bpw-v3-OPD-QAD

## Resumen

WynnD/Qwen3.8-Flash-Next-exl3-2.00bpw-v3-OPD-QAD es una cuantizacion EXL3 (ExLlamaV3) de punto medio de 2 bits (uniforme `2.00 bpw`) del modelo Qwen/Qwen3.8-Flash-Next, un MoE hibrido GDN + QSA de 125B parametros totales con 6B activos, publicado por el usuario WynnD el 30 de diciembre de 2026. El objetivo es hacer que un modelo de 125B quepa y rinda a velocidad util en una unica RTX 3090 de 24 GiB mediante cache de expertos Dynamic-LRU en VRAM (224 de 512 slots residentes) y KV en 8 bits (`--int8-kv`).

La cuantizacion no se limita a PTQ: combina una etapa de On-Policy Distillation y Quantization-Aware Distillation (OPD+QAD) con re-cuantizacion a 6.0 bpw de la columna densa y el `lm_head`, conservando en BF16 las proyecciones de la cabeza MTP para decodificacion especulativa (width=6). El resultado declarado por el autor es una perdida de fidelidad frente al profesor BF16 de 0.02506 de KLD en GPQA Diamond, con un 93.30% de Top-1.

Es relevante ahora porque demuestra que un MoE de 125B con contexto efectivo de hasta 262.272 tokens puede servirse en hardware consumer de 24 GiB con 84,5 tok/s de decodificacion a contexto cero y 2.292 tok/s de prefill a 64K, algo que en BF16 exigiria varias GPUs de 80 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con GDN (Gated DeltaNet) + QSA (Qwen Sparse Attention), 48 capas, 512 expertos enrutados por capa y cabeza MTP |
| Parametros totales | 125B (modelo base); 24.576 expertos enrutados en total; 51B en tabla de embedding n-gram (PLE); 4B en cabeza MTP |
| Parametros activos | 6B (MoE) |
| Longitud de contexto | Hasta 104.832 tokens de KV puramente en VRAM (8 bits) y 262.272 tokens totales con 2,2 GiB de RAM de host; el modelo base soporta contexto extendido mas alla de 128K |
| Tipos de cuantizacion | EXL3 `MUL1` uniforme 2.00 bpw (expertos enrutados), EXL3 6.0 bpw (columna densa y `lm_head`), 1.5 bpw (expertos MTP), EXL3_NGRAM_4BIT (tabla PLE), BF16 (routers, indexers, norms, hyper-connections, `embed_tokens`, proyecciones MTP), FP32 (estados de decaimiento GDN) |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-1.0 (`license: other`) |
| Formato de pesos | safetensors (EXL3 `MUL1`), libreria exllamav3; repo de 63,8 GB |

## Arquitectura y entrenamiento

El modelo base es un MoE hibrido que combina capas GDN (Gated DeltaNet, atencion lineal con estado recurrente) y QSA (atencion dispersa de Qwen), con 512 expertos enrutados por capa a lo largo de 48 capas, mas una tabla de embedding n-gram de 51B parametros (PLE, n-gram embedding) y una cabeza MTP de 4B para decodificacion especulativa. Los estados de decaimiento de GDN (`A_log`, `dt_bias`, 72 tensores) se conservan en FP32 completo, algo relevante porque son sensibles a la cuantizacion.

El pipeline de cuantizacion consta de una PTQ EXL3 uniforme a 2.00 bpw calibrada con secuencias EidoCal de longitud nativa (`scaled_hessian=True`, `max_scale_ratio=8.0`) usando un camino acelerado de PTQ para MoE (2,20x), seguido de un reparto equilibrado 33/33/33 con un 50% de On-Policy Distillation (OPD) y Quantization-Aware Distillation (QAD). Tras el QAD se re-cuantiza a 6.0 bpw la columna densa y el `lm_head` (301 lineales) con error proxy medio de 6,88e-5 y maximo de 2,17e-4. El checkpoint incluye ademas estadisticas de enrutamiento por capa (`expert_stats_v3_25m.safetensors`, 385 KiB) calculadas sobre una cache de profesor de 25,03M de tokens, usadas para sembrar los slots calientes de la cache Dynamic-LRU.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto largo, hasta 262.272 tokens efectivos en la configuracion documentada.
- Razonamiento experto: el autor reporta 90,91% en GPQA Diamond (180/198) con el modelo cuantizado.
- Razonamiento de cadena larga en tareas de contexto de 136K (30/30 PASS en el test Estonia).
- Codigo y matematicas: no se publican resultados especificos en la informacion disponible.
- Decodificacion especulativa nativa via cabeza MTP en BF16 (width=6), con ganancias de velocidad sin perdida de calidad de proyecciones.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y multi-step reasoning: no documentadas de forma explicita, aunque el Pipeline QAD y las pruebas LAVD sugieren tareas de agentes de contexto largo.
- Capacidades multilingues: no disponible.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline es text-generation.

## Casos de uso

- Inferencia local de un modelo de 125B en una RTX 3090 de 24 GiB: la combinacion de Dynamic-LRU (224/512 expertos residentes) y KV en 8 bits permite servir el modelo en hardware consumer, algo impracticable en BF16 (que requeriria ~250 GB).
- Analisis de documentos largos (hasta 262K tokens): con 104.832 tokens de KV en VRAM a 8 bits mas 157.440 en RAM de host, es viable procesar contratos, expedientes o bases de codigo completas en una sola pasada.
- Razonamiento cientifico y de dominio experto: el 90,91% en GPQA Diamond (con 95,3% en fisica y 89,2% en quimica) lo hace adecuado para asistentes de investigacion o resolucion de problemas tecnicos con verificacion humana.
- Evaluacion de tecnicas de cuantizacion: el checkpoint sirve como referencia para medir KLD frente a profesor BF16 (0,02506 en 24x4096 de GPQA Diamond) y comparar recetas OPD+QAD con las versiones 1.28 y 1.32 bpw del mismo autor.
- Generacion asistida con decodificacion especulativa: la cabeza MTP en BF16 con width=6 permite acelerar el decodificado en produccion sin degradar la calidad de las proyecciones.
- Investigacion sobre MoE disperso en GPU unica: las estadisticas de enrutamiento por capa y la telemetria QAD publica (qad.wynndrahorad.com) permiten estudiar trazas de expertos y optimizar politicas de cache.
- Despliegue en estaciones de trabajo de 48-96 GiB: con todos los expertos residentes en VRAM se elimina la penalizacion de cache y se aprovecha el prefill a 2.292 tok/s (64K).

## Benchmarks y rendimiento

| Benchmark | Resultado | Referencia / nota |
|---|---|---|
| GPQA Diamond (198 items, paired A/B) | 90,91% (180/198) | vs 85,86% de la V2 1.32 bpw (+5,05 pp) y 82,32% de la V1 1.28 bpw (+8,59 pp); IC 95% Wilson 86,09%-94,17%; McNemar p=0,0525 |
| GPQA Diamond - Biologia | 78,9% (15/19) | +10,5 pp sobre V2 |
| GPQA Diamond - Quimica | 89,2% (83/93) | +8,6 pp sobre V2 |
| GPQA Diamond - Fisica | 95,3% (82/86) | 0,0 pp sobre V2 |
| KLD vs profesor BF16 (24x4096, GPQA) | 0,02506 | -60,4% vs V2 (0,06320), -74,7% vs V1 (0,09914); Top-1 93,30% (+3,43 pp) |
| KLD vs profesor BF16 (panel OOD 4 dominios, 4K) | 0,03591 | -38,3% vs V2 (0,05821); Top-1 94,04% (+1,61 pp) |
| Estonia 136K long-context | 30/30 PASS (100%) | 0 fallos, media 2.993 tokens (-21,7% vs V2) |
| LAVD, 1x RTX PRO 6000 (SM120, FP8 KV, C=10) | 10/10 PASS (9 EXACT, 1 NEAR) | media 25.309 tokens (-28,4% vs V2); 118,6 tok/s medios / 119,6 tok/s agregados |
| LAVD, 1x RTX 3090 (SM86, int8 KV, Dynamic-LRU, C=2) | 9/9 completados (8 EXACT, 1 NEAR) | 88,1 tok/s medios / 84,9 tok/s agregados; TTFT 8,77 s; media 23.362 tokens (-33,9% vs V2) |
| Prefill RTX 3090 C=1 | 8K: 2.096 tok/s; 16K: 2.267 tok/s; 64K: 2.292 tok/s; 128K: 1.006 tok/s | +38,3% en 64K frente a V2; 1,84x frente a V3 BF16-KV en 64K |
| Decode RTX 3090 (C=1/C=2 agg) | 0 ctx: 84,5/102,3 tok/s; 16K: 83,9/104,5; 64K: 77,4/101,9; 128K: 77,3; 240K: 69,4 | a 128K supera los 75,9 tok/s de la V2 1.32 bpw |

## Requisitos de hardware

- VRAM estimada: el modelo ocupa 35,53 GB de bytes de dispositivo antes de descargar los expertos via Dynamic-LRU; en una RTX 3090 de 24 GiB, el autor reporta 20,7 GiB de pesos en GPU y 1,9 GiB de KV en VRAM, con 20 GiB libres en un host de 60 GiB.
- GPU recomendadas: RTX 3090 de 24 GiB (SM86, `--int8-kv`, Dynamic-LRU 224/512) como minimo documentado; RTX PRO 6000 (SM120, FP8 KV) alcanza 118,6 tok/s medios en LAVD; GPUs de 48-96 GiB permiten todos los expertos residentes en VRAM.
- Host: se recomienda 60 GiB de RAM para mapear `embed_tokens` (1,18 GiB) y la tabla n-gram (24,44 GiB) en RAM fijada o cache de disco de 4 GiB; el arranque en frio es de 17,5 s.
- Opciones de despliegue: ExLlamaV3 (unica libreria oficialmente soportada para este formato EXL3); no se documentan GGUF, vLLM, Ollama ni TGI para este checkpoint. Recetas de despliegue en Ampere/Ada en `hyperflare-ampere-ada-recipes`.
- Latencia y throughput: TTFT de 8,77 s en LAVD con C=2 en RTX 3090; prefill de 2.096-2.292 tok/s hasta 64K y 1.006 tok/s a 128K; decode de 69,4 tok/s a 240K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WynnD/Qwen3.8-Flash-Next-exl3-2.00bpw-v3-OPD-QAD | 125B totales / 6B activos | Hasta 262.272 tokens (VRAM + RAM) | GPQA 90,91%; KLD 0,02506 | qwen-community-1.0 | Hugging Face, exllamav3 |
| WynnD/Qwen3.8-Flash-Next-exl3-1.32bpw-v2-EidoCal-QAD | 125B / 6B activos | Inferior: 128K a 75,9 tok/s | GPQA 85,86%; KLD 0,06320 | qwen-community-1.0 | Hugging Face, exllamav3 |
| WynnD/Qwen3.8-Flash-Next-exl3-1.28bpw (V1) | 125B / 6B activos | No disponible | GPQA 82,32%; KLD 0,09914 | qwen-community-1.0 | Hugging Face |
| Qwen/Qwen3.8-Flash-Next (BF16) | 125B totales / 6B activos | Contexto nativo del modelo base | Profesor de referencia: KLD 0 y Top-1 100% | qwen-community-1.0 | Hugging Face |

## Limitaciones y advertencias

- Riesgo de alucinacion: no hay informacion sobre evaluaciones de alucinacion en la documentacion; el modelo conserva la distribucion del profesor BF16 con KLD de 0,02506, pero cualquier error del modelo base persiste.
- Perdida de fidelidad cuantizada: la KLD frente al profesor no es cero; el p99.9 de la divergencia por token en GPQA es 0,490, por lo que hay tokens con derivas significativas.
- Contexto efectivo dependiente de recursos: los 262.272 tokens solo se alcanzan con 2,2 GiB de RAM de host dedicada; sin ella el limite son 104.832 tokens en VRAM.
- Rendimiento degradado cuando los expertos no estan residentes: en 24 GiB se sirven 224 de 512 expertos por capa; los aciertos de cache dependen de las estadisticas de enrutamiento y del dominio de la tarea, por lo que cargas OOD pueden reducir el throughput.
- Licencia qwen-community-1.0: es una licencia community con condiciones especificas (no es Apache 2.0); debe revisarse el enlace `LICENSE` antes de cualquier uso comercial o redistribucion.
- Idiomas soportados no documentados: no se puede afirmar el rendimiento multilingue sin evaluaciones adicionales.
- Requiere exllamav3 y tipos de GPU concretos: SM86 (RTX 3090) y SM120 (RTX PRO 6000) con `--int8-kv` o FP8 KV; otras arquitecturas no estan contrastadas.
- Cuantizacion de 2 bits en expertos: aunque OPD+QAD mitiga la degradacion, un 2.00 bpw uniforme deja margen para errores en tareas de razonamiento numerico o de codigo no cubiertas por GPQA.

## Enlaces

- Hugging Face: [WynnD/Qwen3.8-Flash-Next-exl3-2.00bpw-v3-OPD-QAD](https://huggingface.co/WynnD/Qwen3.8-Flash-Next-exl3-2.00bpw-v3-OPD-QAD)
- Modelo base: [Qwen/Qwen3.8-Flash-Next](https://huggingface.co/Qwen/Qwen3.8-Flash-Next)
- Release previa: [WynnD/Qwen3.8-Flash-Next-exl3-1.32bpw-v2-EidoCal-QAD](https://huggingface.co/WynnD/Qwen3.8-Flash-Next-exl3-1.32bpw-v2-EidoCal-QAD)
- Telemetria QAD: [qad.wynndrahorad.com](https://qad.wynndrahorad.com/)
- Receta Ampere/Ada: [local-inference-lab/hyperflare-ampere-ada-recipes](https://github.com/local-inference-lab/hyperflare-ampere-ada-recipes)
- Pipeline QAD: [WynnD/exl3-qad](https://github.com/WynnD/exl3-qad)
- PR de PTQ acelerada para MoE: [turboderp-org/exllamav3#872](https://github.com/turboderp-org/exllamav3/pull/872)

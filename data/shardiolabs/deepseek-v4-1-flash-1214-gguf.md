# shardiolabs/DeepSeek-V4.1-Flash-1214-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214 es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por DeepSeek, publicado bajo licencia MIT. Su rasgo diferencial es la incorporacion de tablas de busqueda n-grama denominadas Engram, que anaden 196.600 millones de parametros de memoria asociativa al backbone MoE de 551.900 millones de parametros, para un total de 763.200 millones de parametros. El modelo soporta una ventana de contexto nativa de 1 millon de tokens.

La ficha que nos ocupa corresponde a la cuantizacion GGUF publicada por shardiolabs, orientada a ejecucion en nodos de memoria unificada de 128 GB (1x NVIDIA GB10) y en nodos mas pequenos (16-80 GiB) mediante cache LRU de expertos MoE. La variante recomendada, Spark-110G-v2, ocupa 110,45 GiB de backbone en GPU mas 103,00 GiB de shard Engram en NVMe con carga perezosa, y emplea cuantizaciones mixtas (Q6_K, Q5_K, Q4_K, IQ2_XXS, IQ1_S, BF16 y F32) calibradas con una matriz de importancia de 792 fragmentos.

Su relevancia actual radica en que demuestra que un modelo de 763B con contexto de 1M puede ejecutarse en hardware de consumo profesional de 128 GB de memoria unificada con velocidades de 22,74 tok/s en generacion individual (C1) y 53,56 tok/s agregados (C4), manteniendo puntuaciones competitivas en GSM8K (97,2%), HumanEval (97,0%), AIME 2025 (96,67%) y HMMT Feb 2026 (93,94%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con backbone de 384 expertos (40 capas) y tablas Engram de busqueda n-grama |
| Parametros totales | 763.200 millones (551.900M backbone MoE + 196.600M tablas Engram) |
| Parametros activos | No disponible |
| Longitud de contexto | 1.000.000 tokens (nativo) |
| Tipos de cuantizacion | Q6_K, Q5_K, Q4_K, IQ2_XXS, IQ1_S, IQ4_NL (Engram), BF16, F32 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp 1.1.1-dev) |
| Tamano del repo | 349,5 GB |
| Descargas | 27.409 |
| Fecha de creacion | 14 de diciembre de 2026 |
| Ultima actualizacion | 17 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 combina un backbone MoE de 384 expertos distribuidos en 40 capas con tablas Engram de busqueda n-grama, un mecanismo de memoria asociativa que aporta 196.600 millones de parametros adicionales. El backbone cuenta con 551.900 millones de parametros, incluyendo expertos compartidos (`ffn_*_shexp`), mecanismos de atencion con proyecciones separadas (`attn_q_a`, `attn_q_b`, `attn_kv`, `attn_output_a`, `attn_output_b`) y matrices de hiper-conexion (`hc_*`).

La cuantizacion de shardiolabs se genero a partir de pesos BF16 y MXFP4 sin perdida usando llama.cpp 1.1.1-dev (commit 0da2b84) y una matriz de importancia de calibracion MIT de 792 fragmentos. La asignacion de precision es estratificada: los embeddings de tokens, la salida y el `engram_kv` usan Q6_K; las proyecciones de atencion usan Q6_K en capas 0-9, Q5_K en 10-26 y Q4_K en 27-39; los expertos compartidos usan Q6_K en capas 14-26 y Q5_K en el resto; el indexador y compresor permanecen en BF16; y todas las normas, routers, gates, biases y matrices `hc_*` se mantienen en F32. Los 384 expertos enrutados se conservan completos en 104,41 GiB: `ffn_down_exps` de capas 19-39 en IQ2_XXS y los 99 tensores restantes en IQ1_S. El shard Engram independiente (`DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL.gguf`, 103,00 GiB) se adjunta mediante `--ple` y se carga de forma perezosa desde NVMe con `--lazy-mode on`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva con contexto nativo de hasta 1 millon de tokens.
- Razonamiento matematico avanzado: 96,67% en AIME 2025 y 93,94% en HMMT Feb 2026 con `effort=50`.
- Generacion de codigo: 97,0% en HumanEval-164 (100% en items no truncados).
- Resolucion de problemas aritmeticos: 97,2% en GSM8K-250.
- Tool calling y function calling: 30/30 (100%) en Tools-30 con `temp=0`.
- Modo de razonamiento configurable (`--reasoning-format auto`, parametro `effort`).
- Soporte de decodificacion especulativa mediante DSpark Q8_0 (draft de 3 tokens).
- Memoria asociativa Engram para recuperacion de patrones n-grama con carga perezosa desde NVMe.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Razonamiento matematico de nivel competicion: el modelo resuelve problemas de AIME y HMMT con precision superior al 93%, adecuado para sistemas de tutoria matematica avanzada o generacion de soluciones verificables en entornos academicos.
- Generacion de codigo en produccion: con 97,0% en HumanEval y soporte de tool calling, puede integrarse en pipelines de CI/CD para autocompletado, generacion de tests y revision automatica de parches.
- Agentes multi-paso con tool calling: la puntuacion perfecta en Tools-30 y el contexto de 1M permiten construir agentes que encadenen decenas de llamadas a herramientas manteniendo estado conversacional extenso.
- Analisis de documentos largos: los 1M tokens de contexto nativo habilitan el procesamiento de libros completos, bases de codigo o expedientes legales en una sola pasada sin chunking.
- Atencion al cliente automatizada: conversaciones multi-turno con historial extenso, gracias a la ventana de 1M y a la ejecucion en nodos de 64-128 GiB que mantienen latencias de 14-22 tok/s.
- Servicio de inferencia en hardware de memoria unificada: despliegue en 1x NVIDIA GB10 con 128 GB para servir 4 peticiones concurrentes (C4 agregado de 53,56 tok/s) en entornos de borde o estaciones de trabajo.
- Evaluacion de razonamiento bajo presupuesto controlado: el parametro `effort` permite ajustar la profundidad de razonamiento, util para tareas donde se prioriza latencia sobre precision maxima.

## Benchmarks y rendimiento

Resultados publicados por el autor de la cuantizacion en 1x NVIDIA GB10 con llama.cpp 1.1.1-dev (0da2b84):

| Metrica | Spark-110G v1 (110,54 GiB) | Spark-110G-v2 (110,45 GiB) |
|---|---:|---:|
| 128 GiB GPU completa (4x32k Q8_0) | 18,0 C1 / 47,0 C4 agg, 17,8 s arranque | 22,74 (256t) / 19,34 (512t) C1, 53,56 C4 agg, 15,0 s arranque |
| 128 GiB + DSpark Q8_0 (k=3) | 23,87 warm / 28,46 peak | 26,50 warm / 31,07 peak |
| 64 GiB + DSpark Q8_0 (k=3) | 15,96 warm / 17,60 peak | 17,57 warm / 19,95 peak |
| 64 GiB plano | 12,78 warm | 14,42 warm |
| WikiText-2 PPL (64 x 512) | 5,0153 +/- 0,0915 | 4,9244 +/- 0,0889 |
| Tools-30 (C4, temp=0) | 30/30 (100,0%) | 30/30 (100,0%) |
| GSM8K-250 (C4, temp=0) | 243/250 (97,2%, 1 trunc) | 243/250 (97,2%, 0 trunc) |
| HumanEval-164 (C4, temp=0) | 154/164 (93,9%) | 159/164 (97,0%) |
| AIME 2025 (30 items, effort=50) | 29/30 (96,67%) | 29/30 (96,67%) |
| HMMT Feb 2026 (33 items, effort=50) | 28/33 (84,85%) | 31/33 (93,94%) |

## Requisitos de hardware

- VRAM para inferencia: 110,45 GiB de backbone en GPU mas 103,00 GiB de shard Engram en NVMe (carga perezosa). En configuracion de 128 GiB con 4x32k Q8_0 el uso reportado es de 111,65 GiB con 3,5-4,1 GiB libres.
- GPU recomendadas: 1x NVIDIA GB10 con 128 GB de memoria unificada para ejecucion 100% GPU-resident. Nodos de 64 GiB o menores (16-80 GiB) mediante cache LRU de expertos MoE.
- Cabe en consumer GPU: si, en GB10 de 128 GB; en GPUs consumer convencionales (RTX 4090 24 GB, RTX 5090 32 GB) no es viable sin offload masivo a CPU/NVMe.
- Opciones de despliegue: llama.cpp 1.1.1-dev (0da2b84+) con `llama-server`; soporte de `--cpu-moe`, `--moe-cache-mib`, `--lazy-mode on`, `--ple` para el shard Engram y `--spec-type draft-dspark` para decodificacion especulativa. No se mencionan vLLM, TGI ni Ollama en la informacion proporcionada.
- Latencia y throughput: 22,74 tok/s (C1, 256t) y 53,56 tok/s (C4 agregado) en 128 GiB; 14,42 tok/s warm en 64 GiB plano; 17,57 tok/s warm con DSpark Q8_0 en 64 GiB; 26,50 tok/s warm con DSpark en 128 GiB. Arranque de 15,0 s en 128 GiB.
- Nota de memoria unificada: no combinar `--cpu-moe --moe-cache-mib` con `--load-mode dio`; usar `LLAMA_MOE_CACHE_DIRECT_IO=1 --load-mode mmap --no-host --lazy-mode on --moe-cache-cpu-share 0`.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. Los benchmarks publicados comparan unicamente las versiones v1 y v2 de la propia cuantizacion Spark-110G.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | 763,2B | 1M | MIT | Hugging Face (deepseek-ai) |
| Spark-110G-v2 (esta cuantizacion) | 763,2B | 1M | MIT | Hugging Face (shardiolabs) |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Las cuantizaciones IQ1_S e IQ2_XXS aplicadas a los 384 expertos MoE introducen perdida de precision significativa; la perplejidad WikiText-2 de 4,9244 refleja ese compromiso frente a los pesos BF16 originales.
- El shard Engram requiere streaming desde NVMe con `--lazy-mode on`; el rendimiento depende de la velocidad del disco y de la configuracion de cache, no solo de la GPU.
- La ejecucion en nodos de 64 GiB o menores exige `--cpu-moe` y cache LRU de expertos, con caida de throughput de 22,74 a 14,42 tok/s en C1.
- Existe riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de sesgo ni de robustez en la informacion disponible.
- Los idiomas soportados no estan documentados; no se garantiza cobertura multilingue fuera de los idiomas presentes en el entrenamiento del modelo base.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo base y la cuantizacion deben verificarse por separado en cuanto a atribuciones.
- El modelo requiere llama.cpp 1.1.1-dev (0da2b84+) para soportar `--ple`, `--lazy-mode` y `--spec-type draft-dspark`; versiones anteriores no son compatibles.
- La configuracion de memoria unificada tiene una restriccion operativa critica: no combinar `--cpu-moe --moe-cache-mib` con `--load-mode dio`.
- No se han publicado datos de parametros activos por token, composicion del dataset de entrenamiento ni detalles de RLHF/DPO.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/shardiolabs/DeepSeek-V4.1-Flash-1214-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- llama.cpp: https://github.com/ggml-org/llama.cpp

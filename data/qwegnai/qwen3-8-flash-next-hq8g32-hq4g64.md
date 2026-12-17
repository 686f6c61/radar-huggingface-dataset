# qwegnai/Qwen3.8-Flash-Next-hq8g32-hq4g64

## Resumen

Qwen3.8-Flash-Next-hq8g32-hq4g64 es un paquete de pesos cuantizados de Qwen/Qwen3.8-Flash-Next, publicado por el usuario qwegnai y pensado exclusivamente para el motor de inferencia Qwegn (v0.52.1 o superior), un runtime en Swift y Metal 4 para Apple Silicon. No es un checkpoint en safetensors, GGUF ni MLX: utiliza los contenedores propios QWP1 y QNGRAM v3, por lo que solo carga en Qwegn (v0.14.0+).

El modelo base es un MoE híbrido de 48 capas con 128,80 B de parámetros en el backbone, 512 expertos (10 enrutados y 1 compartido activos), atención dispersa Query-Aware Sparse Attention (QSA) en 12 capas y Gated-DeltaNet (GDN) en 36 capas, además de Hyper-Connections de 4 ramas, Per-Layer Embeddings de 4-gramos y una cabeza MTP-3. El paquete combina cuantización Hadamard mixta HQ8_G32 en el tronco denso y HQ4_G64 en los expertos enrutados (71,29 GiB) con tablas PLE VQ2_G32 de 2 bits (27,13 GiB), reduciendo el almacenamiento total de 122,15 GiB a 98,42 GiB para que la tabla PLE quepa íntegra en la memoria unificada de un Mac de 128 GB.

Su relevancia radica en que demuestra inferencia de un MoE de 128 B con contexto nativo de 262.144 tokens (verificado hasta 1.048.576) en hardware de consumo Apple Silicon, con decodificación especulativa DFlash 2 y MTP-3 que alcanzan entre 95 y 177 tok/s según el modo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido de 48 capas: 12 capas QSA (Query-Aware Sparse Attention) + 36 capas GDN (Gated-DeltaNet), 512 expertos, Hyper-Connections de 4 ramas, PLE de 4-gramos, cabeza MTP-3, torre de visión |
| Parametros totales | 128,80 B en el backbone `.qwp` + 320.001.536 × 160 filas de PLE N-gram |
| Parametros activos | 10 expertos enrutados + 1 compartido por token (no se indica el total de parámetros activos) |
| Longitud de contexto | 262.144 tokens nativos; verificado hasta 1.048.576 (1M) con QSA/LSA nativa (`model.qlsa` incluido) |
| Tipos de cuantizacion | HQ8_G32 (3,36 %) + HQ4_G64 (95,74 %) + BF16 (0,90 %), 4,75 bits/parámetro; PLE en QNGRAM v3 VQ2_G32 (90 bytes/fila, codebook esférico `e-means` de 2 bits) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Contenedores propios QWP1 + QNGRAM v3 (`model.qwp` y `assets/ngram.bin`); no es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El backbone sigue un diseño híbrido que alterna 12 capas de Query-Aware Sparse Attention con 36 capas de Gated-DeltaNet, un mecanismo de estado recurrente que reduce el coste de atención en secuencias largas. El bloque MoE cuenta con 512 expertos, de los que se activan 10 enrutados más 1 compartido por token. Sobre el tronco se aplican Hyper-Connections de 4 ramas, que en Qwegn v0.52.1+ se ejecutan en paralelo sin spill y reducen el SRAM de threadgroup entre un 75 % y un 98 %. La cabeza MTP-3 (multi-token prediction de 3 pasos) habilita decodificación especulativa nativa.

La cuantización es mixta y no uniforme: el tronco denso usa HQ8_G32 y los expertos enrutados HQ4_G64, con un 0,90 % de pesos en BF16, lo que da una media de 4,75 bits por parámetro y, según el autor, una KLD 2,62 veces menor frente a BF16 que la cuantización uniforme HQ4_G32. Las tablas de Per-Layer Embeddings de 4-gramos se almacenan en QNGRAM v3 con codebook esférico `e-means` de 2 bits, lo que reduce su tamaño un 46,7 % respecto a la versión `q8g32` (de 50,86 GiB a 27,13 GiB). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base recibió RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos, con modo de pensamiento (etiquetas think) desactivable mediante `--no-thinking`.
- Generación de código: el autor reporta 93,9 % base en EvalPlus HumanEval y 91,5 % base en EvalPlus MBPP.
- Matemáticas: 93,3 % en GSM8K 5-shot (n=30) y 19/25 en AIME25 según la evaluación Core-92 del autor.
- Razonamiento científico: 22/25 en SuperGPQA, 17/24+1/1 en GPQA y 16/17 en COMPSEC en la misma evaluación.
- Capacidades de visión mediante torre de visión integrada (desactivable con `--no-load-vision`).
- Soporte de tool calling y function calling, con evaluaciones de conformidad de API (292/292 en `--full` con `inspect_ai`/`promptfoo`).
- Razonamiento agéntico multi-paso: 76/88 (86,4 %) en la evaluación agentic de `llmprobe --full`.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Decodificación especulativa DFlash 2 y MTP-3, con caché de prefijo de dos niveles (`.qwcache`) y streaming de n-gramas desde NVMe.

## Casos de uso

- Asistente de código en local para desarrolladores con Mac de 128 GB: el paquete mantiene la tabla PLE residente en la GPU Metal y alcanza 121,4 tok/s en modo greedy de código con DFlash 2, lo que permite un bucle de edición y autocompletado interactivo sin salir del equipo.
- Análisis de repositorios y documentos largos: con contexto nativo de 262.144 tokens y verificación hasta 1M, el modelo puede resumir, buscar y razonar sobre bases de código o expedientes completos en una sola pasada, con un prefill de 1.887,6 tok/s a 1M tokens.
- Atención al cliente multi-turno: la caché de prefijo de dos niveles reduce el TTFT de 113–155 ms en frío a 7–11 ms en caliente (63×–99×), lo que hace viable mantener conversaciones largas con system prompts extensos y contexto acumulado.
- Agentes con tool calling en pipelines internos: la conformidad de API (292/292) y el soporte de function calling permiten integrar el modelo en orquestadores de agentes que consultan APIs, ejecutan comandos o encadenan herramientas en varios pasos.
- Generación aumentada por recuperación (RAG) sobre corpus extensos: la ventana de 1M tokens permite insertar muchos documentos recuperados sin troceado agresivo, y el modo `--stream-ngrams` reduce el uso de RAM en 28,48 GiB al servir desde NVMe.
- Evaluación y prototipado de investigación en Apple Silicon: el motor Qwegn expone métricas reproducibles (`llmprobe`, `paired_perf.py`) y evaluaciones de razonamiento (Core-92, Hard-50) que permiten comparar cuantizaciones y modos de decodificación en el mismo hardware.
- Servicio de inferencia con concurrencia moderada: con 4 streams concurrentes el autor reporta 134,5 tok/s agregados, suficiente para un servidor interno de baja concurrencia en un único Mac.

## Benchmarks y rendimiento

Datos publicados por el autor en Qwegn v0.20.5–v0.52.1 sobre Apple M5 Max (128 GB, GPU de 40 núcleos, 585 GB/s), con `--kv-mode q4 --temperature 0`:

| Metrica | Resultado |
|---|---|
| Prefill 4K / 8K pico | 2.947,3 / 3.034,8 tok/s |
| Prefill 32K / 64K / 256K / 1M | 2.724,7 / 2.385,1 / 1.839,7 / 1.887,6 tok/s |
| TTFT en frío / con caché de prefijo | 113–155 ms / 7–11 ms (63×–99×) |
| TTFT con `.qwcache` a 32,7K | 0,24 s (74,3× frente a 17,84 s en frío) |
| Decodificación estándar (serial) | 53,4–81,5 tok/s |
| Decodificación especulativa DFlash 2 + GPU Stochastic LC | 121,4 tok/s greedy código; 116,9–125,9 tok/s a T=1,0; 146,2 tok/s predicho (7,68 tok/paso) |
| Decodificación especulativa MTP-3 (novel) | 95,1–113,7 tok/s |
| Decodificación predecible (GPU VQ2 PLE) | 177,2 tok/s (DFlash 2) / 145,4 tok/s (4,92 tok/paso) |
| 4 streams concurrentes | 134,5 tok/s agregados |
| 1M tokens prefill / decode | 1.887,6 / 63,74 tok/s |
| EvalPlus HumanEval | 93,9 % base / 92,1 %+ (154/164) |
| EvalPlus MBPP | 91,5 % base / 77,8 %+ (346/378) |
| GSM8K 5-shot (n=30) | 93,3 % |
| IFEval (n=30) | 87,8 % |
| Core-92 (`--no-thinking`) | 75/92 (82 %): 19/25 AIME25, 22/25 SuperGPQA, 17/24+1/1 GPQA, 16/17 COMPSEC |
| Hard-50 (`--no-thinking`) | 44/50 (88 %): 28/30 MMLU-Pro, 6/10 OlympiadBench, 5/5 LiveBench, 5/5 NIST Juliet |
| Conformidad `llmprobe --full` | 291/291 (100 %); 292/292 en v0.25.0 |
| Evaluación agentic | 76/88 (86,4 %) en v0.42.0; 74/88 (84,1 %) en v0.28.0 |
| Code-100 (v0.28.0) | 83/100 (48/50 HE, 35/50 MBPP) |
| Promptfoo | 8/8 (100 %) |

No se han publicado resultados de benchmarks independientes del autor en la información disponible.

## Requisitos de hardware

- Almacenamiento: 98,42 GiB en disco (71,29 GiB de `model.qwp` + 27,13 GiB de `assets/ngram.bin`).
- Memoria unificada: 128 GB en Apple Silicon para mantener el paquete completo residente en la GPU Metal; con `--stream-ngrams --no-load-vision` se ahorran 28,48 GiB de RAM y el modelo se sirve desde NVMe.
- GPU recomendadas: Apple M5 Max (Mac17,6, 40 núcleos, 585 GB/s) es la plataforma de referencia; el autor menciona M3/M4/M5 Pro con perfil `.gpr96Pro` y una decodificación simulada de 58,42 tok/s en Apple9 M4 Max.
- No cabe en GPU de consumo NVIDIA ni en tarjetas con menos de 128 GB de memoria unificada.
- Opciones de despliegue: exclusivamente el motor Qwegn v0.52.1+ (v0.14.0+ para cargar el paquete); no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de hasta 3.035 tok/s a 8K, TTFT en caliente de 7–11 ms, decodificación de 95–177 tok/s según modo especulativo, y 134,5 tok/s agregados con 4 streams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-hq8g32-hq4g64 (este paquete) | 128,80 B backbone + PLE | 262.144 nativo, 1M verificado | QWP1 + QNGRAM v3, solo Qwegn | apache-2.0 | 149 descargas, 0 likes |
| Qwen/Qwen3.8-Flash-Next (base) | 128,80 B | 262.144 nativo | Pesos originales del modelo base | no disponible | Hugging Face |
| Paquete v2 PLE de Qwegn (`q8g32`) | 128,80 B | 262.144 | QWP1 + QNGRAM v2 (122,15 GiB) | apache-2.0 | Repositorio del autor |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, contexto, formato y licencia.

## Limitaciones y advertencias

- El paquete solo carga en el motor Qwegn; no es compatible con safetensors, GGUF, MLX ni con los runtimes de inferencia habituales.
- Requiere Apple Silicon con 128 GB de memoria unificada para ejecución completamente residente; en equipos menores depende del streaming desde NVMe, con la penalización de latencia correspondiente.
- Los benchmarks publicados proceden del autor del paquete y del motor, no de evaluaciones independientes.
- No se especifican los idiomas soportados ni datos de entrenamiento, por lo que el comportamiento multilingüe no está documentado.
- Riesgo de alucinación no cuantificado en la información disponible; las evaluaciones de fidelidad del autor (36/36 en cap & fidelity) se refieren a conformidad del motor, no a veracidad factual.
- La licencia apache-2.0 permite uso comercial, pero el modelo base es Qwen/Qwen3.8-Flash-Next y su licencia no aparece detallada en la información disponible; conviene verificar la del modelo base antes de un despliegue comercial.
- La cuantización a 4,75 bits/parámetro y las tablas PLE de 2 bits introducen pérdida frente a BF16; el autor reporta una KLD 2,62 veces menor que HQ4_G32 uniforme, pero no se ofrecen métricas absolutas de degradación.
- El repositorio tiene 149 descargas y 0 likes, sin evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/qwegnai/Qwen3.8-Flash-Next-hq8g32-hq4g64
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor Qwegn: https://github.com/qwegnai/qwegn

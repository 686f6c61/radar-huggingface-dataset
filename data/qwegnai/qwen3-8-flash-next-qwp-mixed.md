# qwegnai/Qwen3.8-Flash-Next-QWP-Mixed

## Resumen

Qwen3.8-Flash-Next-QWP-Mixed es un paquete de pesos cuantizados del modelo Qwen/Qwen3.8-Flash-Next, publicado por el usuario qwegnai para su uso exclusivo en el motor de inferencia Qwegn, un runtime en Swift y Metal 4 diseñado para Apple Silicon. El paquete combina cuantización Hadamard mixta (HQ8_G32 en el tronco denso y HQ4_G64 en los expertos MoE enrutados) con tablas de embedding por capa (PLE) de 4 gramos comprimidas a 2 bits mediante un codebook esférico e-means (VQ2_G32). El resultado ocupa 98,42 GiB en disco frente a los 122,15 GiB de la versión anterior, una reducción del 23,73 GiB.

El modelo base es un MoE híbrido de 48 capas y 128,80 B de parámetros en el backbone `.qwp`, con 512 expertos (10 enrutados y 1 compartido activo), atención dispersa consciente de consulta (QSA) en 12 capas y Gated-DeltaNet (GDN) en 36 capas, además de Hyper-Connections de 4 ramas, cabeza MTP-3 y torre de visión. Su relevancia actual radica en que permite ejecutar un modelo de más de 128 B de parámetros íntegramente en memoria unificada de un Mac de 128 GB, con contexto nativo de 262.144 tokens verificado hasta 1.048.576 tokens, y velocidades de decodificación especulativa de entre 95 y 177 tok/s.

Es importante señalar que este paquete no es un checkpoint estándar: usa los contenedores propios QWP1 y QNGRAM v3 y solo carga en el motor Qwegn (v0.14.0+), no en llama.cpp, vLLM, Ollama ni MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 48 capas (12 QSA + 36 GDN), 512 expertos (10 enrutados + 1 compartido), Hyper-Connections de 4 ramas, PLE de 4 gramos, cabeza MTP-3, torre de visión |
| Parametros totales | 128,80 B en el backbone `.qwp` + 320.001.536 × 160 filas de N-gram PLE |
| Parametros activos | 10 expertos enrutados + 1 compartido por token (el número exacto de parámetros activos no está disponible) |
| Longitud de contexto | 262.144 tokens nativos; verificado hasta 1.048.576 (1M) tokens con QSA/LSA nativo (`model.qlsa` incluido) |
| Tipos de cuantizacion | HQ8_G32 (3,36%), HQ4_G64 (95,74%), BF16 (0,90%), 4,75 bits/parámetro; PLE en QNGRAM v3 VQ2_G32 (2 bits, 90 bytes/fila) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores propios QWP1 (`model.qwp`, 71,29 GiB) + QNGRAM v3 (`assets/ngram.bin`, 27,13 GiB); no es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura híbrida de 48 capas que alterna 12 capas de atención dispersa consciente de consulta (QSA) con 36 capas de Gated-DeltaNet (GDN), un mecanismo de recurrencia lineal que reduce el coste de atención en secuencias largas. El bloque MoE contiene 512 expertos, de los cuales 10 se enrutan por token más 1 compartido. Se añaden Hyper-Connections de 4 ramas para el flujo residual, embeddings por capa (PLE) de 4 gramos con 320 millones de filas, una cabeza de predicción multi-token MTP-3 y una torre de visión para entrada multimodal.

La cuantización aplicada por qwegnai es mixta: el tronco denso usa HQ8_G32 (Hadamard de 8 bits con grupo 32) y los expertos MoE enrutados usan HQ4_G64 (Hadamard de 4 bits con grupo 64), con un 0,90% de pesos en BF16. Según la model card, esta combinación logra 4,75 bits por parámetro y una KLD frente a BF16 2,62 veces menor que la cuantización uniforme HQ4_G32. Las tablas PLE se comprimen con QNGRAM v3 VQ2_G32, un codebook esférico e-means de 2 bits y 90 bytes por fila, lo que reduce su tamaño de 50,86 GiB a 27,13 GiB (-46,7%). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso, con modo de pensamiento interno (etiquetas think) desactivable mediante `--no-thinking`.
- Generación de código: la model card reporta 93,9% base en EvalPlus HumanEval y 91,5% base en EvalPlus MBPP.
- Razonamiento matemático y científico: 19/25 en AIME25, 22/25 en SuperGPQA, 17/24 en GPQA y 16/17 en COMPSEC en la evaluación Core-92.
- Capacidades de agente: 76/88 (86,4%) en la evaluación agentic de `llmprobe --full`, con soporte de tool calling implícito en el pipeline de texto.
- Contexto largo: ventana nativa de 262.144 tokens y escalado verificado hasta 1M tokens mediante atención dispersa latente (LSA).
- Multimodalidad de entrada: torre de visión incluida en el paquete (cargable o descartable con `--no-load-vision`).
- Decodificación especulativa nativa: cabeza MTP-3 y modo `DFlash 2` con streaming de n-gramas para acelerar la generación.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código en local para desarrolladores en macOS: el paquete se ejecuta en Apple Silicon con 121,4 tok/s en modo greedy de código y 93,9% en EvalPlus HumanEval, lo que permite integrarlo en editores y terminales sin enviar código a la nube.
- Análisis de repositorios completos: con contexto verificado de hasta 1M tokens y 1.887,6 tok/s de prefill a esa longitud, el modelo puede ingerir bases de código extensas o documentación técnica completa en una sola pasada.
- Atención al cliente multi-turno: la ventana de 262.144 tokens nativos permite mantener historiales largos y contexto de producto sin truncar, con TTFT en caliente de 7-11 ms gracias a la caché de prefijo.
- Razonamiento matemático y científico asistido: los resultados de 19/25 en AIME25 y 22/25 en SuperGPQA lo hacen adecuado para tutoría o verificación de problemas técnicos, ejecutándose íntegramente en local.
- Procesamiento de documentos con visión: la torre de visión incluida permite extraer información de capturas, diagramas o páginas escaneadas junto con el texto, aunque puede descartarse con `--no-load-vision` para ahorrar 28,48 GiB de RAM.
- Pipelines de agentes autónomos: la evaluación agentic de 86,4% y el soporte de decodificación especulativa con MTP-3 permiten ejecutar bucles de razonamiento y llamadas a herramientas con latencias de 95-114 tok/s en decodificación novel.
- Servidor de inferencia concurrente en estación de trabajo: con 134,5 tok/s agregados en 4 streams concurrentes, puede atender varias sesiones simultáneas en un Mac de 128 GB sin GPU dedicada.

## Benchmarks y rendimiento

Los datos provienen de evaluaciones del motor Qwegn sobre un Apple M5 Max (128 GB de memoria unificada, GPU de 40 núcleos, 585 GB/s) con `--kv-mode q4 --temperature 0`. No son benchmarks del modelo base en GPU convencionales.

| Metrica | Resultado |
|---|---|
| Prefill 4K / 8K (pico) | 2.947,3 / 3.034,8 tok/s |
| Prefill 32K / 64K / 256K / 1M | 2.724,7 / 2.385,1 / 1.839,7 / 1.887,6 tok/s |
| TTFT en frío / con caché de prefijo | 113-155 ms / 7-11 ms (63x-99x) |
| Decodificación estándar serial | 53,4-81,5 tok/s |
| Decodificación especulativa DFlash 2 (código greedy) | 121,4 tok/s |
| Decodificación especulativa DFlash 2 (T=1.0, código / matemáticas) | 116,9 (pico 125,8) / 125,9 (pico 147,9) tok/s |
| Decodificación especulativa predecible | 177,2 tok/s (DFlash 2 GPU PLE) |
| Decodificación especulativa novel (MTP-3) | 95,1-113,7 tok/s |
| 4 streams concurrentes (agregado) | 134,5 tok/s |
| EvalPlus HumanEval | 93,9% base / 92,1%+ (154/164) |
| EvalPlus MBPP | 91,5% base / 77,8%+ (346/378) |
| GSM8K 5-shot (n=30) | 93,3% |
| IFEval (n=30) | 87,8% |
| Core-92 (`--no-thinking`) | 75/92 (82%): AIME25 19/25, SuperGPQA 22/25, GPQA 17/24, COMPSEC 16/17 |
| Hard-50 | 44/50 (88%): MMLU-Pro 28/30, OlympiadBench 6/10, LiveBench 5/5, NIST Juliet 5/5 |
| Core reasoning (GPQA / SuperGPQA / AIME25 / COMPSEC) | 10/10 (100%) |
| `llmprobe --full` v0.42.0 | 291/291 conformidad, 100% capacidad y fidelidad, 76/88 agentic |
| Promptfoo | 8/8 (100%) |

## Requisitos de hardware

- VRAM/memoria unificada: el paquete completo ocupa 98,42 GiB en disco; en un Mac de 128 GB la tabla PLE cabe residente en memoria GPU Metal. Con `--stream-ngrams --no-load-vision` se ahorran 28,48 GiB de RAM mediante streaming desde NVMe.
- GPU recomendadas: Apple Silicon M1-M5 con macOS 26.2+. Las mejoras de `v0.52.1+` (Hyper-Connections paralelas sin spill, GDN F32 de 512 hilos, routers sin spill) están orientadas a M3/M4/M5 Pro (`.gpr96Pro`).
- Cabe en GPU de consumo: sí, exclusivamente en Apple Silicon con memoria unificada; no hay soporte para GPU NVIDIA o AMD en este formato.
- Opciones de despliegue: únicamente el motor Qwegn (v0.52.1+ recomendado, mínimo v0.14.0), instalable con `brew install --cask qwegnai/tap/qwegn`. No es compatible con vLLM, llama.cpp, Ollama, TGI ni MLX.
- Latencia y throughput: TTFT de 113-155 ms en frío y 7-11 ms en caliente; decodificación de 53-177 tok/s según modo; prefill de hasta 3.035 tok/s en 8K. En M4 Max simulado se reporta un 15,15% de mejora hasta 58,42 tok/s.

## Comparativa con modelos similares

No se dispone de datos de otros paquetes cuantizados del mismo modelo base ni de comparativas con alternativas de la misma categoría en la información proporcionada. Como referencia estructural, el propio paquete se compara internamente con su versión anterior de PLE (122,15 GiB frente a 98,42 GiB) y con la cuantización uniforme HQ4_G32 (4,75 bits/parámetro frente a 4 bits, con KLD 2,62 veces menor frente a BF16).

| Aspecto | Este paquete | Versión v2 PLE | HQ4_G32 uniforme |
|---|---|---|---|
| Tamano en disco | 98,42 GiB | 122,15 GiB | no disponible |
| Bits por parametro | 4,75 | no disponible | 4 |
| KLD vs BF16 | 2,62x menor que HQ4_G32 | no disponible | referencia |
| Motor | Qwegn | Qwegn | Qwegn |

## Limitaciones y advertencias

- Formato propietario: los contenedores QWP1 y QNGRAM v3 solo cargan en el motor Qwegn; no hay conversión a safetensors, GGUF ni MLX, lo que limita el despliegue a Apple Silicon y bloquea el uso en servidores NVIDIA.
- Requisito de memoria elevado: 98,42 GiB en disco exigen un Mac de 128 GB para mantener la PLE residente; en equipos con menos memoria es necesario el streaming desde NVMe, con impacto en latencia.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual independientes; las métricas de capacidad y fidelidad de `llmprobe` son internas del motor.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingüe.
- Licencia: Apache 2.0, permisiva para uso comercial, pero sujeta a las condiciones del modelo base Qwen/Qwen3.8-Flash-Next, que no se detallan en la información disponible.
- Advertencia de producción: los benchmarks reportados corresponden a un M5 Max concreto y a versiones específicas del motor (v0.20.5-v0.52.1); el rendimiento en otros chips puede diferir. El paquete tiene 178 descargas y 0 likes, sin validación comunitaria extensa.
- La torre de visión se incluye pero puede descartarse; con `--no-load-vision` se pierden las capacidades multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/qwegnai/Qwen3.8-Flash-Next-QWP-Mixed
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor Qwegn (repositorio): https://github.com/qwegnai/qwegn
- Sitio web de Qwegn: https://qwegn.app
- Instalación: `brew install --cask qwegnai/tap/qwegn`

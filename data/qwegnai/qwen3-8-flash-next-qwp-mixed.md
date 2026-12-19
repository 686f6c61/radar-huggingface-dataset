# qwegnai/Qwen3.8-Flash-Next-QWP-Mixed

## Resumen

Qwen3.8-Flash-Next-QWP-Mixed es un paquete de pesos cuantizados de terceros (autor `qwegnai`) derivado del modelo base Qwen/Qwen3.8-Flash-Next, publicado en formato propietario QWP1 + QNGRAM v3 y pensado exclusivamente para el motor de inferencia Qwegn, un runtime Swift + Metal 4 para Apple Silicon. No es un checkpoint en safetensors, GGUF ni MLX: solo carga en Qwegn (v0.14.0+, con v0.52.1+ recomendado).

El modelo subyacente es un MoE híbrido de 48 capas y 128,80 B de parámetros, con 12 capas de Query-Aware Sparse Attention (QSA) y 36 capas Gated-DeltaNet (GDN), 512 expertos (10 enrutados + 1 compartido activo), Hyper-Connections de 4 ramas, Per-Layer Embeddings de 4-gramas (PLE) y cabeza MTP-3. El pack ocupa 98,42 GiB en disco (71,29 GiB de backbone `model.qwp` + 27,13 GiB de tabla N-gram `assets/ngram.bin`), con cuantización mixta Hadamard de 4,75 bits/parámetro de media.

Su relevancia práctica es concreta: demuestra que un MoE de ~129 B puede ejecutarse íntegramente en memoria unificada de un Mac de 128 GB con contexto verificado de hasta 1M de tokens y velocidades de decodificación superiores a 100 tok/s mediante decodificación especulativa, algo que en GPUs de consumo equivalentes exigiría cuantizaciones más agresivas o descarga a NVMe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 48 capas (12 QSA + 36 GDN), 512 expertos (10 enrutados + 1 compartido), Hyper-Connections de 4 ramas, PLE de 4-gramas, cabeza MTP-3, torre de visión |
| Parametros totales | 128,80 B en el backbone `.qwp` + 320.001.536 × 160 filas N-gram PLE |
| Parametros activos | 10 expertos enrutados + 1 compartido por token (no se indica el conteo exacto de parámetros activos) |
| Longitud de contexto | 262.144 tokens nativos; verificado hasta 1.048.576 (1M) tokens con QSA/LSA nativo (`model.qlsa` incluido) |
| Tipos de cuantizacion | `HQ8_G32` (3,36%) + `HQ4_G64` (95,74%) + BF16 (0,90%), media de 4,75 bits/param; PLE en `QNGRAM v3 VQ2_G32` (2 bits, 90 bytes/fila) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | QWP1 + QNGRAM v3 (contenedores propietarios de Qwegn); no es safetensors, GGUF ni MLX |

## Arquitectura y entrenamiento

La arquitectura combina atención dispersa consciente de consulta (QSA) en 12 capas con Gated-DeltaNet (GDN) en las 36 restantes, un patrón híbrido que reduce el coste de atención a contexto largo. El bloque MoE emplea 512 expertos con enrutado top-10 más un experto compartido, y añade Hyper-Connections de 4 ramas para mejorar el flujo de gradiente y la representación entre capas. Los Per-Layer Embeddings de 4-gramas actúan como una tabla de memoria n-grama por capa (320M filas) que el motor consulta durante la decodificación, y la cabeza MTP-3 permite decodificación especulativa multi-token.

La cuantización es el rasgo técnico más distintivo del pack: cuantización Hadamard mixta con grupo de 32 para el tronco denso (`HQ8_G32`) y grupo de 64 para los expertos enrutados (`HQ4_G64`), lo que según el autor reduce la KLD frente a BF16 en 2,62× respecto a `HQ4_G32` uniforme. La tabla PLE usa un codebook esférico `e-means` de 2 bits con 90 bytes por fila, reduciendo su tamaño un 46,7% frente a `q8g32` (50,86 GiB → 27,13 GiB). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso, con modo de pensamiento (etiquetas think) desactivable mediante `--no-thinking` en las evaluaciones del autor.
- Generación de código: el autor reporta EvalPlus HumanEval 93,9% base y EvalPlus MBPP 91,5% base.
- Matemáticas y razonamiento científico: AIME25 19/25, SuperGPQA 22/25, GPQA 17/24, COMPSEC 16/17 en la evaluación Core-92.
- Capacidades de visión mediante la torre de visión incluida (el flag `--no-load-vision` permite omitirla para ahorrar 28,48 GiB de RAM).
- Soporte de tool calling y function calling, evaluado con `inspect_ai` y `promptfoo` (8/8 en Promptfoo).
- Razonamiento agéntico multi-paso: 76/88 (86,4%) en la suite agentic de `llmprobe --full`.
- Contexto largo verificado hasta 1M de tokens con QSA/LSA nativo.
- Decodificación especulativa con MTP-3 y `DFlash 2`, con caché de prefijo de dos niveles (`.qwcache`).
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente de código en local sobre Apple Silicon: con 121,4 tok/s en modo greedy de código y HumanEval del 93,9%, el modelo es viable para autocompletado y refactorización en un Mac de 128 GB sin salida a la nube, usando el motor Qwegn con `--stream-ngrams`.
- Análisis de repositorios completos: el contexto verificado de 1M de tokens y la caché de prefijo de dos niveles (TTFT de 0,24 s sobre 32,7K tokens) permiten indexar y consultar bases de código extensas con reutilización de prefijo entre consultas.
- Agentes autónomos con tool calling: el 86,4% en la suite agentic y el soporte de function calling lo hacen adecuado para pipelines de agentes que encadenan búsquedas, ejecución de código y llamadas a API, siempre que el orquestador corra en el mismo host Apple Silicon.
- Razonamiento matemático y científico asistido: los resultados en AIME25 (19/25) y SuperGPQA (22/25) lo sitúan como herramienta de apoyo en resolución de problemas con verificación humana, no como sustituto de un evaluador formal.
- Procesamiento de documentos largos con visión: la torre de visión combinada con 262K tokens nativos permite extraer y razonar sobre informes, facturas o artículos con figuras, cargando la torre solo cuando se necesita.
- Servidor de inferencia local multiusuario: con 134,5 tok/s agregados en 4 streams concurrentes y 87,9 tok/s en servidor forzado a 192 tokens, puede atender un pequeño equipo interno en una sola máquina.
- Evaluación comparativa de cuantizaciones: el pack sirve como referencia reproducible para medir el impacto de cuantización Hadamard mixta frente a BF16 en tareas de código y razonamiento, dado que el autor publica KLD y métricas de conformidad.

## Benchmarks y rendimiento

Datos publicados por el autor en Apple M5 Max (128 GB de memoria unificada, GPU de 40 núcleos, 585 GB/s), con `--kv-mode q4 --temperature 0`:

| Metrica | Resultado |
|---|---|
| Prefill 4K / 8K (pico) | 2.947,3 / 3.034,8 tok/s |
| Prefill 32K / 64K / 256K / 1M | 2.724,7 / 2.385,1 / 1.839,7 / 1.887,6 tok/s |
| TTFT en frio / con caché de prefijo | 113–155 ms / 7–11 ms |
| Decodificación estándar (serial) | 53,4–81,5 tok/s |
| Decodificación especulativa `DFlash 2` (código greedy) | 121,4 tok/s |
| Decodificación especulativa `T=1.0` código / matemáticas | 116,9 (pico 125,8) / 125,9 (pico 147,9) tok/s |
| Decodificación especulativa predecible (GPU PLE) | 177,2 tok/s |
| Decodificación especulativa novedosa (MTP-3) | 95,1–113,7 tok/s |
| 4 streams concurrentes (agregado) | 134,5 tok/s |
| Prefill / decode a 1M tokens | 1.887,6 / 63,74 tok/s |
| EvalPlus HumanEval | 93,9% base / 92,1%+ (154/164) |
| EvalPlus MBPP | 91,5% base / 77,8%+ (346/378) |
| IFEval (n=30) | 87,8% |
| GSM8K 5-shot (n=30) | 93,3% |
| Core-92 (`--no-thinking`) | 75/92 (82%) |
| Hard-50 (`--no-thinking`) | 44/50 (88%) |
| Conformidad `llmprobe --full` | 291/291 (100%) |

Advertencia: todos estos resultados proceden del autor del pack y del motor Qwegn, no de evaluaciones independientes, y mezclan métricas de calidad del modelo con métricas de rendimiento del runtime.

## Requisitos de hardware

- VRAM/RAM estimada: 98,42 GiB de almacenamiento total; el pack completo cabe residente en memoria unificada de un Mac de 128 GB. Con `--stream-ngrams --no-load-vision` se ahorran 28,48 GiB de RAM, permitiendo streaming desde NVMe en máquinas con menos memoria.
- GPU recomendadas: Apple Silicon de gama alta con memoria unificada de 128 GB (M5 Max, M4 Max, M3 Max). El autor menciona optimizaciones específicas para GPUs M3/M4/M5 Pro (`.gpr96Pro`).
- GPU de consumo: no cabe en GPUs NVIDIA o AMD de consumo; el formato QWP1 + QNGRAM v3 no es compatible con CUDA ni ROCm.
- Opciones de despliegue: exclusivamente Qwegn (v0.14.0+, v0.52.1+ recomendado). No hay soporte para vLLM, llama.cpp, Ollama, TGI ni MLX.
- Latencia y throughput: TTFT de 113–155 ms en frío y 7–11 ms con caché de prefijo; decodificación de 53,4–81,5 tok/s en modo serial y hasta 177,2 tok/s con decodificación especulativa; prefill pico de 3.034,8 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-QWP-Mixed | 128,80 B (MoE, 10+1 activos) | 262K nativo, 1M verificado | apache-2.0 | QWP1 + QNGRAM v3, solo Qwegn |
| Qwen/Qwen3.8-Flash-Next (base) | 128,80 B | 262K nativo | apache-2.0 | Safetensors, ecosistema estándar |
| Alternativas de ~100–130 B MoE en formato GGUF | no disponible | no disponible | no disponible | llama.cpp |

No se dispone de datos de benchmarks independientes que permitan comparar el rendimiento de este pack frente al modelo base sin cuantizar ni frente a otras cuantizaciones del mismo modelo; la única referencia es la afirmación del autor de una KLD 2,62× menor que `HQ4_G32` uniforme.

## Limitaciones y advertencias

- Formato propietario: no carga fuera de Qwegn. Cualquier pipeline basado en safetensors, GGUF, MLX, vLLM o TGI es incompatible.
- Dependencia de plataforma: requiere Apple Silicon con Metal 4; no hay soporte para CUDA, ROCm ni CPU x86.
- Resultados autocertificados: todos los benchmarks y cifras de rendimiento provienen del autor del pack, sin verificación independiente.
- Idiomas soportados no documentados en la información disponible; no se puede asumir cobertura multilingüe más allá de lo que ofrezca el modelo base.
- Riesgo de alucinación propio de un modelo de ~129 B en tareas abiertas; las evaluaciones publicadas se centran en conjuntos con respuesta verificable y tamaños de muestra pequeños (n=30 en IFEval y GSM8K).
- La tabla PLE de 2 bits introduce pérdida adicional de precisión en las representaciones n-grama; el autor cuantifica el impacto en KLD frente a BF16, pero no frente al modelo base sin cuantizar.
- Licencia apache-2.0 en el pack, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.8-Flash-Next antes de uso comercial.
- El repositorio ocupa 236,9 GB, muy por encima de los 98,42 GiB del pack activo, por lo que el almacenamiento necesario durante la descarga es considerable.
- Sin likes ni adopción significativa (151 descargas, 0 likes): no hay evidencia comunitaria de estabilidad en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qwegnai/Qwen3.8-Flash-Next-QWP-Mixed
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor de inferencia Qwegn: https://github.com/qwegnai/qwegn

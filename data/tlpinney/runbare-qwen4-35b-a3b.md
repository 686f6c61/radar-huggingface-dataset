# tlpinney/runbare-qwen4-35b-a3b

## Resumen

runbare-qwen4-35b-a3b es un empaquetado "bare-metal" del modelo Qwen4-35B-A3B de Qwen, distribuido por el usuario tlpinney bajo el formato propietario runbare (EXL3 a 2,65 bpw con variante `h4_ng8`). El modelo base es un MoE híbrido con 35B parámetros en el tronco, una tabla PLE de n-gramas de 20,5B parámetros en la capa 1 y un drafter MTP nativo de 2B, lo que suma 57B parámetros totales con aproximadamente 3B activos por token. La contribución principal de este paquete no es el modelo en sí, sino el motor de inferencia y el formato de pesos optimizados para ejecución en hardware de consumo y estaciones compactas.

El objetivo declarado es permitir inferencia de un modelo de 57B parámetros en Macs Apple Silicon de 24 GB de RAM mediante una arena `MAP_SHARED` de 11,76 GiB y streaming directo por NVMe de la tabla PLE (19,4 GiB), con 0 GiB de RAM dedicada a esta última. También se ofrecen binarios CUDA para NVIDIA L4 (sm_89) y DGX Spark GB10 (sm_121), con soporte de CUDA Graphs, decodificación especulativa MTP y atención dispersa QSA para contextos de hasta 1M de tokens.

La relevancia actual reside en la combinación de tres elementos: cuantización EXL3 de bajo bit-width con routers y Hyper-Connections en Q8_0 simétrico, un esquema de atención híbrido 3:1 (Gated DeltaNet + QSA) que reduce el coste del contexto largo, y un speculator MTP de una capa que eleva el throughput entre un 35% y un 110% según plataforma. El paquete tiene 20 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con 30 capas Gated DeltaNet (sigmoid-gated) y 10 capas QSA full-attention (ratio 3:1), más tabla PLE de n-gramas en capa 1 y drafter MTP de 1 capa |
| Parametros totales | 57B (35B tronco MoE + 20,5B tabla PLE + 2B drafter MTP) |
| Parametros activos | ~3B por token |
| Longitud de contexto | 1M tokens (arquitectura); verificado con needle exacto a 4.392 tokens y ventana QSA dispersa de 2.048 tokens con top-512 bloques |
| Tipos de cuantizacion | EXL3 `2.65bpw_h4_ng8` (trellis `mul1` 2,0-6,0 bpw); routers MoE y Hyper-Connections en Q8_0 simétrico; existe build alternativo `2.17bpw` de 9,82 GiB para Macs de 16 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Binario único `QW4M3V1` alineado a páginas de 16 KB (EXL3), con sidecar PLE de 19,4 GiB en NVMe |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que alterna capas de Gated DeltaNet con compuerta sigmoide (30 capas) y capas de atención completa QSA (10 capas), en proporción 3:1. La atención QSA incorpora un indexador disperso de K comprimido en bloques de 4, con presupuesto de 2.048 tokens y selección de top-512 bloques mediante radix sort IEEE-754 de tres pasadas. El tronco MoE activa aproximadamente 3B parámetros por token. La capa 1 incluye una tabla PLE (n-gramas) de 20,5B parámetros que actúa como memoria léxica y se sirve por separado desde NVMe. Se añade un drafter MTP de una capa QSA+MoE con `stream_tap` de 4 flujos pre-colapso y commit de estado sin matmul, que permite rejection sampling sin pérdida tanto en modo greedy como estocástico.

El paquete runbare no documenta el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO). La innovación técnica del empaquetado es el motor de inferencia: arena zero-copy `MAP_SHARED` de 11,76 GiB, streaming paralelo `pread()` de la tabla PLE desde NVMe interno (~0,08 ms/token en M3), decodificación especulativa MTP con `--draft-k` configurable, deduplicación de expertos en WS4 durante la verificación MTP, y kernels CUDA específicos (Split-K EXL3 GEMV/WS4 determinista, WMMA 16x128 CSR expert-grouped para prefill, FlashDecoding Split-K QSA en sm_121). El motor incluye servidor HTTP/SSE compatible con OpenAI y traducción de etiquetas think a `reasoning_content` y de XML `<tool_call>` a JSON `tool_calls`.

## Capacidades

- Generación de texto y razonamiento con modo thinking nativo (etiquetas think separadas a `reasoning_content`).
- Tool calling / function calling nativo en XML con traducción a JSON compatible con OpenAI.
- Razonamiento multi-paso y uso como agente gracias al speculator MTP y al contexto largo.
- Codificación en Python verificada: 3/3 tests unitarios superados en el shootout `mst`, `lru`, `expr` en modo greedy sin thinking.
- Recuperación exacta de needles en contexto largo (passcode `COBALT-7391-QUARTZ` a 4.375 tokens con presupuesto QSA >2K).
- Decodificación estocástica con `temp`, `top_p`, `top_k` y `presence_penalty` bajo rejection sampling sin pérdida.
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión y audio: no disponible.

## Casos de uso

- Asistente de código en Mac de 24 GB: el paquete permite ejecutar un modelo de 57B con 3B activos en un MacBook Air M3 con 24 GB, obteniendo 25,9 tok/s con MTP y 3/3 tests unitarios en generación de funciones Python. Adecuado para autocompletado y generación de tests en local sin GPU dedicada.
- Servidor de inferencia en NVIDIA L4: con 11,85 GiB de VRAM y prefill de 900 tok/s a 512 tokens, encaja en instancias cloud con L4 para servir una API compatible con OpenAI con tool calling y modo thinking.
- Procesamiento de documentos largos: la ventana de 1M tokens con atención QSA dispersa y presupuesto de 2.048 tokens permite resumir o extraer información de contratos, informes o codebases extensos, con recuperación exacta verificada a 4.375 tokens.
- Agentes autónomos con tool calling: la traducción nativa de XML `<tool_call>` a JSON OpenAI y el modo thinking permiten integrar el modelo en frameworks de agentes (LangChain, LlamaIndex) sin adaptadores adicionales.
- Despliegue en DGX Spark GB10: con 128 GiB unificados y streaming PLE por NVMe, alcanza 120,86 tok/s en greedy con `--draft-k 3` y 87,1% de aceptación MTP, adecuado para prototipado de agentes y evaluación de modelos en estación compacta.
- Generación de código en CI/CD: el binario único con servidor HTTP/SSE integrado y salida determinista (Split-K EXL3 GEMV) permite incorporar el modelo como paso de generación en pipelines, con latencia controlada y sin dependencias de Python.
- Experimentación con decodificación especulativa: los parámetros `--draft-k`, `--force-sparse` y `--no-think` permiten medir el impacto del MTP y de la atención dispersa en distintas plataformas (M3, L4, GB10) con datos publicados de referencia.

## Benchmarks y rendimiento

Los benchmarks publicados por el autor son de inferencia (throughput y aceptación MTP), no de calidad del modelo (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de calidad en la información disponible.

Apple M3 MacBook Air 24 GB, NVMe interno, EXL3 2,65bpw:

| Modo | RAM mapeada | Decode (tok/s) | Aceptación MTP | tau (tok/paso) | PLE NVMe (ms/tok) |
|---|---:|---:|---:|---:|---:|
| Greedy plano (`--draft-k 0`) | 11,76 GiB | 19,05 | - | 1,00 | 0,08 |
| MTP greedy (`--draft-k 2`, temp=0) | 11,76 GiB | 25,84 | 64,0% | 2,27 | 0,08 |
| MTP estocástico (`--draft-k 2`, temp=0,6) | 11,76 GiB | 28,54 | 78,4% | 2,57 | 0,08 |

NVIDIA L4 24 GiB (sm_89, 300 GB/s), 11,85 GiB VRAM:

| Modo | Decode (tok/s) | Aceptación MTP | tau | Prefill (tok/s) |
|---|---:|---:|---:|---:|
| Greedy plano (CUDA Graph + Split-K) | 57,17 (16,90 ms GPU) | - | 1,00 | 900,4 (512 tok) / 799,8 (2048 tok) |
| MTP greedy (`--draft-k 2`) | 71,66 | 66,9% | 2,33 | 743,4 (4096 tok, QSA sparse) |
| MTP estocástico (`--draft-k 2`, temp=0,6) | 69,44 | 65,2% | 2,29 | 341,2 (26 tok) |
| Needle QSA 4.375 tok (>2K) | 32,92 | 25,0% | 1,38 | passcode exacto |

NVIDIA DGX Spark GB10 128 GiB (sm_121, 273 GB/s), 11,40 GiB en memoria unificada:

| Modo | Decode (tok/s) | Aceptación MTP | Prefill (tok/s) |
|---|---:|---:|---:|
| Greedy plano | 57,86 (65,10 sin PLE) | - | 1.033,1 (512 tok) / 883,3 (2048 tok) |
| MTP greedy `--draft-k 2` | 109,67 | 87,1% | 827,6 (8192 tok) |
| MTP greedy `--draft-k 3` | 120,86 | 76,7% | - |
| Contexto 2,5K MTP `--draft-k 2` / `3` | 105,12 / 125,34 | 97,7% / 96,0% | 851,9 (2500 tok) |

Shootout de codificación Python (`mst`, `lru`, `expr`, greedy, `--no-think`) en M3 24 GB:

| Modelo | Tests superados | Decode medio (tok/s) | Tiempo total |
|---|---:|---:|---:|
| Qwen4-35B-A3B EXL3 2,65bpw (`--draft-k 2`) | 3/3 | 25,9 | 90,6 s |
| Qwen3.8-27B EXL3 2,50bpw (`--draft-k 3`) | 3/3 | 8,8 | 184,3 s |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 11,76 GiB mapeados en Apple Silicon (más 19,4 GiB de PLE en NVMe); 11,85 GiB de VRAM en NVIDIA L4; 11,40 GiB en memoria unificada en DGX Spark GB10. Build alternativo de 9,82 GiB (`2.17bpw`) para Macs de 16 GB.
- GPU recomendadas: NVIDIA L4 24 GiB (sm_89), DGX Spark GB10 128 GiB (sm_121). Apple Silicon M3 con 24 GB verificado; se mencionan Macs de 16 GB con el build reducido.
- ¿Cabe en GPU de consumo? No hay datos publicados para RTX 4090 u otras GPUs consumer; el paquete se distribuye para Apple Silicon, L4 y GB10. El tamaño de 11,76 GiB sí cabría en GPUs con 16 GB o más, pero no se documenta soporte.
- Opciones de despliegue: motor runbare (`bare` / `bared`) como binario único con servidor HTTP/SSE compatible con OpenAI; soporte CUDA sm_89 y sm_121; soporte Metal en Apple Silicon. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks. Carga en caliente de 3,67 s en L4 y 2,45 s en GB10. PLE a 0,08 ms/token en M3.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Decode (M3 24 GB) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| runbare-qwen4-35b-a3b (este) | 57B totales, ~3B activos | 1M | 25,9 tok/s (MTP) | Apache 2.0 | Hugging Face, motor runbare |
| Qwen3.8-27B EXL3 2,50bpw | 27B (no MoE según datos) | no disponible | 8,8 tok/s | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 57B totales, ~3B activos | 1M | no disponible | Apache 2.0 | Hugging Face |
| turboderp/Qwen4-35B-A3B-exl3 | 57B totales, ~3B activos | 1M | no disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El paquete depende del motor runbare (`bare` / `bared`), propietario y no compatible con ecosistemas estándar (vLLM, llama.cpp, Ollama, TGI). La portabilidad es limitada.
- El formato `QW4M3V1` es específico del autor; no es un GGUF ni un safetensors estándar.
- La tabla PLE de 19,4 GiB requiere NVMe interno; el rendimiento en almacenamiento externo o en red no está documentado.
- Los benchmarks de calidad (MMLU, HumanEval, GSM8K) no están publicados; solo hay un shootout de tres funciones Python, insuficiente para evaluar capacidad general.
- El modelo base Qwen4-35B-A3B tiene licencia Apache 2.0, pero la model card del paquete no detalla restricciones adicionales del motor runbare para uso comercial. Verificar antes de producción.
- Riesgo de alucinación no cuantificado en la información disponible.
- Idiomas soportados no documentados; no hay evidencia de capacidades multilingües más allá del inglés inferido del contenido.
- La atención QSA dispersa con presupuesto de 2.048 tokens puede degradar la recuperación en contextos muy largos si el needle queda fuera del top-512 de bloques; el autor solo verifica needles puntuales.
- El paquete tiene 20 descargas y 0 likes; es un artefacto reciente (creado el 8 de diciembre de 2026) sin validación comunitaria amplia.
- No se documenta soporte para GPUs consumer NVIDIA (RTX 4090, etc.) ni para ROCm/AMD.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/tlpinney/runbare-qwen4-35b-a3b
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización EXL3 de referencia: https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3
- Motor runbare: https://runbare.dev

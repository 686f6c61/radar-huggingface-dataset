# Quozul/NemoChonk-Nano-95B-A7B-Preview-loom

## Resumen
NemoChonk-Nano-95B-A7B-Preview-loom es un paquete de inferencia optimizado para el motor Loom (ROCm/hrx-system) de los pesos GGUF de NemoChonk-Nano-95B-A7B-Preview, un modelo de mezcla de expertos (MoE) de 95.000 millones de parametros totales con 7.000 millones activos y capacidad de vision. Lo publica Quozul a partir del trabajo de unsloth (pesos cuantizados UD-Q4_K_XL) y del modelo base de mistralai, orientado especificamente al chip AMD Ryzen AI Max+ 395 «Strix Halo» (gfx1151).

Resuelve un problema concreto: ejecutar un modelo MoE de gran escala con contexto nativo de 1.048.576 tokens y decodificacion especulativa MTP sobre hardware de memoria unificada, a velocidades muy superiores a las de llama.cpp en ROCm. El autor reporta hasta 159,5 tok/s en decodificacion greedy por flujo y 169,3 tok/s agregados con 4 flujos, frente a 52,97 y 93,5 tok/s en llama.cpp, con un consumo de GTT de 58,37 GiB hasta 32K y 60,68 GiB a 128K. Es relevante ahora porque demuestra que modelos de este tamano pueden servirse localmente en un equipo de escritorio con 128 GB de memoria unificada, y no solo en granjas de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con vision (Pixtral), decodificacion especulativa MTP, presuntamente activacion ReLU^2 en expertos |
| Parametros totales | 95B |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | 1.048.576 tokens (nativo, preset chat-1m) |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL; repack interno Q8_0 -> Q4R; cabezal Q4 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (y paquete .loom con model.json) |
| Tamano del repo | 0,0 GB (no disponible el detalle de archivos) |
| Pipeline | image-text-to-text |
| Hardware objetivo | AMD Ryzen AI Max+ 395 "Strix Halo", gfx1151 |

## Arquitectura y entrenamiento
El modelo base es una mezcla de expertos (MoE) de tipo transformer con 95B parametros totales y 7B activos, con capacidad multimodal de vision mediante un proyector Pixtral (archivo mmproj-BF16.gguf). El paquete Loom anade decodificacion especulativa con Multi-Token Prediction (draft_depth configurable, por defecto 7), cuatro filas concurrentes y un contexto nativo de 1.048.576 tokens. La model card no detalla sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO), por lo que esos datos no estan disponibles.

Las optimizaciones de Loom se centran en el hardware integrado AMD: repack en tiempo de carga de proyecciones Q8_0 a Q4R con kernels de swizzle LDS (t4/t8/t16), planificacion de epocas mixtas con rafagas en el banco 1, proyecciones MoE de prefill al 50% de ocupacion, coalescencia de expertos W_up a 2 tokens para multistream, y un escaneo del cabezal Q4 con pipeline software al 100% de ocupacion. Incluye ademas un modulo pi y un escaner de llamadas a herramientas JSON consciente de comillas y escapes. El repack Q8_0 -> Q4R ahorra 906 MB de memoria GTT en carga.

## Capacidades
- Generacion de texto y razonamiento con niveles de esfuerzo configurables (none, low, high, max).
- Vision: el pipeline es image-text-to-text, con proyector Pixtral; acepta imagenes y texto.
- Codigo y matematicas: capacidad esperable en un modelo de este tamano, aunque no hay benchmarks publicados que lo confirmen.
- Soporte de llamadas a herramientas (tool calling) con escaner JSON para extraer argumentos de forma robusta.
- Capacidad multilingue: idiomas no disponibles en la informacion.
- Decodificacion especulativa MTP (Multi-Token Prediction) con profundidad de borrador adaptable.
- Contexto extendido nativo de hasta 1.048.576 tokens, con presets de 32k, 128k, 256k, 512k y 1M.
- Multistream: hasta 4 filas concurrentes con agregacion de decodificacion.
- Modo de razonamiento con esfuerzo configurable.

## Casos de uso
- Analisis de codebases completos: gracias al contexto nativo de 1M tokens y hasta 129.544 tokens en benchmarks, permite cargar repositorios completos sin chunking ni RAG, mejorando la coherencia de refactorizaciones.
- Asistente de codigo en estacion de trabajo local: sobre un Framework Desktop con Strix Halo, sirve como copiloto con 78-94 tok/s en decodificacion, adecuado para bucles interactivos de programacion.
- Document understanding con vision: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o PDFs renderizados e integrarla con el texto de contexto largo.
- Procesamiento por lotes con 4 flujos simultaneos: 164-169 tok/s agregados en greedy permite atender varias solicitudes cortas en paralelo en un mismo equipo, valido para tareas internas de clasificacion o extraccion.
- Agentes con llamadas a herramientas: el tool calling JSON-consciente y el modo de razonamiento de esfuerzo variable permiten construir agentes locales que deciden que funciones invocar en varios pasos.
- Razonamiento sobre documentos extensos: 3.066 tok/s de prefill a 16K permiten indexar rapidamente informes largos y luego consultarlos con contexto de hasta 128K+.
- Prototipado de investigacion sobre decodificacion especulativa: el paquete permite reproducir y comparar configuraciones MTP y reportar latencias reales en hardware AMD, util para experimentos de inferencia.

## Benchmarks y rendimiento
Benchmarks medidos en Framework Desktop Mainboard (AMD Ryzen AI Max+ 395, 128 GB, Radeon 8060S, gfx1151) el 2026-12-24, comparando Loom B5 (6f57acc) con llama.cpp ROCm (97bedac8f):

| Metrica | Loom B5 | llama.cpp ROCm | Margen |
|---|---:|---:|---:|
| Decode, prompt corto (sampled) | 78,07 tok/s | 33,67 tok/s | +132% |
| Decode, prompt corto (greedy) | 78,44 tok/s | 36,55 tok/s | +115% |
| Decode, 2K contexto (sampled) | 84,19 tok/s | 36,37 tok/s | +131% |
| Decode, 2K contexto (greedy) | 93,73 tok/s (pico 159,53) | 46,88 tok/s (pico 52,97) | +100% |
| Decode, 8K contexto (greedy) | 94,36 tok/s | no disponible | — |
| Decode, 32K contexto (sampled) | 91,69 tok/s | 41,74 tok/s | +120% |
| Decode, 32K contexto (greedy) | 91,54 tok/s | 34,49 tok/s | +165% |
| Decode, 128K contexto (greedy) | 84,59 tok/s | no disponible | — |
| Prefill 1K / 2K | 2.201,5 / 2.782,2 tok/s | 756,2 / 785,5 tok/s | +191% / +254% |
| Prefill 8K / 16K / 32K | 2.957,2 / 3.066,1 / 2.964,1 tok/s | 788,4 / 752,5 / 703,6 tok/s | +275% / +307% / +321% |
| 4 flujos, agregado (sampled) | 146,9 tok/s | 90,1 tok/s | +63% |
| 4 flujos, agregado (greedy) | 164,3 tok/s (pico 169,3) | 93,5 tok/s | +76% |

Memoria: GTT medido 58,37 GiB hasta 32K y 60,68 GiB a 128K; la suite de estres ejecuto 56/56 PASS.

## Requisitos de hardware
- VRAM/GTT: 58,37 GiB (hasta 32K) y 60,68 GiB (128K) en el chip Strix Halo probado; no cabe en GPUs de consumo con menos de 64 GB de VRAM o memoria unificada.
- Hardware objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con 128 GB de memoria unificada; requiere drivers y stack ROCm/hrx-system.
- GPU recomendadas: no disponible fuera de Strix Halo; el paquete .loom es especifico de Loom y de AMD.
- Cabe en consumer GPU: no en GPUs convencionales de 24 GB (por ejemplo RTX 4090) a cuantizacion Q4; si en plataformas de memoria unificada de 128 GB como la probada.
- Opciones de despliegue: loom-serve (con presets chat-1m, chat-512k, chat-256k, chat-128k, chat-32k, chat-4x8k); llama.cpp ROCm como referencia comparativa con `-md mtp-Q8_0 --spec-type draft-mtp --spec-draft-n-max 3 -fa on -ngl 999`; vLLM, Ollama ni TGI mencionados en la informacion.
- Latencia/throughput: segun la tabla de benchmarks anterior (decodificacion 78-94 tok/s por flujo, agregado 146-169 tok/s; prefill 2.201-3.066 tok/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento relevante | Notas |
|---|---|---|---|---|---|
| Quozul/NemoChonk-Nano-95B-A7B-Preview-loom (B5) | 95B totales / 7B activos | 1.048.576 | MIT | Hasta 159,53 tok/s decode, 3.066 tok/s prefill en Strix Halo | Paquete Loom optimizado para AMD |
| llama.cpp ROCm sobre los mismos pesos GGUF | 95B / 7B | no disponible en detalle | MIT (pesos) | Hasta 52,97 tok/s decode, 788,4 tok/s prefill | Referencia a 97bedac8f |
| loom-fun/NemoChonk-Nano-95B-A7B-Preview-loom | 95B / 7B | 1.048.576 | no disponible | Base del paquete (sin optimizaciones B5) | Upstream del que deriva este |
| unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF | 95B / 7B | no disponible | MIT | no disponible | Pesos UD-Q4_K_XL y mmproj |

## Limitaciones y advertencias
- Modelo de vista previa ("Preview" en el nombre): puede cambiar o retirarse sin garantias, y no hay benchmarks de calidad (MMLU, HumanEval, GSM8K) publicados.
- Dependencia fuerte de hardware y stack: requiere AMD Strix Halo, ROCm/hrx-system y Loom; no es portable a NVIDIA ni CUDA con este paquete.
- Memoria elevada: 58-60 GiB de GTT unicamente para pesos y KV cache hasta 128K; equipos de 64 GB pueden quedar justos.
- Idiomas y sesgos: no se documentan idiomas soportados ni alineacion; riesgo de alucinacion inherente a modelos en fase previa sin evaluacion cualitativa publicada.
- Restricciones de licencia: MIT en pesos, pero las cuadrculas de creditos (gufochonk MIT, crucible-strix-halo Apache-2.0, ProSparse) anaden obligaciones de atribucion; conservar CREDITS.md al redistribuir.
- Riesgo de rendimiento no reproducible: las cifras proceden de un equipo concreto (Framework Desktop Mainboard) y revisiones determinadas del software; variaciones de drivers ROCm pueden cambiar los resultados.
- Informacion de entrenamiento ausente: al no detallarse datos de preentrenamiento o alignment no es posible evaluar sesgos sistemicos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Quozul/NemoChonk-Nano-95B-A7B-Preview-loom
- Modelo base (mistralai): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Pesos GGUF (unsloth): https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Paquete upstream Loom: https://huggingface.co/loom-fun/NemoChonk-Nano-95B-A7B-Preview-loom
- Repositorio Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Repositorio crucible-strix-halo: https://github.com/jaedync/crucible-strix-halo
- Repositorio gufochonk: https://github.com/boomskats/gufochonk
- Paper ProSparse: arXiv:2402.13516 (https://arxiv.org/abs/2402.13516)
- Paper Catanzaro et al.: arXiv:1401.7662 (https://arxiv.org/abs/1401.7662)
- Patrocinio: https://github.com/sponsors/Quozul y https://ko-fi.com/Quozul

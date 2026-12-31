# sakpung/Qwen4-35B-A3B-NVFP4

## Resumen

SAKPUNG Qwen4-35B-A3B-NVFP4 es una cuantización en NVFP4 del modelo MoE Qwen4-35B-A3B (35.000 millones de parámetros totales, 3.000 millones activos) publicada por el usuario sakpung. Incluye pesos cuantizados a 4 bits en formato NVFP4 junto con drafters de decodificación especulativa (DFlash-2 y MTP nativo) y un runtime propio orientado a GPUs de consumo NVIDIA (RTX 5090, 4090, 5080, 3090). El objetivo es maximizar la latencia de decodificación en un solo usuario y el rendimiento en alta concurrencia manteniendo todos los expertos en VRAM.

La arquitectura subyacente es un transformer MoE de 40 capas con 256 expertos enrutados top-8, dimensión oculta 2048, y una combinación de Gated DeltaNet, atención QSA dispersa y PLE Engram. El modelo base está licenciado bajo Apache 2.0 y soporta inglés, coreano, chino y multilingüe. Es relevante porque demuestra que un MoE de 35B puede ejecutarse a más de 1.000 tok/s en una RTX 5090 y a más de 600 tok/s en una RTX 4090 gracias a la combinación de cuantización FP4, decodificación especulativa y un runtime optimizado por arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas, 256 expertos enrutados top-8, hidden 2048, Gated DeltaNet + QSA dispersa + PLE Engram) |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | no disponible (se mencionan pruebas de prefill con 8K y 12K tokens) |
| Tipos de cuantizacion | NVFP4 (4 bits, formato propietario .sakp); PLE8 y PLE4 para lookup de embeddings |
| Idiomas soportados | en, ko, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | .sakp (formato propietario del runtime SAKPUNG), tokenizer.json, cjk-ban-mask.bin, drafter-a5.sakp |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas, 256 expertos enrutados con top-8 activos, dimensión oculta de 2048 y una combinación híbrida de Gated DeltaNet (atención lineal recurrente), atención QSA dispersa y PLE Engram. Esta versión NVFP4 cuantiza los pesos a 4 bits en formato NVFP4, con variantes PLE8 y PLE4 para el lookup de embeddings según la RAM del host disponible.

El repositorio incluye además drafters de decodificación especulativa: DFlash-2 (drafters general y coreano) y un drafter MTP nativo (drafter-a5.sakp, 420.457.088 bytes). El runtime SAKPUNG v0.3.0 está compilado para tres rutas de arquitectura: sm_120a (RTX 50, con Tensor Core FP4 nativo, TMA async bulk copy y PDL por hardware), sm_89 (RTX 40, con ruta FP8/4-bit compatible y lookup PLE8 zero-copy mapeado en host) y sm_86 (RTX 30, con FP8→FP16 por software, dp4a/cp.async y hints de evicción L2). No se dispone de información sobre el dataset de entrenamiento, número de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto en inglés, coreano, chino y multilingüe.
- Razonamiento y generación de código (se reportan pruebas específicas de prosa y código en los benchmarks).
- Salida estructurada en JSON con guided decoding (schema) y modo schema-less.
- Decodificación especulativa con DFlash-2 y MTP nativo para acelerar la inferencia.
- Soporte de alta concurrencia (hasta C=16 en RTX 5090 con JSON guiado concurrente).
- Capacidad multilingüe verificada con regresión de 50 turnos en coreano.
- No se menciona soporte explícito de tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso

- Generación de código en producción: el modelo puede integrarse en pipelines de generación asistida con salida JSON guiada (schema) y decodificación especulativa, alcanzando más de 600 tok/s en RTX 4090 y más de 1.000 tok/s en RTX 5090 en modo single-request.
- Atención al cliente multilingüe: soporta inglés, coreano y chino con conversaciones multi-turno; la regresión de 50 turnos en coreano con TTFT mediano de 174 ms demuestra viabilidad para chat interactivo.
- Servicio de inferencia de alta concurrencia: con C=16 en RTX 5090 se alcanzan 2.413 tok/s agregados, adecuado para servidores de inferencia con múltiples usuarios simultáneos y JSON guiado concurrente (16/16 peticiones válidas).
- Procesamiento de contexto largo: el prefill de 8K tokens en 791 ms (10.360 tok/s) y 12K en 1.338 ms en RTX 4090 permite resumir documentos extensos o analizar código de varios ficheros.
- Despliegue en estaciones de trabajo con GPU de consumo: el runtime cubre desde RTX 3060 Ti (8 GB) hasta RTX 5090 (32 GB), con opciones de offload para GPUs de 8-16 GB, lo que permite ejecutar el modelo en equipos de desarrollo sin infraestructura de datacenter.
- Generación de datos sintéticos y aumentación: la salida JSON guiada y el modo schema-less permiten generar datasets estructurados de forma reproducible a alto throughput.
- Evaluación de decodificación especulativa: el repositorio incluye drafters DFlash-2 y MTP, útil para investigadores que quieran medir el impacto de la especulación en latencia y calidad.

## Benchmarks y rendimiento

Datos medidos por el autor en SpeedBench 419e598 (power-limited):

| GPU | VRAM | Power Limit | 8-Cat Mean (C=1) | JSON (schema) | Pattern |
|---|---|---:|---:|---:|---:|
| RTX 5090 (sm120a) | 32 GB | 400 W | 1.105,4 tok/s | 1.050,1 (3/3) | 2.095,8 (3/3) |
| RTX 4090 (sm89) | 24 GB | 300 W | 626,3 tok/s | 624,7 (3/3) | 1.457,3 (3/3) |
| RTX 5080 (sm120a) | 16 GB | 280 W | 112,1 tok/s (4 prompt, MTP) | 100,3 (schema-less) | — |
| RTX 3090 (sm86) | 24 GB | — | build verificado | — | — |

Otros datos reportados:

| Escenario | Valor |
|---|---|
| RTX 5090 C=8 | 1.679,8 tok/s (78,3 W avg) |
| RTX 5090 C=16 | 2.413,4 tok/s (90,3 W avg) |
| RTX 5090 JSON concurrente (16) | 16/16 válidas, 601 ms solapamiento |
| RTX 4090 JSON concurrente (2) | 2/2 válidas, 1.152 ms solapamiento |
| RTX 4090 prefill 8K | 791,4 ms (10.360,6 tok/s) |
| RTX 4090 prefill 12K | 1.338,6 ms (9.178,2 tok/s, decode 324,2 tok/s) |
| RTX 5090 autoregresivo puro (DFlash-2 OFF) | 200,7 tok/s (Plain) / 178,6 tok/s (NVFP4) |
| RTX 5090 regresión coreano 50 turnos | 50/50 completados, TTFT mediano 174,0 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 21,28 GiB de pesos en VRAM con todos los 10.240 expertos residentes (0% offload) en RTX 5090. El repo completo ocupa 55,0 GB, pero se recomienda descargar solo los ficheros del preset.
- GPU recomendadas: RTX 5090 (32 GB, 400 W), RTX 4090 (24 GB, 300 W), RTX 5080 (16 GB, 280 W), RTX 3090 (24 GB).
- GPUs de consumo compatibles: RTX 5090, 5080, 5070 Ti, 5070, 4090, 4080, 4070 Ti S, 4070, 4060, 3090, 3080, 3060, 3060 Ti. Para GPUs de 8-16 GB existe un add-on de offload (qwen4-mtp-native.sakp, sakpung-qwen4-40x256.prof).
- RAM del host: 64 GB o más para el preset A (PLE8); 32 GB para el preset B (PLE4).
- Despliegue: runtime propio SAKPUNG (binarios Windows x64 precompilados para sm120a, sm89 y sm86) y servidor HTTP con endpoint de benchmark (bench_qwen4_http.py). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (hasta 1.106 tok/s en RTX 5090 C=1 y 2.413 tok/s en C=16).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAKPUNG Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | 1.105 tok/s (RTX 5090 C=1), 626 tok/s (RTX 4090 C=1) | Apache 2.0 | Hugging Face + GitHub |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35B totales / 3B activos | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El formato de pesos .sakp es propietario del runtime SAKPUNG; no es compatible con vLLM, llama.cpp, Ollama, TGI ni transformers estándar.
- Los binarios precompilados son para Windows x64; no se mencionan builds para Linux.
- El modelo está optimizado para GPUs NVIDIA de consumo (sm_86, sm_89, sm_120a); no hay soporte documentado para AMD, Apple Silicon ni CPU.
- La cuantización NVFP4 a 4 bits puede degradar la calidad frente al modelo base; el autor reporta 200,7 tok/s en Plain frente a 178,6 tok/s en NVFP4 en autoregresivo puro, pero no se publican métricas de calidad (perplejidad, benchmarks estándar).
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones de idioma más allá de los idiomas declarados (en, ko, zh).
- La licencia Apache 2.0 permite uso comercial, pero el runtime SAKPUNG y los binarios precompilados tienen su propia licencia (no especificada en la información disponible).
- El repositorio ocupa 55 GB; descargar el repo completo es innecesario y se recomienda usar los presets indicados.
- El modelo tiene solo 24 descargas y 1 like en Hugging Face; es un proyecto reciente (creado 2026-12-23) con validación limitada por la comunidad.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan comparar calidad frente a otros modelos.

## Enlaces

- Hugging Face: https://huggingface.co/sakpung/Qwen4-35B-A3B-NVFP4
- GitHub del runtime: https://github.com/sakpung-dev/sakpung-qwen4
- Sitio del autor: https://sakpung.com
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo Dflash2 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2

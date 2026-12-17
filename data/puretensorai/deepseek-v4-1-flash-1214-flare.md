# PureTensorAI/DeepSeek-V4.1-Flash-1214-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214-FLARE es un runtime precompilado y firmado (Ed25519) del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` (MIT), publicado por PureTensorAI bajo el framework NVIDIA Hyperflare ("Flare"). No es un modelo entrenado desde cero, sino un núcleo de inferencia autotuneado para 4 GPU NVIDIA Blackwell `gb202` (`sm_120`), como las RTX PRO 6000 Blackwell Max-Q de 96 GB GDDR7 conectadas por PCIe 5.0 sin NVLink.

El paquete está pensado para despliegues de producción con tensor parallelism TP=4, cuantización MXFP4/NVFP4, decodificación especulativa MTP y soporte de visión. Su relevancia radica en que ofrece un artefacto listo para servir con métricas verificadas de throughput y latencia en contexto largo (hasta 1.048.576 tokens), evitando al equipo de infraestructura la compilación y el ajuste manual de kernels.

El repositorio ocupa 518,4 GB y requiere hardware Blackwell de gama profesional; no está orientado a GPU de consumo convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con MLA; runtime NVIDIA Hyperflare, rama `gb202` (`sm_120`, TP=4) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (compresion inline 1-bit CSF de escalas de expertos), NVFP4 (draft head), FP8 (Markov head), BF16 (computo MLA) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Runtime Flare precompilado (no se indica GGUF ni safetensors; repo de 518,4 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo MoE con atención MLA (multi-head latent attention), segun los tags y la descripcion del runtime. El artefacto FLARE no aporta entrenamiento nuevo: es un core de inferencia compilado con el compilador AOT Ignition de NVIDIA (`hyperflare-inference` y `hyperflare-recipes`) directamente desde el checkpoint oficial de DeepSeek.

Las innovaciones destacables del runtime incluyen decodificacion especulativa MTP con 7 draft tokens (anchos 1..8), presupuesto adaptativo de verificacion empaquetada de 256, 80 grafos especulativos, 144 grafos CUDA capturados por rank (576 en total), 2.281 kernels SM120 autotuneados, chunk de prefill de 16.384 tokens con row-sharding y tablas de embedding Engram de 188,8 GiB en RAM o NVMe. El footprint estatico es de 76,08 GiB por GPU (304,3 GiB en 4 GPU), con capacidad de KV cache en VRAM de 5,24M tokens con reserva `-13G` y 18,52M tokens con `-2G`. No se dispone de datos sobre volumen o composicion del dataset de entrenamiento, ni sobre RLHF/DPO.

## Capacidades

- Generacion de texto autoregresiva con ventana de contexto de 1M tokens.
- Razonamiento y modo think (el benchmark se ejecuta con thinking off; la model card menciona etiquetas think).
- Soporte de vision habilitado (`--image-concurrency 4`).
- Decodificacion especulativa MTP para acelerar la generacion.
- Alta concurrencia: hasta 64 peticiones simultaneas.
- Cache de prefijo en host de 64 GiB, con TTFT de 56 ms en seguimientos multi-turno de 128K.
- Capacidades de codigo y agentes: los benchmarks incluyen escenas multi-agente (`c1` a `c64`) y prompts de codigo (`code-v1`, `fraser-webhook`).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Multilingue: no disponible.

## Casos de uso

- Atencion al cliente automatizada: con 1M de tokens de contexto y hasta 64 peticiones concurrentes, el modelo puede mantener conversaciones multi-turno con historial extenso y cache de prefijo en host (TTFT de 56 ms en seguimientos de 128K).
- Generacion de codigo en produccion: los benchmarks `code-v1` (607,6 tok/s stock, 668,5 tok/s con OC) y `fraser-webhook` muestran rendimiento adecuado para asistencia de codigo en IDE o pipelines de revision.
- Agentes autonomos multi-paso: el escenario `c64` (64 agentes, 70.400 tokens) alcanza 4.611 tok/s stock y 4.921 tok/s con OC, lo que permite orquestar flotas de agentes en una sola estacion de trabajo.
- Analisis de repositorios y documentos largos: la ventana de 1M tokens y la capacidad de KV cache de 5,24M a 18,52M tokens permiten procesar codebases o corpus extensos sin truncar.
- Procesamiento multimodal con vision: el soporte de vision con concurrencia de imagenes 4 permite clasificacion o extraccion sobre documentos escaneados y capturas.
- Inferencia de baja latencia en contexto largo: TTFT p50 de 2,15 s para prompts de 131K tokens en concurrencia 1, con prefill agregado de 51,6K a 57,5K tok/s segun concurrencia.
- Despliegue on-premise en estaciones Blackwell: el paquete firmado y autotuneado reduce el tiempo de puesta en marcha (arranque en frio de 25,1 a 27,8 s) para equipos con 4x RTX PRO 6000.

## Benchmarks y rendimiento

Throughput concurrente y de codebase (`bmx-suite-1`, T=0,01, 4x RTX PRO 6000 Blackwell Max-Q a 325 W):

| Escena | Stock verificado | Tuned + NVML OC | Local stock (`-13G`) | Local OC (`-2G`, 18,52M KV) |
|---|---:|---:|---:|---:|
| `c1` (1 agente, 1.100 tok) | 686 tok/s | 846 tok/s | 691 tok/s | 715 tok/s |
| `c8` (8 agentes, 8.800 tok) | 2.047 tok/s | 2.138 tok/s | 1.825 tok/s | 1.910 tok/s |
| `c16` (16 agentes, 17.600 tok) | 2.799 tok/s | 2.923 tok/s | 2.619 tok/s | 2.695 tok/s |
| `c32` (32 agentes, 35.200 tok) | 3.741 tok/s | 3.885 tok/s | 3.706 tok/s | 3.822 tok/s |
| `c64` (64 agentes, 70.400 tok) | 4.611 tok/s | 4.921 tok/s | 4.666 tok/s | 4.861 tok/s |
| `ctx32k` (16 x 32K ctx) | 801 tok/s | 816 tok/s | 841 tok/s | 882 tok/s |
| `ctx128k` (1 x 125K ctx) | 265 tok/s | 307 tok/s | 288 tok/s | 311 tok/s |

TTFT de prefill en frio a 128K (131.075 tokens de prompt, 0% reutilizacion de prefijo):

| Concurrencia | Peticiones | TTFT p50 | TTFT p95 | Prefill agregado |
|---:|---:|---:|---:|---:|
| 1 | 20 | 2,15 s | 2,17 s | 51,6K tok/s |
| 2 | 20 | 3,82 s | 4,42 s | 52,3K tok/s |
| 4 | 20 | 7,80 s | 8,93 s | 53,6K tok/s |
| 8 | 24 | 16,13 s | 17,71 s | 55,3K tok/s |
| 16 | 32 | 33,13 s | 35,24 s | 56,9K tok/s |
| 32 | 32 | 65,91 s | 71,56 s | 57,5K tok/s |

Escalado de un solo flujo en contexto largo (`lmx_bench`, mediana de 5 ejecuciones, sin think): `code-v1` (217 tokens) 607,6 tok/s stock / 668,5 tok/s OC; `fraser-webhook` (2.675 tokens) 631,9 tok/s stock / 677,5 tok/s OC; `L32K` (32.243 tokens) 620,7 tok/s y prefill de 58,5K tok/s. La informacion sobre `L32K` con OC queda truncada en la fuente.

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 76,08 GiB por GPU (304,3 GiB totales en 4 GPU) de footprint estatico, mas KV cache; con reserva `-13G` se obtienen 5,24M tokens de KV cache, con `-2G` hasta 18,52M tokens.
- GPU recomendadas: 4x NVIDIA Blackwell `gb202` (`sm_120`), en concreto 4x RTX PRO 6000 Blackwell Max-Q o Workstation (96 GB GDDR7 cada una), PCIe 5.0 sin NVLink.
- GPU de consumo: no cabe; el runtime esta compilado para `sm_120` con TP=4 y requiere el footprint de 4 GPU profesionales.
- Memoria host: las tablas Engram ocupan 188,8 GiB (RAM o NVMe); el entorno verificado usa 512 GiB DDR5 y cache de prefijo de 64 GiB.
- Despliegue: runtime NVIDIA Hyperflare (`flare v0.7.4` o `flare main`), no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Arranque en frio: 25,1 s (`flare v0.7.4`, Engram en disco) y 27,8 s (`flare main`, Engram en RAM con cache de prefijo de 64G).
- Latencia y throughput: segun las tablas de benchmarks; TTFT de 56 ms en seguimientos calientes de 128K y 2,15 s p50 en prefill frio de 131K con concurrencia 1.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El artefacto es un runtime especifico para el checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1214`; no se han encontrado alternativas con especificaciones verificables en la busqueda.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-FLARE | no disponible | 1.048.576 | MIT | Hugging Face (PureTensorAI) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MIT | Hugging Face |
| Alternativas de misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Hardware muy restringido: solo funciona en 4x NVIDIA Blackwell `gb202` (`sm_120`) con TP=4; no es portable a A100, H100 ni GPU de consumo.
- Dependencia de versiones exactas del runtime: verificado en `flare v0.7.4` y `flare main` (`2b4676d`); otras versiones pueden romper la compatibilidad.
- Gestion de memoria delicada: si se comparten GPU con otros procesos residentes, debe usarse un limite positivo como `--memory-limit=82G` en lugar de una reserva negativa para evitar infraasignacion del footprint estatico de 76,08 GiB/GPU.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada.
- Idiomas soportados: no disponible.
- Licencia MIT permisiva para uso comercial, heredada del modelo base; el runtime Hyperflare es Apache-2.0.
- El repositorio no incluye datos sobre el entrenamiento del modelo base ni evaluaciones academicas; los benchmarks publicados son de rendimiento (throughput y TTFT), no de calidad.
- La firma Ed25519 del publicador debe verificarse (SHA-256 `8df015fa69db57a53f193dcdd230af31580979b412b4960ebe7c07e11ac76a59`) antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/PureTensorAI/DeepSeek-V4.1-Flash-1214-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Runtime NVIDIA Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Recetas Hyperflare: https://github.com/NVIDIA/hyperflare-recipes
- Receta de serving y scripts: https://github.com/puretensor/DeepSeek-V4.1-Flash-1214-Flare-4x-RTX-PRO-6000-MaxQ
- Benchmarks verificados: https://benchmaxxing.io/run/7bdbujvvpsHc y https://benchmaxxing.io/run/go69MTHAPZpt

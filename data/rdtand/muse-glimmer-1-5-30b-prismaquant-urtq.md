# rdtand/Muse-Glimmer-1.5-30B-PrismaQuant-URTQ

## Resumen

Muse-Glimmer-1.5-30B-PrismaQuant-URTQ es una familia de cuantizaciones de precisión mixta derivada de `meta-models/Muse-Glimmer-1.5-30B`, un transformer denso de 27,9B parámetros con 52 capas, publicado por el autor `rdtand` (no por los creadores del modelo base). La model card describe una asignación de bits por matriz mediante PrismaQuant PACT v2.2 y refinamiento con SVH-QAD (destilación con conciencia de cuantización basada en valores singulares y Hessianos) en las variantes de menor tasa de bits.

La relevancia principal es la compresión extrema de un modelo de 27,9B en rangos de 9,6 a 17,9 GiB de pesos, permitiendo servir modelos de gran tamaño en GPU de consumo (10 GB, 12 GB, 16 GB, 24 GB) mediante el kernel CUDA/ROCm `pqx-ext` y el plugin `vllm-pqx`, sin modificar el núcleo de vLLM. El repositorio incluye siete ramas (`--revision`) que cubren desde una variante de 2,30 bpp hasta una cuasi sin pérdida con torre de visión BF16 intacta.

Un dato importante de gestión: los metadatos del Hub indican 8.221.200.704 parámetros y un tamaño de repositorio de 78,6 GB, mientras que la model card afirma 27,9B parámetros y distingue tamaños de payload por rama. Esa discrepancia debería verificarse antes de dimensionar despliegues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (52 capas; atención con SWA-2048 en proporción 3:1 y atención completa NoPE; `lm_head` no atado) |
| Parametros totales | 27,9B según la model card; metadatos del Hub: 8.221.200.704 |
| Parametros activos | No aplica (modelo denso, no es MoE) |
| Longitud de contexto | 128k citado en la rama `2.51bit-10GB-vram-128k`; resto de ramas: no disponible |
| Tipos de cuantizacion | URTQ1 (`pqx-1.0`, codebook `urtq1_cubic`), precisión mixta por matriz (PrismaQuant PACT v2.2); GPUs: 2,30, 2,51, 3,15, 4,15, 5,00 y 5,75 bpp |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con `quant_method: "pqx"`; requiere `vllm-pqx` (MIT) |
| Torre de vision | Opcional, 3.843.691.520 bytes (3,5797 GiB) en BF16, 809 tensores, sin modificar en las ramas con vision |
| Libreria | vLLM (>= 0,36) + `pqx-ext` (>= 0,4,0) |
| Tamano del repositorio | 78,6 GB (metadatos del Hub) |

Tamaños declarados por rama:

| Rama | bpp | Tamano en disco | Fidelidad FC70 |
|---|---|---|---|
| `2.30bit-12GB-vram` (`t1-12gb-v22`) | 2,30 | 9,6314 GiB | No disponible |
| `2.51bit-10GB-vram-128k` (`t0-10gb-128k-fp8kv`) | 2,51 | 10,2814 GiB | 91,43% |
| `3.15bit-16GB-vram` (`t2-16gb-v22`) | 3,15 | 12,2577 GiB | 96,38% |
| `3.15bit-20GB-vram-vision` (`t2-20gb-vision-v22`) | 3,15 (+ vídeo BF16) | 15,8377 GiB | No disponible |
| `main` / `4.15bit-20GB-vram` (`t3-20gb-v22`) | 4,15 | 15,3404 GiB | 98,97% |
| `5.00bit-24GB-vram` (`t4-24gb-v22`) | 5,00 | 17,9667 GiB | 99,58% |
| `5.75bit-lossless-vision` (`t5-lossless-vision-v22`) | 5,75 (+ visión BF16) | 23,8564 GiB | 99,76% |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27,9B parámetros con 52 capas, que alterna ventana deslizante de 2048 tokens y atención completa sin codificación posicional (NoPE) en proporción 3:1, con `lm_head` no atado y una torre de visión opcional de 3,84 GB en BF16. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO del modelo base.

La cuantización se realiza con PrismaQuant PACT v2.2, que asigna precisión por matriz (mixed-precision), y se refina con SVH-QAD (Singular-Value-Hessian Quantization-Aware Distillation) en los niveles de menor tasa de bits (`t0`–`t3`). El formato de cable es `pqx-1.0` con codebook `urtq1_cubic`, servido nativamente en vLLM mediante los repositorios `vllm-pqx` y `pqx-ext` sin parches al núcleo. Las ramas con visión conservan los 809 tensores de visión en BF16 sin modificar.

En la rama `t0` de 10 GB se aplica un mecanismo de offload de embeddings a RAM del host mediante UVA en modo zero-copy: `embed_tokens` en BF16 (2,6897 GB) reside en memoria fijada del host mientras el resto de pesos ocupa 7,7493 GiB en GPU. En la rama `t3` el payload QM es de 4,7223 bpw y en `t4` de 5,5322 bpw.

## Capacidades

- Generación de texto conversacional y completado de texto (`pipeline: text-generation`), con `lm_head` no atado y vocabulario completo.
- Ventana de contexto de hasta 128k tokens en la rama `2.51bit-10GB-vram-128k` (las demás ramas no documentan contexto).
- Capacidades de visión en las ramas `3.15bit-20GB-vram-vision` y `5.75bit-lossless-vision`, que incluyen la torre de visión BF16 de 3,58 GiB.
- Cuantización de precisión mixta seleccionable por rama entre 2,30 y 5,75 bpp, con fidelidad KL medible (FC70 y FS210).
- Soporte de inferencia en vLLM con plugin (`vllm-pqx` + `pqx-ext`) y kernels CUDA/ROCm.
- Tool calling, function calling y capacidades de agente: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles (idiomas no listados).
- Modo de razonamiento/thinking: no disponible.

## Casos de uso

- **Despliegue en GPU de consumo de 10 GB**: usar la rama `2.51bit-10GB-vram-128k` en una RTX 3080 de 10 GB, donde el modelo ha sido verificado en vivo con 36,05 tok/s a `B=1`, 108,78 tok/s agregados a `B=4` y 100.640 tokens de KV en FP8 dentro de 9,89 GiB de VRAM. El offload UVA de `embed_tokens` (2,50 GiB en RAM del host) permite encajar el modelo de 27,9B en una tarjeta de 10 GB.
- **Inferencia en aceleradores UMA**: la misma rama `t0` ha sido verificada en NVIDIA DGX Spark (GB10, 128 GB UMA) a 24,91 tok/s (`B=1`) y 88,50 tok/s agregados (`B=4`), y en AMD Radeon RX 9070 XT (16 GB, ROCm) a 35,70 tok/s (`B=1`) y 103,64 tok/s agregados (`B=4`), lo que cubre entornos con memoria unificada o ROCm.
- **Servicio en GPU de 12 GB**: la rama `2.30bit-12GB-vram` (`t1-12gb-v22`, 9,6314 GiB en disco) permite alojar todos los pesos en una GPU discreta de 12 GB sin offload a RAM del host, útil para servidores de bajo coste con una sola tarjeta.
- **Atención al cliente o chat multi-turno**: la rama `2.51bit-10GB-vram-128k` dispone de contexto de 128k tokens y KV en FP8, adecuada para conversaciones largas y documentos extensos con coste de VRAM contenido.
- **Servicio equilibrado en 16-20 GB con buena fidelidad**: la rama `main` (`t3-20gb-v22`, 15,3404 GiB en disco, 98,97% FC70 y 98,99% FS210) es el punto medio recomendado para plataformas de 20 GB o más, con 0,45 GiB menos de payload que `LayerFit-Q4_K_M` y menor KL (`0,01032` frente a `0,01236`).
- **Análisis de documentos con imagen en GPU de 20 GB**: la rama `3.15bit-20gb-vision-v22` (15,8377 GiB en disco, texto a 3,15 bpp más torre de visión BF16 sin modificar) permite tareas de visión-lenguaje con la torre intacta dentro de una GPU de 20 GB.
- **Calidad alta en GPU de 24 GB**: la rama `5.00bit-24GB-vram` (`t4-24gb-v22`, 17,9667 GiB en disco, 99,58% FC70, KL = 0,00421) y la rama `5.75bit-lossless-vision` (23,8564 GiB en disco, 99,76% FC70, KL = 0,00238) permiten diferir el modelo base con pérdidas muy bajas cuando la VRAM disponible es de 24 GB o superior (en `t5` se recomienda 32 GB o memoria unificada por el overhead de KV y visión).

## Benchmarks y rendimiento

La model card publica fidelidad KL y acuerdos Top-1 sobre dos conjuntos de evaluación (70 filas `FC70` y 210 filas `FS210`), medidos con KL en FP64 sobre el vocabulario completo. No son benchmarks convencionales de tarea (MMLU, HumanEval, GSM8K): no se han publicado resultados de benchmarks de tarea en la información disponible.

| Rama | Fidelidad FC70 | KL FC70 | Top-1 FC70 | Fidelidad FS210 |
|---|---|---|---|---|
| `2.51bit-10GB-vram-128k` (`t0`) | 91,43% | 0,08964 | 88,41% | No disponible |
| `3.15bit-16GB-vram` (`t2`) | 96,38% | No disponible | No disponible | No disponible |
| `main` / `4.15bit-20GB-vram` (`t3`) | 98,97% | 0,01032 | 95,45% | 98,99% (KL 0,01019) |
| `5.00bit-24GB-vram` (`t4`) | 99,58% | 0,00421 | 96,96% | 99,59% (KL 0,00407) |
| `5.75bit-lossless-vision` (`t5`) | 99,76% | 0,00238 | 97,48% | 99,78% (KL 0,00217) |

Comparaciones publicadas por el autor:

| Rama | Referencia | Fidelidad FC70 | KL | Top-1 FC70 |
|---|---|---|---|---|
| `t3` (15,34 GiB) | `netprojects (LayerFit-Q4_K_M)` (15,76 GiB) | 98,97% | 0,01032 | 95,45% |
| `t3` | `Unsloth (UD-IQ4_XS)` | 98,71% | No disponible | 95,48% |
| `t3` | `Official (NVFP4)` | 96,06% | No disponible | 91,92% |
| `t3` | `Official (QAT INT4)` | 95,75% | No disponible | 91,61% |
| `t4` (17,97 GiB) | `netprojects (Q5_K_M)` (17,86 GiB) | 99,48% | 0,00526 | 97,10% |
| `t5` (23,86 GiB) | `Unsloth (UD-Q5_K_XL)` (20,27 GiB) | 99,73% | 0,00269 | 97,91% |
| `t0` (10,28 GiB) | `Unsloth (UD-IQ2_XXS)` (9,99 GiB) | 93,42% | 0,06806 | 89,55% |

Advertencia del propio autor: en `t3`, `t4` y `t5` la fidelidad KL es mejor que la de las referencias, pero el acuerdo Top-1 es ligeramente inferior en algunos casos (por ejemplo, `t4` Top-1 96,96% frente a 97,10% de `Q5_K_M`).

## Requisitos de hardware

- VRAM de pesos: entre 7,7493 GiB en GPU (`t0`, más 2,5049 GiB en RAM del host) y 17,9395 GiB (`t4`); en disco, de 9,6314 GiB (`t1`) a 23,8564 GiB (`t5` con visión).
- Memoria reservada en runtime según la model card: 15,70 GiB en `t3` sobre GB10, 18,37 GiB en `t4` sobre GB10 y 27,33 GiB en `t5` con visión en modo `B=4` (eager vision).
- GPU verificadas por el autor: NVIDIA GeForce RTX 3080 (10 GB) con `t0`, AMD Radeon RX 9070 XT (16 GB, ROCm) con `t0` y NVIDIA DGX Spark (GB10, 128 GB UMA) con `t0`.
- GPU recomendadas por rango de memoria: 10 GB para `t0`; 12 GB para `t1`; 16 GB para `t2`; 20 GB para `t2-vision` o `t3`; 24 GB para `t4`; 32 GB o memoria unificada para `t5`.
- Opciones de despliegue: vLLM >= 0,36 con `vllm-pqx` y `pqx-ext` >= 0,4,0 (kernels CUDA y ROCm). No se documentan formatos GGUF, llama.cpp, Ollama ni TGI.
- Throughput verificado en `t0`: 36,05 tok/s (`B=1`) y 108,78 tok/s agregados (`B=4`) en RTX 3080; 35,70 y 103,64 tok/s en RX 9070 XT; 24,91 y 88,50 tok/s en GB10.
- KV cache: 100.640 tokens en FP8 dentro de 9,89 GiB de VRAM en la configuración verificada de RTX 3080 con `t0`.

## Comparativa con modelos similares

| Modelo | Tamano de pesos | Contexto | Fidelidad FC70 / KL | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B PrismaQuant URTQ `t3` (4,15 bpp) | 15,34 GiB | No disponible en `t3` | 98,97% / 0,01032 | Apache-2.0 | Hugging Face, vLLM + `vllm-pqx` |
| LayerFit-Q4_K_M (netprojects) | 15,76 GiB | No disponible | 98,77% / 0,01236 | No disponible | No disponible |
| Unsloth UD-IQ4_XS | No disponible | No disponible | 98,71% / No disponible | No disponible | No disponible |
| Official NVFP4 | No disponible | No disponible | 96,06% / No disponible | Apache-2.0 (base) | No disponible |
| Official QAT INT4 | No disponible | No disponible | 95,75% / No disponible | Apache-2.0 (base) | No disponible |

| Modelo | Tamano de pesos | Fidelidad FC70 / KL | Top-1 FC70 | Licencia |
|---|---|---|---|---|
| Muse-Glimmer `t4` (5,00 bpp) | 17,97 GiB | 99,58% / 0,00421 | 96,96% | Apache-2.0 |
| netprojects Q5_K_M | 17,86 GiB | 99,48% / 0,00526 | 97,10% | No disponible |
| Muse-Glimmer `t5` (5,75 bpp, con visión) | 23,86 GiB | 99,76% / 0,00238 | 97,48% | Apache-2.0 |
| Unsloth UD-Q5_K_XL | 20,27 GiB | 99,73% / 0,00269 | 97,91% | No disponible |
| Muse-Glimmer `t0` (2,51 bpp) | 10,28 GiB | 91,43% / 0,08964 | 88,41% | Apache-2.0 |
| Unsloth UD-IQ2_XXS | 9,99 GiB | 93,42% / 0,06806 | 89,55% | No disponible |

## Limitaciones y advertencias

- Discrepancia de metadatos: el Hub declara 8.221.200.704 parámetros, mientras la model card describe un modelo de 27,9B parámetros. Verificar el checkpoint real antes de dimensionar infraestructura.
- El repositorio ocupa 78,6 GB por contener siete ramas; usar `--revision` para descargar solo la variante necesaria.
- La rama `t0` tiene menor fidelidad KL que `UD-IQ2_XXS` (91,43% frente a 93,42% FC70) porque reserva headroom de KV en FP8 dentro de 10 GB mediante offload UVA; no es la mejor opción para calidad en 10 GB.
- `t0` requiere memoria fijada del host (2,50 GiB en UVA) además de la VRAM; el rendimiento depende del ancho de banda PCIe o del enlace de memoria unificado.
- Requiere vLLM >= 0,36 y los plugins externos `vllm-pqx` (MIT) y `pqx-ext` >= 0,4,0; no se distribuyen pesos GGUF ni soporte para llama.cpp, Ollama o TGI.
- Solo se han verificado tasas de inferencia en las GPUs indicadas por el autor (RTX 3080, RX 9070 XT, GB10) y con `t0`; el rendimiento de las demás ramas no está documentado.
- La rama `t5` requiere 27,33 GiB de memoria reservada en runtime con visión en modo `B=4` (32 GB o memoria unificada), pese a su nombre "lossless" (cuasi sin pérdida, 5,75 bpp).
- No se documentan idiomas soportados, sesgos, riesgo de alucinación ni evaluaciones de seguridad en la información disponible.
- Licencia Apache-2.0 en el repositorio cuantizado; la model card incluye además un `USAGE_POLICY.md` de 5.238 bytes que conviene revisar antes de uso comercial.
- No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K); la idoneidad para tareas concretas debe validarse empíricamente.
- Repositorio recién creado (0 descargas, 0 likes en los metadatos consultados) y sin comunidad de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/rdtand/Muse-Glimmer-1.5-30B-PrismaQuant-URTQ
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Plugin vLLM: https://github.com/RobTand/vllm-pqx
- Kernels CUDA/ROCm: https://github.com/RobTand/pqx-ext
- Papers, blogs y demos: no disponibles en la información proporcionada.

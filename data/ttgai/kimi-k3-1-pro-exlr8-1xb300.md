# TTGAI/Kimi-K3.1-Pro-EXLR8-1xB300

## Resumen

Kimi-K3.1-Pro-EXLR8-1xB300 es una versión comprimida y podada del modelo Kimi-K3.1-Pro de Moonshot AI (2,78 billones de parámetros totales, 104.000 millones activos en arquitectura MoE), publicada por TTG AI. El objetivo es permitir la ejecución de un modelo de razonamiento de escala de billones de parámetros en una única GPU NVIDIA B300 (288 GB de HBM3e, 268,6 GiB utilizables) con pesos residentes al 100 % en VRAM, sin offload a CPU ni a NVMe, mediante un plugin CUDA Apache-2.0 para Blackwell SM103a integrado en vLLM 0.36 sin modificar el núcleo de vLLM.

La reducción se consigue combinando cuantización extrema EXLR8 v4 (trellis de ~1,0-1,25 bits por peso, con pesos de expertos `q7x`/`mul1`) y poda de expertos guiada por router (REAP, arXiv:2510.13999). El repositorio ofrece dos perfiles: `main` (HYBRID-v9, 251,81 GiB cargados, 5,77× de compresión, contexto de 65.536 tokens) y `v7-uniform448` (HYBRID-448 v7, 222,6 GiB, 6,53× de compresión, contexto de 262.144 tokens). Es relevante porque demuestra que es viable servir un modelo de 1,454 GiB oficiales en una sola GPU a coste de alquiler de 9,29 USD/hora, a cambio de una pérdida de calidad no despreciable frente al despliegue de 8× B300.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención dispersa y KDA (FlashKDA), derivada de moonshotai/Kimi-K3.1-Pro; plugin CUDA propio para SM103a |
| Parametros totales | 2,78 T (modelo base); el checkpoint comprimido ocupa 442,4 GB en disco |
| Parametros activos | 104 B (modelo base) |
| Longitud de contexto | 65.536 tokens en `main` (HYBRID-v9); 262.144 tokens en `v7-uniform448` |
| Tipos de cuantizacion | EXLR8 v4 trellis `q7x`/`mul1` (~1,0-1,25 bits/peso) en expertos; atención densa en `fp8` (por defecto) o `int8_g32`; KV cache en FP8 |
| Idiomas soportados | no disponible |
| Licencia | `other`, con nombre `kimi-k3.1-pro` (enlace LICENSE en el repo) |
| Formato de pesos | safetensors con shards trellis EXLR8 v4; requiere vLLM 0.36 y el plugin `vllm-exlr8-kimi` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de Moonshot AI con 2,78 T de parámetros totales y 104 B activos por token, que incorpora mecanismos de atención dispersa (DSA), FlashKDA y el modelo K3DSparkModel dentro del stack nativo `vllm/models/kimi_k3/nvidia/`. TTG AI no reentrena el modelo: parte de los shards EXLR8 v4 de Kindling AI (`kindlingai/kimi-k3.1-pro-exlr8`), derivados de `moonshotai/Kimi-K3.1-Pro@80aff651e9b2d2f5b9f70f92a0a7a77054418e16`, y de los ficheros de tokenizer y modeling de Moonshot AI (`moonshotai/Kimi-K3.1-Pro@c51ef0766d2cef8b78c972f97710245f9866c939`). No se requiere re-cuantizar los pesos `q7x`/`mul1` de los expertos ni se mutan los pesos trellis conservados ni los del router.

La compresión combina dos técnicas. Por un lado, EXLR8 v4 aplica una cuantización trellis de ~1,0-1,25 bits por peso con escalares de bloque y transformadas de Hadamard (Sylvester H128 factorizada, que reduce las transformadas 32×). Por otro, se aplica REAP (Router-weighted Expert Activation Pruning, arXiv:2510.13999) calibrado con 51.200 tokens en cinco dominios (finanzas, código, matemáticas, prosa y XTML/herramientas, con 4.475 tokens de control XTML de Kimi). El perfil `main` (HYBRID-v9) conserva entre 448 y 768 expertos por capa (media 496,7) y 45 de 92 capas con `K1.25 + K4`; el perfil `v7-uniform448` conserva 448/896 expertos uniformes y 25 de 92 capas con `K1.25 + K4`. El plugin `vllm_exlr8_kimi/` (Apache-2.0, 1.619 líneas de CUDA `sm_103a`) incluye kernels propios: `q7x` MoE agrupado con LUT de 128 bytes en shared memory y `__hfma2` (0,132 ms/capa a M=1, 12,1 ms en las 92 capas MoE), prefill BF16 con cuBLASLt limitado a 16 expertos (26,5 ms en 92 capas para 812 tokens) y CUDA graphs `FULL_DECODE_ONLY` de 93 capas. La paridad de motor frente a `tesserax 0.8.18` en bf16 se verificó con 6 sondas de logprob top-20: 100 % de acuerdo en top-1 y KL de paso 0 entre 0,00003 y 0,00061 (0,00441 en una sonda KDA de 2.500 tokens) en modo `fp8`, y entre 0,00023 y 0,00068 en modo `int8`.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos con modo de pensamiento extendido (etiquetas think).
- Razonamiento matemático de competición: 25/30 (83,33 %) estricto en una sola pasada en `MathArena/aime_2026` con tope de 49.152 tokens en el perfil `main`.
- Llamada a herramientas (tool calling) y control mediante tokens XTML de Kimi (4.475 tokens de control en el conjunto de calibración).
- Recuperación en contexto largo: 28.000 tokens de prueba de aguja (needle recall) verificados.
- Capacidad multilingüe: no disponible (no se documentan idiomas).
- Capacidades de visión o audio: no disponibles.
- Ejecución en una sola GPU con vLLM 0.36 y plugin SM103a, o con `tesserax 0.8.17/0.8.18` en el perfil `v7-uniform448`.

## Casos de uso

- Razonamiento matemático de competición en una sola GPU: el perfil `main` obtiene 83,33 % estricto en AIME 2026 con tope de 49K tokens y 100 % de acierto sobre respuestas completadas (25/25), lo que permite desplegar un modelo de 2,78 T en un nodo B300 único para evaluación y generación de soluciones matemáticas.
- Agentes con llamada a herramientas: el modelo conserva el vocabulario XTML de Kimi y se calibró específicamente en el dominio XTML/herramientas, por lo que puede usarse en pipelines de agentes que encadenan llamadas a funciones con contexto de hasta 64K tokens.
- Recuperación sobre documentos largos: el perfil `v7-uniform448` soporta 262.144 tokens de contexto, adecuado para búsqueda y síntesis sobre corpus extensos (informes financieros, expedientes, documentación técnica) en un solo servidor.
- Servicio de alta concurrencia: el perfil `v7-uniform448` se validó con concurrencia `c=40` (40/40 peticiones sin OOM) y 35,35 tok/s en matemáticas con DSpark, lo que lo hace apto para APIs internas con múltiples usuarios simultáneos.
- Generación de código asistida: el conjunto de calibración REAP incluye código y el modelo base es de propósito general con razonamiento, por lo que puede integrarse en asistentes de programación siempre que se acepte la pérdida de calidad de la cuantización extrema.
- Evaluación de técnicas de compresión: el repositorio sirve como banco de pruebas reproducible para comparar EXLR8 v4, REAP y kernels Blackwell SM103a frente al modelo completo de 8× B300, con recibos de paridad KL incluidos.
- Prototipado de investigación con presupuesto limitado: a 9,29 USD/hora en RunPod, permite experimentar con un modelo de billones de parámetros sin alquilar un nodo de 8 GPUs.

## Benchmarks y rendimiento

| Benchmark | Perfil `main` (HYBRID-v9) | Perfil `v7-uniform448` (HYBRID-448 v7) |
|---|---|---|
| AIME 2026 estricto, 1 pasada, tope 49K | 25/30 (83,33 %) | no disponible |
| AIME 2026 estricto, tope 32K | 23/30 (76,67 %) | 19/30 (63,33 %) |
| Acierto sobre respuestas completadas | 25/25 (100 %) | 19/22 (86,4 %) |
| Decodificación single-user | 27,01 tok/s | 29,8 tok/s (35,35 tok/s con DSpark en matemáticas) |
| Concurrencia | no disponible | c=40, 40/40 sin OOM |
| Carga de pesos | 26,81 s (213,6 s hasta servidor listo con CUDA graphs) | no disponible |
| Paridad vs. tesserax 0.8.18 (bf16) | 100 % top-1 en 6/6 sondas; KL 0,00003-0,00061 (fp8) | KL 0,00023-0,00068 (int8) |

## Requisitos de hardware

- VRAM: 251,81 GiB cargados en `main` (252,52 GiB en disco) y 222,6 GiB en `v7-uniform448` (227,63 GiB con DSpark), dentro de los 268,6 GiB utilizables de una B300; quedan 10,15 GiB libres en `main` para KV cache FP8 de 145.966 tokens.
- GPU: una NVIDIA B300 (SM103a, 288 GB HBM3e) obligatoria; no cabe en A100, H100 ni RTX 4090.
- Consumer GPU: no es viable en ninguna GPU de consumo.
- Despliegue: vLLM 0.36 con el plugin `vllm-exlr8-kimi` (Apache-2.0) para ambos perfiles; `tesserax 0.8.17/0.8.18` como alternativa para `v7-uniform448`. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: 27,01 tok/s en `main` a concurrencia 1; 29,8 tok/s base y 35,35 tok/s con DSpark en `v7-uniform448`; 26,81 s de carga de pesos y 213,6 s hasta servidor listo con CUDA graphs en `main`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-EXLR8-1xB300 (`main`) | 2,78 T totales / 104 B activos (comprimido a 251,81 GiB) | 65.536 | 83,33 % AIME 2026 estricto; 27,01 tok/s | kimi-k3.1-pro (`other`) | Hugging Face, vLLM 0.36 + plugin |
| Kimi-K3.1-Pro-EXLR8-1xB300 (`v7-uniform448`) | 2,78 T totales / 104 B activos (222,6 GiB) | 262.144 | 63,33 % AIME 2026 a 32K; 29,8-35,35 tok/s | kimi-k3.1-pro (`other`) | Hugging Face, vLLM 0.36 o tesserax |
| moonshotai/Kimi-K3.1-Pro (original) | 2,78 T totales / 104 B activos | no disponible | referencia de calidad (1.454 GiB en 8× B300) | kimi-k3.1-pro | Hugging Face, 8× B300 |
| kindlingai/kimi-k3.1-pro-exlr8 (shards base) | 2,78 T totales / 104 B activos | no disponible | no disponible | no disponible | Hugging Face, shards EXLR8 v4 |

## Limitaciones y advertencias

- La compresión es de ~1,0-1,25 bits por peso (5,77× en `main`, 6,53× en `v7-uniform448`) y el propio autor advierte de que no es sin pérdidas frente al despliegue de 8× B300.
- El perfil `v7-uniform448` pierde 20 puntos porcentuales en AIME 2026 a 32K respecto a `main` (63,33 % frente a 76,67 %); la elección de perfil implica un compromiso explícito entre calidad y contexto/concurrencia.
- La cuantización extrema y la poda de expertos pueden degradar dominios no incluidos en la calibración (finanzas, código, matemáticas, prosa, XTML/herramientas); no hay evaluación publicada fuera de esos dominios.
- Riesgo de alucinación no cuantificado: no se publican benchmarks de veracidad ni de sesgos.
- Idiomas soportados no disponibles; no se documenta cobertura multilingüe.
- La licencia `kimi-k3.1-pro` es `other` con enlace a LICENSE; deben revisarse las restricciones de uso comercial antes de producción, ya que no es una licencia permisiva estándar.
- Dependencia fuerte de hardware y software: requiere B300 (SM103a), vLLM 0.36 y el plugin `vllm-exlr8-kimi`; no hay soporte documentado de llama.cpp, Ollama ni TGI.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación independiente de la comunidad.
- El margen de VRAM en `main` es de solo 10,15 GiB, lo que limita el número de secuencias concurrentes y el tamaño de KV cache.
- Los datos de entrenamiento del modelo base no se detallan en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TTGAI/Kimi-K3.1-Pro-EXLR8-1xB300
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Shards EXLR8 v4 de Kindling AI: https://huggingface.co/kindlingai/kimi-k3.1-pro-exlr8
- Paper de REAP: https://arxiv.org/abs/2510.13999
- Licencia: LICENSE dentro del repositorio de Hugging Face

# samcharles93/Qwen4-35B-A3B-MCF

## Resumen

Qwen4-35B-A3B-MCF es una compilación cuantizada en formato MCF (Model Container Format) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario samcharles93 para su uso con el motor de inferencia Mantle. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, orientado a tareas conversacionales y de imagen-texto. Esta versión MCF aplica cuantización de precisión mixta calibrada mediante una sonda CUDA de una sola pasada (Hessian + importancia de activaciones sobre 2.413 tokens de corpus mixto y 471 proyecciones) partiendo del contenedor BF16 original de 106 GiB.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 35B en GPUs de consumo de 12 GB de VRAM gracias a una técnica de streaming zero-copy de los shards de embeddings n-gram por capa (PLE) directamente desde mmap/NVMe, de modo que solo el tronco transformer, los expertos MoE enrutados y la caché KV ocupan VRAM. Se ofrecen tres packs con distintos compromisos de tamaño, velocidad y fidelidad, con licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con shards PLE (n-gram embedding por capa) y DeltaNet |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | Hasta 131.072 tokens (modo auto-QSA SpeCache); contexto por defecto de 4.096 en preset chat-2k |
| Tipos de cuantizacion | MCF con precisión mixta: `compact-tc2-64` (expertos 2-bit RHT-64, atención/DeltaNet/lm_head en q8), `compact-tc3-64` (expertos 3-bit RHT-64, q8 en resto), `nq4-32-q8-plenq4` (4-bit con q8 y plenq4) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MCF (Model Container Format) v1.4 y v1.5, alineado a 64 bytes, con raíz Merkle BLAKE3 `integrity.v1` |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas de expertos enrutados (40/40 en VRAM en los packs principales), atención con DeltaNet y 128 shards PLE (per-layer n-gram embedding) por capa. Los pesos, configuración y plantilla de chat provienen del repositorio upstream Qwen/Qwen4-35B-A3B (commit `c93e56b88723044caa5fb44d752795e41f7a0cc8`), con licencia Apache 2.0.

La cuantización MCF se realizó con una sonda CUDA de calibración de una sola pasada (`mantle probe`) que combina Hessian e importancia de activaciones sobre 2.413 tokens de corpus mixto y 471 proyecciones. Los tres packs disponibles difieren en el esquema de cuantización de los expertos MoE: 2-bit RHT-64 (compact-tc2-64), 3-bit RHT-64 (compact-tc3-64) y 4-bit con q8 y plenq4 (nq4-32-q8-plenq4). El pack `compact-tc3-64` reporta un MSE 3,3 veces menor que `tc2-64`, y `nq4-32-q8-plenq4` alcanza un `rel_mse` mediano de 0,004 en los expertos MoE. La innovación clave es el streaming zero-copy de filas PLE desde mmap/NVMe bajo demanda, que reduce la VRAM necesaria a 10,77 GiB de pesos para el pack `compact-tc2-64`.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (hasta 131.072 tokens en modo auto-QSA SpeCache).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), lo que habilita entrada multimodal.
- Razonamiento y matemáticas (capacidad inferida del modelo base Qwen4-35B-A3B; no se detallan benchmarks en la información disponible).
- Generación de código (capacidad inferida del modelo base; no se detallan benchmarks).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.
- Decodificación especulativa mediante MTP (`--mtp`), con 1,87 tokens por paso y 87,3 % de aceptación en chat-2k.

## Casos de uso

- Asistente conversacional multimodal en GPU de consumo: con el pack `compact-tc2-64` (16,74 GiB de archivo) se pueden mantener conversaciones multi-turno con entrada de imagen y texto en una RTX 3060 de 12 GB, con 81,3 tok/s de decodificación y 180,8 ms de TTFT en modo chat-2k. Es adecuado porque el streaming PLE permite que los 40/40 expertos MoE quepan en VRAM.
- Servicio de chat con contexto largo en datacenter: el pack `nq4-32-q8-plenq4` en H200 alcanza 256,0 tok/s de decodificación (262,9 tok/s pico) y 486,7 tok/s de prompt, lo que lo hace apto para atender sesiones con ventanas de hasta 131.072 tokens en producción.
- Despliegue en estaciones de trabajo con 16-24 GB de VRAM: el pack `compact-tc3-64` (22,99 GiB de archivo) ofrece un equilibrio de calidad (MSE 3,3 veces menor que tc2-64) y velocidad (25,9-27,6 tok/s en 12 GB con 28/40 expertos en GPU; 218,2 tok/s en H200) para entornos de desarrollo y prototipado.
- Inferencia en servidores con HBM de alta banda: el pack `nq4-32-q8-plenq4` en H200 logra 256,0 tok/s de decodificación con 40/40 expertos en GPU, adecuado para cargas de alta concurrencia donde la fidelidad de cuantización (rel_mse 0,004) es prioritaria.
- Procesamiento de documentos con imagen y texto: el pipeline `image-text-to-text` permite extraer y razonar sobre información de capturas, diagramas o documentos escaneados en flujos de automatización.
- Evaluación de cuantizaciones en entornos de investigación: los tres packs con distintos esquemas (2-bit, 3-bit, 4-bit) y sus métricas de velocidad y calidad permiten comparar el impacto de la cuantización en un MoE de 35B activando solo 3B parámetros por token.
- Integración en pipelines de CI/CD para generación de código: el modelo base Qwen4-35B-A3B está orientado a tareas de código y razonamiento; el pack `compact-tc2-64` permite ejecutar pruebas de inferencia en GPUs de 12 GB con 78,4-90,9 tok/s.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son mediciones de velocidad de inferencia con Mantle:

| Pack | Hardware | Modo | MoE en GPU | VRAM usada | Prompt (tok/s) | Decode (tok/s) |
|---|---|---|---:|---:|---:|---:|
| compact-tc2-64 | RTX 3060 12 GiB | Default (-n 128) | 40/40 | 11,18/11,65 GiB | 256,8-260,1 | 78,4-90,9 |
| compact-tc2-64 | RTX 3060 12 GiB | chat-2k (-c 4096) | 40/40 | 11,19/11,65 GiB | 486,7 | 81,3 |
| compact-tc2-64 | RTX 3060 12 GiB | -c 131072 | 40/40 | 11,27/11,65 GiB | 288,1 | 71,4 |
| compact-tc3-64 | RTX 3060 12 GiB | Default | 28/40 | 11,26/11,65 GiB | 115,1-126,2 | 25,9-27,6 |
| nq4-32-q8-plenq4 | RTX 3060 12 GiB | Default | 20/40 | 11,31/11,65 GiB | 91,7-150,9 | 35,2-38,1 |
| nq4-32-q8-plenq4 | H200 SXM | Default (-n 128) | 40/40 | 20,19 GiB | 486,7 (542,1 pico) | 256,0 (262,9 pico) |
| compact-tc2-64 | H200 SXM | Default (-n 128) | 40/40 | 11,63 GiB | 464,5 (509,8 pico) | 225,6 (226,4 pico) |
| compact-tc2-64 | H200 SXM | chat-2k (-c 4096) | 40/40 | 11,66 GiB | 779,3 | 217,4 (222,5 pico) |

## Requisitos de hardware

- VRAM estimada para inferencia: 11,18 GiB con `compact-tc2-64` (40/40 expertos en GPU), 11,26 GiB con `compact-tc3-64` (28/40 expertos en GPU) y 11,31 GiB con `nq4-32-q8-plenq4` (20/40 expertos en GPU) en GPUs de 12 GB; en H200, 11,63 GiB (tc2-64), 15,41 GiB (tc3-64) y 20,19 GiB (nq4-32-q8-plenq4) con 40/40 expertos.
- GPU recomendadas: NVIDIA RTX 3060 12 GiB o RTX 4070 para el pack `compact-tc2-64`; RTX 4080, 3090 o 4090 (16-24 GB) para `compact-tc3-64`; A100, H100 o H200 para `nq4-32-q8-plenq4` y máximo rendimiento.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GiB con el pack `compact-tc2-64` (11,18/11,65 GiB usados).
- Opciones de despliegue: exclusivamente Mantle (librería `mantle`, backend CUDA), con flags `--backend cuda`, `--cache-type q8`, `--preset chat-2k`, `--mtp` y auto-QSA SpeCache.
- Latencia y throughput: TTFT de 180,8 ms en RTX 3060 con chat-2k y 113 ms en H200 con chat-2k; decodificación de 78,4-90,9 tok/s en RTX 3060 (tc2-64) y 256,0 tok/s en H200 (nq4-32-q8-plenq4); con `--mtp` en RTX 3060 se obtiene 1,87 tok/step y 87,3 % de aceptación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-MCF (este) | 35B totales / 3B activos | Hasta 131.072 tokens | Apache 2.0 | Hugging Face (samcharles93/Qwen4-35B-A3B-MCF) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

El único comparable identificable en la información disponible es el modelo base Qwen/Qwen4-35B-A3B, del que esta versión MCF hereda arquitectura, pesos y licencia. No se dispone de datos de benchmarks de calidad ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no disponible en la información proporcionada; al tratarse de un modelo de lenguaje generativo, existe riesgo inherente de alucinación no cuantificado en esta ficha.
- Limitaciones de contexto o idioma: los idiomas soportados no están detallados; el contexto máximo verificado es de 131.072 tokens en modo auto-QSA SpeCache, con 4.096 tokens en el preset chat-2k.
- Restricciones de licencia: Apache 2.0, que permite uso comercial con atribución y aviso de licencia; no se indican restricciones adicionales.
- Caveats para producción: el despliegue requiere el motor Mantle (no compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible); el streaming PLE depende de mmap/NVMe, por lo que el rendimiento puede degradarse si el almacenamiento es lento; los packs `compact-tc2-64` y `compact-tc3-64` usan cuantización de 2 y 3 bits en expertos, con posible pérdida de calidad frente al BF16 (el pack tc3-64 reporta MSE 3,3 veces menor que tc2-64); el repositorio ocupa 111,6 GB en total y solo tiene 67 descargas y 0 likes, lo que indica una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/samcharles93/Qwen4-35B-A3B-MCF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Mantle: https://github.com/samcharles93/mantle
- Especificación MCF: https://github.com/samcharles93/mantle/blob/main/model-container-file.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

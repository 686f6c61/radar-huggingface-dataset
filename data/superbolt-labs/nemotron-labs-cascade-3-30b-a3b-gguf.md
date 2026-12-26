# superbolt-labs/Nemotron-Labs-Cascade-3-30B-A3B-GGUF

## Resumen de la model card

La model card de `superbolt-labs/Nemotron-Labs-Cascade-3-30B-A3B-GGUF` describe una colección de cuantizaciones GGUF de la arquitectura híbrida Mamba-2 + MoE `Cascade-3-30B-A3B`, con `31,6B` parámetros totales y `3,5B` activos, `52` capas, `128` expertos enrutados (`6` activos + `1` experto compartido), `6` capas de atención GQA completa con solo `2` cabezas KV y `1M` de contexto nativo.

La card advierte de un problema técnico muy concreto: al no ser divisibles `hidden_size = 2688` y `moe_intermediate_size = 1856` por `QK_K = 256`, las cuantizaciones estándar K-quant e IQ caen silenciosamente a formatos de bloque 32, perdiendo el formato esperado y gonflando el tamaño. La colección propone una escalera nativa de bloques 32/64 (`Q8_0`, `Q5_1`, `Q5_0`, `Q4_1`, `IQ4_NL`, `MXFP4` y `Q2_0` en grupo 64) con ocho niveles pareto de `11,6 GiB` a `32,8 GiB`, protección completa del núcleo sensible (capas de atención, proyecciones Mamba-2, expertos compartidos y salida en `Q8_0`; routers y estados Mamba en `F32`) y decodificación especulativa sin VRAM adicional mediante `--spec-type ngram-cache`, validada en RTX 5090 (SM120) y DGX Spark GB10 (SM121a).

También incluye mediciones de KLD a 5 dominios frente a referencia BF16 (`58,84 GiB`) y una matriz de rendimiento en dos equipos: por ejemplo, `SB-Q8_0` (`31,28 GiB`) con KLD medio `0.02357` y Top-1 `94,62%`; `SB-Q5_1` (`22,73 GiB`) con KLD `0.02652` y `315,5` tokens/s de prefilling base en RTX 5090; y `SB-MXFP4` (`16,75 GiB`) con KLD `0.11153` y `349,9` tokens/s base/spec en RTX 5090.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + MoE (atención GQA completa en 6 capas, 52 capas totales) |
| Parámetros totales | 31.577.940.288 (~31,6B) |
| Parámetros activos | 3,5B (MoE: 128 expertos enrutados, 6 activos + 1 experto compartido) |
| Longitud de contexto | 1M nativo; en la práctica, la card indica capacidad de 128K–256K+ con 1–2 GiB de VRAM libre usando KV en Q8_0 (~6 KiB/token) |
| Tipos de cuantización | GGUF: Q8_0, Q5_1, Q5_0, Q4_1, IQ4_NL, MXFP4, Q2_0 (grupo 64); formatos nativos de bloque 32/64, evitando QK_K=256 |
| Idiomas soportados | No disponible |
| Licencia | NVIDIA Open Model License (license: other) |
| Formato de pesos | GGUF (librería llama.cpp) |
| Capas de atención completa | 6 (capas 5, 12, 19, 26, 33, 42), 2 cabezas KV |
| Tamaño de repo | 37,0 GB (conjunto completo de archivos) |
| Modelo base | `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` |
| Decodificación especulativa | Integrada sin VRAM extra: `--spec-type ngram-cache` (verificada también `ngram-mod`, `ngram-map-k`) |
| Librería / pipeline | llama.cpp / text-generation |

## Arquitectura y entrenamiento

La arquitectura es una combinación híbrida Mamba-2 + MoE con `52` capas, de las cuales solo `6` son capas de atención GQA completa (con `2` cabezas KV) y el resto emplea proyecciones de estado Mamba-2 (`ssm_in`/`ssm_out`, presentes en `23` capas según la card). El bloque MoE contiene `128` expertos enrutados con `6` activos por token más `1` experto compartido, lo que explica el reparto `31,6B` totales / `3,5B` activos. Las dimensiones internas son `hidden_size = 2688` y `moe_intermediate_size = 1856`, ambas divisibles por `32` y `64` pero no por `QK_K = 256`.

La colección GGUF de SuperBolt Labs aplica una política de cuantización diferenciada: manteniene en `Q8_0` la totalidad de las `6` capas de atención completa, las `23` proyecciones Mamba-2 `ssm_in`/`ssm_out`, los `23` expertos compartidos (`ffn_*_shexp`) y la proyección de salida (en torno al `7%` de los parámetros, coste aproximado de `2,3 GiB`), mientras que routers y estados Mamba se almacenan en `F32`. El `93%` restante de los parámetros (expertos enrutados, `29,4B`) es el que se cuantiza. Con esta estrategia se publican `8` niveles pareto distintos, desde `11,6 GiB` hasta `32,8 GiB`, verificados con métricas de KLD a 5 dominios (`agentic_coding`, `math_reasoning`, `tool_use`, `deep_long_context`, `broad_chat`) frente a una referencia BF16 de `58,84 GiB`. No se detalla en la card el proceso de entrenamiento del modelo base (`nvidia/Nemotron-Labs-Cascade-3-30B-A3B`), como número de tokens, composición del dataset o si se usó RLHF/DPO; esos datos no están disponibles aquí.

## Capacidades

- Generación de texto conversacional y de propósito general (`pipeline_tag: text-generation`, `conversational`).
- Razonamiento matemático y de dominio (`math_reasoning`) evaluado en el conjunto de dominios de la card.
- Agentes y codificación agentica (`agentic_coding`), con énfasis en flujos multi-paso.
- Uso de herramientas y llamadas a función (`tool_use`), cubierto por la evaluación de 5 dominios.
- Contexto largo real: `1M` nativo y `128K–256K+` práctico gracias a solo `2` cabezas KV y KV en `Q8_0` (~6 KiB/token).
- Decodificación especulativa integrada sin VRAM adicional mediante `--spec-type ngram-cache`; también soporta `ngram-mod` y `ngram-map-k`.
- Compatibilidad con `llama.cpp`, y por tanto con ecosistemas como Ollama y servidores compatibles con GGUF.
- Idiomas: no disponible.
- No se indican capacidades de visión, audio ni modo de "thinking" en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno extensas porque el KV por token ronda los `6 KiB` en `Q8_0`, lo que permite ventanas de `128K–256K` tokens con solo `1–2 GiB` de VRAM libre; el formato GGUF se sirve directamente desde `llama.cpp`.
- Agentes de programación en local: las evaluaciones de `agentic_coding` y `tool_use` de la card indican que el modelo está pensado para flujos de edición y ejecución en multi-paso; con `SB-Q5_0` (`21,09 GiB`) o `SB-IQ4_NL` (`17,6 GiB`) cabe en GPUs de `24 GB` y se acelera con `ngram-cache`.
- Asistente de matemáticas y razonamiento: el dominio `math_reasoning` forma parte de la evaluación de KLD, y el nivel `SB-Q8_0` (`KLD` medio `0.02357`, Top-1 `94,62%`) se aproxima mucho al comportamiento BF16, adecuado para tareas de razonamiento exigente en un servidor con `GB10` o GPU de más de `32 GB`.
- Procesado de documentos largos y código de repositorio: con `1M` de contexto nativo y la evaluación `deep_long_context` de la card, se puede ingerir un repositorio o expediente extenso en una sola pasada sin troceado agresivo.
- Despliegue en estación de trabajo con una RTX 5090: `SB-Q5_1` (`22,73 GiB`) reporta `315,5` tokens/s de `pp2048` en base y `16.654` de prefill; sirve para prototipado de agentes locales con latencia baja y sin depender de la nube.
- Servicio en DGX Spark GB10: para esta plataforma la card mide `75,8` tokens/s con `SB-Q8_0` y `81,6` con `SB-Q4_1`, con cabecera de KV de `95,5–107,5 GB`, útil para entornos de borde o pruebas de integración.
- Evaluación comparativa de cuantizaciones: la colección de `8` archivos con KLD y Top-1 medidos a 5 dominios sirve para elegir el nivel pareto adecuado en función de la VRAM disponible (`12`, `16`, `24` o `32 GB`).
- Decodificación especulativa sin coste de memoria: el modo `--spec-type ngram-cache` está verificado en SM120 y SM121a y no requiere descargas adicionales, útil en entornos sin margen de VRAM.

## Benchmarks y rendimiento

La card pública una tabla de KLD a 5 dominios frente a la referencia `Nemotron-Labs-Cascade-3-30B-A3B-BF16.gguf` (`58,84 GiB`), junto con la mejor velocidad `pp2048` medida en RTX 5090 y DGX Spark GB10 (base / especulativa).

| Archivo GGUF | Tamaño | KLD medio | Top-1% | RTX 5090 (base / spec, pp2048) | DGX Spark GB10 (base / spec, pp2048) | Cabeza de KV libre |
|---|---:|---:|---:|---:|---:|---|
| `SB-Q8_0` | `31,28 GiB` | `0.02357` | `94,62%` | `>32 GiB` (GB10 / Dual 24G) | `57,8 / 75,8` (`2.814` pp) | `GB10: 95,5 G` |
| `SB-Q5_1` | `22,73 GiB` | `0.02652` | `94,22%` | `315,5 / 140,4` (`16.654` pp) | `66,7 / 61,2` (`3.142` pp) | `32G: 8,1 G / GB10: 104,1 G` |
| `SB-Q5_0` | `21,09 GiB` | `0.02769` | `94,19%` | `324,4 / 102,5` (`17.409` pp) | `67,4 / 71,3` (`3.165` pp) | `24G: 1,7 G / 32G: 9,7 G / GB10: 105,7 G` |
| `SB-Q4_1` | `19,31 GiB` | `0.03569` | `93,51%` | `331,5 / 163,9` (`17.513` pp) | `70,5 / 81,6` (`3.366` pp) | `24G: 3,5 G / 32G: 11,5 G / GB10: 107,5 G` |
| `SB-IQ4_NL` | `17,60 GiB` | `0.03601` | `93,62%` | `325,2 / 147,1` (`18.138` pp) | `73,3 / 64,4` (`3.440` pp) | `24G: 5,2 G / 32G: 13,2 G / GB10: 109,2 G` |
| `SB-MXFP4` | `16,75 GiB` | `0.11153` | `88,67%` | `327,6 / 349,9` (`17.738` pp) | no disponible en el fragmento | no disponible en el fragmento |

No se han publicado en la información proporcionada resultados de MMLU, HumanEval, GSM8K ni otros benchmarks académicos. Solo están disponibles las métricas de KLD/Top-1 por dominio y las cifras de velocidad del entorno especificado.

## Requisitos de hardware

- VRAM estimada según GGUF: desde `11,6 GiB` (nivel mínimo pareto de la colección, apto para GPU de `12 GB`) hasta `32,8 GiB` (nivel máximo). Los niveles detallados en la tabla van de `16,75 GiB` (`MXFP4`) a `31,28 GiB` (`Q8_0`).
- Cabe en GPU de consumo: `SB-MXFP4` (`16,75 GiB`) y `SB-IQ4_NL` (`17,60 GiB`) caben en una RTX 4090/5090 de `24 GB`; un nivel de entrada de `11,6 GiB` cabe en GPU de `12 GB`. Los niveles de `19–22 GiB` dejan poco margen en `24 GB` (por ejemplo `1,7 G` para `SB-Q5_0`), pero caben en `32 GB` (RTX 5090).
- GPU recomendadas: RTX 5090 (SM120, con kernels MMA de Blackwell para `MXFP4`), DGX Spark GB10 (SM121a), y cualquier GPU de `24–32 GB` para niveles `Q4_1`/`IQ4_NL`/`Q5_*`. Para `Q8_0` se requiere equipamiento de más de `32 GiB` (Dual 24G o GB10).
- Opciones de despliegue: `llama.cpp` nativo (formato GGUF y decodificación especulativa nativa), con compatibilidad implícita con Ollama y servidores de la familia llama.cpp. Los `endpoints_compatible` figuran como tag.
- Latencia y throughput: prefill `pp2048` de `16.654` (base) y `17.513` (`Q4_1` base) en RTX 5090; `2.814`–`3.440` pp en GB10. En generación, `SB-Q4_1` alcanza `331,5` tokens/s base y `163,9` especulativo en RTX 5090; `SB-MXFP4` sube a `349,9` en modo especulativo.
- Presupuesto de KV: con `2` cabezas KV y KV en `Q8_0`, se estima `~6 KiB/token`, lo que permite `128K–256K+` de contexto con `1–2 GiB` de VRAM libre. La columna "KV Headroom" muestra `95,5–109,2 GB` en GB10 y de `1,7` a `13,2 GB` en GPUs de `24–32 GB`.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la información proporcionada, más allá de la referencia BF16 del propio base (`nvidia/Nemotron-Labs-Cascade-3-30B-A3B`, `58,84 GiB`). La tabla siguiente resume la comparación directa con esa referencia y entre niveles de cuantización.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad / formato |
|---|---|---|---|---|
| `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` (BF16) | 31,6B totales / 3,5B activos | 1M | NVIDIA Open Model License | Hugging Face (referencia de cuantización) |
| `superbolt-labs/Nemotron-Labs-Cascade-3-30B-A3B-GGUF` (`SB-Q8_0`) | 31,6B totales / 3,5B activos | 1M | NVIDIA Open Model License | GGUF, `31,28 GiB` |
| `superbolt-labs/Nemotron-Labs-Cascade-3-30B-A3B-GGUF` (`SB-Q5_1`) | 31,6B totales / 3,5B activos | 1M | NVIDIA Open Model License | GGUF, `22,73 GiB` |
| `superbolt-labs/Nemotron-Labs-Cascade-3-30B-A3B-GGUF` (`SB-MXFP4`) | 31,6B totales / 3,5B activos | 1M | NVIDIA Open Model License | GGUF, `16,75 GiB` |

Comparación frente a modelos de la misma categoría (otros híbridos Mamba + MoE o modelos MoE de ~30B): no disponible.

## Limitaciones y advertencias

- Licencia `nvidia-open-model-license` (etiqueta `license: other`): es una licencia corporativa con términos propios; conviene revisar condiciones de uso comercial, redistribución y atribución antes de producción.
- Idiomas soportados no disponibles: no hay datos para asegurar calidad multilingüe fuera del inglés.
- Las cuantizaciones estándar K-quant (`Q6_K`, `Q5_K`, `Q4_K`, `Q3_K`, `Q2_K`) e `IQ4_XS`/`IQ3_XXS`/`IQ2_XXS`/`IQ1_M` sobre este modelo caen silenciosamente a formatos de bloque 32 en `llama-quantize`; conviene usar los archivos nativos `SB-*` si se necesita el tamaño y la calidad verificados.
- Los niveles agresivos (`SB-MXFP4`) tienen KLD medio `0.11153` y Top-1 `88,67%`, muy por detrás de `Q8_0` (`0.02357` / `94,62%`), por lo que degradan tareas de razonamiento y de contexto largo; no son recomendables para uso intensivo en matemáticas o agentes complejos.
- El modelo base no incluye datos públicos aquí sobre sesgos, dataset de entrenamiento ni alineamiento (RLHF/DPO), así que el riesgo de alucinación y sesgos no se puede evaluar con cifras.
- La decodificación especulativa `ngram-cache` acelera por coincidencia de n-gramas; en tareas con vocabulario muy variado (código novedoso, generación creativa) el multiplicador puede ser mucho menor que el reportado para `pp2048`.
- La latencia y el throughput reportados se limitan a RTX 5090 y DGX Spark GB10; en otras GPUs o con cuantizaciones más grandes se obtendrán valores distintos.
- El repositorio ocupa `37,0 GB` por ser una colección de varios niveles GGUF; descargar solo el archivo deseado, no el conjunto completo, si el ancho de banda o el espacio son limitados.
- No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; la elección de nivel de cuantización se apoya solo en KLD y velocidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/superbolt-labs/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Colección de la familia: https://huggingface.co/collections/superbolt-labs/nemotron-labs-cascade-3-30b-a3b-6b2b42cb90caf9958fe5e44d
- Recetas de despliegue: https://github.com/superbolt-labs/recipes
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/

# rkcth/Qwen4-35B-A3B-Radiance-IQ4R-v4

## Resumen

Qwen4-35B-A3B-Radiance-IQ4R-v4 es una cuantización de 4 bits del modelo Qwen4-35B-A3B (Qwen/Qwen4-35B-A3B), un transformer híbrido MoE de 35.000 millones de parámetros totales y 3.000 millones activos, con arquitectura de 40 capas que combina Gated DeltaNet y QSA, 256 expertos enrutados con top-8, HyperConn con `hc_count=4`, tabla PLE de n-gramas y torre de visión en BF16. El modelo original soporta un contexto nativo de 1M tokens. La cuantización la publica el usuario rkcth mediante el formato propietario `.rad` y el runtime Radiance (v2.5.0+), orientado específicamente a GPUs AMD RDNA4.

La relevancia de esta ficha radica en que reduce el peso en GPU a unos 21,1-21,5 GiB, permitiendo ejecutar un MoE de 35B con contexto de hasta 900K tokens en una única GPU de 32 GB (AMD Radeon AI PRO R9700), o con 10,56 GiB por tarjeta en configuración `tp: 2` con 1,05M tokens de KV cache. Incluye decodificación especulativa mediante DFlash2 (bloque de borrador con `block_size=8`) o el MTP nativo de Qwen4, y publica métricas de calidad de cuantización (KL frente a BF16) y benchmarks de inferencia medidos en silicio RDNA4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas, Gated DeltaNet + QSA (3:1), 256 expertos enrutados top-8, HyperConn (`hc_count=4`), tabla PLE de n-gramas, torre de visión BF16 |
| Parametros totales | 35B (según nombre del modelo base; no se detalla desglose exacto) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | 1M tokens nativo (configurado a 131.072 en el ejemplo de `radiance.yaml`; KV cache soporta 900K en 1×32 GB y 1,05M en 2×32 GB) |
| Tipos de cuantizacion | IQR-V4 4-bit MAD trellis (`codes=u4 tcq=16 tcq_code=mad transform=fwht128`) en expertos enrutados; W8A8 INT8 rotado en lineales del tronco; BF16 en HyperConn mixers, proyecciones PLE key/value y torre de visión; E4M3 con escala exacta `5.126953125e-3` en tabla PLE |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Contenedor nativo `.rad` (Radiance v2.5.0+); dos variantes: `qwen4-35b-a3b-iq4r-v4-df2.rad` (con DFlash2) y `qwen4-35b-a3b-iq4r-v4.rad` (con MTP nativo) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer híbrido MoE de 40 capas que alterna capas de Gated DeltaNet y QSA en proporción 3:1, con 256 expertos enrutados y activación top-8, lo que da 3B parámetros activos sobre 35B totales. Incorpora HyperConn con `hc_count=4`, una tabla PLE de n-gramas (19,07 GiB en esta cuantización, mapeada en RAM de host por defecto) y una torre de visión en BF16. El contexto nativo es de 1M tokens.

La cuantización Radiance IQ4R-v4 se aplica directamente desde el checkpoint BF16 usando trellis MAD de 4 bits con transformada FWHT de 128 puntos en los expertos enrutados y W8A8 INT8 rotado en las lineales del tronco, preservando BF16 en componentes sensibles (mixers HyperConn `hc_down`/`hc_up`, proyecciones `ple_key`/`ple_value` y torre de visión). Se ofrecen dos contenedores: uno con el bloque DFlash2 de RadixArk (`block_size=8`, `max_spec=7`) y otro con el MTP nativo de Qwen4 (cabeza borrador `u2`). No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre fases de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto con razonamiento multi-paso y modo de pensamiento (etiquetas think, según se infiere del modelo base Qwen4; no detallado explícitamente en la model card).
- Generación de código y matemáticas: evaluado en BigCodeBench-Hard, LiveCodeBench v6 y AIME 2024+2025.
- Tool calling / function calling: evaluado en BFCL con 400 tareas (90,25%).
- Capacidades de agente y razonamiento multi-paso con contexto largo (recall 30/30 en NIAH a 256K).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión: el modelo base incluye torre de visión BF16 preservada en la cuantización, aunque no se detallan benchmarks multimodales.
- Decodificación especulativa: DFlash2 (hasta 7 tokens especulativos) o MTP nativo (2 tokens con `draft-suffix`).
- Contexto largo nativo de 1M tokens con KV cache `i8`.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 900K tokens en una sola GPU de 32 GB, lo que permite mantener historiales extensos y documentación de producto en contexto sin truncar.
- Generación de código en producción: soporta tool calling (BFCL 90,25%) y puede integrarse en pipelines de CI/CD para revisión, generación y refactorización de código con 50,29% en LiveCodeBench v6.
- Agentes autónomos con razonamiento multi-paso: la combinación de tool calling, contexto largo y decodificación especulativa (hasta 1.040 tok/s agregados en `tp: 2`) lo hace adecuado para bucles de agente con múltiples llamadas a herramientas.
- Análisis de documentos extensos: con 1M tokens de contexto y 100% de recall en NIAH a 256K, es apto para resumen y QA sobre contratos, informes o bases de código completas.
- Asistente de matemáticas y razonamiento: 80% en AIME 2024+2025 lo sitúa como opción para tutoría y resolución de problemas con traza de razonamiento.
- Despliegue en infraestructura AMD RDNA4: el runtime Radiance y los contenedores `.rad` están optimizados para Radeon AI PRO R9700, permitiendo servir el modelo en hardware AMD con `tp: 1` o `tp: 2`.
- Procesamiento de datos estructurados y SQL: la cuantización mantiene KL bajo en dominios de SQL, JSON de tool calling y tablas estructuradas (Top-1 97,47% en tool-calling JSON).
- Aplicaciones multimodales: la torre de visión BF16 preservada permite tareas de comprensión de imagen, aunque sin benchmarks publicados en la información disponible.

## Benchmarks y rendimiento

Calidad de cuantización (KL frente a BF16 sin cuantizar, 77 documentos / 64.761 posiciones):

| Quant | GPU Weights | Mean KL | Median KL | p99 KL | Top-1 Agreement | PPL vs BF16 |
|---|---:|---:|---:|---:|---:|---:|
| IQ8R | ~36,2-36,6 GiB | 0,01554 | 0,00150 | 0,1906 | 95,38% | 2,9958 / 2,9936 (+0,07%) |
| IQ4R-v4 (este repo) | ~21,1-21,5 GiB | 0,02611 | 0,00266 | 0,3239 | 94,03% | 3,0051 / 2,9936 (+0,38%) |
| IQ3R-v4 | ~17,5 GiB | 0,04924 | 0,00529 | 0,6126 | 92,41% | 3,0246 / 2,9936 (+1,03%) |

Benchmarks de calidad (suite de 4 benchmarks + NIAH 256K):

| Benchmark | Resultado |
|---|---|
| 256K NIAH | 30/30 (100,0%) |
| BFCL (tool calling, 400 tareas) | 90,25% |
| AIME 2024+2025 (60 problemas) | 80,00% |
| BigCodeBench-Hard (148 tareas) | 29,05% |
| LiveCodeBench v6 (175 tareas) | 50,29% |

Rendimiento en AMD Radeon AI PRO R9700 (`gfx1201`, KV `i8`, DFlash2 con 3 tokens especulativos):

| Configuración | GPU Weights | KV Capacity | c=1 Decode | c=2 Decode | c=4 Aggregate | c=8 Aggregate |
|---|---:|---:|---:|---:|---:|---:|
| 1× 32 GB R9700 (`tp: 1`) | ~21,1 GiB | 900K tokens | 228,4 tok/s | 365,1 tok/s | — | — |
| 2× 32 GB R9700 (`tp: 2`) | 10,56 GiB/card | 1,05M tokens | 348,1 tok/s | — | 791,9 tok/s | 1.040,2 tok/s |

Desglose por dominio (IQ4R-v4 vs BF16): Python code Mean KL 0,00682 / Top-1 97,54%; Tool-calling JSON Mean KL 0,01181 / Top-1 97,47%; Long-context QSA (>2K) Mean KL 0,02372 / Top-1 92,24%; AIME Math Mean KL 0,05802 / Top-1 93,23%.

## Requisitos de hardware

- VRAM estimada: ~21,1-21,5 GiB de pesos en GPU para `tp: 1`; 10,56 GiB por tarjeta en `tp: 2`. La tabla PLE de n-gramas (19,07 GiB) se mapea en RAM de host por defecto para liberar VRAM.
- GPU recomendadas: AMD Radeon AI PRO R9700 (32 GB, `gfx1201`) verificada en silicio; el runtime Radiance está orientado a RDNA4. No se mencionan GPUs NVIDIA en la información disponible.
- Cabe en consumer GPU: no se indica compatibilidad con GPUs de consumo; el objetivo declarado es una GPU de 32 GB (R9700) o dos de 32 GB.
- Opciones de despliegue: Radiance v2.5.0+ (servidor propio con `radiance.yaml`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.rad` es propietario.
- Latencia y throughput: 228,4 tok/s (c=1) y 365,1 tok/s (c=2) en 1× R9700; 348,1 tok/s (c=1), 791,9 tok/s (c=4) y 1.040,2 tok/s (c=8) en 2× R9700 con DFlash2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (Mean KL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Radiance-IQ4R-v4 | 35B totales / 3B activos | 1M nativo (900K KV en 32 GB) | 0,02611 | apache-2.0 | Contenedor `.rad`, Radiance v2.5.0+ |
| Qwen4-35B-A3B-Radiance-IQ8R | 35B / 3B | 1M nativo | 0,01554 | apache-2.0 | Contenedor `.rad`, ~36,2-36,6 GiB GPU |
| Qwen4-35B-A3B-Radiance-IQ3R-v4 | 35B / 3B | 1M nativo | 0,04924 | apache-2.0 | Contenedor `.rad`, ~17,5 GiB GPU |
| Qwen/Qwen4-35B-A3B (BF16) | 35B / 3B | 1M nativo | referencia | apache-2.0 | Hugging Face, pesos BF16 |

La comparativa se limita a variantes de cuantización del mismo modelo base, ya que no se proporcionan datos de modelos de otros fabricantes en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la model card; los benchmarks de tool calling y código muestran tasas de acierto parciales (29,05% en BigCodeBench-Hard, 50,29% en LiveCodeBench v6), lo que implica errores en tareas complejas.
- Limitaciones de contexto o idioma: el contexto nativo es de 1M, pero el ejemplo de configuración limita `max-model-len` a 131.072; los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el formato `.rad` requiere el runtime Radiance, cuya licencia no se detalla en la información disponible.
- Caveats para producción: el modelo depende exclusivamente de Radiance v2.5.0+ y de GPUs AMD RDNA4 verificadas; no hay soporte documentado para ecosistemas estándar (vLLM, llama.cpp). La tabla PLE de n-gramas consume 19,07 GiB de RAM de host. La cuantización IQ4R-v4 introduce un incremento de perplejidad del +0,38% frente a BF16 y un Mean KL de 0,02611, con mayor degradación en matemáticas (KL 0,05802). El repositorio tiene 0 descargas y 3 likes en el momento de la ficha, lo que indica adopción muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-IQ4R-v4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- DFlash2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance (tag `v2.5.0`)
- Variante IQ8R: https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-IQ8R
- Variante IQ3R-v4: https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-IQ3R-v4

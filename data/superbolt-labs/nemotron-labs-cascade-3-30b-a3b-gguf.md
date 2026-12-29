# superbolt-labs/Nemotron-Labs-Cascade-3-30B-A3B-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B es un modelo de lenguaje de arquitectura híbrida Mamba-2 + MoE desarrollado por NVIDIA Labs, con 31,6 mil millones de parámetros totales y 3,5 mil millones activos por token. Combina 52 capas, de las cuales 23 son bloques Mamba-2 y solo 6 son capas de atención completa con GQA (2 cabezas KV), lo que reduce drásticamente el coste de la caché KV y permite un contexto nativo de 1 millón de tokens.

La versión publicada por superbolt-labs es una cuantización GGUF diseñada específicamente para llama.cpp. El punto clave es que las dimensiones internas del modelo (hidden_size 2688 y moe_intermediate_size 1856) no son divisibles por QK_K = 256, por lo que las cuantizaciones K-quant estándar caen silenciosamente en formatos de bloque 32 y pierden calidad o tamaño. SuperBolt resuelve esto con una escalera nativa de formatos de bloque 32/64 (Q8_0, Q5_1, Q5_0, Q4_1, IQ4_NL, MXFP4 y Q2_0 de grupo 64), ofreciendo ocho niveles distintos desde 11,6 GiB (cabe en GPU de 12 GB) hasta 32,8 GiB.

Es relevante ahora porque permite ejecutar un modelo MoE de 30B con contexto de 1M en hardware de consumo, con protección selectiva de las capas críticas (atención, proyecciones Mamba, expertos compartidos y output en Q8_0) y decodificación especulativa sin VRAM adicional mediante `--spec-type ngram-cache`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 + MoE (52 capas, 23 bloques Mamba-2, 6 capas de atención completa GQA con 2 cabezas KV) |
| Parametros totales | 31.577.940.288 (31,6B) |
| Parametros activos | 3,5B (128 expertos enrutados, 6 activos + 1 compartido) |
| Longitud de contexto | 1.048.576 tokens (1M nativo) |
| Tipos de cuantizacion | Q8_0, Q5_1, Q5_0, Q4_1, IQ4_NL, MXFP4, Q2_0 (grupo 64) |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (other) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura híbrida de tipo Nemotron-H que intercala 23 bloques Mamba-2 (con proyecciones `ssm_in`/`ssm_out`) con 6 capas de atención completa GQA de solo 2 cabezas KV. La capa MoE usa 128 expertos enrutados con 6 activos por token más 1 experto compartido. Las dimensiones internas son `hidden_size = 2688` (42 × 64) y `moe_intermediate_size = 1856` (29 × 64), divisibles por 32 y 64 pero no por 256.

La cuantización SuperBolt aplica protección selectiva: todas las capas de atención completa (5, 12, 19, 26, 33, 42), las 23 proyecciones Mamba-2, los 23 expertos compartidos y la capa `output` se mantienen en Q8_0, mientras que los routers y estados Mamba se guardan en F32. Todo ello supone solo un 7 % de los parámetros (~2,3 GiB) y preserva la calidad de razonamiento y la estabilidad en contexto largo. Los expertos enrutados (93 % de los parámetros) se cuantizan con formatos nativos de bloque 32/64 para evitar el fallback silencioso de llama-quantize.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento y matemáticas (evaluado en dominios `math_reasoning` y `broad_chat`).
- Generación y edición de código en contexto agéntico (`agentic_coding`).
- Uso de herramientas y function calling (`tool_use`).
- Razonamiento multi-paso y flujos de agente.
- Contexto largo extremo (1M tokens nativos, útil para `deep_long_context`).
- Decodificación especulativa integrada sin coste extra de VRAM (`ngram-cache`, verificado frente a `none`, `ngram-mod` y `ngram-map-k`).
- Soporte de kernels MXFP4 con MMA hardware en Blackwell.

## Casos de uso

- Atención al cliente automatizada: conversaciones multi-turno con contexto de hasta 1M tokens permiten arrastrar historial completo y documentación sin truncar, gracias a la caché KV reducida (3,19 KiB/token en Q8_0 KV).
- Generación de código en producción: el soporte de tool calling y su rendimiento en `agentic_coding` lo hacen apto para integrarse en pipelines de CI/CD o asistentes de repositorio.
- Análisis de documentos extensos: con 1M de contexto nativo y tier Q5_0 en una GPU de 24 GB (más de 450K tokens Q8 en KV), sirve para resumir o interrogar corpus grandes.
- Agentes autónomos multi-paso: la combinación de tool calling y decodificación especulativa `ngram-cache` reduce latencia en bucles de herramientas repetitivas.
- Despliegue en estación de trabajo con GPU consumer: el tier de ~11,6 GiB cabe en una GPU de 12 GB, permitiendo prototipado local del modelo de 30B MoE.
- Servicio en nodo DGX Spark GB10: el tier Q8_0 ofrece 75,8 tokens/s con decodificación especulativa, adecuado para servicios internos de alta concurrencia con contexto largo.
- Evaluación comparativa de modelos: los scripts de reproducción en `superbolt-labs/evals` permiten reproducir trayectorias agénticas y análisis de timeouts.

## Benchmarks y rendimiento

La información proporcionada incluye una matriz de calidad KLD en 5 dominios y velocidad en dos plataformas, pero no resultados estándar tipo MMLU, HumanEval o GSM8K. Se muestran los datos disponibles:

| GGUF | Tamaño | Mean KLD | Top-1% | RTX 5090 (tok/s base / spec · pp2048) | DGX Spark GB10 (tok/s base / spec · pp2048) | KV Q8_0 disponible en 24G / 32G |
|---|---:|---:|---:|---|---|---|
| SB-Q8_0 | 31,28 GiB | 0,02357 | 94,62 % | >32 GiB (no ejecutable en RTX 5090) | 57,8 / 75,8 · 2.814 pp | 48G: 15,2G (5,01M tok) |
| SB-Q5_1 | 22,73 GiB | 0,02652 | 94,22 % | 315,5 / 140,4 · 16.654 pp | 66,7 / 61,2 · 3.142 pp | — / 7,8G (2,56M tok) |
| SB-Q5_0 | 21,09 GiB | 0,02769 | 94,19 % | 324,4 / 102,5 · 17.409 pp | 67,4 / 71,3 · 3.165 pp | 1,4G (452K) / 9,4G (3,... tok) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: desde 11,6 GiB (tier mínimo, cabe en GPU de 12 GB) hasta 32,8 GiB (tier máximo Q8_0 de 31,28 GiB). El tier Q5_1 ocupa 22,73 GiB y cabe en GPU de 24 GB con margen para caché KV.
- GPU recomendadas: RTX 5090 (SM120) para tiers Q5_1/Q5_0 con alto rendimiento (315–324 tok/s en base con pp2048); DGX Spark GB10 (SM121a) para el tier Q8_0 (hasta 75,8 tok/s con especulación); GPU de 12 GB para el tier mínimo.
- Cabe en GPU consumer: sí, en RTX 4090/5090 para tiers Q5_1 y Q5_0; en GPU de 12 GB solo el tier mínimo.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), con decodificación especulativa `--spec-type ngram-cache` sin VRAM adicional. No se han aportado datos sobre vLLM, Ollama o TGI para esta cuantización.
- Latencia y throughput: según la tabla anterior; en RTX 5090 el modo spec puede ser más lento que base para Q5_0/Q5_1 (102,5 vs 324,4 tok/s), mientras que en GB10 ayuda en Q8_0 (75,8 vs 57,8 tok/s). La elección de modo depende de la plataforma.

## Comparativa con modelos similares

No se han proporcionado datos de benchmark frente a modelos comparables de mismo tamaño. Las alternativas directas de la familia serían el modelo base BF16 (`Nemotron-Labs-Cascade-3-30B-A3B-BF16.gguf`, 58,84 GiB, KLD de referencia) y otros GGUFs de la misma colección SuperBolt.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cascade-3-30B-A3B SB-Q8_0 (esta versión) | 31,6B total / 3,5B activos | 1M | KLD 0,02357 · 75,8 tok/s en GB10 | nvidia-open-model-license | GGUF en HF |
| Cascade-3-30B-A3B BF16 | 31,6B / 3,5B | 1M | Referencia (58,84 GiB) | nvidia-open-model-license | GGUF BF16 en HF |
| Cascade-3-30B-A3B SB-Q5_0 | 31,6B / 3,5B | 1M | KLD 0,02769 · 324,4 tok/s en RTX 5090 | nvidia-open-model-license | GGUF en HF |

No se dispone de comparativas con otros modelos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones K-quant estándar (Q6_K, Q5_K, Q4_K, IQ4_XS y menores) no son compatibles de forma fiable con este modelo: llama-quantize cae silenciosamente en formatos de bloque 32 o en IQ4_NL, por lo que hay que usar los GGUFs SuperBolt nativos o aceptar degradación.
- La licencia `nvidia-open-model-license` no es una licencia open source estándar; revisar sus términos antes de uso comercial o redistribución.
- No hay información sobre idiomas soportados; el rendimiento multilingüe no está verificado.
- Es un modelo cuantizado: la calidad (KLD ~0,0236–0,0277) diverge del BF16, con mayor riesgo de alucinación en contextos largos o tareas sensibles.
- La decodificación especulativa no siempre mejora el rendimiento: en RTX 5090 los tiers Q5_0/Q5_1 son más lentos con spec activado (102–140 tok/s frente a 315–324 tok/s base).
- El tier Q8_0 no cabe en RTX 5090 y requiere GB10 o configuración dual de 24 GB.
- No hay datos sobre composición del dataset de entrenamiento ni sobre sesgos conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/superbolt-labs/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Evaluaciones y scripts de reproducción: https://github.com/superbolt-labs/evals
- Recetas y launchers: https://github.com/superbolt-labs/recipes
- Colección SuperBolt Labs: https://huggingface.co/superbolt-labs

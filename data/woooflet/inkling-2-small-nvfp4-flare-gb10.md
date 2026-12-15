# woooflet/Inkling-2-Small-NVFP4-FLARE-GB10

## Resumen

Inkling-2-Small-NVFP4-FLARE-GB10 es un paquete de inferencia listo para servir del modelo Inkling 2 Small de Thinking Machines, publicado por el usuario comunitario woooflet. Se trata de un empaquetado TP4 (tensor parallel de 4 vías) optimizado para Hyperflare (Ignition) sobre cuatro nodos NVIDIA DGX Spark (GB10, SM121) conectados en anillo RoCEv2 de 200 Gb/s sin switch. El modelo base es un MoE de 594B parámetros totales con aproximadamente 17B activos, acompañado de un drafter DSpark de 5 capas y un encoder de visión de 23 capas.

El paquete incorpora optimizaciones específicas para GB10: cuantización NVFP4 en los pesos, prefill W4A16 para secuencias cortas, atención MXFP8 online y muestreo paralelo de vocabulario. Con una longitud de contexto de 1.048.576 tokens y un pool de KV cache de entre 4.763.648 y 4.788.224 tokens, está diseñado para despliegues multimodales (image-text-to-text) de largo contexto en clústeres pequeños.

Es relevante porque demuestra que un modelo MoE de casi 600B parámetros puede servirse en cuatro nodos de escritorio con 78,83 GiB de VRAM fija por rank, alcanzando 48,7-51,4 tok/s en decodificación C1 y 65,3-69,6 tok/s en C2, gracias a optimizaciones de kernel y runtime publicadas junto con el paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con drafter DSpark (5 capas) y encoder de visión (23 capas) |
| Parametros totales | 594B |
| Parametros activos | ~17B |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 (pesos), MXFP8 (atención online), W4A16 (prefill <=2048), W4A4 (prefill 3072-8192) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | FLARE (Hyperflare Ignition), rama `gb10` del repo |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 594B parámetros totales y ~17B activos, complementado con un drafter DSpark de 5 capas para decodificación especulativa y un encoder de visión de 23 capas que habilita la modalidad image-text-to-text. El paquete emplea tensor parallel de 4 vías sobre cuatro nodos GB10 con comunicación por anillo RoCEv2 a 200 Gb/s.

Las optimizaciones técnicas documentadas incluyen: kernel `MMA_PACKED` W4A16 con escalas CSF online y `A4PackedPrefillGemm(situ)` que triplica la ocupación SM del decode MoE (de 8,4-8,8% a 23,6-24,5%) y eleva el ancho de banda efectivo de LPDDR5X de 202,0 a 233,1 GB/s (85,4% del pico de 273 GB/s); prefill calibrado `PREFILL_A16_MAX_TOKENS = 2048` que reduce la divergencia KL de Tinker un 14,0%; atención MXFP8 online y proyecciones DSpark que recortan la atención QKV+O un 45,2% y el head LM un 48,8%; router BF16 con acumulación FP32 y prefill row-sharded que reduce el span GPU+RoCE de un chunk M=7.168 en un factor exacto de 2,001× (de 3.537,0 a 1.767,3 ms); y muestreo paralelo de vocabulario que reduce los canales de gather RoCE 196× (de 51,5 MiB a 256 KiB). No se dispone de información sobre el dataset de entrenamiento, número de tokens o si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text) gracias al encoder de visión de 23 capas.
- Contexto largo de 1.048.576 tokens con pool de KV cache de ~4,7M tokens y 155-156 snapshots de prefix-cache.
- Decodificación especulativa mediante drafter DSpark de 5 capas (7 pasos de drafting).
- Tool calling / function calling con TMLv0 y soporte para argumentos JSON crudos (`&RawValue`), con corrección de errores HTTP 500 en enteros mayores de 64 bits bajo `strict: true`.
- Capacidades multimodales de imagen y texto.
- Receta de muestreo fija: temperature = 1.0, top_p = 1.0.
- 154 grafos CUDA multimodales (11.698 kernels, 359,38 MiB de cubins).
- No se documentan capacidades de audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno extensas gracias a su ventana de 1.048.576 tokens y al pool de KV cache de ~4,7M tokens, manteniendo contexto de múltiples sesiones simultáneas mediante prefix-cache.
- Análisis de documentos largos con imágenes: la combinación de encoder de visión y contexto de 1M tokens permite procesar informes, contratos o expedientes con figuras y tablas incrustadas en una sola pasada.
- Generación de código en producción: el soporte de tool calling con TMLv0 y la preservación de argumentos JSON crudos lo hacen apto para integrarse en pipelines de CI/CD y agentes de codificación.
- Agentes multi-paso: el drafter DSpark de 5 capas y la decodificación especulativa reducen la latencia por token, adecuado para bucles de razonamiento encadenado con llamadas a herramientas.
- Despliegue en clústeres de escritorio: cuatro DGX Spark con 78,83 GiB de VRAM por rank permiten servir un MoE de 594B en entornos sin centro de datos, con 48,7-51,4 tok/s en C1 y 65,3-69,6 tok/s en C2.
- Procesamiento por lotes de alto rendimiento: el prefill row-sharded alcanza 4.056 tok/s en GPU+RoCE para M=7.168 y 4.122 tok/s para M=8.192, útil para ingesta masiva de documentos.
- Búsqueda y recuperación aumentada (RAG) de contexto extenso: el prefix-cache con 155-156 snapshots y el muestreo paralelo de vocabulario reducen el coste de reutilizar prefijos largos en consultas repetidas.

## Benchmarks y rendimiento

Los datos de rendimiento publicados corresponden a mediciones de inferencia (no benchmarks académicos como MMLU o HumanEval) sobre 4× NVIDIA DGX Spark con `--roce-ring`:

| Metrica | 2026-11-22 (`21a40f05`, chunk 4096) | 2026-11-23 Baseline (`e091689`, chunk 8192) | 2026-11-28 Release (`gb10-tp4-202611271425`) |
|---|---:|---:|---:|
| Decode C1 (0k / 16k / 64k, tok/s) | 22,2 / 22,4 / 21,8 | 38,8 / 32,3 / 34,4 | 48,7 / 51,4 / 42,8 |
| Decode C2 (0k / 16k / 64k, tok/s) | — | 52,4 / 51,1 / 52,7 | 65,3 / 69,6 / 67,0 |
| Decode C4 (0k / 16k / 64k, tok/s) | 73,4 / 93,2 / 71,7 | 76,5 / 76,9 / 72,7 | no disponible (tabla truncada) |
| Prefill M=7.168 (GPU+RoCE) | — | 3.537,0 ms | 1.767,3 ms (4.056 tok/s) |
| Prefill M=8.192 (GPU+RoCE) | — | — | 4.122 tok/s |

Ganancias vs 2026-11-22: +119% / +129% / +96% en decode C1 (0k/16k/64k). Ganancias vs 2026-11-23: +25% / +59% / +24% en C1 y +25% / +36% / +27% en C2.

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM fija: 78,83 GiB por rank en cuatro nodos DGX Spark (GB10, SM121); 238,6 MiB de host mapeado por rank.
- Hardware objetivo: 4× NVIDIA DGX Spark conectados en anillo RoCEv2 de 200 Gb/s con ConnectX-7 (`--roce-ring`), sin switch.
- No cabe en GPU de consumo convencional: el paquete TP4 está diseñado exclusivamente para el clúster de cuatro GB10.
- Opciones de despliegue: Hyperflare (Ignition) con runtime `fordbmorris/hyperflare-inference` (rama `inkling-spark`), kernels `fordbmorris/flashinfer` y recetas `fordbmorris/hyperflare-recipes`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 48,7-51,4 tok/s (C1), 65,3-69,6 tok/s (C2), hasta 4.122 tok/s de prefill a M=8.192.
- Memoria de host: 238,6 MiB/rank tras la optimización de muestreo paralelo de vocabulario (antes 707,4 MiB/rank).
- Red: 24,2-24,7 GB/s TX+RX por Spark (98,6% de la línea de 200 Gb/s).

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos alternativos en la información proporcionada. Los únicos puntos de referencia son las versiones anteriores del propio paquete (2026-11-22 y 2026-11-23), cuyas métricas figuran en la tabla de rendimiento. Como referencia estructural, el modelo base es Inkling 2 Small de Thinking Machines (594B totales / ~17B activos), pero no se han publicado comparativas frente a otros MoE de tamaño similar.

## Limitaciones y advertencias

- Build no oficial de la comunidad (woooflet); no está respaldado por Thinking Machines, Local Inference Lab ni NVIDIA.
- Firmado con una clave de editor de desarrollo local, no con clave de producción.
- Requiere hardware muy específico (4× DGX Spark GB10 con ConnectX-7 y anillo RoCEv2); no es portable a otras configuraciones sin reempaquetado.
- Receta de muestreo fija (temperature = 1.0, top_p = 1.0); no se documenta flexibilidad en parámetros de decodificación.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación no evaluado en la información disponible; no hay benchmarks académicos publicados.
- La tabla de rendimiento está truncada en la información proporcionada (falta la columna de ganancia vs 2026-11-23 en decode C4).
- Licencia Apache 2.0 permite uso comercial, pero el paquete depende de componentes con forks comunitarios (`fordbmorris/*`) cuyo mantenimiento no está garantizado.
- El paquete ocupa 677,7 GB en el repositorio; los archivos residen en la rama `gb10`, no en `main`.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/woooflet/Inkling-2-Small-NVFP4-FLARE-GB10
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Modelo base cuantizado: https://huggingface.co/local-inference-lab/Inkling-2-Small-NVFP4-CSF
- Hyperflare inference: https://github.com/NVIDIA/hyperflare-inference
- Guía y forks: https://github.com/fordbmorris/inkling-2-small-dgx-spark
- Runtime: https://github.com/fordbmorris/hyperflare-inference/tree/inkling-spark
- Kernels: https://github.com/fordbmorris/flashinfer/tree/inkling-spark
- Recetas: https://github.com/fordbmorris/hyperflare-recipes/tree/inkling-spark

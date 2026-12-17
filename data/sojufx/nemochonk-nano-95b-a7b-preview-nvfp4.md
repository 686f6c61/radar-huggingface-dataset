# sojufx/NemoChonk-Nano-95B-A7B-Preview-NVFP4

## Resumen

NemoChonk-Nano-95B-A7B-Preview-NVFP4 es un repack cuantizado del modelo Mistral 5 Nano NemoChonk 95B-A7B Preview, publicado en Hugging Face por el usuario sojufx. El modelo original fue entrenado por Mistral AI y NVIDIA; este repositorio redistribuye únicamente los expertos enrutados (routed experts) en formato NVFP4, manteniendo el resto de tensores (trunk de atención, FFN densa y compartida, router, encoder de visión, embeddings, cabeza de salida y MTP) sin cambios byte a byte respecto al release original.

El objetivo del repack es permitir que GPUs Blackwell de consumo y estación de trabajo (DGX Spark/GB10 con SM121, RTX PRO 6000 y serie RTX 50 con SM120) ejecuten los expertos del modelo con kernels NVFP4 nativos de 4 bits. Mistral distribuye los expertos enrutados en MXFP4, formato que su motor de referencia solo ejecuta en Blackwell de centro de datos (SM100/SM103) o en Hopper, mientras que SM12x dispone de kernels MoE NVFP4 rápidos.

El estado actual es de solo pesos: ninguna infraestructura de serving carga este layout de forma nativa, incluido el fork de vLLM de Mistral. El autor está trabajando en una receta para DGX Spark. El modelo base tiene 95,2B parámetros totales con 6,7B activos por token, arquitectura híbrida con atención lineal GDP, atención dispersa estilo DeepSeek y MoE, contexto de 1M tokens y vocabulario de 262k.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: 32 capas de atención lineal GDP, 8 capas de atención dispersa estilo DeepSeek (MQA con una cabeza KV, indexer top-2048, KV en FP8), 28 capas MoE (512 expertos enrutados, top-10, un experto compartido, expertos latentes de 768 dimensiones, squared-ReLU), residuo de 3 streams, cabeza MTP de 3 tokens |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | Expertos enrutados en NVFP4 (E2M1, bloque 16, escala E4M3 + escala FP32 por matriz); trunk en BF16 (8 capas de atención dispersa incluyen además FP8 block-32 qscale_weight); encoder de visión, embeddings, cabeza de salida y trunk MTP sin cambios |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | Mistral consolidated (params.json, tekken.json); tensores .weight uint8, .weight_scale float8_e4m3fn, .weight_scale_2 float32 |

## Arquitectura y entrenamiento

El modelo base emplea una pila híbrida de 72 subcapas: 32 capas de atención lineal GDP, 8 capas de atención dispersa estilo DeepSeek (MQA con una sola cabeza KV, indexer top-2048 y KV en FP8) y 28 capas MoE con 512 expertos enrutados, top-10, un experto compartido y expertos latentes de 768 dimensiones con activación squared-ReLU. Incorpora un residuo de 3 streams, una cabeza MTP (multi-token prediction) de 3 tokens integrada, encoder de visión, vocabulario de 262k y contexto de 1M tokens.

El repack NVFP4 convierte 29.696 matrices de expertos (28 capas × 512, más MTP) desde MXFP4 (E2M1, bloque 32, escala UE8M0) a NVFP4 (E2M1, bloque 16, escala E4M3 más escala FP32 por matriz). El trunk y el resto de componentes permanecen idénticos al release de Mistral. La verificación reportada indica un 99,325% de bloques bit-exactos tras deconvolución (2.899.532.190 de 2.919.235.584), 22.668 de 29.696 matrices bit-exactas de extremo a extremo, error L2 relativo máximo por matriz de 9,4 × 10⁻⁷ y error medio de 2,2 × 10⁻⁸. La diferencia respecto al 100% se debe a que algunas matrices de Mistral tienen escalas de bloque repartidas en hasta 61 potencias de dos, mientras que NVFP4 cubre unas 18 potencias bajo una escala por matriz; el 0,67% restante de bloques se redondea al valor NVFP4 más cercano.

## Capacidades

- Generación de texto, razonamiento y matemáticas con modos de esfuerzo de razonamiento configurables mediante `reasoning_effort` (low, high, max).
- Capacidad de visión gracias al encoder de visión incluido en el modelo base.
- Capacidades multilingües: no disponibles en la información proporcionada (vocabulario de 262k tokens).
- Decodificación especulativa mediante la cabeza MTP de 3 tokens integrada.
- Atención de contexto largo de hasta 1M tokens combinando atención lineal GDP y atención dispersa.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en DGX Spark / GB10 (SM121): el repack está diseñado específicamente para que los expertos enrutados se ejecuten con kernels NVFP4 en GPUs Blackwell de consumo y estación de trabajo, permitiendo inferencia local de un modelo de 95,2B parámetros con 6,7B activos.
- Investigación en kernels SM12x: desarrolladores que construyen soporte de serving para SM12x (FlashInfer CUTLASS, Marlin, vLLM fork) pueden usar este repositorio como fuente de expertos NVFP4 listos para usar sin tener que realizar la conversión desde MXFP4.
- Procesamiento de documentos largos: el contexto de 1M tokens y la atención lineal GDP permiten analizar libros completos, bases de código extensas o expedientes legales en una sola pasada.
- Asistentes con razonamiento configurable: el parámetro `reasoning_effort` (low, high, max) permite ajustar el coste computacional según la tarea, desde respuestas rápidas hasta razonamiento profundo.
- Aplicaciones multimodales: el encoder de visión del modelo base habilita tareas de comprensión de imagen combinadas con texto, como extracción de información de documentos escaneados.
- Generación acelerada con decodificación especulativa: la cabeza MTP de 3 tokens permite reducir la latencia en escenarios de generación interactiva, siempre que el motor de serving la soporte.
- Evaluación comparativa de cuantizaciones: el archivo `verification.json` y la metodología documentada permiten reproducir y auditar la fidelidad de la conversión MXFP4 a NVFP4 para investigación sobre cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que las cifras de velocidad están pendientes ("Speed numbers" figura como tarea no completada en la hoja de ruta).

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 66,2 GB en disco (frente a 63,3 GB del original), por lo que se requiere al menos esa capacidad de memoria para cargar los pesos completos; no se dispone de cifras de VRAM en runtime.
- GPUs objetivo: DGX Spark / GB10 (SM121), RTX PRO 6000 y serie RTX 50 (SM120). El formato NVFP4 está pensado para kernels Blackwell de consumo y estación de trabajo.
- GPUs de centro de datos: el modelo base se ejecuta en Blackwell SM100/SM103 (CuTe-DSL W4A8) y Hopper (kernels Humming); este repack no está orientado a esas plataformas.
- Cabe en GPU de consumo: sí, en GPUs Blackwell con capacidad de memoria suficiente para 66,2 GB de pesos (p. ej. RTX PRO 6000); no se especifican modelos concretos con memoria confirmada.
- Opciones de despliegue: ninguna infraestructura carga este layout de forma nativa actualmente, incluido el fork de vLLM de Mistral. El autor trabaja en una receta para DGX Spark con vLLM fork sobre SM121, kernels MoE NVFP4, Triton sparse-MQA, FLA linear attention y MTP. Los kernels SM12x (FlashInfer CUTLASS, Marlin) esperan su propio swizzle de escalas, que debe aplicarse en tiempo de carga.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion de expertos | Licencia | Estado de serving |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-NVFP4 (este repo) | 95,2B / 6,7B | 1M | NVFP4 (bloque 16, E4M3 + FP32 por matriz) | mistral-5-ecosystem-open-weight-license | Solo pesos; serving en progreso |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (original) | 95,2B / 6,7B | 1M | MXFP4 (bloque 32, UE8M0) | mistral-5-ecosystem-open-weight-license | Motor de referencia en SM100/SM103 y Hopper |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Estado experimental: el repositorio contiene solo pesos; ninguna infraestructura de serving carga este layout de forma nativa, incluido el fork de vLLM de Mistral. No es apto para producción sin desarrollo adicional.
- Fidelidad no exacta al 100%: el 0,675% de los bloques de expertos no son bit-exactos tras la conversión; aunque el error medido es muy bajo (L2 relativo máximo 9,4 × 10⁻⁷), existe una diferencia respecto al original.
- Requiere aplicar swizzle de escalas en tiempo de carga para los kernels SM12x (FlashInfer CUTLASS, Marlin), ya que el repositorio no incluye swizzle ni padding.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license debe consultarse en LICENSE.md antes de cualquier uso comercial; no se dispone de resumen de sus términos en la información proporcionada.
- Idiomas soportados no documentados en la información disponible.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada para este repack ni para el modelo base.
- El rendimiento real (latencia, throughput) no está medido ni publicado.
- El modelo base tiene 95,2B parámetros; aunque solo 6,7B están activos por token, los pesos completos (66,2 GB) deben residir en memoria, lo que limita el despliegue a hardware con capacidad suficiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sojufx/NemoChonk-Nano-95B-A7B-Preview-NVFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Archivo de verificación: verification.json (incluido en el repositorio)
- Licencia: LICENSE.md (incluido en el repositorio)

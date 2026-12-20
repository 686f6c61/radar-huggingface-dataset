# sojufx/NemoChonk-Nano-95B-A7B-Preview-NVFP4

## Resumen

NemoChonk-Nano-95B-A7B-Preview-NVFP4 es un repack cuantizado del modelo Mistral 5 Nano (NemoChonk 95B-A7B Preview), publicado por el usuario sojufx en Hugging Face. El modelo original fue entrenado por Mistral AI y NVIDIA; este repositorio redistribuye únicamente los expertos enrutados (routed experts) en formato NVFP4 en lugar de MXFP4, manteniendo el resto de tensores sin modificar byte a byte. El objetivo es permitir que GPUs Blackwell de consumo y estación de trabajo (DGX Spark / GB10 con SM121, RTX PRO 6000 y RTX 50-series con SM120) ejecuten los expertos con los kernels NVFP4 de 4 bits disponibles en esas arquitecturas.

Se trata de un modelo MoE híbrido de 95,2B parámetros totales con 6,7B activos por token, 72 subcapas, contexto de 1M tokens y vocabulario de 262k. La arquitectura combina 32 capas de atención lineal GDP, 8 capas de atención dispersa estilo DeepSeek (MQA con una cabeza KV, indexador top-2048, KV en FP8) y 28 capas MoE con 512 expertos enrutados, top-10, un experto compartido y expertos latentes de 768 dimensiones con activación ReLU al cuadrado.

La relevancia de este repositorio es de infraestructura: el motor de referencia de Mistral solo ejecuta los expertos MXFP4 en Blackwell de centro de datos (SM100/SM103) o Hopper, mientras que SM12x dispone de kernels NVFP4 rápidos. El repack mueve los expertos a NVFP4 y deja el tronco, el codificador de visión, los embeddings, la cabeza de salida y el tronco MTP intactos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 32 capas GDP linear-attention, 8 capas sparse-attention (MQA, indexador top-2048, KV FP8), 28 capas MoE (512 expertos enrutados, top-10, 1 experto compartido, expertos latentes de 768 dim, ReLU al cuadrado) |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B por token |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | Expertos enrutados en NVFP4 (E2M1, bloque 16, escala E4M3 + escala FP32 por matriz); tronco en BF16 (8 capas de atención dispersa también con `qscale_weight` FP8 bloque 32); el original usa MXFP4 para expertos y MXFP8 para el tronco en el motor de referencia |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other`) |
| Formato de pesos | Formato consolidado de Mistral (`params.json`, `tekken.json`), mismo nombre de ficheros y tensores que el original; 66,2 GB en disco |

## Arquitectura y entrenamiento

El modelo base es un MoE híbrido con 72 subcapas: 32 capas de atención lineal GDP, 8 capas de atención dispersa estilo DeepSeek (MQA con una única cabeza KV, indexador top-2048 y KV en FP8) y 28 capas MoE con 512 expertos enrutados, selección top-10, un experto compartido y expertos latentes de 768 dimensiones con activación ReLU al cuadrado. Incluye un residual de 3 flujos, una cabeza MTP (multi-token prediction) integrada de 3 tokens, codificador de visión, vocabulario de 262k tokens y ventana de contexto de 1M tokens.

El repack no reentrena el modelo: convierte las matrices de expertos enrutados de MXFP4 (E2M1, bloque 32, escala UE8M0) a NVFP4 (E2M1, bloque 16, escala E4M3 más escala FP32 por matriz). Se convirtieron 29.696 matrices de expertos y se verificó que el 99,325% de los bloques (2.899.532.190 de 2.919.235.584) son bit-exactos tras la deconvolución; 22.668 de las 29.696 matrices son bit-exactas de extremo a extremo. El peor error L2 relativo por matriz es 9,4 × 10⁻⁷ y el medio es 2,2 × 10⁻⁸. La razón de que no sea 100% bit-exacto es que la escala de bloque MXFP4 es una potencia de dos pura con rango 2⁻¹²⁷ a 2¹²⁷, mientras que la escala NVFP4 es un FP8 E4M3 que cubre unas 18 potencias de dos bajo una escala por matriz; algunas matrices de Mistral tienen escalas de bloque repartidas en hasta 61 potencias de dos. Se ancló la escala FP32 de cada matriz en su bloque mayor, de modo que todos los bloques dentro de 2¹⁷ del pico convierten exactamente, y el 0,67% restante se redondeó al valor NVFP4 más cercano.

La configuración de muestreo recomendada por Mistral es `temperature=1.0`, `top_p=1.0`, `min_p=0.005`, con `reasoning_effort` en `low`, `high` o `max`. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modos de esfuerzo configurables (`reasoning_effort` en `low`, `high` o `max`).
- Capacidades de visión mediante el codificador de visión incluido en el modelo.
- Tool calling y function calling (confirmado en la receta de servicio del autor).
- Predicción multi-token (MTP) integrada con cabeza de 3 tokens, útil para decodificación especulativa.
- Contexto largo de hasta 1M tokens.
- Soporte multilingüe: no disponible en la información proporcionada (vocabulario de 262k tokens, pero sin lista de idiomas).
- Capacidades de agente y razonamiento multi-paso: no detalladas explícitamente en la información disponible.

## Casos de uso

- Servicio local en DGX Spark / GB10: el autor reporta 50,8 tok/s con un usuario y 121 tok/s con 4 usuarios, con contexto completo de 1M, visión, tool calling y MTP, usando su fork de vLLM con parches para SM121. Es el escenario principal para el que se creó el repack.
- Inferencia en RTX PRO 6000 y RTX 50-series (SM120): estas GPUs disponen de kernels NVFP4 MoE rápidos (FlashInfer CUTLASS, Marlin), por lo que el repack permite ejecutar los expertos con cuantización de 4 bits nativa en lugar de depender de kernels de centro de datos.
- Procesamiento de documentos largos: con 1M tokens de contexto y codificador de visión, el modelo puede analizar contratos, informes o repositorios completos en una sola pasada.
- Asistentes con tool calling: la combinación de contexto largo y soporte de function calling permite integrar el modelo en flujos de automatización con acceso a APIs externas.
- Pipelines de razonamiento con esfuerzo ajustable: el parámetro `reasoning_effort` permite equilibrar latencia y calidad según la tarea, desde consultas rápidas hasta análisis complejos.
- Investigación sobre cuantización NVFP4: el repositorio incluye `verification.json` con el desglose por matriz, el histograma de dispersión de exponentes y las matrices afectadas, lo que lo convierte en material de referencia para estudiar la conversión MXFP4 a NVFP4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento reportados son de servicio en DGX Spark (GB10, SM121) con el fork de vLLM del autor y sus parches SM121: 50,8 tok/s con un usuario y 121 tok/s con 4 usuarios, con contexto completo de 1M.

## Requisitos de hardware

- Tamaño en disco: 66,2 GB (frente a 63,3 GB del original, porque NVFP4 almacena el doble de escalas de bloque).
- VRAM estimada para inferencia: no disponible de forma explícita; el tamaño del repositorio (66,2 GB) da una referencia del orden de magnitud para cargar todos los pesos.
- GPUs objetivo: DGX Spark / GB10 (SM121), RTX PRO 6000 y RTX 50-series (SM120).
- GPUs de centro de datos: el original está pensado para Blackwell SM100/SM103 (CuTe-DSL W4A8) y Hopper (kernels Humming); este repack está orientado a SM12x.
- Opciones de despliegue: vLLM (fork de Mistral con parches SM121 del autor); kernels FlashInfer CUTLASS y Marlin para SM12x (requieren aplicar su propio swizzle de escalas en tiempo de carga).
- Latencia y throughput: 50,8 tok/s con un usuario y 121 tok/s con 4 usuarios en DGX Spark, según el autor.
- Nota de carga: el fork de Mistral no carga este layout sin los parches del autor. El loader debe ramificar sobre la bandera `converted.PackNvfp4RoutedExperts` en `params.json` y mapear los tres tensores (`.weight`, `.weight_scale`, `.weight_scale_2`) a sus pesos NVFP4 MoE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion de expertos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sojufx/NemoChonk-Nano-95B-A7B-Preview-NVFP4 | 95,2B totales / 6,7B activos | 1M | NVFP4 (E2M1, bloque 16, escala E4M3 + FP32 por matriz) | mistral-5-ecosystem-open-weight-license | Hugging Face, 447 descargas, 7 likes |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B totales / 6,7B activos | 1M | MXFP4 (E2M1, bloque 32, escala UE8M0) | mistral-5-ecosystem-open-weight-license | Hugging Face (modelo base) |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa directa disponible en la información es con el modelo base de Mistral: mismo tamaño y arquitectura, pero con expertos en MXFP4 y 63,3 GB en disco frente a los 66,2 GB del repack NVFP4.

## Limitaciones y advertencias

- La conversión no es 100% bit-exacta: el 0,675% de los bloques (unos 19,7 millones de 2.919 millones) se redondeó al valor NVFP4 más cercano porque sus escalas de bloque quedan más de 2¹⁷ por debajo del bloque mayor de su matriz. El impacto medido es ruido muy por debajo de lo que resuelven las activaciones FP8 o BF16 (peor error L2 relativo por matriz: 9,4 × 10⁻⁷).
- El fork de vLLM de Mistral no carga este layout sin los parches SM121 del autor; es necesario usar la receta de servicio proporcionada.
- Los kernels SM12x (FlashInfer CUTLASS, Marlin) esperan su propio swizzle de escalas, que debe aplicarse en tiempo de carga.
- Licencia `mistral-5-ecosystem-open-weight-license` (etiquetada como `other`): es necesario revisar los términos del fichero LICENSE.md antes de cualquier uso comercial; no se detallan restricciones concretas en la información disponible.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingüe.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K u otros), por lo que no hay evidencia publicada del impacto de la cuantización en tareas de evaluación estándar.
- Riesgo de alucinación y sesgos conocidos: no disponible en la información proporcionada.
- El repositorio tiene un volumen reducido de adopción (447 descargas, 7 likes) y fue creado en diciembre de 2026; conviene validar su estabilidad antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sojufx/NemoChonk-Nano-95B-A7B-Preview-NVFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Receta de servicio en DGX Spark: https://github.com/sojufx/Mistral5-NemoChonk-Nano-NVFP4-DGX-Spark
- Fichero de verificación: `verification.json` (incluido en el repositorio)
- Licencia: `LICENSE.md` (incluido en el repositorio)

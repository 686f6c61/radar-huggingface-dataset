# Victory61/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un modelo de lenguaje especializado desarrollado por Victory61 para la tarea de compactación de sesiones de agente (agent session compaction) dentro de la arena Microtensor `ctx_compress-3b-120k`. El modelo lee una sesión completa de un agente de programación de hasta 120.000 tokens y produce un resumen de compactación estructurado en nueve encabezados, con listas numeradas y contadas que permiten al modelo detenerse de forma limpia.

Se trata de un ajuste fino mediante LoRA (r64 / alpha 128) sobre el modelo base ibm-granite/granite-4.0-h-micro de IBM, una arquitectura híbrida GraniteMoeHybrid que combina atención con capas Mamba. El adaptador se fusionó en bf16 y el resultado se distribuye en formato safetensors con 3.191.396.096 parámetros totales y un repositorio de 12,8 GB.

El modelo es relevante en el contexto de los agentes autónomos de programación, donde la gestión eficiente del contexto a largo plazo es un cuello de botella: en lugar de truncar o perder información de sesiones largas, este modelo genera resúmenes compactos y estructurados que preservan lo esencial para continuar el trabajo. Su licencia es específica de la plataforma Microtensor (microtensor-submission) y no equivale a la Apache 2.0 del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GraniteMoeHybrid (transformer híbrido con capas Mamba), ajuste LoRA fusionado |
| Parámetros totales | 3.191.396.096 |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 120.000 tokens (según la arena de destino) |
| Tipos de cuantización | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (other); modelo base Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de ibm-granite/granite-4.0-h-micro en la revisión `d5f01a3ea75f`, una arquitectura GraniteMoeHybrid que combina mecanismos de atención con capas Mamba para manejar secuencias largas con coste computacional reducido. Sobre esa base se aplicó un ajuste fino con LoRA de rango 64 y alpha 128 sobre las capas de atención, la proyección de entrada de Mamba (mamba in_proj) y el MLP compartido; el adaptador resultante se fusionó en bf16 para su distribución.

Los datos de entrenamiento provienen del split público de la arena `microtensor-io/ctx-compress-3b-120k`, con objetivos construidos de forma determinista a partir de la sesión y sus etiquetas. La receta completa se documenta en `training/recipe.json`. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron etapas de RLHF o DPO. El modelo está diseñado específicamente para producir resúmenes con nueve encabezados y listas numeradas contadas, un formato que induce una parada limpia de la generación.

## Capacidades

- Compactación de sesiones de agente: lee una sesión de programación completa (hasta 120k tokens) y genera un resumen estructurado en nueve encabezados.
- Generación de listas numeradas y contadas, con control de parada limpio para evitar divagación.
- Procesamiento de contexto largo gracias a la arquitectura híbrida del modelo base y a la ventana de 120k tokens de la arena.
- Generación de texto general heredada del modelo base Granite 4.0 h-micro.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para este ajuste.
- Capacidades de agente multi-paso: no documentadas para este ajuste específico.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Compactación de sesiones de agentes de programación: el modelo resume sesiones largas de hasta 120k tokens en un formato de nueve encabezados, permitiendo continuar el trabajo sin perder el hilo tras alcanzar el límite de contexto.
- Memoria a largo plazo en pipelines de agentes: integrado como paso de compactación entre turnos, transforma el historial completo en un resumen estructurado que se inyecta como contexto en la siguiente iteración.
- Reducción de costes de inferencia: al sustituir historiales extensos por resúmenes compactos, disminuye el número de tokens enviados al modelo principal en cada llamada.
- Registro y auditoría de sesiones: los resúmenes con encabezados fijos y listas numeradas facilitan el almacenamiento estructurado y la revisión posterior de lo ocurrido en una sesión de agente.
- Traspaso de contexto entre agentes: un agente puede entregar a otro el resumen compactado en lugar del historial completo, preservando la información esencial de la tarea.
- Evaluación en la arena Microtensor: el modelo está preparado para participar en la arena `ctx_compress-3b-120k`, donde se compara su capacidad de compactación frente a otros modelos.
- Preprocesamiento de datos para entrenamiento: los resúmenes generados pueden servir como datos de contexto comprimido en pipelines de ajuste de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos (3,19B parámetros × 2 bytes), más overhead de activaciones y caché KV para contextos de hasta 120k tokens.
- En cuantización de 8 bits: alrededor de 3,2 GB de pesos; en 4 bits: alrededor de 1,6 GB, aunque los tipos de cuantización no están documentados oficialmente para este modelo.
- GPU recomendadas: A100 (40/80 GB) o H100 para contextos completos de 120k tokens; RTX 4090 (24 GB) viable para contextos moderados con cuantización.
- Cabe en GPU de consumo: sí, en tarjetas con 16-24 GB (RTX 4080, 4090) para contextos reducidos y cuantización; los contextos de 120k requieren mayor memoria por la caché KV.
- Opciones de despliegue: carga con `AutoModelForCausalLM` de Transformers; compatible con vLLM, TGI y llama.cpp/Ollama previa conversión a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,19B | 120k (arena) | microtensor-submission | Hugging Face |
| ibm-granite/granite-4.0-h-micro (base) | ~3B | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de compactación de contexto | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: su rendimiento fuera de la tarea de compactación de sesiones con formato de nueve encabezados no está documentado y probablemente sea inferior al del modelo base.
- Licencia `microtensor-submission`: no es Apache 2.0 aunque el modelo base sí lo sea; el uso comercial está sujeto a los términos de Microtensor (https://www.microtensor.cloud/terms) y debe revisarse antes de producción.
- Idiomas soportados no documentados: no hay garantía de comportamiento multilingüe más allá de lo heredado del modelo base.
- Riesgo de alucinación: como todo modelo generativo, puede inventar detalles en el resumen que no estén presentes en la sesión original; conviene validar los resúmenes en flujos críticos.
- Dependencia del formato: el modelo espera sesiones de agente y produce un formato fijo de nueve encabezados; entradas fuera de ese esquema pueden degradar la calidad.
- Contexto de 120k tokens: aunque la arena lo permite, la memoria necesaria para la caché KV en contextos completos es elevada y puede requerir hardware de gama alta.
- Sesgos conocidos: no documentados en la información disponible.
- Popularidad muy baja (9 descargas, 0 likes): no hay validación comunitaria extensa ni informes independientes de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Victory61/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Términos de licencia Microtensor: https://www.microtensor.cloud/terms
- Dataset de la arena: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k

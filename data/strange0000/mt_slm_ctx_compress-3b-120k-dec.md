# strange0000/mt_slm_ctx_compress-3b-120k-dec

## Resumen

`mt_slm_ctx_compress-3b-120k-dec` es un ajuste fino (fine-tuning) de `ibm-granite/granite-4.0-h-micro`, un modelo de arquitectura híbrida GraniteMoeHybrid de IBM, orientado a la tarea de compresión de contexto dentro de la arena Microtensor (subnet 129 de Bittensor). Lo publica el usuario `strange0000` en Hugging Face y conserva la misma arquitectura, configuración y tokenizador que el modelo base, con pesos en bfloat16.

El modelo se ha entrenado mediante LoRA supervisado sobre las proyecciones de atención y Mamba en 14 etapas con arranque en caliente, fusionando finalmente el adaptador en los pesos base. Su relevancia radica en que es un ejemplo de modelo especializado en una tarea concreta (compresión de contexto) derivado de un modelo pequeño de IBM, con licencia específica de la plataforma Microtensor y no la licencia Apache 2.0 del modelo base.

Con 3.191.396.096 parámetros totales y un repositorio de 25,5 GB, el modelo está pensado para entornos donde se necesita reducir o condensar contexto de forma eficiente, aunque la información pública disponible sobre sus capacidades concretas y rendimiento es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoeHybrid (híbrida, con proyecciones de atención y Mamba) |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponibles |
| Licencia | microtensor-submission (términos en https://www.microtensor.cloud/terms); modelo base Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, bfloat16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GraniteMoeHybrid de `ibm-granite/granite-4.0-h-micro`, que combina mecanismos de atención con capas de tipo Mamba (state space model) en un diseño híbrido. El ajuste fino se realizó con LoRA supervisado sobre las proyecciones de atención y Mamba en 14 etapas con arranque en caliente: dos cadenas de etapas desde el modelo base, una media exacta de sus adaptadores finales (etapas 2 y 11), y tres etapas adicionales. El adaptador final se fusionó en los pesos base.

Los datos de entrenamiento incluyen el dataset público de la arena, las entradas de la Ronda 1 publicadas por la subnet tras cerrarse esa ronda, y sesiones sintéticas generadas por el autor. El repositorio incluye `training/recipe.json` con la receta (modelo base, método, etapas y ajustes de la etapa final), `training/data/sources.json` con las fuentes y sus licencias, y `training/runs/e49df3875ba1/metrics.jsonl` con el registro de entrenamiento de la etapa final. No se especifica el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y procesamiento de contexto, heredadas del modelo base Granite 4.0.
- Especialización en la tarea de compresión de contexto de la arena `ctx_compress-3b-120k-dec`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Compresión de contexto en pipelines de recuperación aumentada (RAG): el modelo se ha ajustado específicamente para condensar contexto, por lo que puede emplearse para reducir documentos recuperados antes de pasarlos a un modelo mayor, disminuyendo el coste en tokens.
- Resumen de conversaciones largas: en sistemas de atención al cliente con historiales extensos, el modelo puede comprimir el diálogo previo manteniendo la información relevante para turnos posteriores.
- Preprocesado de prompts en producción: integrado como etapa previa a un LLM mayor, permite recortar o condensar entradas largas y reducir la latencia y el consumo de memoria del modelo principal.
- Experimentación en la arena Microtensor: el modelo está pensado para participar en la tarea `ctx_compress-3b-120k-dec` de la subnet 129 de Bittensor, por lo que sirve como referencia para comparar estrategias de compresión.
- Investigación sobre ajuste fino con LoRA en arquitecturas híbridas: el repositorio incluye receta y métricas de entrenamiento, lo que facilita reproducir o estudiar el proceso de ajuste sobre Granite 4.0 h-micro.
- Despliegue en entornos con recursos limitados: con ~3,2 mil millones de parámetros, el modelo puede ejecutarse en GPU de consumo si se cuantiza, aunque no se publican cuantizaciones oficiales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de ~3,2 mil millones de parámetros en bfloat16 requiere del orden de 6-7 GB de VRAM solo para los pesos, más memoria para el contexto y las activaciones.
- GPU recomendadas: no disponible. Por tamaño, cabría en GPU de consumo como RTX 4090 (24 GB) en bfloat16, y en GPU profesionales (A100, H100) sin problema.
- Cabe en consumer GPU: previsiblemente sí en tarjetas con 8 GB o más si se cuantiza, aunque no se publican cuantizaciones oficiales.
- Opciones de despliegue: no disponible en la información proporcionada. Al ser safetensors en bfloat16, sería compatible con frameworks estándar (transformers, vLLM, TGI) siempre que soporten la arquitectura GraniteMoeHybrid.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k-dec | 3.191.396.096 | no disponible | microtensor-submission | Hugging Face (24 descargas) |
| ibm-granite/granite-4.0-h-micro (modelo base) | no disponible en la información | no disponible | Apache 2.0 | Hugging Face (IBM) |
| Alternativas de ~3B para compresión de contexto | no disponible | no disponible | no disponible | no disponible |

El modelo base `ibm-granite/granite-4.0-h-micro` es el comparable más directo, ya que comparte arquitectura, configuración y tokenizador. No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: se publica bajo los términos de Microtensor (`microtensor-submission`), no bajo la Apache 2.0 del modelo base; es necesario revisar https://www.microtensor.cloud/terms antes de cualquier uso comercial.
- Riesgo de alucinación: no evaluado en la información disponible; como todo modelo generativo, puede producir contenido incorrecto, especialmente al comprimir contexto.
- Idiomas soportados: no se especifican; no se garantiza un rendimiento multilingüe.
- Longitud de contexto: no se indica; no se debe asumir que soporte contextos largos pese a la tarea de compresión.
- Sesgos conocidos: no disponibles.
- Repositorio de 25,5 GB: el tamaño es considerable para un modelo de ~3,2B parámetros, lo que puede indicar la inclusión de artefactos de entrenamiento además de los pesos.
- Modelo con pocas descargas (24) y sin likes: no hay evidencia pública de validación por la comunidad.
- No se publican cuantizaciones oficiales ni benchmarks, lo que dificulta evaluar su rendimiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/strange0000/mt_slm_ctx_compress-3b-120k-dec
- Términos de licencia Microtensor: https://www.microtensor.cloud/terms
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Dataset de entrenamiento: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k

# Samonte/mt_slm_ctx_compress-3b-120k-dec

## Resumen

mt_slm_ctx_compress-3b-120k-dec es un ajuste fino (fine-tuning) del modelo ibm-granite/granite-4.0-h-micro, desarrollado por el usuario Samonte y publicado en Hugging Face. El modelo está especializado en una tarea muy concreta: la compactación de sesiones de agentes de programación (agent session compaction). Lee una sesión completa de un agente de código de hasta 122.880 tokens y genera un resumen estructurado en nueve secciones (nine heading compaction summary) ajustándose al presupuesto de longitud que indique la instrucción.

El modelo conserva la arquitectura, configuración y tokenizador del modelo base sin cambios, por lo que hereda su naturaleza híbrida (granitemoehybrid) y sus aproximadamente 3.190 millones de parámetros. El ajuste se realizó mediante LoRA sobre todas las proyecciones lineales (entrada/salida de Mamba, atención y MLP compartida), fusionado en fp32 y convertido posteriormente a bf16.

Este modelo forma parte del ecosistema Microtensor, concretamente del arena ctx_compress-3b-120k, y su relevancia radica en abordar un problema práctico de los agentes autónomos: mantener el contexto manejable en sesiones largas sin perder información esencial. Su licencia es específica de Microtensor (microtensor-submission), no Apache 2.0 como el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba/atención (granitemoehybrid), heredada de ibm-granite/granite-4.0-h-micro |
| Parametros totales | 3.191.396.096 (3,19 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 122.880 tokens (según la tarea de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (other), enlace a términos de Microtensor |
| Formato de pesos | safetensors |
| Modelo base | ibm-granite/granite-4.0-h-micro (commit d5f01a3ea75f, Apache 2.0) |
| Método de ajuste | LoRA en todas las proyecciones lineales (Mamba in/out, atención, MLP compartida), fusionado en fp32 a bf16 |
| Tamaño del repositorio | 6,4 GB |
| Tags | safetensors, granitemoehybrid, microtensor, ctx_compress-3b-120k |

## Arquitectura y entrenamiento

El modelo hereda íntegramente la arquitectura del modelo base ibm-granite/granite-4.0-h-micro, una arquitectura híbrida que combina capas Mamba con mecanismos de atención (etiquetada como granitemoehybrid). La configuración y el tokenizador no se modificaron durante el ajuste. Con 3.191.396.096 parámetros, se sitúa en la categoría de modelos pequeños-medianos optimizados para eficiencia.

El entrenamiento consistió en un ajuste LoRA aplicado sobre todas las proyecciones lineales del modelo: las capas de entrada y salida de Mamba, las proyecciones de atención y la MLP compartida. Los adaptadores LoRA se fusionaron en precisión fp32 y el resultado se convirtió a bf16 para su distribución. La tarea de entrenamiento es la compactación de sesiones de agentes de código: el modelo recibe hasta 122.880 tokens de una sesión y produce un resumen con nueve encabezados dentro del presupuesto indicado en la instrucción. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Compactación de sesiones de agentes de programación: lee sesiones de hasta 122.880 tokens y genera resúmenes estructurados en nueve secciones.
- Generación de resúmenes con control de presupuesto: respeta el límite de longitud especificado en la instrucción.
- Procesamiento de contexto largo: ventana de hasta 122.880 tokens, adecuada para sesiones de agente extensas.
- Herencia de las capacidades del modelo base Granite 4.0 h-micro (generación de texto, razonamiento y código), aunque el ajuste está orientado a la tarea de compactación.
- Soporte de tool calling / function calling: no disponible (no confirmado en la información proporcionada).
- Soporte de agentes y razonamiento multi-paso: orientado específicamente al ecosistema de agentes de código, aunque para la tarea de compactación, no como agente autónomo.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Compactación de sesiones de agentes de código: el modelo recibe el historial completo de una sesión de programación (hasta 122.880 tokens) y genera un resumen en nueve secciones que permite al agente continuar el trabajo sin superar los límites de contexto.
- Integración en pipelines de agentes autónomos: usar el modelo como módulo de "memoria" que comprime periódicamente el estado de la conversación para liberar ventana de contexto en el agente principal.
- Evaluación en el arena ctx_compress-3b-120k de Microtensor: el modelo está diseñado para competir en esta tarea específica, por lo que sirve como referencia o participante en dicho entorno de evaluación.
- Investigación sobre compresión de contexto: útil para estudiar cómo modelos pequeños (3B) pueden resumir sesiones largas de forma estructurada y con presupuesto controlado.
- Generación de resúmenes técnicos estructurados: la salida en nueve encabezados puede reutilizarse para documentar sesiones de desarrollo o auditorías de agentes.
- Prototipado de sistemas de memoria a largo plazo: combinado con el modelo base, permite construir agentes que mantienen coherencia a lo largo de sesiones muy extensas mediante compactación iterativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 3,19 mil millones de parámetros, en bf16 requiere aproximadamente 6,4 GB de pesos, más overhead de activaciones y KV cache. Con contexto de 122.880 tokens, la memoria para la caché de atención puede ser significativa; se recomienda al menos 16-24 GB de VRAM para contextos largos en bf16.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para contextos completos. Para contextos reducidos, una RTX 3090 o 4080 puede ser suficiente.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) o RTX 3090 (24 GB) con cuantización o contextos moderados; en bf16 con contexto completo puede requerir más de 24 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp (si se generan pesos GGUF, no confirmado), Ollama (si se convierte). El formato disponible es safetensors, por lo que vLLM y TGI son las opciones naturales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k-dec | 3,19 B | 122.880 tokens | Compactación de sesiones de agente | microtensor-submission | Hugging Face |
| ibm-granite/granite-4.0-h-micro (base) | 3,19 B | no disponible | Generación general, código | Apache 2.0 | Hugging Face |
| Otros modelos de compactación de contexto | no disponible | no disponible | Compactación | no disponible | no disponible |

No se dispone de información sobre modelos comparables específicos en la misma tarea (compactación de sesiones de agentes) dentro de la información proporcionada.

## Limitaciones y advertencias

- Licencia restrictiva: la licencia microtensor-submission (other) no es Apache 2.0 como el modelo base; es necesario revisar los términos en el enlace de Microtensor antes de cualquier uso comercial.
- Especialización estrecha: el modelo está entrenado exclusivamente para la tarea de compactación de sesiones de agentes de código; su rendimiento en otras tareas no está garantizado y puede degradarse respecto al modelo base.
- Riesgo de alucinación: como todo modelo generativo, puede inventar detalles al resumir sesiones largas, especialmente si la información es ambigua o el contexto es muy extenso.
- Limitación de contexto: aunque soporta hasta 122.880 tokens, la calidad del resumen puede degradarse en los extremos de esa ventana.
- Idiomas: no se dispone de información sobre el soporte multilingüe; probablemente esté optimizado para inglés, dado el contexto de entrenamiento (sesiones de código).
- Sin datos de benchmarks: no hay métricas públicas que permitan evaluar su calidad frente a alternativas.
- Repositorio con 0 descargas y 0 likes: modelo muy reciente y sin validación comunitaria.
- La model card menciona el nombre "mt_slm_lpo-a-s20" en el título, lo que puede indicar una discrepancia con el ID del repositorio; conviene verificar la versión exacta.

## Enlaces

- Hugging Face: https://huggingface.co/Samonte/mt_slm_ctx_compress-3b-120k-dec
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Términos de licencia Microtensor: https://www.microtensor.cloud/terms

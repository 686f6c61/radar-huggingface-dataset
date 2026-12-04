# Zayaan/mt_slm_ctx_compress-3b-120k

## Resumen

Zayaan/mt_slm_ctx_compress-3b-120k es un ajuste fino (fine-tune) del modelo ibm-granite/granite-4.0-h-micro, desarrollado por el usuario Zayaan para participar en la arena Microtensor bajo la tarea `ctx_compress-3b-120k`. El modelo está especializado en una única función: leer sesiones de agentes de programación de hasta 120.000 tokens y generar un resumen de compactación estructurado en nueve secciones, respetando el presupuesto de salida definido por la arena.

Se trata de un modelo de 3.191.396.096 parámetros (aproximadamente 3,2 mil millones) construido sobre la arquitectura híbrida GraniteMoEHybrid de IBM, lo que combina atención con mezcla de expertos. Su relevancia es acotada pero específica: aborda el problema del desbordamiento de contexto en agentes autónomos de código, donde las sesiones largas superan la ventana del modelo y requieren compactación semántica antes de continuar la conversación.

El modelo se publica con licencia `microtensor-submission` (distinta de la Apache 2.0 del modelo base) y su uso está vinculado a los términos de Microtensor. Con solo 9 descargas en el momento de la consulta, es un artefacto de investigación orientado a la competición, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoEHybrid (transformer híbrido con mezcla de expertos) |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | 120.000 tokens (entrada de sesión de agente) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (modelo base Apache 2.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura GraniteMoEHybrid de IBM, una variante que combina capas de atención con capas de mezcla de expertos (MoE) y componentes híbridos. El fine-tune se realizó sobre la revisión `d5f01a3ea75f088947be3aae039f4ad52837dfde` del modelo base ibm-granite/granite-4.0-h-micro. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

El entrenamiento utiliza el conjunto de datos `microtensor-io/ctx-compress-3b-120k` (revisión `2d574cba39a1ca4ac0c5c29174dde94e047bbd24`), diseñado específicamente para la tarea de compactación de sesiones de agentes. La inferencia se realiza con la plantilla de prompt propia de la arena, decodificación greedy y parada en el token `<|end_of_text|>`. La innovación principal no reside en la arquitectura, sino en la especialización: el modelo aprende a producir un resumen de nueve encabezados a partir de sesiones de hasta 120.000 tokens, una tarea de compresión semántica de largo alcance.

## Capacidades

- Generación de resúmenes de compactación de sesiones de agentes de programación con estructura de nueve encabezados.
- Procesamiento de entradas de hasta 120.000 tokens, adecuado para sesiones de agente de larga duración.
- Generación de texto dentro del presupuesto de salida definido por la arena Microtensor.
- Decodificación greedy con parada en `<|end_of_text|>`.
- Especialización en contexto de código y sesiones de agentes de programación.
- No se ha documentado soporte de tool calling, function calling, agentes multi-paso, capacidades multilingües, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Compactación de sesiones de agentes de código: el modelo lee una sesión completa de hasta 120.000 tokens y genera un resumen estructurado en nueve secciones que puede reinyectarse en el contexto del agente para continuar la conversación sin perder información clave.
- Integración en pipelines de agentes autónomos: cuando la ventana de contexto de un agente se acerca al límite, se invoca este modelo para comprimir el historial y liberar espacio antes de la siguiente iteración.
- Evaluación comparativa en la arena Microtensor: sirve como referencia para medir la calidad de compactación frente a otros modelos participantes en la tarea `ctx_compress-3b-120k`.
- Investigación sobre compresión de contexto: útil para estudiar cómo modelos de ~3B parámetros pueden resumir sesiones muy largas con una estructura fija y un presupuesto de salida controlado.
- Generación de resúmenes de depuración: a partir de sesiones largas de programación, el modelo produce un resumen con encabezados que facilita la revisión posterior por parte de un desarrollador humano.
- Prototipado de sistemas de memoria para agentes: el resumen de nueve encabezados puede almacenarse como memoria episódica comprimida y recuperarse en sesiones futuras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 6,4 GB solo para pesos, más memoria para el contexto de 120.000 tokens, que puede elevar el requisito muy por encima de 20 GB según la implementación de atención.
- GPU recomendadas: A100 (40/80 GB) o H100 para manejar la ventana completa de 120.000 tokens sin fragmentación; RTX 4090 (24 GB) puede ser suficiente con cuantización y gestión eficiente de KV cache.
- En GPU de consumo: posible con cuantización (no documentada) y contextos reducidos; la ventana completa de 120k tokens es problemática en GPUs de 24 GB o menos.
- Opciones de despliegue: no se han documentado integraciones específicas con vLLM, llama.cpp, Ollama o TGI. Al ser un modelo safetensors con arquitectura GraniteMoEHybrid, requeriría soporte de la arquitectura en el runtime elegido.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zayaan/mt_slm_ctx_compress-3b-120k | 3,19B | 120k | Compactación de sesiones de agente | microtensor-submission | Hugging Face |
| ibm-granite/granite-4.0-h-micro (base) | ~3B (no confirmado) | no disponible | Propósito general | Apache 2.0 | Hugging Face |
| Alternativas de compactación de contexto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos especializados en compactación de sesiones de agentes con los que comparar directamente.

## Limitaciones y advertencias

- Modelo altamente especializado: solo está entrenado para la tarea de compactación de sesiones de agentes; su rendimiento en tareas generales de generación, código o razonamiento no está documentado y probablemente sea inferior al del modelo base.
- Licencia restrictiva: la licencia `microtensor-submission` está vinculada a los términos de Microtensor (https://www.microtensor.cloud/terms), lo que puede limitar el uso comercial fuera del contexto de la arena. El modelo base es Apache 2.0, pero el fine-tune no hereda necesariamente esa permisividad.
- Riesgo de alucinación en resúmenes: al comprimir sesiones largas, el modelo puede omitir detalles relevantes o inventar contenido no presente en la sesión original.
- Idiomas no documentados: se desconoce si el modelo mantiene capacidades multilingües del base o si está sesgado hacia el inglés técnico de las sesiones de código.
- Ventana de 120.000 tokens: aunque soporta entradas largas, la calidad de la compactación puede degradarse en los extremos de la ventana.
- Sin datos de benchmarks: no hay evidencia publicada de calidad de compactación frente a alternativas.
- Escasa adopción: 9 descargas y 0 likes indican que es un artefacto de competición sin validación comunitaria.
- Sin soporte documentado de tool calling, agentes multi-paso ni modo de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zayaan/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Dataset de entrenamiento: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k
- Términos de licencia Microtensor: https://www.microtensor.cloud/terms

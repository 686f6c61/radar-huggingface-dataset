# Resi007/mt_slm_ctx_compress-3b-120k-dec

## Resumen

mt_slm_ctx_compress-3b-120k-dec es un modelo especializado desarrollado por el usuario Resi007 para la arena `ctx_compress-3b-120k-dec` de la plataforma Microtensor. Su tarea es concreta: leer una sesión de agente de programación de hasta 120.000 tokens y producir un resumen de compactación estructurado en nueve secciones con encabezados, de aproximadamente 300 tokens. No es un modelo de propósito general, sino un componente de infraestructura para pipelines de agentes que necesitan comprimir contexto largo sin perder información operativa.

El modelo parte de `ibm-granite/granite-4.0-h-micro` (Apache 2.0), un transformer híbrido MoE de IBM, y aplica sobre él un LoRA de rango 128 y alpha 256 que se fusiona en bf16, manteniendo intactos los nombres y formas de todos los tensores del modelo base. El resultado son 3.191.396.096 parámetros totales y un repositorio de 6,4 GB en safetensors. La arquitectura subyacente es `granitemoehybrid`, con atención y capas lineales combinadas según el diseño de Granite 4.0.

La relevancia de este modelo radica en su enfoque de entrenamiento: no usa modelo profesor, genera los objetivos en código a partir de cada sesión y sus etiquetas de hechos, y pondera la función de pérdida para favorecer los tokens que determinan listas (finales de línea ×6,0, primeros tokens de línea ×3,0, finales de sección ×6,0). Según la model card, alcanza un recall limpio de 1,0000 sobre los 100 originales de la época 1 del conjunto de evaluación público, sin haber entrenado sobre ellos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | granitemoehybrid (transformer híbrido MoE, sin modificar respecto al base) |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 120.000 tokens de sesión de entrada (según la arena) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (other); modelo base Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base `ibm-granite/granite-4.0-h-micro` en el commit `d5f01a3ea75f`, un transformer híbrido con componentes MoE y capas lineales, sin ningún cambio estructural: todos los nombres y formas de tensores se conservan. Sobre esa base se entrena un único LoRA de rango 128 y alpha 256 que abarca las proyecciones `in_proj`, `input_linear`, `k_proj`, `o_proj`, `output_linear`, `q_proj` y `v_proj`, y que posteriormente se fusiona en bf16 para producir los pesos publicados.

El entrenamiento se realizó en dos etapas. La primera consistió en 581 pasos de optimizador con 2 sesiones por paso, tasa de aprendizaje 0,0001 con decaimiento coseno y sesiones de hasta 106.200 tokens; se promediaron los últimos 3 estados guardados. La segunda etapa añadió 110 pasos con 2 sesiones nuevas por paso, tasa 3e-05 con decaimiento coseno, partiendo de ese promedio y ejecutándose en una única RTX 4090; la mitad de las peticiones incluían la línea `Key files:` y la lista corta como objetivo. Los datos provienen del conjunto público de entrenamiento `microtensor-io/ctx-compress-3b-120k` y de sesiones generadas por el propio autor imitando el estilo de Claude Code sobre repositorios ficticios, sin elementos de evaluación de ninguna época. La pérdida es entropía cruzada solo sobre el resumen, con ponderación por tokens.

## Capacidades

- Generación de resúmenes de compactación de sesiones de agente de programación en un formato fijo de nueve secciones con encabezados.
- Listado numerado de todos los ficheros tocados en la sesión, en orden de primer contacto, bajo la sección "Files and code sections".
- Identificación de tipos de excepción ocurridos bajo la sección "Errors and fixes".
- Producción de resúmenes de aproximadamente 300 tokens, con las secciones no críticas limitadas a una o dos líneas.
- Modo especial: cuando la tercera sección comienza con la línea `Key files:`, genera una lista de exactamente doce entradas con los ficheros clave (primero los modificados en orden de primera edición, luego los abiertos).
- Procesamiento de entradas de hasta 120.000 tokens, adecuado para sesiones largas de agentes.
- Carga estándar mediante `AutoModelForCausalLM`.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Compactación de contexto en agentes de programación: el modelo recibe la transcripción completa de una sesión de hasta 120k tokens y devuelve un resumen de ~300 tokens que el agente puede usar como memoria comprimida en turnos posteriores, reduciendo el coste de contexto sin perder los ficheros y errores relevantes.
- Registro de auditoría de sesiones: al listar cada fichero tocado en orden de primer contacto y los tipos de excepción, el resumen sirve como traza estructurada para revisar qué hizo un agente en un repositorio.
- Integración en harness de evaluación: la línea `Key files:` activa el modo de lista corta de doce entradas, pensado para que el arnés del artefacto companion consuma directamente los ficheros clave sin post-procesado.
- Memoria entre sesiones: en pipelines que encadenan varias sesiones de agente, el resumen compacto puede persistirse como estado y reinyectarse en la siguiente sesión para mantener continuidad.
- Generación de informes de cambios: la sección de ficheros y la de errores permiten construir informes automáticos de qué se modificó y qué falló durante una sesión de codificación.
- Preprocesado para revisión humana: un revisor puede leer el resumen de 300 tokens en lugar de la sesión completa de 120k tokens para decidir si merece una revisión detallada.
- Benchmarking de compresión de contexto: al ser un modelo de arena con métrica de recall publicada, sirve como referencia para comparar estrategias de compactación en entornos Microtensor.

## Benchmarks y rendimiento

| Metrica | Resultado | Conjunto |
|---|---|---|
| Recall limpio | 1,0000 | 100 originales época 1 de `ctx_compress-3b-120k` (solo evaluación) |

La model card indica que esta puntuación se calcula contra etiquetas reconstruidas a partir del texto de sesión publicado con el código público de etiquetado de la arena, ya que las etiquetas oficiales de la arena no se publican. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y caché KV; con contexto de 120k tokens la caché KV domina el consumo y puede requerir decenas de GB según la configuración de atención del modelo base.
- GPU recomendadas: A100 40/80 GB o H100 para contextos completos de 120k; RTX 4090 (24 GB) es suficiente para el entrenamiento según la model card (una sola 4090) y para inferencia con contextos moderados.
- Cabe en GPU de consumo: sí, en RTX 4090 y posiblemente en GPUs de 16 GB con cuantización, aunque no se documentan cuantizaciones publicadas.
- Opciones de despliegue: carga mediante `AutoModelForCausalLM` de Transformers; no se documenta soporte explícito de vLLM, llama.cpp, Ollama o TGI, y la arquitectura híbrida del base puede limitar algunos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k-dec | 3,19B | 120k (sesión) | Compactación de sesiones de agente | microtensor-submission | Hugging Face |
| ibm-granite/granite-4.0-h-micro (base) | ~3B | no disponible en la información | Propósito general | Apache 2.0 | Hugging Face |
| Otros modelos de la arena ctx_compress-3b-120k | no disponible | 120k | Compactación de sesiones | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: fuera de la tarea de compactación de sesiones de agente en el formato de nueve secciones, su utilidad es limitada y no se han evaluado sus capacidades generales tras el fine-tuning.
- El recall de 1,0000 se midió contra etiquetas reconstruidas con código público, no contra las etiquetas oficiales de la arena, que no se publican; la comparación con otros participantes puede no ser directa.
- El formato de salida es rígido (nueve secciones, ~300 tokens, listas numeradas); desviaciones del formato esperado pueden degradar la calidad del resumen.
- El modo `Key files:` depende de que el arnés escriba exactamente esa línea al inicio de la tercera sección; sin ella, el comportamiento es el modo general.
- No se documentan idiomas soportados; el entrenamiento se basa en sesiones generadas al estilo de Claude Code, presumiblemente en inglés, por lo que el rendimiento en otros idiomas es desconocido.
- Licencia `microtensor-submission` con términos en microtensor.cloud/terms: es necesario revisar las restricciones de uso comercial antes de desplegarlo en producción, aunque el modelo base sea Apache 2.0.
- Riesgo de alucinación en la lista de ficheros o tipos de excepción si la sesión de entrada es ambigua o supera los 120k tokens.
- Sin descargas ni likes en el momento de la consulta; no hay evidencia de uso en producción por terceros.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Resi007/mt_slm_ctx_compress-3b-120k-dec
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Conjunto de datos de entrenamiento: https://huggingface.co/microtensor-io/ctx-compress-3b-120k
- Términos de licencia: https://www.microtensor.cloud/terms

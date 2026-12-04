# zsniper117/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un modelo de lenguaje especializado desarrollado por el usuario zsniper117 para el arena `ctx_compress-3b-120k` de la plataforma Microtensor. Su tarea concreta es compactar sesiones de un agente de programación de hasta 120.000 tokens en un resumen markdown estructurado en nueve secciones. No es un modelo de propósito general, sino una herramienta de compresión de contexto orientada a pipelines de agentes que necesitan reducir el historial de conversación sin perder información operativa.

El modelo parte de `ibm-granite/granite-4.0-h-micro` (Apache 2.0) y se ha afinado mediante LoRA sobre todas las capas lineales, fusionando después los adaptadores en los pesos base y almacenando el resultado en bf16. Cuenta con 3.191.396.096 parámetros totales y un repositorio de 12,8 GB. La arquitectura heredada es de tipo híbrido (granitemoehybrid), aunque el autor no detalla en la model card los pormenores de la mezcla de expertos ni la ventana de contexto nativa del modelo base.

Su relevancia es acotada pero específica: cubre un nicho creciente, la gestión de memoria de agentes de código de larga duración, donde el coste de tokens y la degradación del contexto son problemas reales. La licencia es `microtensor-submission`, con términos propios enlazados a microtensor.cloud, lo que condiciona su uso comercial. El modelo tiene un historial muy reciente (creado el 1 de diciembre de 2026) y un volumen de descargas de 7, por lo que su validación externa es prácticamente inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (tag `granitemoehybrid`), derivado de granite-4.0-h-micro |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 120.000 tokens de entrada (según la tarea del arena); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (términos en microtensor.cloud/terms) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `ibm-granite/granite-4.0-h-micro`, etiquetada como `granitemoehybrid`, lo que sugiere una combinación de capas transformer con componentes de mezcla de expertos o híbridos. El autor no publica en la model card el desglose de capas, el número de expertos ni la dimensión oculta, por lo que esos detalles deben consultarse en la documentación del modelo base de IBM.

El entrenamiento consistió en un ajuste LoRA aplicado sobre todas las capas lineales, posteriormente fusionado en los pesos base y almacenado en bf16. Los datos de entrenamiento provienen del dataset público `microtensor-io/ctx-compress-3b-120k`, y la receta completa se archiva en `training/recipe.json` y `training/data/`. No se menciona en la información disponible el uso de RLHF, DPO ni ninguna fase de alineación adicional; tampoco se especifica el número de tokens de entrenamiento ni la composición del dataset más allá de su origen. La tarea de salida está fuertemente estructurada: un resumen markdown con nueve encabezados fijos, lo que actúa como formato de salida impuesto por el arena.

## Capacidades

- Compresión de contexto de sesiones de agente de programación de hasta 120.000 tokens en un resumen markdown de nueve secciones.
- Generación de texto estructurado con formato fijo (encabezados markdown), adecuado para consumo posterior por otros agentes o pipelines.
- Procesamiento de historiales largos de conversación y trazas de herramientas dentro de una sesión de codificación.
- Capacidad de resumen extractivo y reorganización de información técnica (código, comandos, decisiones) en secciones canónicas.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso más allá de la tarea de compresión.
- No se documentan capacidades multilingües específicas; los idiomas soportados figuran como no disponibles.
- No se documentan modos especiales como thinking, visión o audio.

## Casos de uso

- Gestión de memoria de agentes de código: el modelo recibe el historial completo de una sesión de hasta 120.000 tokens y devuelve un resumen de nueve secciones que el agente puede reinyectar como contexto comprimido en la siguiente iteración, reduciendo el coste por token y evitando el desbordamiento de ventana.
- Compactación de trazas de CI/CD asistidas por IA: en pipelines donde un agente revisa logs, ejecuta tests y propone parches, el modelo resume la sesión para que el siguiente paso del pipeline disponga de un estado conciso y estructurado.
- Traspaso entre agentes (handoff): cuando un agente especializado debe pasar el control a otro (por ejemplo, de un agente de análisis a uno de refactorización), el resumen en formato fijo sirve como contrato de interfaz entre ambos.
- Archivado de sesiones para auditoría: el resumen markdown de nueve encabezados facilita el almacenamiento y la revisión posterior de decisiones tomadas por un agente de programación, con una estructura predecible para indexar y buscar.
- Reducción de coste en asistentes de IDE: integrado en un asistente de editor, el modelo puede comprimir el historial de una sesión larga antes de enviarlo a un modelo mayor, disminuyendo el gasto en tokens de entrada.
- Preprocesado para recuperación aumentada: el resumen estructurado puede indexarse en un almacén vectorial o en un sistema de búsqueda documental, de modo que futuras sesiones recuperen el estado previo de forma eficiente.
- Evaluación comparativa en el arena de Microtensor: el modelo está diseñado para puntuar en el arena `ctx_compress-3b-120k`, por lo que sirve como referencia para medir la calidad de compresión de contexto frente a otros participantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las puntuaciones propias del autor están en `training/runs/` y que las puntuaciones de la ronda provienen del ledger de Microtensor, pero no se incluyen valores numéricos en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos (3,19 mil millones de parámetros a 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 8 y 12 GB para sesiones de contexto moderado.
- Con contexto de 120.000 tokens, la caché KV puede dominar el consumo de memoria; se recomienda al menos 24 GB de VRAM para sesiones completas sin cuantización agresiva, aunque el valor exacto depende de la configuración de capas y cabezas del modelo base.
- GPU recomendadas: A100 40/80 GB o H100 para despliegues de producción con contexto máximo; RTX 4090 (24 GB) para desarrollo y sesiones de contexto reducido; RTX 3090/4080 para pruebas.
- Cabe en GPU de consumo (RTX 4090, 3090) si se limita la longitud de contexto o se aplica cuantización; no se documentan pesos GGUF ni cuantizaciones oficiales, por lo que habría que generarlos.
- Opciones de despliegue: `AutoModelForCausalLM` de Transformers carga el repositorio raíz; vLLM y TGI son compatibles en principio con safetensors bf16, aunque no se documenta soporte verificado. llama.cpp y Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,19 B | hasta 120k (tarea) | Compresión de contexto de agentes | microtensor-submission | Hugging Face, 7 descargas |
| ibm-granite/granite-4.0-h-micro (base) | ~3 B (micro) | no disponible | Propósito general | Apache 2.0 | Hugging Face, ampliamente disponible |
| Alternativas específicas de compresión de contexto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos del mismo arena ni sobre benchmarks comparables; la comparación más directa es con el modelo base, del que este hereda arquitectura y pesos, pero del que se diferencia por el ajuste LoRA y la licencia restrictiva.

## Limitaciones y advertencias

- Licencia `microtensor-submission` con términos propios: el uso comercial está sujeto a las condiciones de microtensor.cloud/terms, que no se detallan en la información disponible; conviene revisarlas antes de cualquier despliegue en producción.
- El modelo está especializado en una única tarea (resumen de sesiones de agente en nueve secciones); su rendimiento fuera de ese formato no está documentado y probablemente sea deficiente.
- Riesgo de alucinación inherente a los modelos de lenguaje: el resumen puede omitir detalles críticos del historial original o inventar secciones no presentes en la sesión.
- Idiomas soportados no disponibles; no se garantiza un comportamiento correcto en castellano ni en otros idiomas distintos del inglés.
- Contexto de 120.000 tokens: aunque la tarea lo exige, no se documenta la ventana nativa del modelo base ni si se aplicaron técnicas de extensión de contexto; el rendimiento en los extremos de la ventana es desconocido.
- Validación externa prácticamente nula: 7 descargas, 0 likes y publicación muy reciente; no hay evidencia independiente de calidad.
- No se publican cuantizaciones oficiales ni pesos GGUF, lo que limita el despliegue en entornos con recursos ajustados.
- El repositorio incluye directorios de entrenamiento (`training/`) que no forman parte del modelo puntuable; deben ignorarse al cargar los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zsniper117/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Dataset de entrenamiento: https://huggingface.co/datasets/microtensor-io/ctx-compress-3b-120k
- Términos de licencia: https://www.microtensor.cloud/terms

# SiddarthAhhh/system15-extract-9b-v4-fp8

## Resumen

System15-extract-9b-v4-fp8 es un ajuste fino (fine-tune) del modelo Qwen3.5-9B, desarrollado por el usuario SiddarthAhhh, especializado en extracción de JSON estructurado a partir de texto largo y ruidoso. El modelo se ha construido para la Interfaze System One Extraction Challenge y está orientado a tareas de extracción de datos desde documentos como facturas escaneadas con OCR, extractos bancarios, hilos de correo electrónico y transcripciones de llamadas o reuniones. Se distribuye en formato FP8 con licencia Apache 2.0.

Con 8.953.803.264 parámetros (8,95B), el modelo conserva únicamente la torre de lenguaje de Qwen3.5-9B, eliminando la torre de visión y la cabeza MTP (multi-token prediction). La arquitectura es `Qwen3_5ForCausalLM` con una ventana de contexto nativa de 262K tokens, lo que lo hace adecuado para procesar documentos extensos en una sola pasada.

La innovación principal es el modo "System 1.5": antes de emitir el JSON, el modelo puede generar un scratchpad aritmético muy breve (100-300 tokens) dentro de etiquetas think cuando el esquema requiere sumas, recuentos o aritmética de fechas. Este comportamiento se aprendió mediante autoentrenamiento estilo STaR, seleccionando únicamente los scratchpads cuyo JSON final era validado como completamente correcto por el scorer SOB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (transformer decoder-only) |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (262K) |
| Tipos de cuantizacion | FP8 (pesos publicados en FP8) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer decoder-only, y se ha modificado eliminando la torre de visión y la cabeza de predicción multi-token (MTP), conservando exclusivamente el componente de lenguaje. El contexto nativo es de 262.144 tokens. El ajuste fino está orientado a una tarea concreta: la extracción de JSON restringido por esquema (schema-constrained JSON extraction).

El entrenamiento emplea una técnica de autoentrenamiento estilo STaR para el modo "System 1.5": se muestrean scratchpads aritméticos, se conservan únicamente aquellos cuyo JSON final es marcado como completamente correcto por el scorer SOB, y se reajusta el modelo sobre esa selección. El scratchpad nunca contiene llaves, de modo que el `extract_json` del scorer (json.loads y, en su defecto, búsqueda voraz de `{...}`) siempre recupera el JSON. La plantilla de chat abre siempre el bloque think, independientemente del valor de `enable_thinking` que envíe la petición, y la decodificación voraz (greedy) está configurada por defecto en `generation_config.json`. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Extracción de JSON estructurado a partir de texto largo y ruidoso (OCR de facturas, extractos bancarios, hilos de correo, transcripciones).
- Generación de texto y conversación multi-turno mediante chat completions.
- Razonamiento aritmético breve en scratchpad (sumas, recuentos, aritmética de fechas) dentro de etiquetas think, solo cuando el esquema lo requiere.
- Soporte de guiado de decodificación mediante `response_format` con json_schema (guided decoding), opcional.
- Compatibilidad con el parser de razonamiento `qwen3` en vLLM, que separa el scratchpad en `reasoning_content` y deja el contenido como JSON puro.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de visión: no (torre de visión eliminada).

## Casos de uso

- Extracción de datos de facturas con OCR: el modelo recibe el texto OCR ruidoso junto con un esquema JSON y devuelve los campos estructurados (importes, fechas, emisor, líneas de detalle), aprovechando el contexto de 262K tokens para procesar documentos completos sin fragmentar.
- Procesamiento de extractos bancarios: extracción de movimientos, saldos y conceptos a un esquema fijo, con scratchpad aritmético para calcular totales o recuentos cuando el esquema lo exige.
- Enriquecimiento de hilos de correo: a partir de conversaciones largas, extraer entidades, acuerdos, fechas y responsables en JSON validable, útil para pipelines de CRM o gestión documental.
- Transcripción de reuniones y llamadas: convertir transcripciones extensas en actas estructuradas (asistentes, decisiones, tareas, plazos) con salida JSON consumible por sistemas posteriores.
- Pipelines de automatización documental: integración en flujos ETL donde la salida debe ser JSON estricto y validable, con guided decoding para garantizar el cumplimiento del esquema.
- Ingesta de datos para analítica: normalización de documentos heterogéneos a un esquema común antes de cargarlos en bases de datos o almacenes analíticos.
- Despliegue en producción con vLLM: el modelo funciona directamente con `vllm serve`, y opcionalmente con especulación n-gram para reducir latencia en la generación del scratchpad y el JSON.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: los pesos en FP8 ocupan aproximadamente 9 GB (8,95B parámetros × 1 byte); el repositorio completo pesa 11 GB. A ello hay que sumar la caché KV, que con 262K tokens de contexto puede ser muy elevada.
- GPU recomendadas: para contexto completo de 262K se requiere una GPU con gran memoria (A100 80 GB, H100 80 GB o superior). Para contextos moderados, una RTX 4090 (24 GB) puede alojar los pesos FP8 con margen para caché KV limitada.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 16-24 GB de VRAM (RTX 4090, RTX 4080, etc.), siempre que se limite la longitud de contexto.
- Opciones de despliegue: vLLM (`vllm serve`), con soporte opcional de `--reasoning-parser qwen3` y `--speculative-config` con método ngram (prompt-lookup). No se mencionan otras opciones como llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles. La model card indica que la especulación con prompt-lookup es más rápida, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| System15-extract-9b-v4-fp8 | 8,95B | 262K | Extraccion JSON estructurado | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (base) | 9B aprox. | no disponible | Proposito general (lenguaje + vision) | no disponible | Hugging Face |
| Alternativas de extraccion JSON de 7-9B | no disponible | no disponible | Extraccion estructurada | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: está ajustado para extracción JSON con esquema; su rendimiento en tareas generales de conversación o generación libre puede degradarse respecto al Qwen3.5-9B original.
- Sin torre de visión: no puede procesar imágenes directamente; requiere texto OCR previo.
- El scratchpad aritmético está pensado para operaciones simples (sumas, recuentos, fechas); no debe esperarse razonamiento matemático complejo.
- La plantilla de chat abre siempre el bloque think, lo que puede afectar a integraciones que esperen JSON puro sin parser de razonamiento; se recomienda usar `--reasoning-parser qwen3` para separar el scratchpad.
- Riesgo de alucinación en campos no presentes en el texto de entrada; conviene validar la salida contra el esquema y contra el documento original.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda conservar los avisos de licencia y verificar las obligaciones de atribución.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SiddarthAhhh/system15-extract-9b-v4-fp8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Interfaze System One Extraction Challenge: no disponible (no se proporciona URL)

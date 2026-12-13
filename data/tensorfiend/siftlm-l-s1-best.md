# tensorfiend/SiftLM-L-S1-best

## Resumen

SiftLM-L-S1-best es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-9B, publicado por el usuario tensorfiend en Hugging Face. Se trata de un checkpoint fusionado en BF16, sin cuantización, entrenado específicamente para la tarea de extracción estructurada (structured extraction) a partir de documentos y conversaciones, con salida en JSON validable contra esquemas. El modelo fue preparado para el System One Extraction Challenge celebrado en Bengaluru en diciembre de 2026.

El modelo parte de la arquitectura de Qwen3.5-9B, un transformer denso de aproximadamente 9.400 millones de parámetros, y conserva sus capacidades generales de generación de texto y conversación, pero orienta su comportamiento hacia la producción de JSON directo y de baja latencia. La innovación principal del ajuste es el entrenamiento en modo "sin razonamiento" (zero-thinking), es decir, con `enable_thinking=False` y un cierre inmediato de las etiquetas think, para que la respuesta JSON se emita de forma directa y quede por debajo del límite de 30 segundos por petición que imponía el reto.

Es relevante ahora porque aborda un problema muy concreto de los pipelines de datos: convertir documentos heterogéneos (extractos bancarios, facturas, correos, transcripciones, informes) en estructuras JSON exactas y verificables, con agregaciones decimales calculadas de forma determinista. Su licencia Apache 2.0 y su formato safetensors lo hacen apto para uso comercial e integración en infraestructura propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-9B) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el checkpoint publicado esta en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 9.400 millones de parámetros que hereda la arquitectura y los pesos del Qwen3.5-9B (revisión fijada `c202236235762e1c871ad0ccb60c8ee5ba337b9a`). El ajuste se realizó en BF16 completo, con pérdida de entropía cruzada restringida a la completion (completion-only cross-entropy), lo que concentra el aprendizaje en la parte de salida estructurada y no en el prompt. El resultado se exportó como checkpoint fusionado, sin adaptadores ni cuantización, en un repositorio de 18,8 GB.

Los datos de entrenamiento combinan un conjunto independiente de extracción estructurada con licencia Apache 2.0 (`LiquidAI/structured-extraction`, limitado a 1.000 filas) y "mundos sintéticos" generados con verdad de referencia determinista en diez dominios: extractos bancarios, facturas GST, hilos de correo de compras B2B, llamadas de pedidos y soporte ASR, reuniones con múltiples hablantes, informes de laboratorio, manifiestos de envío, documentos web y de administración, y distractores multi-documento de 4K a 16K tokens. Las agregaciones se calcularon con `Decimal` exacto. El autor declara explícitamente que no se entrenó con `interfaze-ai/sob` en ninguna partición y que las 130 filas de `interfaze-ai/system-one-extraction` se reservaron para evaluación. La supervisión se hizo en modo dual sin razonamiento, forzando una salida JSON inmediata.

## Capacidades

- Extracción estructurada de información a partir de documentos y conversaciones, con salida en JSON.
- Generación de JSON conforme a esquemas (json-schema) y validación de campos.
- Procesamiento de agregaciones numéricas exactas mediante `Decimal` en los dominios entrenados.
- Manejo de distractores multi-documento en rangos de 4K a 16K tokens.
- Procesamiento de transcripciones ASR y reuniones con múltiples hablantes.
- Modo conversacional y de generación de texto heredado del modelo base Qwen3.5-9B.
- Salida directa sin razonamiento intermedio (etiquetas think cerradas de forma inmediata), orientada a baja latencia.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Extracción de datos de extractos bancarios: el modelo convierte movimientos, saldos y fechas en JSON estructurado, con agregaciones decimales exactas, lo que lo hace adecuado para conciliación contable automatizada.
- Procesamiento de facturas y documentos fiscales (GST): extracción de líneas de factura, importes e impuestos a estructuras validadas, útil en pipelines de contabilidad y cumplimiento.
- Análisis de hilos de correo de compras B2B: el modelo identifica pedidos, cantidades y condiciones dentro de conversaciones multi-turno, lo que permite alimentar sistemas de aprovisionamiento.
- Transcripción y estructuración de llamadas de pedidos y soporte (ASR): convierte el texto de la llamada en campos JSON concretos (pedido, incidencia, cliente), adecuado para centros de contacto que necesitan datos explotables.
- Actas de reuniones con múltiples hablantes: extrae acuerdos, responsables y acciones a partir de transcripciones, con soporte para contextos largos de hasta 16K tokens en los datos de entrenamiento.
- Digitalización de informes de laboratorio y manifiestos de envío: transforma documentos técnicos y logísticos en registros estructurados para bases de datos y sistemas de trazabilidad.
- Ingesta de documentos web y administrativos con distractores: el modelo está entrenado para discriminar información relevante en entornos con múltiples documentos, útil en procesos de enriquecimiento de datos a gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 19 GB solo para pesos, más memoria para el contexto y el runtime; en la práctica se recomienda al menos 24 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 10-11 GB; en 4 bits, en torno a 5-6 GB (estimaciones a partir del número de parámetros, no confirmadas por el autor).
- GPU recomendadas: A100 (40/80 GB) o H100 para despliegue en BF16 con contexto largo; RTX 4090 (24 GB) para BF16 con contextos moderados; RTX 3090 (24 GB) como alternativa.
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 en BF16 con margen ajustado, y con más holgura si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama para variantes cuantizadas; el checkpoint publicado es safetensors BF16, por lo que requiere conversión para formatos GGUF.
- Latencia y throughput: no disponibles; el autor indica que el entrenamiento busca respuestas por debajo de los 30 segundos por petición, pero no publica cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiftLM-L-S1-best | 9,41 B | No disponible | Extraccion estructurada JSON | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9,41 B | No disponible | Generacion de texto general | No disponible | Hugging Face |
| LiquidAI/structured-extraction | No disponible | No disponible | Dataset de extraccion estructurada | Apache 2.0 | Hugging Face |

La comparación con alternativas de la misma categoría (modelos especializados en extracción estructurada) no está disponible en la información proporcionada; el único punto de referencia directo es el modelo base del que deriva.

## Limitaciones y advertencias

- El modelo está especializado en extracción estructurada y JSON; su rendimiento en tareas generales de conversación o razonamiento abierto puede degradarse respecto al Qwen3.5-9B original.
- Los datos de entrenamiento son sintéticos y de dominio acotado (diez dominios); el comportamiento fuera de esos dominios no está validado.
- Riesgo de alucinación en campos no presentes en el documento de entrada; conviene validar la salida contra el esquema JSON y aplicar comprobaciones de integridad.
- El autor no publica datos de evaluación ni resultados de benchmarks, por lo que no hay evidencia cuantitativa de calidad.
- La longitud de contexto real no está especificada; los datos de entrenamiento llegan a 16K tokens, pero no se confirma el máximo soportado.
- Idiomas soportados no disponibles; el entrenamiento se describe en inglés, por lo que el rendimiento en castellano no está garantizado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y no hay evidencia de uso en producción.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y atribución correspondiente.
- El checkpoint se publica en BF16 sin cuantizar; para despliegues con poca VRAM será necesario cuantizar y validar de nuevo la calidad de extracción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tensorfiend/SiftLM-L-S1-best
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de extracción estructurada: https://huggingface.co/datasets/LiquidAI/structured-extraction
- Dataset de referencia del reto: https://huggingface.co/datasets/interfaze-ai/system-one-extraction
- Dataset excluido del entrenamiento: https://huggingface.co/datasets/interfaze-ai/sob

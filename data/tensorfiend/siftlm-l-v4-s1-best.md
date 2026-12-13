# tensorfiend/SiftLM-L-v4-S1-best

## Resumen

SiftLM-L-v4-S1-best es un ajuste fino (post-entrenamiento) del modelo base Qwen3.5-9B, desarrollado por el usuario tensorfiend para la System One Extraction Challenge celebrada en Bengaluru en diciembre de 2026. El modelo está especializado en extracción estructurada de información: convertir texto no estructurado (extractos bancarios, facturas, correos, transcripciones de llamadas, informes de laboratorio) en JSON conforme a un esquema predefinido. Su rasgo diferencial es el modo "system one": genera la salida JSON de forma directa e inmediata, sin cadenas de razonamiento intermedias, lo que lo hace adecuado para pipelines de extracción con latencia estricta.

Arquitectura transformer heredada de Qwen3.5-9B, con 9.409.813.744 parámetros únicos y pesos en BF16 sin cuantizar. El checkpoint se distribuye como safetensors fusionados (merged), sin adaptadores LoRA separados, con un tamaño de repositorio de 18,8 GB. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales más allá de las del modelo base.

Su relevancia es acotada pero específica: cubre el nicho de extracción estructurada determinista con salida JSON validable contra esquema, un caso de uso frecuente en automatización documental y back-office. No obstante, el modelo tiene cero descargas y cero likes en el momento de la ficha, y no se han publicado resultados de benchmarks en la información disponible, por lo que debe evaluarse empíricamente antes de adoptarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; cuantizaciones derivadas (GGUF, AWQ, GPTQ) no publicadas por el autor |
| Idiomas soportados | no disponible (la model card no los declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, checkpoint fusionado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B en la revisión fijada `c202236235762e1c871ad0ccb60c8ee5ba337b9a` y se ha post-entrenado en BF16 completo con pérdida de entropía cruzada restringida a la completación (completion-only cross-entropy), es decir, se optimiza únicamente sobre los tokens de salida JSON y no sobre el prompt. El resultado es un checkpoint fusionado exportado desde el adaptador `/runs/SiftLM-L-v4-S1/best`, sin cuantización.

Los datos de entrenamiento combinan dos fuentes: por un lado, el conjunto Apache 2.0 `LiquidAI/structured-extraction`, limitado a 1.000 filas; por otro, "mundos sintéticos" generados de forma determinista con verdad de referencia primero (ground-truth-first) en diez dominios, incluyendo extractos bancarios, facturas GST, hilos de correo de compras B2B, llamadas de pedido y soporte transcritas por ASR, reuniones con múltiples hablantes, informes de laboratorio, manifiestos de envío, documentos web y de administración, y distractores multi-documento de 4K a 16K tokens. Las agregaciones se calculan con `Decimal` exacto. La supervisión emplea un modo dual sin razonamiento: con `enable_thinking=False` y cierre inmediato vacío de etiquetas think bajo la plantilla por defecto, de modo que el modelo emite JSON directo por debajo del límite de 30 segundos por petición exigido en el reto.

Un dato relevante para evaluar el riesgo de contaminación: el autor declara cero entrenamiento sobre `interfaze-ai/sob` en cualquier split, y las 130 filas de `interfaze-ai/system-one-extraction` se mantienen reservadas para evaluación durante la iteración.

## Capacidades

- Extracción estructurada de texto a JSON conforme a esquema (json-schema), con salida directa sin cadena de razonamiento.
- Generación de texto y modo conversacional (pipeline text-generation, tag conversational).
- Procesamiento de documentos largos con distractores de hasta 4K–16K tokens según la descripción del dataset de entrenamiento.
- Extracción sobre dominios financieros y administrativos: extractos bancarios, facturas, informes de laboratorio, manifiestos.
- Procesamiento de transcripciones: llamadas ASR de pedidos y soporte, reuniones con múltiples hablantes.
- Cálculo de agregaciones exactas con `Decimal` en las salidas (según el diseño del entrenamiento).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo está diseñado explícitamente para extracción en un solo paso.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponibles; es un modelo de texto.

## Casos de uso

- Automatización de cuentas por cobrar y conciliación bancaria: el modelo convierte extractos bancarios en JSON estructurado con importes y fechas, y su entrenamiento con agregaciones en `Decimal` reduce errores de redondeo en los totales extraídos.
- Procesamiento de facturas y cumplimiento fiscal: extracción de campos de facturas GST a esquemas JSON validables, adecuado para pipelines de contabilidad que necesitan salida determinista y verificable.
- Triaje de correo de compras B2B: el modelo está entrenado sobre hilos de correo de procurement, por lo que puede extraer líneas de pedido, proveedores y condiciones de un hilo completo con contexto multi-turno.
- Post-procesamiento de transcripciones de contact center: extracción de pedidos y datos de soporte desde llamadas ASR, con salida JSON lista para insertar en un CRM.
- Digitalización de informes de laboratorio y manifiestos de envío: conversión de documentos técnicos a registros estructurados para sistemas LIMS o logísticos.
- Extracción en pipelines con SLA de latencia: al operar en modo system one con salida JSON directa por debajo de 30 segundos por petición, encaja en servicios síncronos de back-office donde un modelo con razonamiento extendido no cumpliría el tiempo de respuesta.
- Enriquecimiento de documentos web y administrativos: extracción de campos desde páginas y formularios administrativos hacia esquemas internos, incluyendo escenarios con múltiples documentos y distractores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no reporta métricas sobre MMLU, HumanEval, GSM8K ni sobre el conjunto de evaluación `interfaze-ai/system-one-extraction` en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18,8 GB solo para pesos, más overhead de KV cache y activaciones; en la práctica se recomienda un mínimo de 24 GB.
- En cuantización de 8 bits (no publicada por el autor, pero derivable con herramientas estándar): alrededor de 10 GB de pesos.
- En cuantización de 4 bits (derivada, no oficial): alrededor de 5-6 GB de pesos, lo que lo sitúa al alcance de GPUs de consumo con 8 GB o más.
- GPU recomendadas: A100 40/80 GB o H100 para despliegue en BF16 con concurrencia; RTX 4090 (24 GB) para BF16 en una sola GPU con batch pequeño; RTX 3090/4080 para cuantizaciones de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en BF16 con contexto moderado, y en GPUs de 8-12 GB con cuantización de 4-8 bits.
- Opciones de despliegue: vLLM y TGI para serving en BF16; llama.cpp u Ollama requieren generar previamente un GGUF, que el autor no publica; transformers con `enable_thinking=False` para integración directa.
- Latencia y throughput estimados: no disponibles; el único dato es el objetivo de diseño de menos de 30 segundos por petición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiftLM-L-v4-S1-best | 9,41 B | no disponible | Extraccion JSON system one | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen3.5-9B (base) | ~9 B | no disponible | Proposito general | no disponible en esta ficha | Hugging Face |
| LiquidAI/structured-extraction (dataset) | no aplica | no aplica | Conjunto de datos de extraccion | Apache 2.0 | Hugging Face |

No se dispone de información suficiente para comparar rendimiento con alternativas de la misma categoría; los datos de benchmarks y contexto del modelo base no se detallan en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta análisis de sesgo.
- Riesgo de alucinación: presente como en cualquier modelo generativo; la salida JSON debe validarse siempre contra el esquema y contra reglas de negocio antes de persistirla.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se declaran; el entrenamiento descrito está orientado a dominios y terminología en inglés (facturas GST, procurement, ASR), por lo que el rendimiento en castellano es incierto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-9B, que no se detalla en la información disponible.
- Madurez: cero descargas y cero likes, creado y actualizado el mismo día; no hay evidencia de uso en producción ni evaluaciones independientes.
- Especialización estrecha: el modo sin razonamiento y el entrenamiento completion-only lo hacen poco adecuado para tareas generales de conversación o razonamiento abierto.
- Dependencia de la plantilla: el comportamiento correcto asume `enable_thinking=False` y el cierre inmediato de etiquetas think bajo la plantilla por defecto; usar otra plantilla puede degradar la salida.
- Riesgo de sobreajuste a los dominios sintéticos descritos; la generalización a documentos reales de otros sectores no está verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tensorfiend/SiftLM-L-v4-S1-best
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de extracción estructurada: https://huggingface.co/datasets/LiquidAI/structured-extraction
- Conjunto de evaluación reservado: https://huggingface.co/datasets/interfaze-ai/system-one-extraction
- Conjunto excluido del entrenamiento: https://huggingface.co/datasets/interfaze-ai/sob

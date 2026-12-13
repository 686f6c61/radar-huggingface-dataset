# tensorfiend/SiftLM-L-v3-S1-best

## Resumen

SiftLM-L-v3-S1-best es un modelo de extracción estructurada desarrollado por tensorfiend, derivado mediante post-entrenamiento del modelo base Qwen/Qwen3.5-9B. Está especializado en la conversión de documentos y conversaciones en bruto (extractos bancarios, facturas, correos de compras, transcripciones de llamadas, informes de laboratorio) a JSON conforme a un esquema, dentro de lo que el autor denomina "System One Extraction Challenge" celebrado en Bengaluru en diciembre de 2026.

El modelo conserva la arquitectura del Qwen3.5-9B original, con 9.409.813.744 parámetros únicos exportados en safetensors BF16 sin cuantización. Se distribuye como un checkpoint fusionado (merged) independiente, no como un adaptador LoRA, lo que simplifica su despliegue directo con frameworks de inferencia estándar.

Su relevancia radica en la combinación de dos factores: por un lado, el entrenamiento con supervisión "zero-thinking" (modo dual con etiquetas think desactivadas) que fuerza la salida JSON directa en menos de 30 segundos por petición; por otro, la procedencia de datos declarada, que excluye explícitamente el conjunto de evaluación `interfaze-ai/sob` y reserva las 130 filas de `interfaze-ai/system-one-extraction` para validación durante el desarrollo, lo que aporta cierta trazabilidad metodológica poco habitual en modelos de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3.5-9B, sin dato explícito en la model card) |
| Tipos de cuantizacion | BF16 en origen; no se publican versiones GGUF/AWQ/GPTQ en el repo |
| Idiomas soportados | no disponible (la model card no declara idiomas; el corpus de entrenamiento incluye documentos en inglés y posibles mezclas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, checkpoint fusionado) |

## Arquitectura y entrenamiento

El modelo reutiliza la arquitectura del Qwen3.5-9B, un transformer denso de aproximadamente 9.400 millones de parámetros. El autor no detalla en la model card modificaciones estructurales sobre el base, por lo que se asume una arquitectura idéntica con los pesos post-entrenados para la tarea de extracción. El checkpoint se exporta fusionado desde el adaptador `/runs/SiftLM-L-v3-S1/best`, en precisión BF16 y sin cuantización.

El entrenamiento combina dos fuentes de datos: por un lado, el conjunto Apache 2.0 `LiquidAI/structured-extraction`, limitado a 1.000 filas; por otro, "mundos sintéticos" generados de forma determinista con verdad de referencia primero (ground-truth-first) en diez dominios: extractos bancarios, facturas GST, hilos de correo de compras B2B, llamadas de pedido y soporte ASR, reuniones multihablante, informes de laboratorio, manifiestos de envío, documentos web y de administración, y distractores multi-documento de entre 4K y 16K tokens. Las agregaciones se calculan con `Decimal` exacto, lo que reduce el ruido en campos numéricos. La pérdida es cross-entropy solo sobre la completación (completion-only) y se aplica supervisión en modo dual sin razonamiento: `enable_thinking=False` con cierre instantáneo de etiquetas think vacías bajo la plantilla por defecto, para forzar la emisión directa del JSON.

## Capacidades

- Extracción estructurada a JSON conforme a esquema (json-schema) a partir de texto libre y documentos.
- Procesamiento de documentos financieros y administrativos: extractos bancarios, facturas, manifiestos, informes de laboratorio.
- Extracción desde conversaciones: hilos de correo, llamadas de soporte transcritas (ASR) y reuniones multihablante.
- Manejo de contextos multi-documento con distractores de 4K a 16K tokens.
- Cálculo de agregaciones numéricas exactas mediante `Decimal` en los campos derivados.
- Salida directa sin cadena de razonamiento (modo zero-thinking), orientada a latencia baja.
- Generación de texto y modo conversacional heredados del base Qwen3.5-9B.
- Soporte de tool calling / function calling: no confirmado explícitamente en la model card; heredable del base pero sin validación publicada.
- Capacidades multilingües: no disponibles como dato declarado.

## Casos de uso

- Digitalización de extractos bancarios: el modelo recibe el texto de un extracto y devuelve JSON con movimientos, fechas, importes y saldos, aprovechando las agregaciones exactas con `Decimal` para evitar errores de redondeo en totales.
- Automatización de cuentas por pagar: extracción de campos de facturas GST (NIF, base imponible, IVA, total) para alimentar un ERP, con salida conforme a un esquema fijo y latencia inferior a 30 segundos por documento.
- Procesamiento de correos de compras B2B: conversión de hilos de correo multi-turno en registros estructurados de pedido (referencias, cantidades, plazos), usando la ventana de contexto del base para abarcar el hilo completo.
- Análisis de llamadas de soporte: transcripción ASR a JSON con motivo de contacto, producto, resolución y sentimiento declarado, apto para volcado a un data warehouse de atención al cliente.
- Actas de reuniones multihablante: extracción de acuerdos, responsables y fechas límite a partir de transcripciones, con salida estructurada lista para integrarse en herramientas de gestión de proyectos.
- Procesamiento de manifiestos de envío: conversión de documentos logísticos en registros con número de bultos, peso, origen y destino, para sistemas de trazabilidad.
- Ingesta de informes de laboratorio: normalización de resultados analíticos a un esquema JSON validable, útil en pipelines de datos clínicos o industriales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 18,8 GB solo para pesos (9.409.813.744 parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica se recomienda un mínimo de 24 GB.
- GPU profesionales recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB; permiten batch y contextos largos con holgura.
- GPU de consumo: una RTX 4090 (24 GB) puede alojar los pesos en BF16 con margen ajustado; una RTX 3090 (24 GB) queda al límite. Para contextos largos o concurrencia conviene cuantizar a 8 bits o usar varias GPU.
- Despliegue: vLLM y TGI son las opciones naturales para servir el checkpoint safetensors en BF16; llama.cpp u Ollama requerirían convertir los pesos a GGUF, paso no publicado por el autor.
- Latencia y throughput: no disponibles como cifras medidas; el autor declara un objetivo de menos de 30 segundos por petición, pero no aporta mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiftLM-L-v3-S1-best | 9,41 B | no disponible | Extraccion estructurada JSON | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-9B (base) | ~9,4 B | no disponible | Proposito general | Apache 2.0 | Hugging Face |
| LiquidAI/structured-extraction | no disponible | no disponible | Dataset de extraccion (no modelo) | Apache 2.0 | Hugging Face (dataset) |

La comparación con modelos de extracción estructurada de tamaño similar no puede completarse con los datos disponibles; el modelo base Qwen3.5-9B es la referencia más directa por herencia arquitectónica, y el dataset de LiquidAI es la fuente de datos citada, no un competidor.

## Limitaciones y advertencias

- Modelo de nicho con cero descargas y cero likes en el momento de la ficha: sin validación comunitaria ni reportes independientes de calidad.
- Riesgo de alucinación en campos no presentes en el documento fuente; la supervisión con datos sintéticos no garantiza robustez ante formatos reales fuera de los diez dominios entrenados.
- El conjunto de evaluación `interfaze-ai/system-one-extraction` (130 filas) se mantiene fuera del entrenamiento, pero no se publican métricas sobre él, por lo que el rendimiento real es desconocido.
- Idiomas soportados no declarados; el corpus parece centrado en inglés (facturas GST, correos B2B), lo que limita su uso fiable en castellano sin evaluación previa.
- Longitud de contexto no especificada en la model card; los distractores de entrenamiento llegan a 16K tokens, pero no se garantiza comportamiento correcto más allá.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de mantenimiento posterior (repo actualizado una sola vez) desaconseja su adopción en producción sin una evaluación propia.
- No se publican versiones cuantizadas (GGUF, AWQ, GPTQ), lo que encarece el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tensorfiend/SiftLM-L-v3-S1-best
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de extracción estructurada citado: https://huggingface.co/datasets/LiquidAI/structured-extraction
- Conjunto de evaluación reservado: https://huggingface.co/datasets/interfaze-ai/system-one-extraction
- Conjunto excluido del entrenamiento: https://huggingface.co/datasets/interfaze-ai/sob

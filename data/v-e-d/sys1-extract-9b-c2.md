# V-E-D/sys1-extract-9b-c2

## Resumen

sys1-extract-9b-c2 es un modelo de lenguaje de 8.950 millones de parámetros, ajustado a partir de Qwen/Qwen3.5-9B por el autor V-E-D, especializado en una tarea muy concreta: responder a una pregunta sobre un documento de negocio devolviendo un único objeto JSON que cumple un JSON Schema proporcionado. Los documentos objetivo son correos de empresa, facturas, extractos bancarios, nóminas y transcripciones de llamadas y reuniones. Fue construido para el Interfaze System 1 Extraction Challenge y se evalúa con el evaluador SOB del mismo proyecto.

El modelo es de tipo transformer, solo texto (se han eliminado el codificador visual y la cabeza de predicción multi-token del modelo base, lo que reduce el recuento de 9.650 a 8.950 millones de parámetros) y mantiene la ventana de contexto extendida del Qwen3.5 original, con un límite de servicio de 262.144 tokens en vLLM. Su relevancia actual radica en que aborda la extracción estructurada determinista en un formato de pesos ya cuantizado en FP8, con carga directa en vLLM sin flags adicionales.

La innovación práctica no está en la arquitectura, sino en el ajuste fino: un LoRA de rango 32 fusionado y promediado (model soup) sobre tres fine-tunes, entrenado en apenas 150 minutos sobre una H100 con datos sintéticos de documentos generados a partir de plantillas. El resultado es un modelo de extracción de bajo coste, licencia Apache 2.0 y latencia media de unos 2,4 segundos por petición en una RTX PRO 6000.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5, solo texto; sin codificador visual ni cabeza multi-token) |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (configurado en el ejemplo de servicio con vLLM) |
| Tipos de cuantizacion | FP8 (dynamic activations, bloques de peso 128x128) en proyecciones MLP, full-attention y linear-attention; embeddings, lm_head y norms en bf16 |
| Idiomas soportados | No disponible (entrenado con documentos en inglés con convenciones de negocio indias) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 11,0 GB) |
| Biblioteca | transformers |
| Modelo base | Qwen/Qwen3.5-9B |
| Pipeline | text-generation |
| Decodificacion recomendada | Greedy (temperatura 0), límite de salida de 2.048 tokens |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer decoder-only. Para esta variante se han eliminado el codificador visual y la cabeza de predicción multi-token, dejando un modelo estrictamente de texto de 8,95B parámetros. El ajuste se realizó con LoRA de rango 32 aplicado a todas las proyecciones de atención y MLP, con tasa de aprendizaje 2,5e-4 y un tiempo total de 150 minutos en una H100. Los adaptadores se fusionaron en los pesos base y posteriormente se aplicó un model soup: la media uniforme de tres fine-tunes distintos del mismo modelo base (ya fusionados), que obtuvo mejor puntuación que cualquiera de ellos por separado.

Los datos de entrenamiento son documentos sintéticos generados a partir de plantillas: correos con cambios de pedido, facturas, extractos bancarios, nóminas, llamadas de pedido y soporte, y reuniones de diseño de producto con ruido de speech-to-text. Aproximadamente un tercio incluía schemas que pedían listas. Uno de los fine-tunes promediados incorporó además 763 filas del split público de entrenamiento de texto de SOB. Las respuestas se escriben como JSON indentado, imitando el estilo propio del modelo base. No se usaron registros de evaluación ni de test para el entrenamiento. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Extracción estructurada: dada una pregunta y un JSON Schema sobre un documento, devuelve un único objeto JSON que cumple el schema.
- Generación de texto de un solo turno orientada a la tarea; el modo de razonamiento (etiquetas think) está desactivado por defecto en la plantilla de chat salvo que se active explícitamente.
- Cálculo de campos derivados: totales de pedido, sumas de facturas y algunos totales de extractos, escribiendo primero una línea corta de aritmética y después el JSON.
- Compatibilidad con decodificadores de salida estructurada (schema-enforced): bajo un decodificador de este tipo responde únicamente con el objeto JSON.
- Procesamiento de documentos de negocio en inglés: correos, facturas, extractos bancarios, nóminas, transcripciones de llamadas y reuniones, incluyendo ruido de speech-to-text.
- Manejo de schemas que solicitan listas (aproximadamente un tercio de los datos de entrenamiento).
- No soporta tool calling ni function calling según la información disponible.
- No soporta visión, audio ni otras modalidades: es un modelo solo de texto.
- Capacidades multilingües: no disponibles; el entrenamiento se centró en inglés con convenciones indias.

## Casos de uso

- Extracción de datos de facturas en un pipeline de cuentas a pagar: el modelo recibe el texto de la factura, una pregunta y el schema de campos (número, fecha, importe, proveedor) y devuelve el JSON listo para insertar en el ERP; su entrenamiento específico en facturas y su compatibilidad con decodificación estructurada lo hacen adecuado para este flujo.
- Procesamiento de nóminas para integración con sistemas de RR. HH.: dado el texto de una nómina y el schema de conceptos salariales, devuelve un objeto JSON con los campos normalizados, reduciendo el trabajo manual de transcripción.
- Conciliación de extractos bancarios: extrae movimientos y algunos totales de un extracto; conviene limitar el tamaño del documento porque los extractos largos con muchas transacciones son su punto más débil.
- Triaje de correos de pedido y soporte: a partir del cuerpo de un correo con cambios de pedido, extrae los campos estructurados (referencia, artículos, cantidades) para enrutarlos automáticamente al sistema de gestión de pedidos.
- Resumen estructurado de llamadas de soporte: convierte la transcripción con ruido de speech-to-text en un JSON con los campos definidos por el schema (motivo, resolución, datos del cliente), gracias a que fue entrenado con ese tipo de ruido.
- Actas de reuniones de diseño de producto: extrae decisiones, asistentes y acciones a partir de transcripciones de reunión en un formato JSON consumible por herramientas de gestión de proyectos.
- Servicio de extracción de bajo coste en producción: con FP8 y carga directa en vLLM, permite desplegar el modelo en una sola GPU con una latencia media de 2,4 segundos por petición, adecuado para APIs de extracción con volumen moderado.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card indica únicamente que el modelo fue puntuado en el conjunto oculto del Interfaze System 1 Extraction Challenge y remite a la tabla de clasificación de Interfaze. El único dato de rendimiento publicado es la latencia media de aproximadamente 2,4 segundos por petición en una RTX PRO 6000 con vLLM.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 11,0 GB con pesos FP8 y componentes en bf16; se necesita algo más de esa cifra para el runtime (KV cache y overhead de vLLM).
- GPU recomendadas: H100 (usada en el entrenamiento), RTX PRO 6000 (usada para medir latencia) y, en general, GPU con soporte FP8.
- GPU de consumo: cabe en GPUs consumer con al menos 16 GB de VRAM si el backend soporta FP8; no se especifican modelos concretos en la información disponible.
- Opciones de despliegue: vLLM es el backend documentado (`vllm serve V-E-D/sys1-extract-9b-c2 --max-model-len 262144`), con carga sin flags adicionales. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente 2,4 segundos por petición de media en una RTX PRO 6000 con vLLM. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| V-E-D/sys1-extract-9b-c2 | 8,95B | 262.144 tokens | Extracción JSON con schema | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-9B (base) | 9,65B | No disponible | Modelo generalista multimodal | No disponible en la información | Hugging Face |
| Otros modelos de extracción estructurada | No disponible | No disponible | Extracción JSON | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos ni de otros modelos de extracción estructurada en la información proporcionada, por lo que la comparación cuantitativa con alternativas no está disponible.

## Limitaciones y advertencias

- Los extractos bancarios largos con muchas transacciones son su punto más débil: los totales que suman decenas de filas suelen ser incorrectos.
- Entrenado con documentos en inglés y convenciones de negocio indias (rupia ₹, lakh, GST); otros formatos y convenciones están menos probados.
- Riesgo de alucinación en campos calculados: el modelo escribe una línea de aritmética antes del JSON, lo que puede producir totales plausibles pero erróneos.
- El modo de razonamiento está desactivado por defecto; activarlo cambia el comportamiento de salida y no está documentado para esta variante.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo base Qwen3.5-9B puede tener sus propias condiciones que conviene verificar.
- Modelo de un solo turno y tarea única: no está pensado para conversación general, tool calling ni agentes multi-paso.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni informes independientes de calidad.
- No se han publicado resultados de benchmarks en la información disponible, por lo que el rendimiento real fuera del conjunto oculto del challenge no está verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/V-E-D/sys1-extract-9b-c2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Evaluador SOB: https://github.com/InterfazeAI/sob

# Suraj527/Qwen3.5-9B-StructExtract

## Resumen

Qwen3.5-9B-StructExtract es un ajuste fino (fine-tuning) del modelo Qwen/Qwen3.5-9B de Alibaba, publicado por el usuario Suraj527 en Hugging Face. Se trata de una exportación solo de texto del modelo base, en la que se han fusionado los pesos de un adaptador LoRA entrenado específicamente para la extracción de datos estructurados: convertir documentos en JSON que cumple un esquema predefinido. El codificador de visión del modelo original se ha eliminado, por lo que el checkpoint resultante es puramente lingüístico.

El modelo conserva los 8.953.803.264 parámetros de la parte de texto del Qwen3.5-9B original, pero cuantiza los pesos lineales a FP8 por tensor con activaciones dinámicas, mientras que los embeddings, la cabeza de salida y el resto de tensores no cuantizados permanecen en BF16. Esta decisión reduce el espacio en disco (el repositorio ocupa 11 GB) y acelera la inferencia en GPUs con soporte nativo de FP8, manteniendo la calidad numérica del modelo base.

Su relevancia práctica radica en que está especializado en una tarea muy concreta y de gran demanda en producción: la extracción de información de documentos con salida JSON validada mediante decodificación restringida por esquema. Además, la plantilla de chat incluida desactiva el modo de razonamiento (las etiquetas think) por defecto, lo que simplifica el despliegue con vLLM y evita la necesidad de parsers de razonamiento adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), exportación solo texto con LoRA fusionado |
| Parametros totales | 8.953.803.264 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | FP8 por tensor (pesos lineales) con activaciones dinámicas; BF16 en embeddings, cabeza de salida y tensores no cuantizados |
| Idiomas soportados | No disponible (heredados del modelo base Qwen3.5-9B, sin detalle en la model card) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3.5-9B, un transformer decoder-only de la familia Qwen3.5 de Alibaba. Sobre este modelo base se aplicó un ajuste fino supervisado (SFT) con LoRA sobre datos sintéticos de extracción documento-a-JSON, etiquetados de forma programática. Posteriormente, los pesos del adaptador LoRA se fusionaron en los pesos del modelo, y los pesos lineales se cuantizaron a FP8 por tensor con escalas de peso en FP32 (248 valores, 992 bytes adicionales). El codificador de visión del modelo original se ha eliminado por completo, de modo que el checkpoint resultante es exclusivamente de texto.

La innovación técnica más destacable no está en la arquitectura, sino en el pipeline de despliegue: la plantilla de chat incluida desactiva el modo de razonamiento por defecto, y el modelo está pensado para usarse junto con decodificación restringida por esquema (schema-constrained decoding) en vLLM, de forma que la salida siempre cumple la estructura JSON solicitada. No se especifican en la model card el número de tokens de entrenamiento, la composición exacta del dataset sintético ni si se aplicaron técnicas de RLHF o DPO adicionales.

## Capacidades

- Extracción de información de documentos a JSON: tarea principal para la que fue entrenado, con salida validada contra un esquema proporcionado por el usuario.
- Generación de texto general: conserva las capacidades del Qwen3.5-9B original al estar fusionado sobre él.
- Salida estructurada con decodificación restringida: compatible con `response_format` de tipo `json_schema` con `strict: true` en la API compatible con OpenAI.
- Modo de razonamiento desactivado por defecto: la plantilla de chat desactiva las etiquetas think, por lo que no requiere parser de razonamiento.
- Soporte de conversación multi-turno: la model card lo etiqueta como `conversational`.
- Capacidades multilingües: no detalladas en la información disponible, aunque presumiblemente heredadas del modelo base.
- Tool calling / function calling: no documentado explícitamente en la model card.
- Capacidades de visión: eliminadas en esta exportación (el codificador de visión se omite).
- Capacidades de audio: no disponibles.

## Casos de uso

- Extracción de datos de facturas: el modelo convierte el texto de una factura en un JSON con campos como `invoice_id` y `total`, usando un esquema estricto y temperatura 0 para maximizar la consistencia. Es el caso de uso de referencia documentado en la model card.
- Procesamiento de documentos financieros a escala: integrado en un pipeline con vLLM, permite procesar lotes de recibos, extractos o albaranes y obtener registros estructurados listos para una base de datos, reduciendo el trabajo manual de digitalización.
- Enriquecimiento de datos para RAG: antes de indexar documentos en un sistema de recuperación, el modelo puede extraer metadatos estructurados (fechas, entidades, importes) que luego se usan como filtros o campos de búsqueda.
- Automatización de back-office: extracción de campos de contratos, pólizas o formularios administrativos con validación de esquema, lo que permite derivar los valores a sistemas ERP o CRM con menor riesgo de formato inválido.
- Generación de datasets sintéticos etiquetados: dado que fue entrenado con datos sintéticos etiquetados programáticamente, puede emplearse para etiquetar documentos no vistos y generar nuevos conjuntos de datos de entrenamiento o evaluación.
- APIs de extracción como servicio: desplegado con vLLM y la API compatible con OpenAI, se puede exponer como endpoint interno que recibe texto y un esquema JSON y devuelve el objeto extraído, con validación posterior en el cliente.
- Preprocesado para agentes: un agente que necesite interpretar documentos puede usar este modelo como paso previo de estructuración, convirtiendo texto libre en JSON que el agente consume de forma fiable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos FP8 y resto en BF16, el checkpoint ocupa aproximadamente 11 GB en disco, por lo que la VRAM necesaria ronda los 12-14 GB para el modelo en memoria, más el espacio para la caché KV según la longitud de contexto.
- GPU recomendadas: GPUs con soporte nativo de FP8 (H100, H200, L40S, A100 con kernels compatibles) para aprovechar la cuantización; también funciona en GPUs Ampere o superiores con conversión interna.
- GPU de consumo: cabe en GPUs consumer con 16 GB o más de VRAM (RTX 4080, RTX 4090, RTX 5080/5090), especialmente si se reduce la longitud de contexto o se aplica cuantización adicional.
- Opciones de despliegue: vLLM (probado con la versión 0.35.0 según la model card), con servidor compatible con la API de OpenAI. Otras opciones como llama.cpp, Ollama o TGI no están documentadas para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada; dependen de la GPU, la longitud de contexto y el tamaño del esquema de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-StructExtract | 8.953.803.264 | 32.768 | Extraccion documento-a-JSON con LoRA fusionado y FP8 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B (texto + vision) | No disponible | Modelo generalista multimodal | Apache-2.0 | Hugging Face |
| Alternativas especializadas en extraccion JSON de 7-9B | No disponible | No disponible | Extraccion estructurada | Variable | No disponible |

La comparación directa con otros modelos especializados en extracción JSON de tamaño similar no está disponible en la información proporcionada. Frente al Qwen3.5-9B base, este checkpoint elimina la visión, cuantiza a FP8 y añade la especialización en salida estructurada, a costa de perder generalidad y capacidades multimodales.

## Limitaciones y advertencias

- Riesgo de valores incorrectos: la propia model card advierte de que, aunque la decodificación restringida garantiza la estructura JSON, los valores extraídos pueden ser erróneos y deben validarse para el uso previsto.
- Datos de entrenamiento sintéticos: el ajuste se realizó sobre datos sintéticos etiquetados programáticamente, lo que puede introducir un sesgo de distribución respecto a documentos reales y reducir la generalización a formatos no vistos.
- Sin visión: el codificador de visión se ha eliminado, por lo que no puede procesar imágenes de documentos; solo texto.
- Idiomas no documentados: la model card no detalla los idiomas soportados, por lo que el rendimiento multilingüe debe validarse empíricamente.
- Modo de razonamiento desactivado: la plantilla de chat desactiva las etiquetas think por defecto; si se necesita razonamiento explícito, habría que modificarla, lo que puede afectar al comportamiento esperado.
- Cuantización FP8: la cuantización de pesos lineales puede introducir pequeñas degradaciones numéricas frente al modelo en BF16, especialmente en tareas sensibles a la precisión.
- Licencia Apache-2.0: permite uso comercial, pero al ser un derivado del Qwen3.5-9B conviene revisar las condiciones del modelo base y citar correctamente la autoría.
- Modelo con cero descargas y cero likes en el momento de la consulta: no hay evidencia comunitaria de uso en producción ni informes independientes de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suraj527/Qwen3.5-9B-StructExtract
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/c202236235762e1c871ad0ccb60c8ee5ba337b9a/LICENSE

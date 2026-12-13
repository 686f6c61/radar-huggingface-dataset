# Suraj527/Qwen3.5-9B-StructExtract-bf16-r2

## Resumen

Qwen3.5-9B-StructExtract-bf16-r2 es un modelo derivado de Qwen/Qwen3.5-9B, publicado por el usuario Suraj527 en Hugging Face. Se trata de una exportación solo de texto del modelo base, en la que se han fusionado los pesos de un adaptador LoRA entrenado mediante SFT para la tarea de extracción de datos estructurados: convertir documentos en JSON conforme a un esquema. El codificador de visión del modelo base se ha eliminado, por lo que el resultado es un modelo puramente lingüístico de 8.953.803.264 parámetros.

La relevancia de esta variante radica en su especialización: en lugar de un modelo generalista, ofrece un comportamiento afinado para producir salidas JSON válidas a partir de documentos, con todos los tensores en BF16 y sin cuantización. El modelo se distribuye con una plantilla de chat que desactiva el modo de razonamiento (etiquetas think) por defecto, y con valores de generación pensados para decodificación greedy en vLLM (temperatura 0, top_k 1, límite de 2.048 tokens de salida).

La licencia es Apache-2.0, heredada del modelo base, y los pesos se almacenan en safetensors. El repositorio ocupa 17,9 GB, coherente con un modelo de casi 9.000 millones de parámetros en bfloat16. No se han publicado datos de benchmarks ni información sobre idiomas soportados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, variante text-only; tipo `qwen3_5_text`) |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 65.536 tokens en el ejemplo de servicio con vLLM (`--max-model-len 65536`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | BF16 (bfloat16) sin cuantizacion en el repositorio; cuantizaciones posteriores no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una exportación solo de texto de Qwen/Qwen3.5-9B, con la arquitectura transformer propia de la familia Qwen3.5 (etiqueta `qwen3_5_text`). El codificador de visión del modelo base se ha omitido, de modo que el resultado conserva únicamente los parámetros del modelo de lenguaje, que suman 8.953.803.264. Todos los tensores están en BF16, sin cuantización, y se almacenan en formato safetensors.

El entrenamiento consistió en un ajuste fino supervisado (SFT) mediante LoRA sobre datos sintéticos de extracción documento-a-JSON, etiquetados de forma programática. Los pesos del adaptador LoRA se han fusionado con los del modelo base para producir esta exportación. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO. La plantilla de chat incluida modifica el comportamiento por defecto del modelo base al desactivar el modo de razonamiento (etiquetas think), y los valores de generación recomendados usan temperatura 0 y top_k 1 para decodificación greedy en vLLM, con un límite de 2.048 tokens de salida.

## Capacidades

- Generación de texto y extracción de información estructurada a partir de documentos.
- Producción de salida JSON conforme a un esquema proporcionado, con soporte de modo JSON-object.
- Ajuste específico para la tarea documento-a-JSON mediante LoRA fusionado.
- Modo de razonamiento (etiquetas think) desactivado por defecto en la plantilla de chat incluida.
- Compatibilidad con el cliente OpenAI y con endpoints compatibles (`endpoints_compatible`).
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión: no disponibles (el codificador de visión se ha omitido).

## Casos de uso

- Extracción de datos de facturas: el modelo convierte el texto de una factura en un JSON con campos como `invoice_id` y `total`, tal como muestra el ejemplo de la model card, validando después los valores extraídos.
- Procesamiento de documentos financieros a escala: con decodificación greedy y modo JSON-object, se puede integrar en pipelines por lotes que normalizan documentos heterogéneos a un esquema común.
- Digitalización de formularios y contratos: extracción de campos clave a JSON para su carga en bases de datos o sistemas de gestión documental.
- Enriquecimiento de datos en ETL: uso del modelo como paso de transformación que convierte texto no estructurado en registros estructurados antes de su almacenamiento.
- Automatización de back office: generación de JSON conforme a esquemas internos para alimentar sistemas de contabilidad o ERP, con validación posterior de los valores.
- Servicio de extracción como API: despliegue con vLLM y exposición mediante un endpoint compatible con OpenAI en modo JSON-object para que otras aplicaciones soliciten extracciones bajo demanda.
- Preprocesamiento para RAG o análisis: conversión de documentos a JSON estructurado que luego se indexa o se consulta con mayor precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 18 GB solo para los pesos (8,95 mil millones de parámetros × 2 bytes), más overhead de KV cache y activaciones; se recomienda al menos 24 GB para contextos moderados.
- Para la ventana completa de 65.536 tokens, la KV cache aumenta de forma significativa y puede requerir GPUs de mayor memoria (A100 80 GB, H100 80 GB) o tensor parallelism.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para producción con contexto largo; RTX 4090 (24 GB) puede alojar los pesos en BF16 con contexto limitado.
- Cabe en GPU de consumo: RTX 4090 (24 GB) en BF16 con margen ajustado; otras GPU de 24 GB o más podrían ser viables, aunque no se confirma en la información disponible.
- Opciones de despliegue: vLLM (recomendado en la model card, con `--max-model-len 65536`); otras opciones como llama.cpp, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-StructExtract-bf16-r2 | 8.953.803.264 | hasta 65.536 (ejemplo vLLM) | Extraccion documento-a-JSON (LoRA fusionado) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (modelo base) | no disponible | no disponible | Modelo generalista multimodal (incluye vision) | Apache-2.0 | Hugging Face |
| Alternativas de extraccion estructurada de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables especializados en extracción estructurada de este tamaño en la información proporcionada.

## Limitaciones y advertencias

- Los valores extraídos pueden ser incorrectos aunque la salida sea JSON válido; la propia model card advierte de que deben validarse para el uso previsto.
- Riesgo de alucinación en la extracción: el modo JSON-object solo restringe el formato, no garantiza la veracidad de los datos.
- El modelo es solo de texto; no conserva las capacidades de visión del modelo base.
- El modo de razonamiento (etiquetas think) está desactivado por defecto en la plantilla de chat, lo que puede afectar a tareas que se beneficien de razonamiento explícito.
- Idiomas soportados no disponibles; no se puede garantizar un rendimiento multilingüe.
- Licencia Apache-2.0 heredada del modelo base, que permite uso comercial; conviene revisar los términos del modelo base original.
- Modelo derivado con pocas descargas y sin benchmarks publicados; su robustez en producción no está validada de forma independiente.
- El repositorio ocupa 17,9 GB en BF16, lo que limita su despliegue en hardware con poca memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suraj527/Qwen3.5-9B-StructExtract-bf16-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/c202236235762e1c871ad0ccb60c8ee5ba337b9a/LICENSE

# perfect7614/qwen3.5-9b-sys1-v10

## Resumen

Qwen3.5-9b-sys1-v10 es un ajuste fino de tipo extraction fine-tune sobre el modelo Qwen/Qwen3.5-9B, publicado por el usuario perfect7614 en Hugging Face. Se trata de una conversión text-only del modelo original: el autor ha eliminado el codificador de visión y la cabeza MTP (multi-token prediction) del Qwen3.5-9B, dejando únicamente el decoder de lenguaje, y ha aplicado un entrenamiento LoRA posteriormente fusionado en pesos BF16. El resultado es un modelo de 8.953.803.264 parámetros (aproximadamente 8,95 mil millones) con licencia Apache 2.0.

El modelo está orientado a tareas de extracción de información estructurada a partir de documentos y conversaciones: hilos de correo con pedidos, transcripciones de llamadas telefónicas, facturas GST, extractos bancarios y documentos generales. Según la model card, el entrenamiento se realizó con datos generados programáticamente con respuestas exactas calculadas, más aproximadamente 180 transcripciones y documentos sintéticos etiquetados por modelos mayores (Gemini 4 Neon y otros). No se utilizaron filas del Structured Output Benchmark ni del conjunto de práctica de los organizadores.

La relevancia de este modelo es acotada: se presenta como una entrada a un desafío denominado "System One Extraction Challenge" y no cuenta con descargas ni likes en el momento de la consulta. Su interés técnico radica en ser un ejemplo de conversión text-only de un modelo multimodal con eliminación de componentes (vision encoder y MTP head) y un ajuste fino orientado a extracción estructurada, cargable en vLLM estándar sin `trust_remote_code`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (transformer decoder-only, conversión text-only del Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 (BF16, sin cuantizar) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos BF16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, del que se ha eliminado el codificador de visión y la cabeza MTP (multi-token prediction), conservando el decoder de lenguaje bajo la clase `Qwen3_5ForCausalLM`. El ajuste fino se realizó mediante LoRA y posteriormente se fusionó en los pesos BF16, de modo que el repositorio contiene un checkpoint denso estándar de 8.953.803.264 parámetros. Al no requerir `trust_remote_code`, el modelo carga en vLLM de serie, lo que simplifica su despliegue en infraestructura existente.

Los datos de entrenamiento descritos en la model card consisten en hilos de correo de pedidos, transcripciones de llamadas telefónicas, facturas GST, extractos bancarios y documentos generales generados programáticamente con respuestas exactas calculadas, complementados con aproximadamente 180 transcripciones y documentos sintéticos etiquetados por modelos mayores (Gemini 4 Neon y otros). No se emplearon filas del Structured Output Benchmark ni del conjunto de práctica de los organizadores del desafío. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; tampoco se documentan innovaciones técnicas adicionales más allá de la conversión text-only y la fusión del LoRA.

## Capacidades

- Generación de texto y conversación multi-turno, con plantilla de chat que responde directamente sin modo thinking por defecto.
- Extracción de información estructurada de documentos: pedidos en hilos de correo, facturas GST, extractos bancarios y documentos generales.
- Procesamiento de transcripciones de llamadas telefónicas para extraer datos concretos.
- Decodificación greedy por defecto según `generation_config.json`, orientada a respuestas deterministas.
- Carga en vLLM estándar sin `trust_remote_code`.
- Capacidades de visión: eliminadas en esta conversión (el codificador de visión fue retirado del modelo base).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: la plantilla de chat responde directamente sin thinking por defecto; no se documenta un modo thinking explícito.

## Casos de uso

- Extracción de datos de pedidos en correo electrónico: el modelo puede procesar hilos de correo con pedidos y devolver los campos estructurados (referencias, cantidades, importes) gracias al entrenamiento específico sobre este tipo de documentos con respuestas exactas calculadas.
- Procesamiento de facturas GST: adecuado para pipelines de contabilidad que necesitan extraer importes, bases imponibles y datos fiscales de facturas, un dominio presente explícitamente en el dataset de entrenamiento.
- Análisis de extractos bancarios: extracción de movimientos, saldos y conceptos para conciliación contable o generación de informes financieros automatizados.
- Transcripción y estructuración de llamadas: el modelo fue entrenado con transcripciones de llamadas telefónicas, por lo que puede convertir conversaciones en registros estructurados para CRM o atención al cliente.
- Automatización de back-office documental: clasificación y extracción de campos de documentos generales en flujos de digitalización, aprovechando la naturaleza determinista de la decodificación greedy por defecto.
- Despliegue en producción con vLLM: al cargar sin `trust_remote_code` en vLLM estándar, puede integrarse en servicios de inferencia existentes con pesos BF16 y sin pasos de conversión adicionales.
- Evaluación comparativa de extracción estructurada: como entrada a un desafío de extracción, sirve como referencia para comparar estrategias de ajuste fino sobre modelos base de ~9B en tareas de extracción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 17,9 GB solo para pesos (8,95 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; se recomienda al menos 24 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 9 GB para pesos; en 4 bits, alrededor de 4,5 GB para pesos (estimaciones teóricas, no documentadas por el autor).
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para BF16 con contexto moderado; GPU consumer de 16 GB o menos requerirían cuantización no documentada en el repo.
- Cabe en GPU consumer: sí en RTX 4090 (24 GB) en BF16 para contextos moderados; en GPUs de 16 GB solo mediante cuantización, que no se distribuye en el repositorio.
- Opciones de despliegue: vLLM (soporte nativo sin `trust_remote_code`); llama.cpp, Ollama y TGI no están documentados para este checkpoint y requerirían conversión a GGUF u otros formatos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| perfect7614/qwen3.5-9b-sys1-v10 | 8,95 B | no disponible | Apache 2.0 | Hugging Face, 0 descargas | Fine-tune de extracción text-only sobre Qwen3.5-9B |
| Qwen/Qwen3.5-9B | no disponible | no disponible | no disponible en la informacion | Hugging Face (modelo base) | Modelo original multimodal con vision encoder y MTP head |
| Alternativas de ~9B para extracción estructurada | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de benchmarks para comparar rendimiento |

No se dispone de datos de benchmarks ni de especificaciones completas de modelos alternativos en la información proporcionada, por lo que la comparación de rendimiento no está disponible.

## Limitaciones y advertencias

- El modelo es una conversión text-only: no procesa imágenes, ya que el codificador de visión fue eliminado del modelo base.
- Sin descargas ni likes en el momento de la consulta, lo que implica ausencia de validación comunitaria y de reportes independientes de calidad.
- El autor no documenta la longitud de contexto, los idiomas soportados ni el número de tokens de entrenamiento, lo que dificulta planificar su uso en producción.
- Riesgo de alucinación inherente a los modelos de ~9B, especialmente en extracción de campos no presentes en el documento; el entrenamiento con respuestas exactas calculadas puede no cubrir la variabilidad de documentos reales.
- Los datos de entrenamiento incluyen etiquetas generadas por modelos mayores (Gemini 4 Neon y otros), lo que puede introducir errores heredados de esos modelos.
- La decodificación greedy por defecto puede producir salidas repetitivas o poco diversas en tareas generativas abiertas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni documentación sobre sesgos o limitaciones idiomáticas.
- No se documentan variantes cuantizadas, por lo que el despliegue en hardware limitado requiere conversión manual y validación propia.
- El modelo está orientado a un desafío específico de extracción; su rendimiento fuera de ese dominio no está evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/perfect7614/qwen3.5-9b-sys1-v10
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B

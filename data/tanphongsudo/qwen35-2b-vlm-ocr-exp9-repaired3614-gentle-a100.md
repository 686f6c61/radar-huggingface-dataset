# tanphongsudo/qwen35-2b-vlm-ocr-exp9-repaired3614-gentle-a100

## Resumen

El modelo `qwen35-2b-vlm-ocr-exp9-repaired3614-gentle-a100` es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario tanphongsudo. Está especializado en extracción estructurada de documentos vietnamitas, con soporte para generación de JSON guiado por esquema (Part 1) e inducción de esquema (Part 2). Se distribuye como un modelo multimodal de tipo image-text-to-text, lo que indica que procesa imágenes de documentos y produce texto estructurado.

El modelo tiene 2.213.241.664 parámetros (aproximadamente 2,2 mil millones) y se distribuye en formato safetensors con pesos fusionados en bfloat16 (merged 16-bit). Su propósito es resolver tareas de OCR y extracción de información de documentos en vietnamita, un nicho con pocos modelos especializados disponibles públicamente.

Es relevante por su tamaño compacto (2B), que permite despliegue en hardware modesto, y por su enfoque específico en un idioma y una tarea (document extraction) donde los modelos generalistas suelen fallar. Sin embargo, la información pública disponible es muy limitada: no hay datos de benchmarks, licencia ni especificaciones detalladas de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.5-2B |
| Parametros totales | 2.213.241.664 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16; se desconoce si existen GGUF/AWQ) |
| Idiomas soportados | Vietnamita (vi), ingles (en) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (merged 16-bit, bfloat16) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3.5-2B, un transformer multimodal de aproximadamente 2,2 mil millones de parámetros. El ajuste fino se realizó sobre la revisión fijada `15852e8c16360a2fea060d615a32b45270f8a8fc` del modelo base. Según la model card, el entrenamiento corresponde a la configuración "Exp9 llm_only r16 gentle" con los siguientes hiperparámetros: learning rate de 8e-5, weight decay de 0,10, dropout de 0,10, semilla 2026, y fusión con alpha=1,00. El dataset de entrenamiento se denomina "HTML30_repaired+V2" con 3614 ejemplos, y se menciona una resolución nativa de 16,78 MP para el procesamiento de imágenes.

La anotación "llm_only" sugiere que el ajuste se aplicó únicamente a la componente de lenguaje del modelo, manteniendo congelado el codificador visual. No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Extracción estructurada de documentos: generación de JSON guiado por esquema a partir de imágenes de documentos vietnamitas.
- Inducción de esquema: capacidad de inferir la estructura de un documento sin esquema previo (Part 2 del entrenamiento).
- OCR y comprensión de imágenes: procesamiento de imágenes de documentos con resolución nativa de hasta 16,78 MP.
- Generación de texto conversacional: el tag "conversational" indica soporte para diálogo multi-turno.
- Multilingüismo limitado: vietnamita e inglés.
- Procesamiento image-text-to-text: entrada de imagen y texto, salida de texto estructurado.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- No se documenta modo thinking ni capacidades de audio.

## Casos de uso

- Digitalización de facturas y recibos vietnamitas: el modelo puede recibir una imagen de factura y generar un JSON con campos como fecha, importe, proveedor e impuestos, gracias a su entrenamiento en esquema guiado.
- Extracción de datos de formularios administrativos: adecuado para procesar documentos oficiales vietnamitas y convertirlos en registros estructurados para bases de datos.
- Procesamiento de contratos y documentos legales: con su capacidad de inducción de esquema, puede identificar cláusulas y partes contratantes sin un esquema predefinido.
- Automatización de entrada de datos en sistemas ERP/CRM: integración en pipelines que reciben imágenes de documentos y necesitan campos estructurados para su registro.
- Análisis de documentos históricos o archivales en vietnamita: su resolución de 16,78 MP permite trabajar con escaneos de alta calidad.
- Asistente de extracción en atención al cliente: conversaciones multi-turno donde el usuario sube una imagen de documento y el modelo responde con los datos extraídos o solicita aclaraciones.
- Preprocesamiento para pipelines de RAG: convertir documentos vietnamitas en JSON estructurado antes de indexarlos en un sistema de recuperación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,4 GB solo para pesos (2,2B parámetros × 2 bytes), más overhead de activaciones y caché KV; se estiman 6-8 GB en total para contexto moderado.
- GPU recomendadas: NVIDIA A100 (mencionada en el nombre del modelo), H100, o GPUs consumer con al menos 8 GB de VRAM.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB o superiores. En cuantización de 8 bits podría caber en 6 GB; en 4 bits, en 4-5 GB.
- Opciones de despliegue: transformers (nativo), vLLM (si soporta la arquitectura Qwen3.5), TGI, llama.cpp/Ollama (requiere conversión a GGUF, no disponible en el repo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| qwen35-2b-vlm-ocr-exp9 (este) | 2,2B | No disponible | vi, en | No disponible | OCR/extracción documentos vietnamitas |
| Qwen/Qwen3.5-2B (base) | ~2B | No disponible | Multilingüe | No disponible | Modelo generalista multimodal |
| Donut (OCR-free) | ~200M | No disponible | Multilingüe | MIT | OCR/document understanding |
| LayoutLMv3 | ~130M | 512 tokens | Multilingüe | CC BY-NC-SA 4.0 | Document understanding |

La comparativa es limitada porque no se dispone de datos de rendimiento del modelo evaluado ni de alternativas especializadas en vietnamita. El modelo base Qwen3.5-2B es la referencia más directa, pero se desconoce su rendimiento en tareas de extracción estructurada en vietnamita.

## Limitaciones y advertencias

- Licencia no disponible: no se puede determinar si el uso comercial está permitido; es imprescindible contactar con el autor antes de usarlo en producción.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su calidad frente a alternativas; el nombre "exp9" sugiere un experimento, no un modelo validado.
- Sesgos desconocidos: al ser un fine-tuning sobre un dataset específico (HTML30_repaired+V2, 3614 ejemplos), puede heredar sesgos del corpus y del modelo base.
- Riesgo de alucinación: en tareas de extracción estructurada, puede generar campos JSON con valores inventados si la imagen es de baja calidad o el esquema no se ajusta al documento.
- Cobertura lingüística limitada: solo vietnamita e inglés; no se garantiza un rendimiento aceptable en otros idiomas.
- Contexto desconocido: se desconoce la longitud máxima de contexto, lo que limita la planificación para documentos largos.
- Modelo experimental: el sufijo "exp9-repaired3614-gentle-a100" y las 0 descargas indican que es un artefacto de investigación sin validación comunitaria.
- Sin soporte documentado de tool calling ni agentes: no apto para pipelines que requieran function calling.
- Formato único: solo safetensors en bfloat16; no hay GGUF ni cuantizaciones listas para usar, lo que obliga a convertirlo para despliegue en CPU o GPUs de baja VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-exp9-repaired3614-gentle-a100
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Revisión fijada del modelo base: 15852e8c16360a2fea060d615a32b45270f8a8fc
- Configuración de envío: `submission_config.json` en el repositorio

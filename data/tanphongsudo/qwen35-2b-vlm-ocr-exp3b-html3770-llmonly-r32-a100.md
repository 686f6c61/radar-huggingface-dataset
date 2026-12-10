# tanphongsudo/qwen35-2b-vlm-ocr-exp3b-html3770-llmonly-r32-a100

## Resumen

El modelo `tanphongsudo/qwen35-2b-vlm-ocr-exp3b-html3770-llmonly-r32-a100` es un ajuste fino (fine-tuning) de tipo merged en precisión de 16 bits sobre `Qwen/Qwen3.5-2B`, desarrollado por el usuario tanphongsudo. Está orientado a la extracción estructurada de documentos en vietnamita, en concreto a dos tareas: extracción guiada por esquema (schema-guided JSON) y inducción de esquemas (schema induction). Se trata de un modelo de visión-lenguaje (VLM) de tipo image-text-to-text, es decir, acepta imágenes de documentos y produce texto estructurado.

El modelo parte de la arquitectura Qwen3.5 (etiqueta `qwen3_5` en Hugging Face) con aproximadamente 2.213 millones de parámetros totales (2,2 B), lo que lo sitúa en la gama de modelos pequeños desplegables en hardware modesto. El ajuste se realizó mediante LoRA con rango 32 (r32) y posteriormente se fusionó (merged) en un checkpoint bfloat16 de 16 bits, con un tamaño de repositorio de 4,4 GB. El nombre interno del experimento ("exp3b", "html3770", "llmonly", "a100") sugiere un entrenamiento sobre un conjunto de datos de aproximadamente 3.770 muestras relacionadas con HTML y una ejecución en GPU A100.

Su relevancia actual radica en el nicho que cubre: la digitalización y extracción de información de documentos vietnamitas con salida JSON estructurada, una tarea con poca cobertura en modelos abiertos de pequeño tamaño. No obstante, el modelo tiene cero descargas y cero likes en el momento de redactar esta ficha, y la información publicada es muy escasa, por lo que muchas especificaciones deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer multimodal image-text-to-text, etiqueta `qwen3_5`) |
| Parametros totales | 2.213.241.664 (2,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en bfloat16 (merged 16-bit); no se publican GGUF ni otras cuantizaciones |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |
| Modelo base | Qwen/Qwen3.5-2B (revision fijada 15852e8c16360a2fea060d615a32b45270f8a8fc) |
| Tipo de ajuste | LoRA r32 fusionado (merged bf16, alpha=1.00) |
| Tamano del repositorio | 4,4 GB |
| Tarea (pipeline) | image-text-to-text |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `Qwen/Qwen3.5-2B`, un transformer multimodal de tipo vision-lenguaje que procesa pares imagen-texto y genera texto. El ajuste fino se realizó mediante LoRA con rango 32 sobre el modelo base, y posteriormente los pesos del adaptador se fusionaron en el checkpoint base para producir un modelo merged en bfloat16 con alpha=1.00. El nombre del experimento indica una variante "llm_only" (entrenamiento centrado en la parte de lenguaje) con datos etiquetados como "HTML30+V2" y "3770" muestras, y una resolución nativa de imagen de 16,78 MP.

No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset, ni si se aplicaron técnicas de RLHF, DPO o decodificación especulativa. La model card únicamente documenta la configuración de exportación y remite a `submission_config.json` para los metadatos de la entrega, sin detallar hiperparámetros ni procedimiento de evaluación.

## Capacidades

- Extracción estructurada de documentos: genera JSON guiado por un esquema predefinido (Part 1 Schema-Guided JSON).
- Inducción de esquemas: infiere la estructura de un documento a partir de su contenido (Part 2 Schema Induction).
- Procesamiento de imágenes de documentos (OCR implícito) con entrada image-text-to-text.
- Generación de texto conversacional en vietnamita e inglés.
- Soporte de tool calling / function calling: no disponible en la información publicada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información publicada.
- Capacidades multilingües: limitadas a vietnamita e inglés según los metadatos.
- Capacidades especiales (modo thinking, audio, visión general): visión para documentos; no se documentan otras.

## Casos de uso

- Digitalización de facturas y recibos vietnamitas: el modelo recibe la imagen del documento y devuelve un JSON con los campos solicitados (importe, fecha, proveedor), lo que permite alimentar sistemas contables sin transcripción manual.
- Extracción de datos de formularios administrativos: dado un esquema de campos, el modelo rellena la estructura a partir de la imagen escaneada, adecuado para trámites con plantillas fijas.
- Inducción de esquemas en documentos desconocidos: cuando no existe un esquema previo, el modelo puede proponer la estructura de campos del documento, útil en pipelines de ingesta de documentos heterogéneos.
- Procesamiento de documentos HTML convertidos a imagen: el nombre del experimento ("html3770") sugiere entrenamiento con documentos renderizados, por lo que encaja en la extracción de contenido de páginas web o correos renderizados.
- Asistencia a la digitalización de archivos históricos o administrativos en vietnamita: al ser un modelo pequeño (2,2 B), puede desplegarse en local para procesar lotes de documentos sin enviar datos sensibles a servicios externos.
- Prototipado rápido de pipelines OCR+JSON: su tamaño reducido permite iterar en entornos con una sola GPU, sirviendo como base para validar la viabilidad de un flujo de extracción antes de escalar a modelos mayores.
- Extracción bilingüe vi/en en documentos mixtos: para documentos que combinan texto en vietnamita e inglés, el modelo cubre ambos idiomas según sus metadatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 4,4-5 GB solo para los pesos, más memoria para el procesador de visión y el KV cache; se recomienda al menos 8-12 GB para trabajar con imágenes de resolución alta.
- GPU recomendadas: A100 (usada en el entrenamiento según el nombre del modelo), H100 para producción de alto throughput, L40S o RTX 4090 para despliegue individual.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090); en 8 GB puede requerir cuantización o reducción de resolución de imagen.
- Opciones de despliegue: transformers (librería declarada), servidores compatibles con endpoints; vLLM, llama.cpp u Ollama no están confirmados para esta arquitectura y formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| tanphongsudo/qwen35-2b-vlm-ocr-exp3b-html3770-llmonly-r32-a100 | 2,2 B | no disponible | vi, en | no disponible | Fine-tuning OCR/extracción de documentos |
| Qwen/Qwen3.5-2B (modelo base) | 2,2 B | no disponible | multilingüe (no detallado) | según Qwen (no verificada aquí) | Modelo generalista image-text-to-text |
| Otros VLM pequeños para OCR (p. ej. variantes de Qwen2-VL 2B) | ~2 B | no disponible | multilingüe | variable | Alternativas generalistas, sin especialización en vietnamita |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Información muy escasa: la model card no documenta dataset, hiperparámetros, evaluación ni limitaciones; cualquier uso en producción requiere validación propia.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe verificarse antes de desplegar.
- Riesgo de alucinación: como todo modelo generativo, puede inventar campos o valores en el JSON de salida, especialmente con documentos de baja calidad o esquemas ambiguos.
- Cobertura idiomática limitada a vietnamita e inglés; no se garantiza un rendimiento correcto en castellano u otros idiomas.
- Longitud de contexto no documentada: no se puede asegurar el manejo de documentos extensos o conversaciones multi-turno largas.
- Modelo de nicho con cero descargas y cero likes: no hay evidencia de uso comunitario ni de robustez probada.
- El ajuste "llm_only" sugiere que la parte de visión pudo no haberse entrenado, lo que puede limitar la calidad del OCR en imágenes complejas.
- Resolución nativa de 16,78 MP: imágenes de mayor resolución pueden requerir preprocesado y degradar la calidad de extracción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-exp3b-html3770-llmonly-r32-a100
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de metadatos de la entrega: `submission_config.json` dentro del repositorio del modelo
- Paper, blog o demo adicionales: no disponibles en la información proporcionada

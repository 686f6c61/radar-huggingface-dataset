# tanphongsudo/qwen35-2b-vlm-ocr-s1200-ep1-wise045-hires

## Resumen

El modelo `tanphongsudo/qwen35-2b-vlm-ocr-s1200-ep1-wise045-hires` es un ajuste fino (fine-tuning) del modelo base `Qwen/Qwen3.5-2B` de Alibaba Qwen, publicado por el usuario tanphongsudo en Hugging Face. Está especializado en extracción estructurada de documentos en vietnamita, concretamente en dos tareas: extracción guiada por esquema (schema-guided JSON) y inducción de esquema (schema induction). Se distribuye como un modelo multimodal de tipo image-text-to-text, es decir, recibe imágenes de documentos y genera texto estructurado.

El modelo parte de una arquitectura Qwen3.5 de 2B parámetros y se ha fusionado (merged) en precisión de 16 bits (bfloat16) tras aplicar un adaptador LoRA con la técnica WiSE-FT (lora_scale=0.45). El repositorio ocupa 4,4 GB y contiene 2.213.241.664 parámetros reales según los pesos en safetensors. Está pensado para pipelines de digitalización y extracción de datos de documentos vietnamitas, un nicho con poca cobertura en modelos abiertos.

Su relevancia actual radica en que cubre una tarea concreta (OCR estructurado en vietnamita) sobre un modelo base pequeño y desplegable en hardware modesto, lo que facilita su integración en flujos de producción de bajo coste. No obstante, la información pública disponible es muy limitada: la model card es escueta, no hay benchmarks publicados y el repositorio no registra descargas ni interacciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (image-text-to-text), ajuste fino con LoRA fusionado (merged bf16) |
| Parametros totales | 2.213.241.664 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo distribuye pesos en bfloat16; no se documentan otras cuantizaciones) |
| Idiomas soportados | Vietnamita (vi), ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (merged, bfloat16) |
| Modelo base | Qwen/Qwen3.5-2B (revision fijada 15852e8c16360a2fea060d615a32b45270f8a8fc) |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 4,4 GB |
| Preprocesador | preprocessor_config nativo, longest_edge=16777216 |
| Tecnica de fusion | WiSE-FT con lora_scale=0.45 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3.5-2B, un transformer multimodal de 2B parámetros que procesa pares imagen-texto y genera texto. El autor ha fusionado los pesos del adaptador LoRA con los del modelo base mediante WiSE-FT (Weight-Space Ensembling for Fine-Tuning), con un factor de escala de 0,45, y ha exportado el resultado en bfloat16. La model card menciona una configuración de "Scale-1200 EP1" con "LLM-only 96 layers", lo que sugiere un entrenamiento de una época (epoch 1) sobre un conjunto de datos de escala 1200, aunque no se detalla la composición exacta del dataset ni el número de tokens utilizados.

No se dispone de información sobre el proceso de entrenamiento más allá de lo indicado: no se documenta si hubo RLHF, DPO u otras fases de alineación, ni la composición del corpus de entrenamiento. El preprocesador nativo está configurado con un `longest_edge` de 16.777.216, lo que apunta a un procesamiento de imágenes de alta resolución, coherente con la etiqueta "hires" del nombre del modelo. No se describen innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto multimodal: recibe imágenes de documentos y genera texto, incluyendo JSON estructurado.
- Extracción guiada por esquema: produce salidas JSON ajustadas a un esquema predefinido (schema-guided JSON).
- Inducción de esquema: infiere la estructura de un documento a partir de la imagen (schema induction).
- OCR de documentos vietnamitas: orientado a digitalización y extracción de datos de documentos en vietnamita.
- Soporte bilingüe vi/en según los metadatos del repositorio.
- Capacidad conversacional (etiqueta "conversational" en los tags).
- Compatibilidad con endpoints (etiqueta "endpoints_compatible").
- No se documenta soporte explícito de tool calling, function calling, agentes o modo thinking.

## Casos de uso

- Digitalización de facturas y recibos en vietnamita: el modelo puede recibir la imagen de una factura y devolver un JSON con campos como fecha, importe, proveedor y líneas de detalle, gracias a su especialización en extracción guiada por esquema.
- Extracción de datos de formularios administrativos: adecuado para procesar documentos oficiales vietnamitas y convertirlos en registros estructurados listos para bases de datos.
- Inducción de esquema en documentos desconocidos: cuando no se conoce la estructura de un documento, el modelo puede inferir los campos presentes y proponer un esquema, útil en flujos de ingesta de documentos heterogéneos.
- Procesamiento de documentos de alta resolución: la configuración "hires" del preprocesador permite manejar imágenes de gran tamaño, útil para escaneos de calidad o documentos densos en texto.
- Pipelines de OCR en producción de bajo coste: al tratarse de un modelo de 2B parámetros en bf16, puede desplegarse en hardware modesto y servir como componente de extracción en sistemas de gestión documental.
- Enriquecimiento de archivos históricos vietnamitas: digitalización de colecciones de documentos en vietnamita para su indexación y búsqueda posterior.
- Integración en flujos de atención al cliente con documentos: extracción de datos de imágenes enviadas por usuarios (capturas, facturas) para su procesamiento automatizado en vietnamita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bfloat16 ocupan aproximadamente 4,4 GB, por lo que se necesitan al menos 6-8 GB de VRAM para inferencia con overhead, dependiendo de la longitud de contexto y la resolución de imagen.
- GPU recomendadas: tarjetas con 8 GB o más de VRAM, como RTX 3060/4060, RTX 4070, RTX 4090; para mayor throughput, A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en modelos con 8 GB o más de VRAM en bf16; con cuantización a 8 bits o 4 bits (si se generan pesos GGUF/AWQ, no documentados) cabría en GPUs de 4-6 GB.
- Opciones de despliegue: transformers (librería indicada en el repo); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, aunque al ser un modelo transformers estándar podría adaptarse.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Especialidad |
|---|---|---|---|---|---|
| tanphongsudo/qwen35-2b-vlm-ocr-s1200-ep1-wise045-hires | 2,2B | No disponible | vi, en | No disponible | OCR y extracción estructurada en vietnamita |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | Multilingüe | No disponible | Modelo base multimodal generalista |
| Otros modelos OCR/VLM de ~2B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Información pública muy escasa: la model card no detalla dataset, hiperparámetros de entrenamiento ni proceso de alineación, lo que dificulta evaluar su robustez.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su rendimiento frente a alternativas.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es un riesgo importante para producción.
- Cobertura lingüística limitada a vietnamita e inglés; no se garantiza buen rendimiento en castellano u otros idiomas.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en extracción de campos no presentes en el documento.
- Especialización estrecha: su uso fuera de OCR y extracción estructurada en vietnamita puede dar resultados pobres.
- Repositorio sin descargas ni interacciones: no hay evidencia de validación por parte de la comunidad.
- El modelo es un merged de LoRA con escala 0,45; el comportamiento puede diferir del modelo base de forma no documentada.
- No se documentan cuantizaciones alternativas, lo que limita el despliegue en hardware muy restringido sin trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-s1200-ep1-wise045-hires
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio del autor: no disponible
- Paper o blog: no disponible
- Demo: no disponible

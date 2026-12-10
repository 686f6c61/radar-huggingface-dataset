# tanphongsudo/qwen35-2b-vlm-ocr-exp11b-v5mix-structloss-a100

## Resumen

El modelo `tanphongsudo/qwen35-2b-vlm-ocr-exp11b-v5mix-structloss-a100` es un ajuste fino (fine-tuning) de tipo vision-language (VLM) desarrollado por el usuario tanphongsudo a partir del modelo base `Qwen/Qwen3.5-2B`. Está especializado en la extracción estructurada de documentos en vietnamita, concretamente en dos tareas: extracción guiada por esquema (Schema-Guided JSON, "Part 1") e inducción de esquema (Schema Induction, "Part 2"). El modelo se distribuye como un checkpoint fusionado en 16 bits (`bfloat16`).

El modelo resuelve el problema de convertir documentos visuales (imágenes de formularios, tablas y documentos escaneados) en JSON estructurado, un caso de uso típico en digitalización documental y automatización de procesos. Con 2.213.241.664 parámetros totales y un tamaño de repositorio de 4,4 GB, se posiciona como un modelo compacto orientado a OCR y extracción de información, no a razonamiento general.

Es relevante ahora por su enfoque en vietnamita, un idioma con menor cobertura en modelos VLM de propósito general, y por su pipeline de entrenamiento específico (pérdida contrastiva con ramificación de árbol JSON). No obstante, la información publicada es muy escasa: la model card es mínima y no incluye benchmarks, licencia ni detalles de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (VLM) basado en Qwen3.5-2B; detalles de la arquitectura visual no disponibles |
| Parametros totales | 2.213.241.664 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos distribuidos en `bfloat16` (16 bits); no se documentan otras cuantizaciones |
| Idiomas soportados | Vietnamita (vi), ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (checkpoint fusionado, 16 bits) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` (revisión fijada `15852e8c16360a2fea060d615a32b45270f8a8fc`) y se exporta como checkpoint fusionado (`merged`) en `bfloat16`. La arquitectura subyacente es un transformer multimodal de tipo image-text-to-text, aunque la model card no detalla la composición del encoder visual ni el número de capas o dimensión oculta.

El entrenamiento corresponde a una etapa 2 ("Stage-2") con una innovación técnica concreta: "JSON Tree-Branching + Contrastive Margin Loss", con hiperparámetros `branch_w=3.0`, `margin_w=0.5` y `margin=2.0`. El ajuste se inicializó en caliente (warm-start) desde un experimento previo (Exp10) sobre datos estructurales emparejados "V5" limpios y sin recortes, más una repetición (replay) de datos "V4" limpios: 1620 registros, tasa de aprendizaje `lr=2e-5`, configuración `S0` y resolución de 16,78 megapíxeles. No se especifica el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto e imagen-a-texto (pipeline `image-text-to-text`).
- OCR y extracción de información de documentos visuales.
- Extracción guiada por esquema: generación de JSON estructurado a partir de un esquema predefinido.
- Inducción de esquema: inferencia de la estructura de un documento sin esquema previo.
- Soporte bilingüe vietnamita-inglés.
- Capacidad conversacional (etiqueta `conversational`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, audio): no disponibles en la información proporcionada.

## Casos de uso

- Digitalización de formularios administrativos vietnamitas: el modelo recibe la imagen del formulario y devuelve un JSON con los campos extraídos según un esquema predefinido, adecuado para sustituir la introducción manual de datos.
- Procesamiento de facturas y recibos: extracción de importes, fechas y datos del emisor en formato estructurado, aprovechando su especialización en documentos vietnamitas.
- Inducción de esquema en documentos desconocidos: cuando no existe un esquema previo, el modelo infiere la estructura del documento (Part 2) y facilita la creación de plantillas de extracción posteriores.
- Enriquecimiento de pipelines de RAG documental: conversión de documentos escaneados a JSON estructurado antes de indexarlos en una base de datos vectorial.
- Automatización de back-office en banca o seguros: extracción de datos de solicitudes y contratos escaneados en vietnamita para alimentar sistemas internos.
- Procesamiento por lotes de archivos históricos: al ser un modelo de 2B parámetros, puede ejecutarse en GPUs de gama media para digitalizar grandes volúmenes de documentos sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un modelo de 2,2B parámetros en `bfloat16`, se estiman aproximadamente 4,4 GB solo para los pesos; con overhead de activaciones y del encoder visual, el consumo real será superior (no cuantificado en la información disponible).
- GPU recomendadas: el nombre del repositorio sugiere entrenamiento en A100; para inferencia, una GPU con al menos 8-12 GB de VRAM debería ser suficiente en 16 bits (estimación, no confirmada por el autor).
- Cabe en GPU de consumo: probablemente sí en tarjetas con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4090), aunque no hay confirmación oficial.
- Opciones de despliegue: `transformers` (librería declarada); compatibilidad con vLLM, llama.cpp, Ollama o TGI no está documentada. La etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| tanphongsudo/qwen35-2b-vlm-ocr-exp11b-v5mix-structloss-a100 | 2,21B | No disponible | vi, en | No disponible | Especializado en extracción documental vietnamita |
| Qwen/Qwen3.5-2B (modelo base) | ~2B | No disponible | Multilingüe | No disponible | Modelo generalista sin especialización OCR |
| Alternativas OCR/VLM de 2B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas específicas de la misma categoría (VLM de ~2B para OCR). Los datos del modelo base se limitan a su identificador y revisión.

## Limitaciones y advertencias

- La model card es mínima: no se documentan sesgos, datos de entrenamiento completos ni evaluación de calidad.
- Riesgo de alucinación inherente a los modelos generativos; en extracción documental puede inventar campos o valores no presentes en la imagen.
- Especialización estrecha: el modelo está ajustado para extracción documental en vietnamita; su rendimiento en otras tareas o idiomas será presumiblemente inferior al del modelo base.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia del modelo base Qwen3.5-2B antes de usarlo en producción.
- Longitud de contexto no documentada: no se puede garantizar el procesamiento de documentos muy extensos o de múltiples páginas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su precisión frente a alternativas.
- Modelo con 0 descargas y 1 like en el momento de la consulta: ecosistema y soporte comunitario prácticamente inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-exp11b-v5mix-structloss-a100
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Revisión fijada del modelo base: `15852e8c16360a2fea060d615a32b45270f8a8fc`
- Metadatos de la submission: `submission_config.json` en el repositorio del modelo

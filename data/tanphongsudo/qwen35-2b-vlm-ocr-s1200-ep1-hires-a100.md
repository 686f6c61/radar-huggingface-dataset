# tanphongsudo/qwen35-2b-vlm-ocr-s1200-ep1-hires-a100

## Resumen

El modelo `tanphongsudo/qwen35-2b-vlm-ocr-s1200-ep1-hires-a100` es un ajuste fino (fine-tuning) de tipo merged en precisión de 16 bits sobre el modelo base `Qwen/Qwen3.5-2B` de Alibaba Qwen, publicado por el usuario tanphongsudo. Está especializado en extracción estructurada de documentos en vietnamita mediante OCR y generación de JSON guiado por esquema (Part 1 Schema-Guided JSON) e inducción de esquemas (Part 2 Schema Induction). Es, por tanto, un modelo de imagen a texto (image-text-to-text) orientado a un dominio muy concreto: digitalización y estructuración de documentos vietnamitas.

El modelo conserva la arquitectura multimodal del Qwen3.5-2B original (un transformer multimodal con torre de visión y un LLM de 96 capas, según la model card) y ha sido fusionado en bfloat16 con técnicas de WiSE-FT (lora_scale=1.00). Con 2.213.241.664 parámetros reales en safetensors y un tamaño de repositorio de 4.4 GB, es un modelo compacto, apto para despliegue en hardware modesto, pero con un alcance funcional deliberadamente estrecho: OCR y extracción de documentos en vietnamita e inglés.

Su relevancia es limitada y muy específica: no es un modelo generalista ni un competidor de los grandes VLM, sino una herramienta de dominio para pipelines de document AI en vietnamita. No tiene descargas ni likes en el momento de la ficha, lo que indica que es un experimento o una entrega de un reto/competición más que un modelo de producción consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM), base Qwen3.5-2B, LLM de 96 capas |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (preprocessor_config con longest_edge=16777216 para visión) |
| Tipos de cuantizacion | solo se distribuye en bfloat16 (merged 16-bit); no hay GGUF ni otras publicadas |
| Idiomas soportados | vietnamita (vi) e inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (merged bf16) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` (revisión fijada `15852e8c16360a2fea060d615a32b45270f8a8fc`) y se ha ajustado para tareas de extracción documental. La model card indica que se trata de una exportación de tipo `merged` en bfloat16, con un LLM de 96 capas y fusión de un adaptador LoRA mediante WiSE-FT con `lora_scale=1.00`. Se incluye el `preprocessor_config` nativo completo con `longest_edge=16777216`, lo que sugiere que el pipeline de visión admite imágenes de muy alta resolución, coherente con el sufijo `hires` del nombre y con el uso de OCR sobre documentos.

No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. El nombre del modelo (`s1200-ep1`) sugiere un entrenamiento de 1200 pasos o muestras y una sola época, así como un entorno de entrenamiento en A100 (`a100`), pero estos extremos no están confirmados en la model card. La innovación principal declarada es el ajuste específico para extracción estructurada en vietnamita con esquemas guiados, no una innovación arquitectónica propia.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de imágenes de documentos.
- OCR y extracción de texto estructurado en vietnamita e inglés.
- Generación de JSON guiado por esquema (schema-guided JSON) para extracción de campos.
- Inducción de esquemas (schema induction) a partir de documentos no estructurados.
- Procesamiento de imágenes de alta resolución (preprocessor con longest_edge muy elevado).
- Conversacional (tag `conversational`), aunque el foco es la extracción documental.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a vietnamita e inglés.
- Capacidades especiales (thinking mode, audio, etc.): no disponibles en la información proporcionada.

## Casos de uso

- Digitalización de facturas y recibos vietnamitas: el modelo puede recibir la imagen de una factura y devolver un JSON con campos como fecha, importe, emisor e IVA, gracias a su ajuste en schema-guided JSON.
- Extracción de datos de formularios administrativos: adecuado para convertir formularios escaneados en vietnamita en registros estructurados listos para bases de datos.
- Procesamiento de documentos de identidad y contratos: el ajuste en inducción de esquemas permite inferir la estructura de documentos no tabulados y extraer entidades.
- Pipeline de document AI en back office: integrable con transformers para lotes de documentos escaneados, con la ventaja de un modelo de 2.2B parámetros que cabe en GPUs de consumo.
- Enriquecimiento de archivos históricos digitalizados: OCR en vietnamita con salida estructurada para indexación y búsqueda posterior.
- Prototipado rápido de extracción documental: al ser un modelo pequeño y merged en bf16, permite iterar en local sin infraestructura de gran escala.
- Evaluación comparativa en retos de document extraction: útil como baseline especializado en vietnamita frente a modelos generalistas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 4.5-5 GB solo para pesos, más overhead de activaciones y de la torre de visión; se recomienda al menos 8-12 GB para imágenes de alta resolución.
- GPU recomendadas: A100 (entorno de entrenamiento declarado), así como L4, L40S, A10G o RTX 4090 para inferencia.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090 y GPUs con 12 GB o más; en 8 GB puede requerir reducción de resolución de imagen.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles (tag `endpoints_compatible`); vLLM, llama.cpp, Ollama o TGI no están confirmados para esta arquitectura multimodal concreta.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tanphongsudo/qwen35-2b-vlm-ocr-s1200-ep1-hires-a100 | 2.213.241.664 | no disponible | OCR y extracción documental en vietnamita | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-2B (base) | ~2.2B | no disponible | VLM generalista | no disponible | Hugging Face |
| Otros VLM de ~2B para OCR | no disponible | no disponible | OCR/document AI | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables verificados en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo de dominio muy estrecho: entrenado para extracción documental en vietnamita; su rendimiento fuera de ese ámbito no está garantizado.
- Idiomas limitados a vietnamita e inglés; no se declara soporte para castellano.
- Licencia no disponible: no puede asumirse uso comercial sin verificar los términos del modelo base Qwen3.5-2B y del autor.
- Riesgo de alucinación en la generación de JSON: puede inventar campos o valores si el esquema o la imagen son ambiguos; se recomienda validación posterior.
- Sin datos de benchmarks ni de evaluación publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- Sin descargas ni likes: modelo reciente o experimental, sin validación comunitaria.
- Solo se distribuye en bf16 merged; no hay cuantizaciones GGUF ni versiones ligeras publicadas.
- El ajuste de una sola época (ep1) y 1200 pasos sugiere un entrenamiento corto; posible infraajuste o sobreajuste al conjunto de entrenamiento.
- La ventana de contexto del LLM no está declarada; el valor `longest_edge=16777216` corresponde al preprocesador de imagen, no al contexto textual.

## Enlaces

- Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-s1200-ep1-hires-a100
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Revisión fijada del base: 15852e8c16360a2fea060d615a32b45270f8a8fc
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información disponible.

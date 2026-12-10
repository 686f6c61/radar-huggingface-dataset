# tanphongsudo/qwen35-2b-vlm-ocr-exp3-html3770-wise055

## Resumen

El modelo `tanphongsudo/qwen35-2b-vlm-ocr-exp3-html3770-wise055` es un ajuste fino (fine-tuning) de tipo merged en bfloat16 del modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario tanphongsudo. Está especializado en extracción estructurada de documentos vietnamitas, concretamente en dos tareas: generación de JSON guiado por esquema (Part 1 Schema-Guided JSON) e inducción de esquemas (Part 2 Schema Induction). Combina capacidades de visión y lenguaje (image-text-to-text) con OCR, por lo que procesa imágenes de documentos y produce salidas estructuradas.

Con 2.213.241.664 parámetros (aproximadamente 2,2 mil millones), el modelo se posiciona en la gama compacta de VLMs, lo que facilita su despliegue en hardware modesto. El repositorio ocupa 4,4 GB en formato safetensors. Su relevancia radica en ser un modelo pequeño y especializado para un nicho concreto (documentos vietnamitas), lo que puede resultar útil para pipelines de digitalización y extracción de datos en ese idioma.

La información pública disponible es escasa: el repositorio no registra descargas ni interacciones, y la model card se limita a indicar la configuración de exportación y una línea de metadatos de entrenamiento. No se detallan datos sobre el dataset, el proceso de entrenamiento ni resultados de evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (hereda de Qwen/Qwen3.5-2B; tag `qwen3_5`) |
| Parámetros totales | 2.213.241.664 (~2,2 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | vietnamita (vi), inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (merged 16-bit, bfloat16) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del base `Qwen/Qwen3.5-2B` (revisión fijada `15852e8c16360a2fea060d615a32b45270f8a8fc`), exportado como merged en bfloat16. La etiqueta `qwen3_5` y la pipeline `image-text-to-text` indican que se trata de un modelo de visión-lenguaje de la familia Qwen 3.5, con capacidad para procesar imágenes y texto. No se dispone de detalles sobre el número de capas, dimensión oculta, mecanismo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa.

Respecto al entrenamiento, la model card incluye una línea de metadatos: "Exp3 llm_full r32 HTML30+V2 3770 merged bf16 WiSE alpha=0.55 native 16.78MP S0". De ella se deduce un ajuste fino con LoRA de rango 32 (`r32`), entrenamiento completo del LLM (`llm_full`), una mezcla de datos denominada HTML30+V2 con 3770 muestras, y una técnica denominada WiSE con alpha=0.55. También se menciona una resolución nativa de 16,78 megapíxeles. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento sobre contenido visual (image-text-to-text).
- OCR sobre imágenes de documentos, orientado a texto vietnamita.
- Extracción estructurada de documentos: generación de JSON guiado por esquema (schema-guided JSON).
- Inducción de esquemas (schema induction) a partir de documentos.
- Procesamiento de documentos a alta resolución (se menciona resolución nativa de 16,78 MP en los metadatos de entrenamiento).
- Soporte bilingüe vietnamita e inglés.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, audio): no disponible.

## Casos de uso

- Digitalización de facturas y recibos vietnamitas: el modelo recibe la imagen del documento y devuelve un JSON estructurado con los campos definidos por un esquema, adecuado para integrarse en sistemas de contabilidad automatizada.
- Extracción de datos de formularios administrativos: dado un esquema de campos, el modelo transcribe y estructura la información de documentos escaneados en vietnamita, reduciendo la introducción manual de datos.
- Inducción de esquemas para documentos no tipificados: cuando no existe un esquema previo, el modelo puede inferir la estructura de campos de un documento, útil para construir plantillas de extracción automáticamente.
- Procesamiento por lotes de archivos históricos: al ser un modelo de 2,2 B, puede ejecutarse en hardware modesto para procesar grandes volúmenes de documentos escaneados en pipelines batch.
- Enriquecimiento de bases de datos documentales: extracción de entidades y campos clave de documentos vietnamitas para poblar bases de datos o índices de búsqueda.
- Prototipado rápido de sistemas OCR estructurados: su tamaño compacto permite desplegarlo en entornos de desarrollo o en el borde (edge) para validar flujos de extracción antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bfloat16 ocupan aproximadamente 4,4 GB; con overhead de activaciones y caché KV, se estima un mínimo de 6-8 GB de VRAM, aunque no se dispone de cifras oficiales.
- GPU recomendadas: no disponible en la documentación; por tamaño, una GPU consumer con 8-12 GB (por ejemplo, RTX 3060 12 GB, RTX 4070) podría ser suficiente en bfloat16, y GPUs de datacenter (A100, H100) para despliegues de mayor throughput.
- Cabe en GPU consumer: probablemente sí, en GPUs con al menos 8 GB de VRAM, aunque no confirmado oficialmente.
- Opciones de despliegue: transformers (librería indicada), y potencialmente vLLM, TGI o llama.cpp si se generan cuantizaciones, aunque no se documentan.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| tanphongsudo/qwen35-2b-vlm-ocr-exp3-html3770-wise055 | ~2,2 B | no disponible | vi, en | no disponible | OCR y extracción estructurada de documentos vietnamitas |
| Qwen/Qwen3.5-2B (base) | ~2,2 B | no disponible | no disponible | no disponible | VLM generalista |
| Alternativas de OCR/VLM de ~2 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer comparaciones cuantitativas con alternativas de la misma categoría.

## Limitaciones y advertencias

- La licencia no está disponible, por lo que se desconoce si se permite el uso comercial; es imprescindible verificar los términos antes de usarlo en producción.
- El modelo está especializado en documentos vietnamitas; su rendimiento en otros idiomas o dominios no está documentado y probablemente sea limitado.
- No se han publicado evaluaciones, benchmarks ni métricas de calidad; el rendimiento real es desconocido.
- Riesgo de alucinación inherente a los modelos generativos: puede inventar campos o valores en la extracción JSON, por lo que se recomienda validación posterior.
- El repositorio no registra descargas ni interacciones, lo que sugiere una validación comunitaria nula.
- La información sobre el proceso de entrenamiento es mínima (una línea de metadatos), lo que dificulta evaluar sesgos y robustez.
- Se desconoce la longitud de contexto efectiva, lo que limita la planificación de documentos largos.
- Al ser un ajuste fino merged, no se documentan cuantizaciones oficiales; cualquier cuantización sería de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-exp3-html3770-wise055
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de Qwen: no disponible en la información proporcionada
- Paper: no disponible en la información proporcionada
- Blog o demo: no disponible en la información proporcionada

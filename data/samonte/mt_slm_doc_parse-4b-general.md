# Samonte/mt_slm_doc_parse-4b-general

## Resumen

El modelo `Samonte/mt_slm_doc_parse-4b-general` es un ajuste fino (fine-tune) del modelo base Qwen3.5-4B, desarrollado por el usuario Samonte. Su propósito específico es la conversion de imagenes de paginas de documentos a Markdown, incluyendo la extraccion de tablas en HTML, ecuaciones en LaTeX y datos de graficos en forma de tablas. Se trata, por tanto, de un modelo multimodal de tipo image-text-to-text orientado a tareas de digitalizacion y parseo documental.

Arquitectura y disposicion de tensores se mantienen identicas al modelo base Qwen3.5-4B, con pesos en formato bf16 safetensors. El modelo cuenta con aproximadamente 4.660 millones de parametros (4.659.865.088 segun los metadatos del Hub) y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de este modelo radica en su especializacion: frente a modelos generalistas, se ha entrenado para una tarea concreta de alta demanda en pipelines de digitalizacion de documentos (facturas, articulos cientificos, informes con graficos), donde la fidelidad en la conversion de tablas y formulas es critica. Al estar construido sobre Qwen3.5-4B, hereda la ventana de contexto y las capacidades del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), misma que Qwen3.5-4B |
| Parametros totales | 4.659.865.088 (~4,66 mil millones) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3.5-4B, un transformer multimodal que procesa imagenes y texto. Segun la model card, el fine-tune conserva la misma arquitectura y disposicion de tensores que el modelo base, lo que significa que es compatible con las herramientas y pipelines de transformers que ya soportan Qwen3.5-4B. Los pesos se publican en bf16 safetensors.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La unica descripcion del objetivo de entrenamiento es la conversion de una imagen de pagina de documento a Markdown, con soporte para tablas HTML, ecuaciones LaTeX y tablas de datos de graficos. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Conversion de imagenes de paginas de documentos a Markdown estructurado.
- Extraccion de tablas y representacion de estas en HTML.
- Reconocimiento y transcripcion de ecuaciones matematicas en LaTeX.
- Extraccion de datos de graficos y su volcado en tablas.
- Procesamiento multimodal image-text-to-text (entrada de imagen y texto).
- Compatibilidad con el ecosistema transformers y con endpoints compatibles (segun los tags del Hub).
- Capacidades conversacionales heredadas del modelo base (tag conversational).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Digitalizacion de articulos cientificos: el modelo convierte cada pagina de un PDF a Markdown, transcribiendo formulas en LaTeX y tablas en HTML, lo que facilita la reindexacion y busqueda del contenido en repositorios academicos.
- Procesamiento de facturas y albaranes: a partir de la imagen de la pagina, extrae las tablas de lineas de detalle en HTML, lo que permite alimentar sistemas de contabilidad sin OCR manual.
- Conversion de informes financieros con graficos: el modelo genera tablas de datos a partir de las representaciones graficas, lo que agiliza la extraccion de series temporales y comparativas.
- Construccion de corpus de entrenamiento: se puede usar para transformar grandes volumenes de documentos escaneados en texto Markdown limpio, listo para alimentar otros pipelines de IA.
- Migracion de documentacion legacy: conversion de manuales tecnicos escaneados a Markdown para su publicacion en plataformas como wikis o generadores de sitios estaticos.
- Extraccion de contenido de libros de texto y apuntes: transcripcion de formulas matematicas y tablas de datos para su uso en plataformas educativas.
- Preprocesamiento en pipelines RAG: el modelo actua como etapa de parseo documental previa a la indexacion vectorial, garantizando que tablas y ecuaciones lleguen en formato estructurado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos (4,66 mil millones de parametros a 2 bytes por parametro), mas el overhead de activaciones y del codificador visual.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4,7 GB para pesos, mas overhead.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 2,3 GB para pesos, mas overhead.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para inferencia en bf16 con margen suficiente.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 (24 GB) y potencialmente en GPUs de 16 GB si se cuantiza a 8 bits; en 4 bits podria caber en GPUs de 8-12 GB, aunque el codificador visual anade consumo adicional.
- Opciones de despliegue: transformers (libreria indicada en la model card), vLLM y TGI si soportan la arquitectura Qwen3.5 con entrada de imagen; llama.cpp u Ollama solo si existe soporte de la arquitectura multimodal en GGUF, no confirmado en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Samonte/mt_slm_doc_parse-4b-general | ~4,66 mil millones | no disponible | Parseo de documentos a Markdown | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (modelo base) | ~4 mil millones (segun denominacion) | no disponible | Multimodal generalista | no disponible en la informacion | Hugging Face |
| Alternativas especializadas en parseo documental | no disponible | no disponible | Parseo de documentos | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de otros modelos especializados equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo con 0 descargas y 0 likes en el Hub: no hay evidencia de validacion por parte de la comunidad ni de pruebas independientes de calidad.
- No se documentan sesgos conocidos, pero al derivar de un modelo generalista puede heredar los sesgos del modelo base.
- Riesgo de alucinacion en la transcripcion de tablas y formulas: al ser una tarea de extraccion, errores en cifras o simbolos pueden pasar desapercibidos y afectar a datos criticos.
- No se especifican los idiomas soportados; el rendimiento en documentos en castellano no esta garantizado.
- La longitud de contexto no esta documentada, lo que impide planificar el procesamiento de paginas densas o de multiples paginas por invocacion.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen3.5-4B, cuya licencia no se detalla en la informacion disponible.
- Al ser un fine-tune reciente (creado en diciembre de 2026 segun los metadatos), no hay historial de mantenimiento ni versionado.
- Para produccion se recomienda validacion humana en la extraccion de tablas financieras y ecuaciones, dado el riesgo de errores silenciosos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Samonte/mt_slm_doc_parse-4b-general
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B

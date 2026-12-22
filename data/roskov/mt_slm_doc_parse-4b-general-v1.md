# Roskov/mt_slm_doc_parse-4b-general-v1

## Resumen

`mt_slm_doc_parse-4b-general-v1` es un modelo de vision-lenguaje publicado por el usuario Roskov en Hugging Face, afinado sobre el modelo base `microtensor-archive/mt_slm_doc_parse-4b-general` (denominado MT-Parse-1 en la model card). Su proposito declarado es el parseo de paginas de documentos: recibe una imagen de pagina y devuelve Markdown como salida, lo que lo situa en la categoria de modelos de extraccion de estructura documental (layout, tablas, texto y orden de lectura) a partir de imagenes.

El modelo tiene 4.659.865.088 parametros en pesos (aproximadamente 4,66 B) almacenados en safetensors en precision bf16, con un repositorio de 37,3 GB. La arquitectura declarada en los metadatos es `qwen3_5`, aunque no se proporcionan detalles sobre capas, atencion ni configuracion interna. El pipeline es `image-text-to-text` y el tag de tarea es `doc_parse-4b-general-v1`.

Su relevancia es limitada en el momento de la publicacion: se trata de un fine-tune con 6 descargas y 0 likes, sin datos publicados de benchmarks, idiomas ni composicion de entrenamiento, y con una licencia propia de Microtensor cuyos terminos no se detallan en la informacion disponible. Es util como referencia de un pipeline especializado de document AI, pero la ausencia de evaluacion publica impide recomendarlo en produccion sin validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (familia declarada en metadatos; detalles internos no disponibles) |
| Parametros totales | 4.659.865.088 (aproximadamente 4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | microtensor-submission (license: other; enlace a terminos de Microtensor) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

La arquitectura declarada en los metadatos del Hub es `qwen3_5`, lo que sugiere una familia de transformer decoder-only con capacidad multimodal, coherente con el pipeline `image-text-to-text`. No se dispone de informacion sobre numero de capas, dimensiones de atencion, mecanismo de vision (encoder de imagenes, proyector, resolucion de entrada) ni sobre si emplea atencion lineal, decodificacion especulativa u otras innovaciones.

Respecto al entrenamiento, la model card solo indica que se trata de un fine-tune del modelo base `microtensor-archive/mt_slm_doc_parse-4b-general` (MT-Parse-1). No se especifican el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni la naturaleza del ajuste (supervisado, instruccional o de preferencia). Tampoco se detalla si el fine-tune anade capacidades nuevas respecto al base o si solo especializa el comportamiento de parseo de documentos.

## Capacidades

- Parseo de paginas de documentos: entrada de imagen de pagina y salida en Markdown, segun la descripcion de la model card.
- Generacion de texto multimodal (pipeline `image-text-to-text`).
- Conversacional: el tag `conversational` aparece en los metadatos del Hub.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; no se declaran idiomas.
- Capacidades especiales (modo thinking, audio, vision adicional): no disponible; solo se declara vision de entrada para parseo documental.

## Casos de uso

- Digitalizacion de archivistico y documentos escaneados: el modelo recibe la imagen de una pagina y devuelve Markdown, lo que permite convertir expedientes en PDF escaneado a texto estructurado para su indexacion posterior en un motor de busqueda o en un RAG.
- Extraccion de tablas y estructura de informes financieros: al devolver Markdown, las tablas pueden preservarse como tablas Markdown y procesarse despues con parsers de Markdown a CSV o JSON, evitando OCR plano que pierde la estructura.
- Pipeline de ingestion documental para RAG: el Markdown generado por pagina se trocea y se embebe en un almacen vectorial; el modelo actua como primera etapa de conversion antes del chunking.
- Procesamiento de facturas y albaranes en back-office: la salida Markdown permite localizar campos (fechas, importes, lineas de detalle) con expresiones regulares o modelos de extraccion posteriores, sin necesidad de un modelo de extraccion de campos dedicado.
- Conversion de documentacion tecnica con diagramas y texto mixto: al ser multimodal, puede capturar texto y elementos graficos de una pagina y serializarlos en Markdown para wikis internas.
- Revision de contratos y documentos legales: la salida Markdown estructurada facilita la comparacion de clausulas entre versiones mediante diff de texto, siempre que se valide la fidelidad del parseo en cada tipo de documento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos (4,66 B x 2 bytes), mas overhead de activaciones y KV cache; en la practica, se recomienda al menos 16 GB de VRAM para bf16 con contexto moderado.
- Cuantizacion: no se publican versiones cuantizadas (GGUF, AWQ, GPTQ) en la informacion disponible; habria que generarlas a partir de los safetensors bf16.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para despliegue en servidor; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) para bf16, y GPUs de 12-16 GB si se cuantiza a 8 bits o 4 bits.
- Cabe en consumer GPU: si, en RTX 4090/3090 en bf16, y en GPUs de 12 GB con cuantizacion (no publicada, habria que generarla).
- Opciones de despliegue: al ser safetensors de arquitectura `qwen3_5`, es compatible con frameworks que soporten esa familia (vLLM, TGI, transformers); para llama.cpp/Ollama habria que convertir a GGUF, lo cual no esta verificado en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Roskov/mt_slm_doc_parse-4b-general-v1 | 4,66 B | no disponible | microtensor-submission | Hugging Face (6 descargas) | Fine-tune de MT-Parse-1; sin benchmarks |
| microtensor-archive/mt_slm_doc_parse-4b-general (MT-Parse-1) | no disponible | no disponible | no disponible | Hugging Face (modelo base) | Modelo base declarado del fine-tune |
| Otros modelos de document parsing | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

La comparativa con alternativas de la misma categoria (por ejemplo, modelos de document AI de 3-7 B) no puede completarse con datos verificados en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documenta evaluacion de sesgos.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad del parseo; en tareas de document parsing, el riesgo principal es la omision o invencion de texto en paginas densas, tablas complejas o baja resolucion.
- Limitaciones de contexto o idioma: no se declara longitud de contexto ni idiomas soportados; no se puede asumir cobertura multilingue.
- Restricciones de licencia: la licencia es `microtensor-submission` (license: other), con terminos en https://www.microtensor.cloud/terms; no se detalla si permite uso comercial, por lo que debe revisarse antes de cualquier despliegue en produccion.
- Caveats para produccion: el modelo tiene 6 descargas y 0 likes, sin benchmarks publicados ni versiones cuantizadas; se recomienda validacion propia con un conjunto representativo de documentos antes de adoptarlo.
- El repositorio ocupa 37,3 GB para pesos de 4,66 B en bf16, lo que sugiere la presencia de ficheros adicionales (posiblemente pesos en otras precisiones o checkpoints intermedios) no detallados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Roskov/mt_slm_doc_parse-4b-general-v1
- Modelo base: https://huggingface.co/microtensor-archive/mt_slm_doc_parse-4b-general
- Terminos de licencia: https://www.microtensor.cloud/terms

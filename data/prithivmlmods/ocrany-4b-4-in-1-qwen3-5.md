# prithivMLmods/OCRany-4B-4-in-1-Qwen3.5

## Resumen

OCRany-4B-4-in-1-Qwen3.5 es un modelo vision-lenguaje (VLM) de 4B parámetros para OCR y comprensión de documentos, publicado por el usuario prithivMLmods. No es un modelo entrenado desde cero, sino un merge de cuatro modelos especializados de documentos que comparten el backbone Qwen3.5-4B: OCRia-1 (40%), LightOnOCR-3-4B (30%), chandra-ocr-2 (20%) y NuExtract3 (10%), todos fusionados sobre Qwen/Qwen3.5-4B.

La relevancia del modelo radica en su estrategia de consolidación: en lugar de depender de un único checkpoint especializado, combina task vectors de cuatro modelos complementarios sobre el mismo backbone mediante DARE-TIES con reescalado DAREx, abarcando tanto los pesos del decoder de lenguaje como los de la torre de visión. El resultado es un único checkpoint multimodal orientado a transcripción página-a-Markdown, parseo de tablas y layout, lectura de gráficos y formularios, y extracción de información estructurada, conservando además las capas MTP (Multi-Token Prediction) del modelo base.

El modelo está marcado explícitamente como experimental por su autor, con 4.659.865.088 parámetros según los metadatos del Hub, un tamaño de repositorio de 9,3 GB y soporte exclusivo del idioma inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-4B (vision-lenguaje, transformer con torre de vision y capas MTP) |
| Parametros totales | 4.659.865.088 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | other (sigue las licencias de los modelos fuente) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-4B, un VLM con encoder de visión y decoder de lenguaje, e incorpora las capas de Multi-Token Prediction (MTP) del modelo base, que se conservan intactas tras el merge. No se ha realizado un entrenamiento conjunto sobre un dataset consolidado; el modelo se obtuvo mediante fusión de pesos (delta merging) de cuatro checkpoints especializados en documentos.

El pipeline de merge sigue una receta DARE-TIES con reescalado DAREx, implementada con referencia a arcee-ai/mergekit: (1) extracción de deltas respecto a la base (Delta_i = W_i - W_base); (2) dispersión mediante máscara top-k por magnitud con densidad 0,53; (3) reescalado DAREx con q = 0,75; (4) escalado por las ponderaciones de cada fuente (0,40 / 0,30 / 0,20 / 0,10); (5) resolución de conflictos mediante elección de signo y selección de máxima magnitud; y (6) reconstrucción final W_merged = W_base + Delta_merged, aplicada tanto al modelo de lenguaje como a la torre de visión. No se proporciona información sobre datos de entrenamiento (número de tokens, composición del dataset) ni sobre etapas de RLHF o DPO de los modelos fuente.

## Capacidades

- Generación de texto a partir de imágenes y documentos (pipeline image-text-to-text).
- Transcripción de páginas completas a Markdown.
- Parseo de tablas y extracción de estructura de layout.
- Lectura de gráficos, diagramas y formularios.
- Extracción de información estructurada (herencia del modelo NuExtract3).
- Comprensión multimodal de documentos en inglés.
- Conservación de las capas MTP del base, aptas para decodificación especulativa.
- Modo de razonamiento (thinking) disponible en la arquitectura, aunque el autor recomienda inferencia con el modo thinking desactivado (`enable_thinking=False`).
- Soporte de tool calling y function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).

## Casos de uso

- Digitalización de archivos históricos y administrativos: el modelo convierte escaneos página a página en Markdown estructurado, facilitando pipelines de indexación y búsqueda sobre documentos no digitalizados.
- Parsing de facturas y albaranes: extracción de campos estructurados (importes, fechas, emisor) aprovechando la capacidad heredada de NuExtract3 para información estructurada sobre documentos en inglés.
- Conversión de informes financieros con tablas complejas: lectura y transcripción de tablas y gráficos a formatos legibles por máquina, útil para equipos de análisis de datos financieros.
- Procesamiento de formularios y encuestas: identificación de campos y valores rellenados en formularios escaneados, integrándose en flujos de captura documental masiva.
- Extracción de contenido de papers y literatura técnica: conversión a Markdown de secciones, figuras y tablas para alimentar bases de conocimiento o sistemas RAG.
- Pipeline de preselección de documentos para revisión humana: como modelo experimental de 4B, puede desplegarse para clasificar y transcribir documentos en una primera pasada antes de validación manual, reduciendo el coste frente a modelos de mayor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada; con 4,66B parámetros, el repo ocupa 9,3 GB en safetensors (aproximadamente bf16), por lo que la inferencia en bf16 requeriría del orden de 10-12 GB de VRAM contando activaciones y caché KV.
- GPU recomendadas: no disponible (no especificadas por el autor).
- Cabe en GPU de consumo: no disponible como dato publicado; con cuantización GGUF de 4-8 bits, modelos de este tamaño suelen caber en GPUs de consumo (RTX 3090, RTX 4080, RTX 4090), pero el autor no documenta este escenario.
- Opciones de despliegue: transformers (librería declarada); la tag text-generation-inference figura en el repositorio, por lo que es compatible con TGI; compatibilidad con vLLM, llama.cpp u Ollama no está documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se proporcionan resultados comparativos en la información disponible. Los modelos que componen el merge pueden servir como referencia estructural:

| Modelo | Relación con OCRany-4B | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B | Modelo base del merge | 4B | no disponible | no disponible | Hugging Face |
| llamaindex/OCRia-1 | Fuente del merge (40%) | no disponible | no disponible | no disponible | Hugging Face |
| lightonai/LightOnOCR-3-4B | Fuente del merge (30%) | 4B | no disponible | no disponible | Hugging Face |
| datalab-to/chandra-ocr-2 | Fuente del merge (20%) | no disponible | no disponible | no disponible | Hugging Face |
| numind/NuExtract3 | Fuente del merge (10%) | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo experimental: el autor advierte explícitamente de que, al ser un merge experimental, puede generar artefactos.
- Idiomas: solo inglés (en); el rendimiento en castellano u otros idiomas no está soportado ni documentado.
- Licencia: "other", con la obligación de respetar las licencias de todos los modelos fuente; es necesario revisar cada licencia antes de uso comercial.
- Riesgo de alucinación: al ser un VLM especializado en OCR, no se han publicado evaluaciones de fidelidad de transcripción ni tasas de error.
- Modo de razonamiento: el autor recomienda desactivar thinking (`enable_thinking=False`), lo que sugiere que el modo thinking puede degradar la calidad en tareas OCR.
- Sin benchmarks ni datos de entrenamiento publicados, la evaluación en producción depende de pruebas propias.
- Longitud de contexto no disponible: limita la estimación de documentos largos o multi-página en una sola pasada.
- Soporte de tool calling y agentes no documentado; no debe asumirse en integraciones que dependan de estas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prithivMLmods/OCRany-4B-4-in-1-Qwen3.5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Fuente del merge (40%): https://huggingface.co/llamaindex/OCRia-1
- Fuente del merge (30%): https://huggingface.co/lightonai/LightOnOCR-3-4B
- Fuente del merge (20%): https://huggingface.co/datalab-to/chandra-ocr-2
- Fuente del merge (10%): https://huggingface.co/numind/NuExtract3
- Framework de merge de referencia: https://github.com/arcee-ai/mergekit

# Project-Ikusei/Naegi-Archivist-Gemma-4-21B-A6B-PLE-QAT

## Resumen

Naegi-Archivist-Gemma-4-21B-A6B-PLE-QAT es un modelo de lenguaje multimodal (imagen-texto) desarrollado por Project Ikusei, un proyecto independiente que construye variantes de Gemma 4 mediante técnicas de "sparse upcycling" a Mixture-of-Experts. El modelo deriva de google/gemma-4-E4B-it y de un checkpoint intermedio propio (Naegi-Heretic-Gemma-4-E4B), y está especializado en digitalización y estructuración de archivos históricos: transcripción de manuscritos, extracción de metadatos y generación de esquemas JSON/CSV, BibTeX o Dublin Core.

Arquitectura MoE de grano fino con 21,22 mil millones de parámetros totales y 5,74 mil millones activos. El backbone denso original se conserva como un experto compartido de ancho completo, al que se añaden 32 expertos enrutados de ancho 1/8 del FFN, junto con cabezas de Multi-Token Prediction (MTP) para decodificación especulativa. El modelo incorpora además una ablación ortogonalizada de la dirección de rechazo ("Heretic") y un proceso de Quantization-Aware Training (QAT) para formatos de 4 bits.

Es relevante por tres motivos: combina visión y audio en un único modelo de tamaño medio, aplica QAT específicamente para despliegue en 4 bits (Q4_K_M, AWQ, EXL2) y está orientado a un nicho concreto (archivística y humanidades digitales) en lugar de ser un modelo generalista. La licencia Apache 2.0 facilita su uso comercial, aunque el modelo solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de grano fino con upcycling disperso desde Gemma 4 E4B; 1 experto compartido de ancho completo + 32 expertos enrutados (1/8 de ancho FFN); cabezas MTP |
| Parametros totales | 21,22B |
| Parametros activos | 5,74B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QAT para 4 bits: Q4_K_M, AWQ, EXL2 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers); cuantizaciones Q4_K_M, AWQ y EXL2 mencionadas por el autor |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer multimodal (visión y audio) de Google. Sobre ese backbone se aplica primero una ablación ortogonalizada de la dirección de rechazo ("Heretic"), que elimina respuestas de rechazo sin degradar la inteligencia base según el autor, produciendo el checkpoint Naegi-Heretic-Gemma-4-E4B. Después se realiza el upcycling a MoE: el backbone denso intacto se mantiene como un único experto compartido de ancho completo y se añaden 32 expertos enrutados de ancho 1/8 del FFN, junto con cabezas de Multi-Token Prediction (MTP) que permiten predecir varios tokens por paso y acelerar la decodificación.

El entrenamiento se organiza en dos fases. La primera entrena router, expertos y cabezas MTP sobre 60 millones de tokens de datos intercalados multi-fuente del dataset Project-Ikusei-Archivist-Mix (v1.0). La segunda aplica Quantization-Aware Training sobre 15 millones de tokens para formatos de 4 bits (Q4_K_M, AWQ, EXL2), seguida de una pasada de verificación de 10 millones de tokens. No se especifican en la información disponible el número total de tokens de preentrenamiento del modelo base, la composición detallada del dataset ni si hubo RLHF o DPO adicionales.

## Capacidades

- Generación de texto y razonamiento general, heredados del backbone Gemma 4 E4B.
- Procesamiento de imagen y texto (pipeline image-text-to-text): transcripción de manuscritos, escaneos y documentos multi-columna.
- Procesamiento de audio (etiqueta "audio" en la model card).
- Extracción y estructuración de metadatos: tablas, JSON, CSV, BibTeX y Dublin Core.
- Multi-Token Prediction (MTP) para decodificación especulativa y mayor throughput.
- Modo "abliterated" (Heretic): respuestas sin rechazo por defecto.
- Capacidades multilingües limitadas al inglés según la model card.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte explícito de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de archivos históricos: transcripción de diarios manuscritos y manuscritos históricos a partir de imágenes escaneadas, aprovechando la entrada multimodal de visión y texto.
- Estructuración de catálogos bibliotecarios: generación de registros Dublin Core y BibTeX a partir de portadas, índices y páginas de créditos de libros digitalizados.
- Extracción de tablas de documentos escaneados: conversión de tablas multi-columna en CSV o JSON limpio para su carga en bases de datos institucionales.
- Apoyo a investigadores e historiadores: síntesis fundamentada sobre corpus documentales, con citas y metadatos extraídos de las fuentes proporcionadas.
- Gestión de registros institucionales: normalización de metadatos de expedientes y archivos administrativos para su incorporación a sistemas de gestión documental.
- Digitalización de material audiovisual: uso de la capacidad de audio para transcribir y etiquetar grabaciones de archivo oral.
- Despliegue en hardware limitado: gracias al QAT en 4 bits (Q4_K_M, AWQ, EXL2), puede ejecutarse en GPUs de consumo para tareas de digitalización por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 21,22B parámetros en 4 bits requiere aproximadamente 12-14 GB de VRAM para los pesos, más overhead de contexto y activaciones; en 8 bits, en torno a 22-24 GB; en FP16, unos 43 GB. Estas cifras son estimaciones, no datos del autor.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una RTX 4090 (24 GB) sería adecuada en 4 bits; A100 40/80 GB o H100 para FP16 o mayor contexto.
- Compatibilidad con GPU de consumo: probable en 4 bits (Q4_K_M, AWQ, EXL2) en GPUs con 16-24 GB, aunque no confirmado por el autor.
- Opciones de despliegue: transformers (librería declarada); el QAT para Q4_K_M, AWQ y EXL2 sugiere compatibilidad con llama.cpp, vLLM y ExLlamaV2, aunque no se confirma explícitamente.
- Latencia y throughput estimados: no disponibles. Las cabezas MTP están diseñadas para mejorar el throughput mediante decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Naegi-Archivist-Gemma-4-21B-A6B-PLE-QAT | 21,22B | 5,74B | no disponible | Apache 2.0 | MoE upcycled, MTP, QAT 4 bits, visión y audio, solo inglés |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | no disponible | Gemma (términos propios) | Modelo denso original de Google; sin ablación ni MoE |
| Project-Ikusei/Naegi-Heretic-Gemma-4-E4B (rootstock) | no disponible | no disponible | no disponible | Apache 2.0 | Checkpoint intermedio con ablación de rechazo, sin upcycling MoE |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa de rendimiento con alternativas.

## Limitaciones y advertencias

- Solo declara soporte para inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación en transcripción y extracción de metadatos: los documentos históricos manuscritos pueden contener grafías ambiguas y el modelo podría inventar lecturas.
- Modelo "abliterated" (Heretic): la eliminación de la dirección de rechazo implica que puede generar contenido que el modelo base rechazaría; requiere moderación externa en producción.
- Entrenamiento de dominio limitado a 60 millones de tokens, un volumen reducido que puede provocar olvido catastrófico de capacidades generales del backbone.
- No se especifican la longitud de contexto ni los detalles del dataset, lo que dificulta evaluar su idoneidad para documentos largos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 tiene sus propios términos que conviene revisar.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por parte de la comunidad.
- Las cuantizaciones Q4_K_M, AWQ y EXL2 se mencionan como objetivo del QAT, pero no se confirma que los artefactos estén publicados en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Project-Ikusei/Naegi-Archivist-Gemma-4-21B-A6B-PLE-QAT
- Dataset: https://huggingface.co/datasets/Project-Ikusei/Project-Ikusei-Archivist-Mix
- Checkpoint rootstock: https://huggingface.co/Project-Ikusei/Naegi-Heretic-Gemma-4-E4B
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Hub del proyecto: https://huggingface.co/Project-Ikusei

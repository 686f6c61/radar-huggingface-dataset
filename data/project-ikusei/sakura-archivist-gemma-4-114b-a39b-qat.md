# Project-Ikusei/Sakura-Archivist-Gemma-4-114B-A39B-QAT

## Resumen

Sakura-Archivist-Gemma-4-114B-A39B-QAT es un modelo de lenguaje multimodal (texto e imagen) desarrollado por Project Ikusei, un proyecto independiente que parte de Google Gemma 4 31B para construir una familia de modelos MoE mediante una técnica de "sparse upcycling". El modelo resultante declara 113,95B de parámetros totales con 38,51B activos, lo que lo sitúa en la categoría de modelos grandes dispersos con coste de inferencia contenido.

La especialización declarada es la digitalización y estructuración de archivos: transcripción de manuscritos, diarios y escaneos, extracción de metadatos, generación de esquemas JSON/CSV, Dublin Core o BibTeX, y síntesis documental para bibliotecarios, historiadores y gestores de registros. El modelo parte de una variante "abliterated" (Sakura-Heretic-Gemma-4-31B) en la que se ha eliminado la dirección de rechazo mediante ablación ortogonalizada, y sobre esa base se añaden 32 expertos enrutados de granularidad fina más cabezas de predicción multi-token (MTP).

El modelo se distribuye con licencia Apache 2.0 y entrenamiento de cuantización (QAT) orientado a formatos de 4 bits (Q4_K_M, AWQ, EXL2). Está pensado para despliegues con requisitos de VRAM moderados gracias a la dispersión de expertos y a la cuantización, aunque el tamaño total de pesos sigue siendo elevado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con MoE de grano fino (sparse upcycling) y cabezas MTP |
| Parametros totales | 113,95B |
| Parametros activos | 38,51B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QAT para 4 bits: Q4_K_M, AWQ, EXL2 |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); cuantizaciones derivadas no especificadas en la información disponible |

## Arquitectura y entrenamiento

El modelo se construye en cuatro fases según la model card. Primero, una ablación ortogonalizada de la dirección de rechazo sobre google/gemma-4-31B-it, que da lugar al rootstock Sakura-Heretic-Gemma-4-31B sin degradar, según el autor, la inteligencia base. Segundo, el "sparse upcycling": el backbone denso original se conserva como un experto compartido de ancho completo, se añaden 32 expertos enrutados de grano fino con 1/8 del ancho del FFN y se incorporan cabezas de predicción multi-token (MTP). Tercero, un entrenamiento del router, expertos y cabezas MTP sobre 60 millones de tokens del dataset Project-Ikusei-Archivist-Mix v1.0, con datos intercalados de múltiples fuentes. Cuarto, una fase de QAT de 15 millones de tokens para formatos de 4 bits, seguida de una pasada de verificación de 10 millones de tokens.

La arquitectura combina por tanto un experto compartido (el backbone denso) con 32 expertos enrutados, lo que da un ratio de activación aproximado del 34 % del total de parámetros. La inclusión de cabezas MTP permite la predicción de varios tokens por paso, lo que puede habilitar decodificación especulativa o paralela. El modelo conserva la torre de visión del Gemma 4 base, de ahí su pipeline image-text-to-text. No se detalla en la información disponible la composición exacta del dataset ni si hubo fases de RLHF o DPO adicionales.

## Capacidades

- Generación de texto y razonamiento general, heredados del backbone Gemma 4 31B.
- Comprensión de imágenes y documentos escaneados (pipeline image-text-to-text).
- Transcripción de manuscritos, diarios históricos y escaneos multiculumna.
- Extracción y estructuración de metadatos en formatos como JSON, CSV, Dublin Core y BibTeX.
- Síntesis documental con anclaje a fuentes ("grounded synthesis").
- Predicción multi-token (MTP) para acelerar la decodificación.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni modos de agente multi-paso.
- No se documenta modo "thinking" ni capacidades de audio.

## Casos de uso

- Digitalización de archivos históricos: el modelo puede transcribir manuscritos y diarios escaneados directamente desde imagen, generando texto estructurado y metadatos asociados, gracias a su torre de visión y a su especialización declarada en archivística.
- Catalogación bibliotecaria: extracción automática de campos Dublin Core y BibTeX a partir de portadas, índices y páginas de créditos, lo que reduce el trabajo manual de catalogación en bibliotecas.
- Estructuración de datasets para investigación: conversión de documentos heterogéneos en esquemas JSON o CSV consistentes, útil para equipos que preparan corpus históricos para análisis computacional.
- Gestión de registros institucionales: clasificación y resumen de expedientes, actas y correspondencia administrativa para gestores documentales, con salida en formatos normalizados.
- Apoyo a historiadores e investigadores: síntesis anclada a fuentes sobre lotes de documentos, permitiendo consultas sobre colecciones digitalizadas sin perder la referencia al original.
- Digitalización de material educativo: transcripción y estructuración de apuntes, exámenes históricos y material de archivo escolar para su reutilización en plataformas docentes.
- Procesamiento por lotes de escaneos: al ser un modelo MoE con 38,51B activos y QAT de 4 bits, puede desplegarse en pipelines de digitalización masiva donde el coste por token importa más que la latencia interactiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo declara 113,95B parámetros totales; en 4 bits (QAT) los pesos ocuparían aproximadamente 57 GB, más overhead de activaciones y caché KV. En FP16/BF16 serían necesarios del orden de 228 GB solo para pesos.
- GPU recomendadas: para cuantización 4 bits, una o varias GPU con 80 GB (A100, H100) permiten cargar el modelo con margen; en FP16 se requiere un nodo multi-GPU.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en ninguna cuantización documentada, dado el tamaño total de pesos. Podría requerir configuraciones multi-GPU de consumo con offload, no documentadas.
- Opciones de despliegue: transformers (librería declarada); los formatos QAT Q4_K_M, AWQ y EXL2 sugieren compatibilidad con llama.cpp, vLLM/AutoAWQ y ExLlamaV2, aunque no se detalla en la información disponible.
- Latencia y throughput: no disponibles. La presencia de cabezas MTP y de 38,51B parámetros activos sugiere un coste de inferencia inferior al de un modelo denso de 114B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Sakura-Archivist-Gemma-4-114B-A39B-QAT | 113,95B / 38,51B | no disponible | Apache 2.0 | MoE por upcycling de Gemma 4 31B, multimodal, QAT 4 bits |
| google/gemma-4-31B-it | 31B (denso) | no disponible | Gemma license (no disponible en detalle) | Modelo base denso original; menor capacidad total pero sin dispersión |
| Project-Ikusei/Sakura-Heretic-Gemma-4-31B | 31B (denso) | no disponible | Apache 2.0 | Rootstock abliterated previo al upcycling; sin expertos ni MTP |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes.

## Limitaciones y advertencias

- El modelo ha sufrido ablación de la dirección de rechazo ("abliterated"), lo que elimina las respuestas de negativa del modelo base; esto puede aumentar el riesgo de generar contenido dañino o inapropiado y reduce las salvaguardas originales de Gemma.
- Riesgo de alucinación inherente a los modelos generativos, especialmente crítico en transcripción de documentos históricos donde una fecha o un nombre mal transcrito puede propagarse a catálogos y bases de datos.
- Idiomas soportados limitados al inglés según la model card; no se garantiza rendimiento en castellano u otras lenguas.
- Longitud de contexto no documentada, lo que impide planificar tareas sobre documentos extensos sin validación previa.
- El entrenamiento de especialización se realizó sobre solo 60 millones de tokens más 25 millones de QAT, un volumen reducido frente a los preentrenamientos habituales; la especialización puede ser superficial en dominios poco representados en Archivist-Mix.
- La licencia Apache 2.0 se declara en la model card, pero al derivar de Gemma 4 conviene verificar la compatibilidad con los términos de la licencia original de Google antes de uso comercial.
- No hay evidencia publicada de benchmarks, evaluaciones independientes ni auditorías; el modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica ausencia de validación por la comunidad.
- El pipeline declarado es image-text-to-text, pero no se detallan resoluciones de imagen soportadas ni calidad de OCR en escaneos degradados.

## Enlaces

- Hugging Face: https://huggingface.co/Project-Ikusei/Sakura-Archivist-Gemma-4-114B-A39B-QAT
- Hub del proyecto: https://huggingface.co/Project-Ikusei
- Dataset Archivist Mix v1.0: https://huggingface.co/datasets/Project-Ikusei/Project-Ikusei-Archivist-Mix
- Rootstock Heretic: https://huggingface.co/Project-Ikusei/Sakura-Heretic-Gemma-4-31B
- Modelo base upstream: https://huggingface.co/google/gemma-4-31B-it

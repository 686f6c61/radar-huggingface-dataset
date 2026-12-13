# prithivMLmods/NuExtract3-MTP-GGUF

## Resumen

NuExtract3-MTP-GGUF es la versión cuantizada en formato GGUF con soporte de Multi-Token Prediction (MTP) de NuExtract3, un modelo vision-language de 4.326 millones de parámetros desarrollado por NuMind sobre la base de Qwen3.5-4B. Está diseñado específicamente para comprensión de documentos: combina extracción estructurada de información con conversión de imagen a Markdown de alta calidad, lo que lo hace adecuado para pipelines de extracción, OCR y preprocesado de RAG sobre escaneos, recibos, formularios, facturas, contratos y tablas. Esta variante concreta la publica prithivMLmods e incorpora cabezas de predicción multi-token integradas en los pesos para acelerar la inferencia local mediante decodificación especulativa, sin necesidad de un modelo borrador separado.

El modelo acepta texto, imágenes o ambos junto con una plantilla JSON que describe el esquema de salida deseado (con hojas tipadas como `verbatim-string`, `date-time`, `currency`, enums y multi-enums), instrucciones opcionales en lenguaje natural y ejemplos en contexto. También puede generar plantillas de extracción a partir de descripciones en lenguaje natural o convertir documentos directamente a Markdown estructurado con tablas HTML y matemáticas LaTeX. Soporta tanto un modo de inferencia rápido sin razonamiento como un modo de pensamiento más profundo.

Su relevancia actual radica en que, según la model card, en el benchmark interno de extracción estructurada de NuMind (~600 documentos diversos) la variante NuExtract3.4-4B-RL obtiene la mejor puntuación media (0.651) con muchas menos salidas fallidas o no deserializables que modelos mayores como Qwen3.5-9B, superando a Gemma-4-E4B-it, GLM-4.6V-Flash y Nemotron-3-Nano-Omni. La licencia Apache 2.0 y el despliegue vía vLLM con API compatible con OpenAI lo hacen atractivo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language basada en Qwen3.5-4B, con cabezas de Multi-Token Prediction (MTP) para decodificación especulativa |
| Parametros totales | 4.326.350.848 (~4,3 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_0, Q5_1, Q5_K_S, Q5_K_M, Q6_K, Q8_0, Q8_K_XL, mmproj-bf16, mmproj-f16 |
| Idiomas soportados | en (inglés; la model card menciona multilingüe en tags, pero el campo language declara solo en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con archivos mmproj para visión); el modelo base en safetensors |

## Arquitectura y entrenamiento

NuExtract3 se construye sobre Qwen3.5-4B, un transformer vision-language que procesa conjuntamente texto e imágenes. La variante MTP-GGUF añade cabezas de predicción multi-token dentro de la arquitectura principal: en lugar de requerir un modelo borrador externo para decodificación especulativa, el propio modelo predice varios tokens futuros en un único forward pass, lo que acelera la inferencia local. Los archivos GGUF incluyen además un proyector multimodal (mmproj) en BF16 o F16 para habilitar las capacidades de visión en llama.cpp.

La model card indica que la variante NuExtract3.4-4B-RL ha pasado por un proceso de reinforcement learning orientado a la extracción estructurada. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO más allá de la mención al RL. Una innovación destacable documentada es que el razonamiento más pesado perjudica a los modelos pequeños al provocar bucles de repetición y fallos por longitud de salida, de ahí que el modelo ofrezca modos rápido y de pensamiento.

## Capacidades

- Extracción estructurada de información a partir de plantillas JSON con hojas tipadas (`verbatim-string`, `date-time`, `currency`, enums, multi-enums).
- Generación automática de plantillas de extracción a partir de descripciones en lenguaje natural.
- Conversión de imagen a Markdown de alta calidad, con tablas HTML y matemáticas LaTeX.
- OCR y comprensión de documentos: escaneos, recibos, formularios, facturas, contratos y tablas.
- Entrada multimodal: acepta texto, imágenes o ambos, más instrucciones en lenguaje natural y ejemplos en contexto.
- Dos modos de inferencia: rápido sin razonamiento y modo de pensamiento profundo (etiquetas think).
- Capacidades multilingües mencionadas en los tags, aunque el campo de idioma declara solo inglés.
- No se documenta soporte explícito de tool calling, function calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Digitalización de facturas y recibos: el modelo recibe la imagen del documento y una plantilla JSON con campos como fecha, importe, moneda y proveedor, y devuelve la extracción estructurada lista para insertar en un ERP.
- Preprocesado de RAG sobre contratos: convierte escaneos de contratos a Markdown estructurado con tablas y secciones, de modo que el pipeline de chunking y embeddings trabaja sobre texto limpio y preserva la jerarquía del documento.
- Procesamiento de formularios administrativos: con hojas tipadas `date-time` y `currency`, extrae campos normalizados de formularios heterogéneos y reduce la necesidad de postprocesado manual.
- Automatización de OCR en archivos históricos o tablas: la conversión a Markdown con tablas HTML permite reconstruir la estructura tabular que un OCR plano perdería.
- Generación de esquemas de extracción: a partir de una descripción en lenguaje natural del tipo de documento, el modelo produce la plantilla JSON que luego se reutiliza en el pipeline de extracción.
- Despliegue local con llama.cpp u Ollama: gracias a los GGUF desde 2,12 GB (Q3_K_S) y al MTP integrado, puede ejecutarse en estaciones de trabajo sin GPU dedicada para tareas de extracción por lotes.
- Servicio de extracción con API compatible con OpenAI: desplegado en vLLM con decodificación especulativa MTP para aumentar el throughput en cargas de producción.

## Benchmarks y rendimiento

La model card cita el benchmark interno de extracción estructurada de NuMind (~600 documentos diversos). No se aportan cifras por tarea (MMLU, HumanEval, GSM8K) en la información disponible.

| Modelo | Puntuación media (benchmark interno NuMind) |
|---|---|
| NuExtract3.4-4B-RL | 0.651 (mejor media; menos salidas fallidas/no deserializables) |
| Qwen3.5-9B | Inferior en media y con más fallos (sin cifra exacta disponible) |
| Gemma-4-E4B-it | Superado (sin cifra exacta disponible) |
| GLM-4.6V-Flash | Superado (sin cifra exacta disponible) |
| Nemotron-3-Nano-Omni | Superado (sin cifra exacta disponible) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1-2,6 GB en cuantizaciones Q3/Q4, 3,1-3,6 GB en Q5/Q6, 4,6-5,5 GB en Q8, y 8,67 GB en BF16; hay que sumar el proyector multimodal (676 MB en BF16).
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM para cuantizaciones Q4/Q5; RTX 3060, RTX 4060, RTX 4090 para mayor throughput; A100 o H100 para despliegue en vLLM con MTP y cargas concurrentes.
- Cabe en GPU consumer: sí, desde una GTX 1650 de 4 GB con Q3_K_S hasta una RTX 4090 con BF16.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (API compatible con OpenAI con decodificación especulativa MTP) y Hugging Face Transformers para el modelo base.
- Latencia y throughput: no disponibles de forma numérica; la model card indica que MTP acelera la inferencia local al integrar la decodificación especulativa en los pesos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (benchmark interno NuMind) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NuExtract3-MTP-GGUF (este) | ~4,3 B | no disponible | 0.651 (mejor media) | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-9B | ~9 B | no disponible | Inferior en media, más fallos | no disponible | no disponible |
| Gemma-4-E4B-it | no disponible | no disponible | Superado | no disponible | no disponible |
| GLM-4.6V-Flash | no disponible | no disponible | Superado | no disponible | no disponible |
| Nemotron-3-Nano-Omni | no disponible | no disponible | Superado | no disponible | no disponible |

Los datos de los modelos comparables no están detallados en la información proporcionada; solo se indica que NuExtract3.4-4B-RL los supera en el benchmark interno.

## Limitaciones y advertencias

- El campo de idioma declara únicamente inglés; el soporte multilingüe solo aparece como tag y no está verificado en la model card.
- Riesgo de alucinación inherente a modelos generativos: en extracción estructurada puede inventar valores si la plantilla no está bien definida o el documento es ilegible.
- El razonamiento pesado perjudica a modelos pequeños según la model card, provocando bucles de repetición y fallos por longitud de salida; conviene usar el modo rápido salvo que se requiera thinking.
- La longitud de contexto no está documentada, lo que dificulta planificar documentos muy extensos.
- No se documentan sesgos conocidos en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base NuExtract3 debe verificarse por separado en su repositorio original.
- El rendimiento en benchmarks se limita al benchmark interno de NuMind; no hay validación independiente publicada.
- Los archivos mmproj son necesarios para las capacidades de visión; sin ellos, el modelo GGUF solo procesa texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prithivMLmods/NuExtract3-MTP-GGUF
- Modelo base: https://huggingface.co/numind/NuExtract3
- Archivo BF16 GGUF: https://huggingface.co/prithivMLmods/NuExtract3-MTP-GGUF/blob/main/NuExtract3.BF16.gguf
- Archivo Q4_K_M GGUF: https://huggingface.co/prithivMLmods/NuExtract3-MTP-GGUF/blob/main/NuExtract3.Q4_K_M.gguf
- Proyector multimodal BF16: https://huggingface.co/prithivMLmods/NuExtract3-MTP-GGUF/blob/main/NuExtract3.mmproj-bf16.gguf

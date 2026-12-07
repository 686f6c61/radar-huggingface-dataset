# Xylolabs/granite-vision-5.0-4b-GGUF

## Resumen

Granite Vision 5.0 4B es un modelo de lenguaje y visión (VLM) compacto desarrollado por IBM, especializado en comprensión de documentos visuales. Este repositorio concreto, publicado por Xylolabs, contiene la versión cuantizada en formato GGUF del modelo original, lo que permite ejecutarlo con llama.cpp en hardware de consumo. El modelo base combina el LLM de texto Granite 4.1 3B con el codificador visual SigLIP2-so400m-patch16-384, y está afinado para extraer datos de gráficos, convertir tablas complejas en formatos estructurados y capturar campos de formularios y facturas.

La relevancia de esta versión GGUF radica en que reduce un modelo de 3.400 millones de parámetros a ficheros de entre 1,37 GB (Q2_K) y 3,62 GB (Q8_0), manteniendo el proyector visual en BF16. Esto lo sitúa al alcance de GPUs de consumo como la RTX 4090 o incluso equipos con memoria unificada. El modelo está pensado como complemento de conversores de documentos como Docling: el conversor analiza la página y Granite Vision enriquece el resultado extrayendo y resumiendo los elementos visuales complejos.

La licencia Apache 2.0 y el soporte de 12 idiomas (inglés, alemán, español, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino) lo convierten en una opción atractiva para pipelines de procesamiento documental en producción, con la salvedad de que la información disponible sobre benchmarks del modelo base es limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LLM Granite 4.1 3B + codificador visual SigLIP2-so400m-patch16-384) |
| Parámetros totales | 3.402.836.480 (3,4 mil millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K (según tabla de hardware de la model card) |
| Tipos de cuantización | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyector visual en BF16 |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector visual en GGUF BF16 |

## Arquitectura y entrenamiento

El modelo base Granite Vision 5.0 4B es un VLM que empareja un LLM de texto (Granite 4.1 3B) con un codificador visual SigLIP2-so400m-patch16-384. El modelo está afinado específicamente para comprensión de documentos visuales, con capacidades orientadas a gráficos, tablas, formularios y diagramas. Los datasets de entrenamiento incluyen ChartNet (ibm-granite/ChartNet) según los metadatos de la model card. No se dispone de información detallada sobre el número total de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal de esta versión concreta es la cuantización GGUF realizada por Xylolabs, que incluye un proyector visual en BF16 separado (mmproj-model-bf16.gguf, 1,164 GB) y no incluye el modelo de texto en BF16. La model card reporta métricas de fidelidad respecto a BF16 mediante divergencia KL y acuerdo top-1 sobre WikiText-2, datos de chat y texto reservado. El fichero Q8_0 es idéntico tensor a tensor al Q8_0 de IBM. La cuantización IQ4_XS y Q4_K_M ofrecen un equilibrio destacable: Q4_K_M logra un 91,676% de acuerdo top-1 en WikiText-2 con solo 2,1 GB.

## Capacidades

- Comprensión de imágenes y texto: generación de descripciones de imágenes, figuras y diagramas.
- Extracción de datos de gráficos: conversión de gráficos a CSV, generación de resúmenes o código Python.
- Conversión de tablas complejas a formatos estructurados.
- Captura de campos en formularios y facturas (key-value pairs).
- Comprensión de documentos visuales en general, complementando conversores como Docling.
- Soporte multilingüe en 12 idiomas.
- Conversación multi-turno (etiqueta conversational en los metadatos).
- Integración con llama.cpp mediante llama-mtmd-cli.
- No se dispone de información sobre soporte de tool calling, function calling o modo de razonamiento explícito en la documentación proporcionada.

## Casos de uso

- Extracción de datos de gráficos financieros: el modelo puede procesar imágenes de gráficos de barras o líneas y devolver los datos subyacentes en CSV, lo que permite automatizar la digitalización de informes financieros escaneados.
- Digitalización de tablas complejas: conversión de tablas en imágenes (por ejemplo, de PDF escaneados) a formatos estructurados como Markdown o JSON, adecuado para pipelines de ingesta documental.
- Procesamiento de facturas y formularios: captura de campos clave-valor en facturas y formularios, integrándose con sistemas de contabilidad o ERP para extraer importes, fechas y datos de proveedores.
- Enriquecimiento de pipelines Docling: el conversor Docling analiza la página y Granite Vision extrae y resume los elementos visuales complejos (gráficos, diagramas) que el conversor no puede interpretar por sí solo.
- Descripción automática de figuras y diagramas: generación de texto alternativo o descripciones para figuras en documentación técnica, artículos científicos o material educativo.
- Procesamiento en local con privacidad: al ejecutarse con llama.cpp en GPUs de consumo (RTX 4090, 24 GB), permite procesar documentos sensibles sin enviar datos a servicios en la nube.
- Generación de código Python a partir de gráficos: el modelo puede escribir código que reproduzca o analice los datos de un gráfico, útil en entornos de análisis de datos.

## Benchmarks y rendimiento

La model card de esta versión GGUF reporta métricas de fidelidad de cuantización (divergencia KL y acuerdo top-1) frente a BF16, no benchmarks de tareas del modelo base:

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q2_K | 1,371 GB | 0,272738 | 75,980% | 0,312677 | 79,824% | 0,440010 | 68,088% |
| Q3_K_M | 1,726 GB | 0,111102 | 83,975% | 0,097082 | 88,627% | 0,133012 | 81,510% |
| IQ4_XS | 1,895 GB | 0,040492 | 90,441% | 0,033502 | 92,775% | 0,046115 | 89,775% |
| Q4_K_S | 1,998 GB | 0,036030 | 90,760% | 0,029389 | 93,471% | 0,037883 | 89,990% |
| Q4_K_M | 2,100 GB | 0,031483 | 91,676% | 0,024903 | 93,931% | 0,031373 | 90,843% |
| Q5_K_M | 2,437 GB | 0,010159 | 95,225% | 0,008486 | 96,588% | 0,010164 | 94,333% |
| Q6_K | 2,796 GB | 0,006735 | 96,064% | 0,005162 | 97,363% | 0,005487 | 96,098% |
| Q8_0 | 3,620 GB | 0,002621 | 97,882% | 0,001736 | 98,245% | 0,001809 | 97,824% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 1,37 GB (Q2_K) y 3,62 GB (Q8_0) para los pesos del modelo, más 1,164 GB del proyector visual BF16. El contexto de 32K añade memoria KV adicional.
- GPU recomendadas: RTX 4090, RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB unificada), H200 (141 GB), B200 (192 GB), Mac Studio M5 Ultra (256 GB y 512 GB unificada), B300 (288 GB).
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 3090 con Q8_0 y contexto de 32K según la model card.
- Opciones de despliegue: llama.cpp (requiere build b12531 o superior), mediante llama-mtmd-cli con el fichero mmproj para el proyector visual.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Granite Vision 5.0 4B (esta versión GGUF) | 3,4 mil millones | 32K | Apache 2.0 | GGUF | Cuantizado por Xylolabs, proyector BF16 incluido |
| Granite Vision 5.0 4B (original, ibm-granite) | 3,4 mil millones | no disponible | Apache 2.0 | safetensors | Modelo base en BF16 |
| Granite Docling v2 2B (ibm-granite) | 2 mil millones | no disponible | Apache 2.0 | no disponible | Conversión de páginas completas (texto, layout, orden de lectura) |
| Granite Docling v2 500M (ibm-granite) | 500 millones | no disponible | Apache 2.0 | no disponible | Versión ligera del conversor de documentos |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. Las alternativas citadas pertenecen a la misma familia de IBM y están diseñadas para complementarse: Docling convierte el documento y Granite Vision extrae los datos de sus elementos visuales.

## Limitaciones y advertencias

- La información sobre sesgos conocidos no está disponible en la documentación proporcionada.
- Riesgo de alucinación inherente a los modelos de lenguaje; en extracción de datos de gráficos y tablas, los errores de transcripción pueden propagarse a pipelines posteriores.
- El modelo está especializado en comprensión de documentos visuales; su rendimiento en otras tareas de visión general puede ser limitado.
- La cuantización Q2_K muestra una degradación notable (68,088% de acuerdo top-1 en texto reservado), por lo que no se recomienda para producción.
- El fichero GGUF no incluye el modelo de texto en BF16, solo la versión cuantizada y el proyector visual BF16.
- Requiere llama.cpp build b12531 o superior; versiones anteriores pueden no ser compatibles.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de uso comercial del modelo base original de IBM.
- La longitud de contexto de 32K se indica en la tabla de hardware, pero no se detalla cómo afecta al consumo de memoria KV en cada configuración.

## Enlaces

- Repositorio Hugging Face de esta versión GGUF: https://huggingface.co/Xylolabs/granite-vision-5.0-4b-GGUF
- Modelo base original: https://huggingface.co/ibm-granite/granite-vision-5.0-4b
- Granite Docling v2 2B: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Granite Docling v2 500M: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Granite Embedding Vision: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Repositorio Docling: https://github.com/docling-project/docling
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Referencias arXiv citadas en los tags: arxiv:1911.10683, arxiv:2603.11243, arxiv:2502.09927, arxiv:2603.27064, arxiv:2402.03300, arxiv:2203.12555, arxiv:2406.04334
- Fichero de benchmarks completo: BENCHMARKS.md en el repositorio de la versión GGUF

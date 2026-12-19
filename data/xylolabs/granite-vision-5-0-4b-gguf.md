# Xylolabs/granite-vision-5.0-4b-GGUF

## Resumen

Granite Vision 5.0 4B es un modelo de visión-lenguaje (VLM) compacto desarrollado por IBM, especializado en comprensión visual de documentos. Está diseñado para extraer datos de gráficos, convertir tablas complejas a formatos estructurados (HTML, OTSL), capturar campos de formularios y facturas, y describir imágenes y diagramas. Este repositorio concreto, publicado por Xylolabs, contiene versiones cuantizadas en GGUF del modelo base para su ejecución con llama.cpp.

El modelo se construye sobre una arquitectura que combina el modelo de lenguaje Granite 4.1 3B con el codificador visual SigLIP2-so400m-patch16-384, totalizando aproximadamente 3.400 millones de parámetros. Su propósito principal es complementar conversores de documentos como Docling: el conversor analiza la página y Granite Vision enriquece el resultado extrayendo y resumiendo los elementos visuales complejos.

La relevancia de esta versión cuantizada radica en que permite ejecutar un VLM especializado en documentos en GPUs de consumo (24 GB o más) y en Macs con Apple Silicon, con soporte de hasta 32K tokens de contexto usando la cuantización Q8_0 (3,6 GB). La versión 5.0 introduce extracción de gráficos multi-panel, soporte multilingüe (12 idiomas para gráficos, chino y japonés para tablas) y una etapa de post-entrenamiento con GRPO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (VLM): Granite 4.1 3B (texto) + SigLIP2-so400m-patch16-384 (visión) |
| Parametros totales | 3.402.836.480 (~3,4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32K tokens (con Q8_0, según model card) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | 12 idiomas: en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector visual en BF16 |

## Arquitectura y entrenamiento

Granite Vision 5.0 4B emplea una arquitectura de vision-language model que acopla el modelo de lenguaje Granite 4.1 3B con el codificador visual SigLIP2-so400m-patch16-384. El modelo base fue afinado (finetune) a partir de estos dos componentes. En esta distribución GGUF, el proyector visual se mantiene en BF16 mientras que el modelo de texto se cuantiza a los distintos niveles disponibles.

El entrenamiento de la versión 5.0 incorpora datos reestructurados y una nueva etapa de post-entrenamiento con GRPO (Group Relative Policy Optimization) con recompensas específicas por tarea, lo que mejora la precisión en extracción de gráficos y pares clave-valor. El dataset ChartNet de IBM se menciona como parte del entrenamiento. Las tareas de gráficos y tablas se activan mediante etiquetas de tarea cortas (chart2csv, chart2summary, chart2code, tables_html, tables_otsl) que la plantilla de chat expande automáticamente. La versión 5.0 elimina el formato JSON de tablas (tables_json) en favor de HTML y OTSL.

## Capacidades

- Extracción de datos de gráficos: convierte gráficos a CSV, genera resúmenes o produce código Python que recrea el gráfico. Soporta gráficos multi-panel (novedad en 5.0) y 12 idiomas.
- Conversión de tablas complejas: transforma tablas recortadas, incluyendo celdas combinadas y diseños complejos, a HTML u OTSL. Soporta tablas en chino y japonés.
- Extracción de formularios y pares clave-valor: extrae campos definidos por un esquema JSON de facturas, recibos y formularios.
- Descripción de imágenes y figuras: describe y resume imágenes, diagramas y fotografías, y responde preguntas simples sobre imágenes de documentos.
- Extracción de elementos de interfaz: extrae elementos UI (bounding box, clase y texto) de capturas de pantalla de aplicaciones web y de escritorio.
- Capacidades multilingües: 12 idiomas soportados en total.
- Integración con Docling: diseñado como complemento del conversor de documentos Docling.
- No se menciona soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Extracción de datos de informes financieros: el modelo puede convertir gráficos de ingresos o evolución bursátil a CSV para su posterior análisis, gracias a su capacidad de extracción chart2csv y su soporte de gráficos multi-panel.
- Digitalización de facturas y recibos: mediante extracción de pares clave-valor guiada por esquema JSON, el modelo captura campos como importe, fecha, proveedor y número de factura de documentos escaneados.
- Conversión de tablas de documentos técnicos: transforma tablas con celdas combinadas a HTML u OTSL, integrándose en pipelines de conversión documental junto con Docling.
- Automatización de pruebas de interfaz: extrae bounding boxes, clases y texto de capturas de pantalla de aplicaciones web y de escritorio para generar localizadores de elementos UI.
- Generación de código para visualizaciones: a partir de un gráfico, el modelo produce código Python que lo recrea (chart2code), útil para reproducir visualizaciones en notebooks o informes.
- Resumen de figuras científicas: describe y resume diagramas y figuras de artículos, incluyendo figuras multi-panel con extracción de datos por panel.
- Búsqueda documental multimodal: combinado con Granite Embedding Vision, permite indexar y buscar contenido visual dentro de documentos.
- Despliegue en entornos con recursos limitados: las cuantizaciones Q4_K_M (2,1 GB) o Q5_K_M (2,4 GB) permiten ejecutar el modelo en GPUs de consumo y Macs con Apple Silicon.

## Benchmarks y rendimiento

La model card del repositorio GGUF proporciona métricas de fidelidad de cuantización (divergencia KL media y acuerdo top-1 frente a BF16) sobre WikiText-2, chat y texto held-out:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q2_K | 1,371 GB | 0,272738 | 75,980% | 0,312677 | 79,824% | 0,440010 | 68,088% |
| Q3_K_M | 1,726 GB | 0,111102 | 83,975% | 0,097082 | 88,627% | 0,133012 | 81,510% |
| IQ4_XS | 1,895 GB | 0,040492 | 90,441% | 0,033502 | 92,775% | 0,046115 | 89,775% |
| Q4_K_S | 1,998 GB | 0,036030 | 90,760% | 0,029389 | 93,471% | 0,037883 | 89,990% |
| Q4_K_M | 2,100 GB | 0,031483 | 91,676% | 0,024903 | 93,931% | 0,031373 | 90,843% |
| Q5_K_M | 2,437 GB | 0,010159 | 95,225% | 0,008486 | 96,588% | 0,010164 | 94,333% |
| Q6_K | 2,796 GB | 0,006735 | 96,064% | 0,005162 | 97,363% | 0,005487 | 96,098% |
| Q8_0 | 3,620 GB | 0,002621 | 97,882% | 0,001736 | 98,245% | 0,001809 | 97,824% |

Según la model card, Q8_0 es idéntico tensor por tensor a la versión Q8_0 de ibm-granite. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: desde ~1,4 GB (Q2_K) hasta ~3,6 GB (Q8_0) para los pesos; el proyector visual en BF16 añade una cantidad no especificada.
- GPU recomendadas: la model card indica que cabe en GPUs de 24 GB o más y en Macs con Apple Silicon, con hasta 32K de contexto usando Q8_0.
- GPU de consumo: las cuantizaciones Q4_K_M (2,1 GB) y Q5_K_M (2,4 GB) son adecuadas para GPUs de consumo con VRAM moderada, aunque la model card solo confirma explícitamente el requisito de 24 GB+ para el contexto máximo.
- Opciones de despliegue: llama.cpp (requiere build b12531 o posterior), mediante llama-mtmd-cli con el archivo GGUF y el proyector mmproj-model-bf16.gguf. Compatible con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Granite Vision 5.0 4B (GGUF, Xylolabs) | ~3,4B | hasta 32K | Apache-2.0 | GGUF | Cuantizado para llama.cpp |
| Granite Vision 5.0 4B (original, IBM) | ~3,4B | no disponible | Apache-2.0 | transformers | Modelo base sin cuantizar |
| Granite Vision 4.1 4B | ~4B | no disponible | Apache-2.0 | transformers | Misma arquitectura; 5.0 añade multi-panel y multilingüe |
| Granite Docling v2 | 2B / 500M | no disponible | no disponible | no disponible | Conversor de páginas completas, complementario |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinación en la extracción de datos de gráficos y tablas, especialmente con cuantizaciones agresivas (Q2_K muestra un acuerdo top-1 del 68% en held-out).
- El modelo está especializado en comprensión de documentos; su rendimiento en tareas generales de visión o razonamiento fuera de ese dominio no está documentado.
- La cuantización Q2_K presenta una degradación notable (KL de 0,44 en held-out); se recomienda Q4_K_M o superior para uso en producción.
- La versión 5.0 elimina el formato JSON de tablas (tables_json), lo que puede romper flujos existentes que dependan de ese formato.
- El repositorio GGUF no incluye el modelo de texto en BF16, solo el proyector visual; la fidelidad máxima se obtiene con Q8_0.
- No se menciona soporte de tool calling ni de agentes; no asumir estas capacidades.
- La licencia Apache-2.0 permite uso comercial, pero deben verificarse las condiciones del modelo base de IBM.
- El contexto máximo de 32K se confirma solo para Q8_0; otras cuantizaciones podrían tener límites distintos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/granite-vision-5.0-4b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-vision-5.0-4b
- Granite Vision 4.1 4B: https://huggingface.co/ibm-granite/granite-vision-4.1-4b
- Granite Docling v2 (2B): https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Granite Docling v2 (500M): https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Granite Embedding Vision: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Docling (GitHub): https://github.com/docling-project/docling
- BENCHMARKS.md: https://huggingface.co/Xylolabs/granite-vision-5.0-4b-GGUF/blob/main/BENCHMARKS.md
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq

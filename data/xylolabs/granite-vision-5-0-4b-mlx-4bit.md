# Xylolabs/granite-vision-5.0-4b-MLX-4bit

## Resumen

Granite Vision 5.0 4B es un modelo de visión-lenguaje (VLM) compacto de IBM, especializado en comprensión visual de documentos: extrae datos de gráficos, convierte tablas complejas a formatos estructurados, captura campos de formularios y facturas y describe figuras y diagramas. Está diseñado como complemento de conversores de documentos como Docling: el conversor analiza la página y Granite Vision enriquece el resultado extrayendo y resumiendo los elementos visuales complejos que contiene.

Esta ficha corresponde a la cuantización de 4 bits en formato MLX publicada por Xylolabs, pensada para ejecutarse con `mlx-vlm` en hardware Apple Silicon. El modelo de lenguaje se cuantiza a 4 bits con embeddings y cabeza de salida en 8 bits, mientras que el codificador de visión y los proyectores se mantienen en BF16. El repositorio ocupa 3,5 GB.

La versión 5.0 introduce mayor precisión en extracción de gráficos y pares clave-valor gracias a datos de entrenamiento reelaborados y una etapa de post-entrenamiento con GRPO y recompensas específicas por tarea, además de soporte nuevo para gráficos multipanel y para gráficos en 12 idiomas y tablas en chino y japonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de visión-lenguaje (VLM) con codificador de visión y modelo de lenguaje tipo transformer; misma arquitectura que Granite Vision 4.1 4B |
| Parametros totales | 4B (según el nombre del modelo; recuento de parámetros no verificado en el repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits en MLX (modelo de lenguaje a 4 bits, embeddings y cabeza de salida a 8 bits, codificador de visión y proyectores en BF16). Existen variantes MLX de 6 y 8 bits del mismo autor |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), librería `mlx` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Granite Vision 4.1 4B, con un codificador de visión acoplado a un modelo de lenguaje mediante proyectores, y es compatible con todas las tareas y prompts de la versión anterior salvo la salida JSON de tablas (`<tables_json>`), que se elimina en 5.0 en favor de los formatos más compactos HTML (`<tables_html>`) y OTSL (`<tables_otsl>`). Las tareas de gráficos y tablas se activan mediante etiquetas de tarea cortas como `<chart2csv>`, `<chart2summary>`, `<chart2code>`, `<tables_html>` y `<tables_otsl>`; las preguntas en lenguaje natural también funcionan sin etiqueta.

En cuanto al entrenamiento, la model card del modelo base indica que la versión 5.0 se apoya en datos de entrenamiento reelaborados y en una nueva etapa de post-entrenamiento con GRPO y recompensas específicas por tarea, lo que mejora la precisión en extracción de gráficos y pares clave-valor y mantiene o mejora ligeramente el rendimiento en tablas recortadas. No se detallan el número de tokens de entrenamiento ni la composición del dataset en la información disponible. La cuantización MLX de 4 bits aplicada por Xylolabs mantiene el codificador de visión y los proyectores en BF16 para preservar la calidad de la parte visual.

## Capacidades

- Extracción de datos de gráficos a CSV (`<chart2csv>`), resumen de gráficos (`<chart2summary>`) y generación de código Python que recrea el gráfico (`<chart2code>`).
- Extracción de datos y resúmenes de gráficos multipanel, panel a panel y del conjunto de la figura.
- Conversión de tablas recortadas complejas, incluidas celdas combinadas, a HTML u OTSL.
- Extracción de campos clave-valor definidos por un esquema JSON en facturas, recibos y formularios.
- Descripción y resumen de imágenes, diagramas y fotografías, y respuesta a preguntas simples sobre imágenes de documentos.
- Extracción de elementos de interfaz (caja delimitadora, clase y texto) desde capturas de pantalla de aplicaciones web y de escritorio.
- Soporte multilingüe: extracción de gráficos en 12 idiomas y tablas en chino y japonés.
- Conversación multimodal de imagen a texto (pipeline `image-text-to-text`).
- No se menciona soporte de tool calling, function calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Digitalización de informes financieros: el modelo convierte gráficos de barras y líneas en CSV o resúmenes estructurados, lo que permite alimentar pipelines de análisis de datos sin transcripción manual.
- Extracción de tablas de artículos científicos y documentos técnicos: la salida HTML u OTSL se integra directamente en conversores como Docling para reconstruir tablas con celdas combinadas y diseños complejos.
- Procesamiento de facturas y recibos: con un esquema JSON de campos, el modelo extrae importes, fechas y proveedores de documentos escaneados, adecuado para flujos de contabilidad automatizada.
- Enriquecimiento de pipelines de RAG documental: combinado con Granite Docling v2 para la conversión de páginas y Granite Embedding Vision para la búsqueda, Granite Vision extrae el contenido de gráficos y figuras que el conversor no captura.
- Automatización de pruebas de interfaz: la extracción de cajas delimitadoras, clases y texto desde capturas de pantalla permite generar localizadores para pruebas de UI en aplicaciones web y de escritorio.
- Resumen de figuras multipanel en publicaciones: el modelo extrae los datos de cada panel y resume la figura completa, útil para revisión de literatura o generación de resúmenes de informes.
- Despliegue local en Mac con Apple Silicon: la cuantización MLX de 4 bits (3,5 GB) permite ejecutar el modelo con `mlx-vlm` en equipos Apple sin GPU dedicada, para prototipos y procesamiento de documentos en local.

## Benchmarks y rendimiento

La model card de la cuantización publica métricas de fidelidad de la cuantización frente al modelo en BF16 (divergencia KL media y acuerdo top-1 del modelo de lenguaje), no benchmarks de tareas:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 3,50 GB | 0,036985 | 90,84% | 0,037632 | 93,30% | 0,033137 | 90,52% |
| Xylolabs MLX 6-bit | 4,29 GB | 0,005763 | 96,63% | 0,004199 | 97,52% | 0,003533 | 97,01% |
| Xylolabs MLX 8-bit | 5,08 GB | 0,002268 | 97,83% | 0,001563 | 98,55% | 0,001554 | 97,90% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 3,5 GB en disco; en Apple Silicon la memoria unificada necesaria ronda ese tamaño más el overhead de ejecución de `mlx-vlm` (no se publica una cifra oficial de memoria en inferencia).
- Hardware objetivo: Apple Silicon (MLX); no está pensado para GPU NVIDIA directamente, ya que el formato es MLX.
- Cabe en equipos consumer Apple con memoria unificada de 8 GB o superior; para contexto y lotes mayores se recomienda 16 GB o más.
- Opciones de despliegue: `mlx-vlm` (>= 0.8.6) mediante `python -m mlx_vlm.generate`; no se indican soportes para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/granite-vision-5.0-4b-MLX-4bit | 4B | No disponible | MLX 4-bit | Apache-2.0 | Cuantización MLX para Apple Silicon; 3,5 GB |
| Xylolabs/granite-vision-5.0-4b-MLX-6bit | 4B | No disponible | MLX 6-bit | Apache-2.0 | Mejor fidelidad (top-1 96,63% en WikiText-2); 4,29 GB |
| Xylolabs/granite-vision-5.0-4b-MLX-8bit | 4B | No disponible | MLX 8-bit | Apache-2.0 | Mayor fidelidad (top-1 97,83% en WikiText-2); 5,08 GB |
| ibm-granite/granite-vision-5.0-4b | 4B | No disponible | Safetensors (BF16) | Apache-2.0 | Modelo base sin cuantizar; referencia de calidad |

No se dispone de datos de benchmarks de tareas para comparar con otros VLM de tamaño similar.

## Limitaciones y advertencias

- La cuantización de 4 bits introduce una pérdida medible de fidelidad: 90,84% de acuerdo top-1 en WikiText-2 frente al BF16, inferior a las variantes de 6 y 8 bits; para tareas sensibles a la precisión de extracción conviene evaluar la variante de 6 u 8 bits.
- La salida JSON de tablas (`<tables_json>`) se elimina en 5.0; los flujos que dependían de ella deben migrar a HTML u OTSL.
- El modelo está orientado a comprensión de documentos; no se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.
- Riesgo de alucinación en la extracción de datos de gráficos y tablas de baja resolución o con layouts muy complejos; no se publican tasas de error por tarea en la información disponible.
- La cuantización MLX solo es ejecutable con `mlx-vlm` en Apple Silicon; no es portable a otros runtimes sin reconversión.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el fichero NOTICE del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente sin validación comunitaria amplia.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/Xylolabs/granite-vision-5.0-4b-MLX-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-vision-5.0-4b
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/granite-vision-5.0-4b-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/granite-vision-5.0-4b-MLX-8bit
- Granite Docling v2 (2B): https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Granite Docling v2 (500M): https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Granite Embedding Vision: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Granite Vision 4.1 4B: https://huggingface.co/ibm-granite/granite-vision-4.1-4b
- Docling (GitHub): https://github.com/docling-project/docling
- mlx-vlm (GitHub): https://github.com/Neywa-Labs/mlx-vlm
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/granite-vision-5.0-4b-MLX-4bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/granite-vision-5.0-4b-MLX-4bit/blob/main/accuracy-by-size.csv
- Papers referenciados en los tags: arxiv:1911.10683, arxiv:2603.11243, arxiv:2502.09927, arxiv:2603.27064, arxiv:2402.03300, arxiv:2203.12555, arxiv:2406.04334

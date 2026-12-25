# Xylolabs/granite-vision-5.0-4b-GGUF

## Resumen

Granite Vision 5.0 4B es un modelo de visión-lenguaje (VLM) compacto desarrollado por IBM, especializado en comprensión de documentos visuales: extracción de datos de gráficos, conversión de tablas complejas a formatos estructurados, captura de campos en formularios y facturas, y descripción de imágenes y diagramas. Esta ficha corresponde a la cuantización GGUF publicada por Xylolabs para su uso con llama.cpp, que incluye tanto cuantizaciones del modelo de lenguaje como proyectores visuales en `Q8_0` y BF16.

El modelo complementa a conversores de documentos como Docling: el conversor analiza la página y Granite Vision enriquece el resultado extrayendo y resumiendo los elementos visuales complejos. Se publica junto a Granite Docling v2 (2B y 500M) y Granite Embedding Vision, formando un ecosistema completo de procesamiento documental.

Con 3.402.836.480 parámetros (aproximadamente 3,4 mil millones), una ventana de contexto de hasta 32K y licencia Apache-2.0, es una opción atractiva para despliegues en hardware de consumo (GPU de 6 GB o superiores y Apple Silicon) sin las restricciones habituales de licencias de modelos comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de visión-lenguaje (detalles internos no disponibles) |
| Parámetros totales | 3.402.836.480 (~3,4B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32K |
| Tipos de cuantización | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyectores visuales en Q8_0 y BF16 |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh (según la model card; los metadatos del Hub no especifican) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

No se ha publicado en la información disponible el detalle arquitectónico interno (número de capas, configuración del codificador visual, tipo de fusión modal) ni los datos de entrenamiento del modelo base original. La documentación indica únicamente que es un VLM compacto orientado a comprensión documental visual, cuantizado con el método imatrix de llama.cpp para generar los distintos niveles GGUF.

Xylolabs publica métricas de fidelidad de la cuantización frente a BF16 en WikiText-2, chat y texto reservado, medidas como divergencia KL media y acuerdo top-1. Estas métricas permiten evaluar el impacto de cada nivel de cuantización antes de desplegar el modelo.

## Capacidades

- Extracción de datos de gráficos: obtiene los datos subyacentes en CSV, genera resúmenes o produce código Python que recrea el gráfico. Para figuras multipanel, extrae los datos de cada panel y resume la figura completa. La extracción de gráficos soporta 12 idiomas.
- Conversión de tablas complejas: transforma tablas recortadas, incluidas celdas combinadas y diseños complejos, a HTML u OTSL.
- Extracción de formularios y pares clave-valor: extrae campos definidos por un esquema JSON de facturas, recibos, formularios y otros documentos.
- Descripción de imágenes y figuras: describe y resume fotografías, diagramas e ilustraciones, y responde preguntas sencillas sobre imágenes de documentos.
- Extracción de elementos de interfaz: identifica elementos UI (caja delimitadora, clase y texto) en capturas de pantalla de aplicaciones web y de escritorio.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`).
- Soporte multilingüe declarado en 12 idiomas.
- Conversacional (tag `conversational` en el Hub).

## Casos de uso

- Digitalización de informes financieros: el modelo extrae a CSV los datos de gráficos de barras, líneas o sectores y genera un resumen textual, lo que permite alimentar paneles analíticos sin transcripción manual.
- Conversión de tablas escaneadas a HTML/OTSL: tablas con celdas combinadas y cabeceras complejas se convierten a marcado estructurado que después se procesa con Docling u otras herramientas de extracción.
- Procesamiento de facturas y recibos: definiendo un esquema JSON con los campos relevantes, el modelo devuelve los valores presentes en el documento, reduciendo el trabajo de etiquetado manual en pipelines de contabilidad.
- Enriquecimiento de pipelines Docling: Docling convierte la página (texto, diseño, orden de lectura, fórmulas y tablas) y Granite Vision añade los datos de gráficos, figuras y formularios que el conversor no captura.
- Automatización de capturas de interfaz: extracción de elementos UI (bounding box, clase, texto) de capturas de aplicaciones para generar documentación, pruebas o datasets de entrenamiento de agentes.
- Búsqueda multimodal de documentos: combinando el modelo con Granite Embedding Vision, se puede indexar y localizar contenido de gráficos y figuras que normalmente queda fuera de las búsquedas basadas en texto.
- Análisis de figuras científicas: descripción y extracción de datos de gráficos multipanel en artículos, con soporte de 12 idiomas para informes internacionales.
- Respuestas sobre contenido documental: preguntas sencillas sobre imágenes de documentos dentro de flujos de atención interna.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye métricas de fidelidad de cuantización frente a BF16 (divergencia KL media y acuerdo top-1) en WikiText-2, chat y texto reservado:

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| IQ1_S | 0,845 GB | 2,331119 | 35,990 % | 2,477947 | 34,157 % | 2,871092 | 18,598 % |
| IQ1_M | 0,909 GB | 1,500977 | 47,010 % | 1,729803 | 45,892 % | 2,044152 | 30,490 % |
| IQ2_XXS | 1,015 GB | 0,829048 | 59,324 % | 1,012644 | 59,029 % | 1,276512 | 44,088 % |
| IQ2_XS | 1,109 GB | 0,618310 | 64,681 % | 0,665895 | 67,441 % | 0,911610 | 53,618 % |
| IQ2_S | 1,156 GB | 0,544183 | 66,446 % | 0,543669 | 70,598 % | 0,735549 | 57,500 % |
| IQ2_M | 1,241 GB | 0,374280 | 71,480 % | 0,403844 | 75,284 % | 0,498203 | 65,000 % |
| Q2_K | 1,371 GB | 0,272738 | 75,980 % | 0,312677 | 79,824 % | 0,440010 | 68,088 % |
| IQ3_XXS | 1,387 GB | 0,240899 | 76,627 % | 0,214402 | 81,882 % | 0,279949 | 73,765 % |
| IQ3_S | 1,574 GB | 0,128033 | 82,912 % | 0,112661 | 87,118 % | 0,161127 | 80,078 % |
| IQ3_M | 1,623 GB | 0,126289 | 83,147 % | 0,103438 | 87,627 % | 0,145486 | 80,775 % |
| Q3_K_M | 1,726 GB | 0,111102 | 83,975 % | 0,097082 | 88,627 % | 0,133012 | 81,510 % |
| IQ4_XS | 1,895 GB | 0,040492 | 90,441 % | 0,033502 | 92,775 % | 0,046115 | 89,775 % |
| IQ4_NL | 1,991 GB | 0,040388 | 90,706 % | 0,032306 | 92,922 % | 0,044777 | 89,539 % |
| Q4_K_S | 1,998 GB | 0,036030 | 90,760 % | 0,029389 | 93,471 % | 0,037883 | 89,990 % |
| Q4_K_M | 2,100 GB | 0,031483 | 91,676 % | 0,024903 | 93,931 % | 0,031373 | 90,843 % |
| Q5_K_M | 2,437 GB | 0,010159 | 95,225 % | 0,008486 | 96,588 % | 0,010164 | 94,333 % |
| Q6_K | 2,796 GB | 0,006735 | 96,064 % | 0,005162 | 97,363 % | 0,005487 | 96,098 % |
| Q8_0 | 3,620 GB | 0,002621 | 97,882 % | 0,001736 | 98,245 % | 0,001809 | 97,824 % |

## Requisitos de hardware

- Un `Q4_K_M` de 2,1 GB más el proyector `mmproj` en `Q8_0` (0,75 GB según la model card) puede ejecutarse en hardware modesto; la documentación indica que el modelo cabe en GPU de 6 GB o superiores y en Apple Silicon Macs hasta 32K de contexto (con `Q8_0` de 3,6 GB + `mmproj-Q8_0` de 0,75 GB).
- Un `Q8_0` completo ocupa 3,620 GB; con el proyector de 0,75 GB, cerca de 4,4 GB, lo que deja margen para el contexto en GPU de 6 GB.
- Los niveles IQ1 e IQ2 (0,845–1,241 GB) permiten despliegues en equipos con muy poca memoria, a cambio de una pérdida notable de fidelidad (acuerdo top-1 por debajo del 75 % en chat para IQ2_M).
- Requiere una compilación de llama.cpp b12531 o posterior y usar `llama-mtmd-cli` con `--mmproj` para la inferencia multimodal.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`), y los formatos GGUF son compatibles con herramientas como Ollama o servidores que consuman GGUF; en la información disponible no se detallan otras rutas (vLLM, TGI) para esta cuantización.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

En la información disponible no se han publicado comparativas con modelos de la misma categoría (mismo tamaño o misma tarea). Como modelos relacionados del mismo ecosistema se citan:

| Modelo | Parámetros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| Granite Vision 5.0 4B (GGUF, esta ficha) | ~3,4B | Hasta 32K | Comprensión visual de documentos | Apache-2.0 |
| Granite Docling v2 | 2B y 500M | No disponible | Conversión de páginas completas a documentación estructurada | No disponible en la información |
| Granite Embedding Vision | 748M | No disponible | Búsqueda multimodal texto-imagen | No disponible en la información |

## Limitaciones y advertencias

- Los niveles de cuantización IQ1 e IQ2 presentan una degradación severa de fidelidad frente a BF16 (acuerdo top-1 en testo reservado de 18,6 % para IQ1_S y 65 % para IQ2_M); no se recomiendan para tareas de extracción precisa de datos.
- El modelo está orientado a comprensión documental visual; no se documentan capacidades de razonamiento general, código o matemáticas fuera de la extracción de gráficos y tablas.
- Sesgos conocidos: no se dispone de información sobre sesgos en la documentación proporcionada.
- Riesgo de alucinación en valores extraídos de gráficos y formularios: conviene validar los campos extraídos mediante esquemas JSON y reglas de negocio antes de usarlos en producción.
- La ventana de contexto máxima documentada es de 32K, pero las imágenes de alta resolución consumen muchos tokens; documentos muy extensos pueden requerir segmentación previa.
- Licencia Apache-2.0: permite uso comercial con obligación de conservar los avisos de licencia y copyright; no se documentan restricciones adicionales.
- Requiere una versión de llama.cpp b12531 o posterior; versiones anteriores no soportarán el formato.
- Los proyectores visuales (`mmproj`) se publican en Q8_0 y BF16; el proyector en BF16 puede consumir más memoria de la indicada en la tabla de hardware.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/granite-vision-5.0-4b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-vision-5.0-4b
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/granite-vision-5.0-4b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Docling: https://github.com/docling-project/docling
- Granite Docling v2 (2B): https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Granite Docling v2 (500M): https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Granite Embedding Vision: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Referencias arXiv etiquetadas en el Hub: 1911.10683, 2603.11243, 2502.09927, 2603.27064, 2402.03300, 2203.12555, 2406.04334 (sin título ni relación confirmada en la información disponible)

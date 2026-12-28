# Xylolabs/granite-vision-5.0-4b-MLX-6bit

## Resumen

Granite Vision 5.0 4B MLX 6-bit es una cuantización de 6 bits en formato MLX del modelo vision-language ibm-granite/granite-vision-5.0-4b, publicada por Xylolabs para su uso con la librería mlx-vlm en hardware Apple Silicon. El modelo original lo desarrolla IBM dentro de la familia Granite y está especializado en comprensión visual de documentos: extracción de datos de gráficos, conversión de tablas complejas a formatos estructurados, captura de campos en formularios y facturas, y descripción de imágenes y diagramas.

Con 4B parámetros, el modelo está pensado para complementar conversores de documentos como Docling: el conversor analiza la página y Granite Vision enriquece el resultado extrayendo y resumiendo los elementos visuales complejos. La versión 5.0 introduce un entrenamiento posterior con GRPO y recompensas específicas por tarea, además de soporte para gráficos multi-panel y gráficos en 12 idiomas.

La relevancia de esta ficha concreta radica en que ofrece los pesos cuantizados a 6 bits (lenguaje en 6 bits con embeddings y cabeza de salida en 8 bits, mientras el encoder de visión y los proyectores permanecen en BF16), con una pérdida de precisión medida frente al modelo BF16 original, lo que permite ejecutar el modelo en equipos con memoria unificada limitada manteniendo una fidelidad alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (granite4_vision); encoder de visión + LM; misma arquitectura que Granite Vision 4.1 4B |
| Parametros totales | 4B (según nombre del modelo base; no se detalla desglose visión/lenguaje) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit MLX (LM en 6 bits, embeddings y output head en 8 bits, visión y proyectores en BF16); existen variantes 4-bit y 8-bit del mismo autor |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh (gráficos en 12 idiomas; tablas en chino y japonés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), tamaño del repo 4.3 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Granite Vision 4.1 4B: un encoder de visión acoplado a un modelo de lenguaje de 4B parámetros mediante proyectores, con soporte de tareas activadas por etiquetas de tarea específicas. En esta cuantización de Xylolabs, el LM se cuantiza a 6 bits, los embeddings y la cabeza de salida a 8 bits, y el encoder de visión y los proyectores se mantienen en BF16 para preservar la calidad de la representación visual.

El entrenamiento de la versión 5.0 incorpora datos reelaborados y una nueva etapa de post-entrenamiento con GRPO y recompensas específicas por tarea, lo que mejora la precisión en extracción de gráficos y pares clave-valor. El modelo base se publica junto a Granite Docling v2 (2B y 500M) y Granite Embedding Vision, formando un pipeline de conversión, extracción y búsqueda documental. Los datos concretos de número de tokens y composición del dataset no están disponibles en la información proporcionada.

## Capacidades

- Extracción de datos de gráficos a CSV mediante la etiqueta `<chart2csv>`, con soporte de gráficos multi-panel y 12 idiomas.
- Generación de resúmenes de gráficos (`<chart2summary>`) y de código Python que recrea el gráfico (`<chart2code>`).
- Conversión de tablas complejas (celdas combinadas, diseños complejos) a HTML (`<tables_html>`) y OTSL (`<tables_otsl>`); soporte de tablas en chino y japonés.
- Extracción de campos clave-valor definidos por un esquema JSON en facturas, recibos y formularios.
- Descripción y resumen de imágenes, figuras, diagramas y fotografías; respuesta a preguntas simples sobre imágenes de documentos.
- Extracción de elementos de interfaz (bounding box, clase y texto) a partir de capturas de pantalla de aplicaciones web y de escritorio.
- Capacidades multilingües en 12 idiomas para tareas de gráficos.
- Conversación image-text-to-text; soporte de preguntas en lenguaje natural además de las etiquetas de tarea.
- No se menciona soporte explícito de tool calling, agentes o modo de razonamiento en la información disponible.

## Casos de uso

- Digitalización de informes financieros: el modelo extrae los datos subyacentes de gráficos de barras o líneas a CSV, lo que permite alimentar bases de datos o hojas de cálculo sin transcripción manual.
- Procesamiento de facturas y recibos: con un esquema JSON de campos esperados, el modelo captura importes, fechas y proveedores de forma estructurada, integrándose en pipelines de contabilidad automatizada.
- Conversión de tablas de documentos escaneados: las tablas con celdas combinadas se transforman a HTML u OTSL, formatos que los conversores de documentos pueden consumir directamente.
- Enriquecimiento de pipelines Docling: el conversor parsea la página y Granite Vision añade la extracción de los elementos visuales complejos (gráficos, figuras) que el parser no cubre.
- Accesibilidad y descripción de figuras: generación de resúmenes en lenguaje natural de diagramas y fotografías para publicaciones técnicas o documentación interna.
- Automatización de pruebas de interfaz: extracción de bounding boxes, clases y texto de capturas de pantalla para generar localizadores o validar estados de UI.
- Análisis de gráficos multi-panel en artículos científicos: extracción por panel y resumen global de la figura, útil para revisión de literatura o curación de datos.

## Benchmarks y rendimiento

La model card de la cuantización publica métricas de fidelidad frente al modelo BF16 (divergencia KL media y acuerdo top-1) sobre WikiText-2, chat y texto reservado:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 3.50 GB | 0.036985 | 90.84% | 0.037632 | 93.30% | 0.033137 | 90.52% |
| Xylolabs MLX 6-bit | 4.29 GB | 0.005763 | 96.63% | 0.004199 | 97.52% | 0.003533 | 97.01% |
| Xylolabs MLX 8-bit | 5.08 GB | 0.002268 | 97.83% | 0.001563 | 98.55% | 0.001554 | 97.90% |

No se han publicado en la información disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) para el modelo base ni para la cuantización.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 4.3 GB; la inferencia en MLX requiere memoria unificada suficiente para los pesos más la caché de activaciones, por lo que se recomienda al menos 8 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: hardware Apple Silicon (M-series) con memoria unificada; el formato MLX no está pensado para GPUs NVIDIA o AMD.
- Cabe en equipos consumer Apple: sí, en Mac con 8 GB o más de memoria unificada; las variantes 4-bit (3.50 GB) y 8-bit (5.08 GB) permiten ajustar el compromiso memoria/fidelidad.
- Opciones de despliegue: mlx-vlm (>=0.8.6) mediante `python -m mlx_vlm.generate`; no aplica vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs granite-vision-5.0-4b MLX 6-bit | 4B | no disponible | MLX safetensors | Apache-2.0 | Cuantización 6-bit para Apple Silicon |
| ibm-granite/granite-vision-5.0-4b | 4B | no disponible | safetensors (BF16) | Apache-2.0 | Modelo base original de IBM |
| Xylolabs granite-vision-5.0-4b MLX 4-bit | 4B | no disponible | MLX safetensors | Apache-2.0 | Variante 4-bit, 3.50 GB, menor fidelidad |
| Xylolabs granite-vision-5.0-4b MLX 8-bit | 4B | no disponible | MLX safetensors | Apache-2.0 | Variante 8-bit, 5.08 GB, mayor fidelidad |

## Limitaciones y advertencias

- La cuantización a 6 bits introduce una pérdida de fidelidad medible frente al BF16 (KL de 0.005763 en WikiText-2, acuerdo top-1 de 96.63%); para tareas sensibles a la precisión puede ser preferible la variante 8-bit o el modelo original.
- El formato MLX es específico de Apple Silicon; no es desplegable en GPUs NVIDIA/AMD ni en servidores x86 estándar sin conversión.
- La versión 5.0 elimina la salida de tablas en JSON (`<tables_json>`) presente en 4.1, lo que puede romper flujos existentes que dependan de ese formato.
- Riesgo de alucinación inherente a los modelos de lenguaje: la extracción de valores de gráficos y tablas debe validarse en producción, especialmente con documentos de baja calidad o layouts atípicos.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; el modelo hereda los del modelo base y sus datos de entrenamiento.
- La longitud de contexto no está documentada, lo que limita la planificación de cargas con documentos extensos o muchas imágenes.
- El recuento de parámetros no está verificado por la plataforma y no debe usarse para inferir el tamaño de pesos o la VRAM a partir de él.
- Licencia Apache-2.0: permite uso comercial con atribución y aviso de cambios; conviene revisar el archivo NOTICE del repositorio.

## Enlaces

- Hugging Face (cuantización 6-bit): https://huggingface.co/Xylolabs/granite-vision-5.0-4b-MLX-6bit
- Modelo base: https://huggingface.co/ibm-granite/granite-vision-5.0-4b
- Variante 4-bit: https://huggingface.co/Xylolabs/granite-vision-5.0-4b-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/granite-vision-5.0-4b-MLX-8bit
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Granite Docling v2 (2B): https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Granite Docling v2 (500M): https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Granite Embedding Vision: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Docling: https://github.com/docling-project/docling
- Granite Vision 4.1 4B: https://huggingface.co/ibm-granite/granite-vision-4.1-4b
- Papers referenciados en los tags: arxiv:1911.10683, arxiv:2603.11243, arxiv:2502.09927, arxiv:2603.27064, arxiv:2402.03300, arxiv:2203.12555, arxiv:2406.04334

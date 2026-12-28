# Xylolabs/granite-vision-5.0-4b-MLX-8bit

## Resumen

Granite Vision 5.0 4B es un modelo de visión y lenguaje compacto desarrollado por IBM para comprensión visual de documentos. Extrae datos de gráficos, convierte tablas complejas a formatos estructurados, captura campos de formularios y facturas, y describe figuras y diagramas. Está diseñado para complementar conversores de documentos como Docling: el conversor analiza la página y Granite Vision enriquece el resultado extrayendo y resumiendo los elementos visuales complejos que contiene.

La versión aquí presentada es una cuantización de 8 bits en formato MLX realizada por Xylolabs, pensada para ejecutarse con `mlx-vlm` en hardware Apple Silicon. El modelo de lenguaje se cuantiza a 8 bits mientras que el codificador visual y los proyectores permanecen en BF16. El repositorio ocupa 5,1 GB y la cuantización de 8 bits alcanza un 97,83 % de acuerdo top-1 con el modelo BF16 en WikiText-2.

Granite Vision 5.0 se publica junto a Granite Docling v2 (2B y 500M), que convierte páginas completas, y Granite Embedding Vision, que hace los documentos buscables entre texto e imágenes. La versión 5.0 incorpora un entrenamiento posterior con GRPO, soporte de gráficos multipanel y multilingüismo en gráficos (12 idiomas) y tablas (chino y japonés).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language model (VLM) basado en transformer; misma arquitectura que Granite Vision 4.1 4B |
| Parámetros totales | 4B (según nombre del modelo; recuento no verificado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8 bits (MLX); el repositorio base ofrece también 4 y 6 bits en MLX |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 8 bits) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Granite Vision 4.1 4B, un VLM de tipo transformer con codificador visual y proyectores que permanecen en BF16 en esta cuantización, mientras que el modelo de lenguaje se cuantiza a 8 bits. El entrenamiento de la versión 5.0 se rehízo con datos revisados y añade una etapa de post-entrenamiento con GRPO (Group Relative Policy Optimization) con recompensas específicas por tarea, lo que mejora la precisión en extracción de gráficos y pares clave-valor.

Las tareas de gráficos y tablas se activan mediante etiquetas cortas de tarea (`<chart2csv>`, `<chart2summary>`, `<chart2code>`, `<tables_html>`, `<tables_otsl>`) que la plantilla de chat expande. La versión 5.0 elimina la salida JSON de tablas (`<tables_json>`) en favor de los formatos más compactos HTML y OTSL. No se dispone de datos sobre el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Extracción de datos de gráficos como CSV, resumen o código Python que recrea el gráfico.
- Soporte de gráficos multipanel: extrae datos y resúmenes de figuras con varios gráficos.
- Conversión de tablas complejas (celdas combinadas, diseños complejos) a HTML u OTSL.
- Extracción de campos y pares clave-valor definidos por un esquema JSON en facturas, recibos y formularios.
- Descripción y resumen de imágenes, figuras, diagramas y fotografías.
- Respuesta a preguntas simples sobre imágenes de documentos.
- Extracción de elementos de interfaz (cuadro delimitador, clase y texto) de capturas de aplicaciones web y de escritorio.
- Multilingüismo: gráficos en 12 idiomas y tablas en chino y japonés.
- Compatibilidad con las tareas y prompts de Granite Vision 4.1 4B (salvo la salida JSON de tablas).
- No se indica soporte explícito de tool calling ni de modo de razonamiento en la información disponible.

## Casos de uso

- Digitalización de informes financieros: el modelo convierte gráficos de barras y líneas en CSV o resúmenes, integrándose en pipelines de extracción documental donde Docling parsea la página y Granite Vision extrae los datos de los gráficos incrustados.
- Procesamiento de facturas y recibos: extrae campos definidos por un esquema JSON (importe, fecha, proveedor) de documentos escaneados, adecuado por su precisión en pares clave-valor tras el post-entrenamiento con GRPO.
- Conversión de tablas de informes a HTML u OTSL: maneja celdas combinadas y diseños complejos, útil para alimentar sistemas de gestión documental o bases de datos estructuradas.
- Análisis de figuras científicas multipanel: extrae los datos de cada panel y resume la figura completa, aplicable a revisión de literatura técnica.
- Automatización de pruebas de interfaz: extrae cuadros delimitadores, clases y texto de capturas de aplicaciones web y de escritorio para generar selectores o validar estados de UI.
- Accesibilidad documental: describe diagramas y fotografías para generar texto alternativo en 12 idiomas.
- Despliegue local en Apple Silicon: la cuantización MLX de 8 bits (5,1 GB) permite ejecutar el modelo en Mac con `mlx-vlm`, útil para prototipado y procesamiento de documentos sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye métricas de fidelidad de la cuantización frente al modelo BF16 (divergencia KL media y acuerdo top-1 del modelo de lenguaje):

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit | 3,50 GB | 0,036985 | 90,84 % | 0,037632 | 93,30 % | 0,033137 | 90,52 % |
| MLX 6-bit | 4,29 GB | 0,005763 | 96,63 % | 0,004199 | 97,52 % | 0,003533 | 97,01 % |
| MLX 8-bit | 5,08 GB | 0,002268 | 97,83 % | 0,001563 | 98,55 % | 0,001554 | 97,90 % |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 5,1 GB; la inferencia requiere memoria unificada suficiente para los pesos más el estado de activación, no cuantificado en la información disponible.
- Hardware objetivo: Apple Silicon (formato MLX, librería `mlx-vlm >= 0.8.6`); no está pensado para GPU NVIDIA en este formato.
- Cabe en equipos Apple con memoria unificada de al menos 8 GB, aunque el margen real depende de la longitud de contexto y la resolución de imagen.
- Despliegue: `mlx-vlm` mediante `python -m mlx_vlm.generate`; no se indican opciones para vLLM, llama.cpp, Ollama o TGI en este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Granite Vision 5.0 4B (MLX 8-bit, este) | 4B | No disponible | Apache-2.0 | Hugging Face (MLX) |
| Granite Vision 4.1 4B | 4B | No disponible | Apache-2.0 | Hugging Face (BF16) |
| Granite Docling v2 2B | 2B | No disponible | No disponible | Hugging Face |
| Granite Embedding Vision 748M r2 | 748M | No disponible | No disponible | Hugging Face |

La comparativa de rendimiento frente a estos modelos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización de 8 bits introduce una divergencia KL media de 0,002268 en WikiText-2 y un acuerdo top-1 del 97,83 %; no es idéntica al modelo BF16.
- El modelo está orientado a documentos; su comportamiento fuera de tareas de extracción documental no está documentado.
- La salida JSON de tablas (`<tables_json>`) se elimina en 5.0; los flujos existentes que la usen deben migrar a HTML u OTSL.
- El soporte multilingüe de tablas se limita a chino y japonés; el de gráficos a 12 idiomas.
- Riesgo de alucinación en la extracción de datos de gráficos y tablas no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles.
- Licencia Apache-2.0 permite uso comercial; se recomienda revisar el archivo NOTICE del repositorio.
- Este repositorio es una cuantización de terceros (Xylolabs) del modelo de IBM; la calidad de la cuantización y el soporte dependen del mantenedor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-vision-5.0-4b-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-vision-5.0-4b
- Cuantización MLX 4-bit: https://huggingface.co/Xylolabs/granite-vision-5.0-4b-MLX-4bit
- Cuantización MLX 6-bit: https://huggingface.co/Xylolabs/granite-vision-5.0-4b-MLX-6bit
- Granite Docling v2 2B: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Granite Docling v2 500M: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Granite Embedding Vision: https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2
- Granite Vision 4.1 4B: https://huggingface.co/ibm-granite/granite-vision-4.1-4b
- mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Docling: https://github.com/docling-project/docling
- Benchmarks de cuantización: https://huggingface.co/Xylolabs/granite-vision-5.0-4b-MLX-8bit/blob/main/BENCHMARKS.md
- Precisión por tamaño: https://huggingface.co/Xylolabs/granite-vision-5.0-4b-MLX-8bit/blob/main/accuracy-by-size.csv

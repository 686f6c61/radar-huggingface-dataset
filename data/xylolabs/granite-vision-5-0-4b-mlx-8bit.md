# Xylolabs/granite-vision-5.0-4b-MLX-8bit

## Resumen

Granite-vision-5.0-4b-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo IBM Granite Vision 5.0 4B, un VLM compacto orientado a la comprensión de documentos visuales. Lo publica Xylolabs, no IBM, y está pensado para ejecutarse en Apple Silicon mediante la librería `mlx-vlm`. El modelo base extrae datos de gráficas, convierte tablas complejas a formatos estructurados, captura campos de formularios y facturas y describe imágenes, figuras y diagramas.

La versión 5.0 introduce mejoras sobre la 4.1 en precisión de extracción de gráficas y pares clave-valor, añade soporte para gráficas multi-panel y amplía el multilingüismo a 12 idiomas en gráficas y a chino y japonés en tablas. Herbarium de entrenamiento reestructurado y una etapa de post-entrenamiento con GRPO y recompensas específicas por tarea. La arquitectura es la misma que la de Granite Vision 4.1 4B, con prompts compatibles salvo la retirada de la salida JSON de tablas.

Esta cuantización concreta mantiene el modelo de lenguaje en 8 bits y deja el codificador visual y los proyectores en BF16, con un tamaño de repositorio de 5,1 GB. Es relevante para desarrolladores en macOS que necesitan capacidades de extracción documental en local sin depender de APIs externas, con una divergencia KL media frente a BF16 de 0,002268 en WikiText-2.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language model (VLM) basada en la arquitectura de Granite Vision 4.1 4B; el modelo de lenguaje en 8 bits, codificador visual y proyectores en BF16 |
| Parámetros totales | 4B (según nombre del modelo base; recuento de parámetros no verificado) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 8 bits (MLX); el autor publica también versiones de 4 y 6 bits |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 5,1 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Granite Vision 4.1 4B, con un codificador visual acoplado a un modelo de lenguaje de 4B parámetros mediante proyectores. En esta cuantización de Xylolabs, el modelo de lenguaje se comprime a 8 bits mientras que el codificador visual y los proyectores permanecen en BF16 para preservar la calidad de la representación visual. La librería de inferencia es `mlx-vlm` (versión mínima 0.8.6).

El entrenamiento incluye una etapa de post-entrenamiento con GRPO y recompensas específicas por tarea, además de un rediseño de los datos de entrenamiento que mejora la precisión en extracción de gráficas y pares clave-valor. El modelo está diseñado para complementar convertidores de documentos como Docling: el convertidor analiza la página y Granite Vision enriquece el resultado extrayendo y resumiendo los elementos visuales complejos. Los detalles sobre número de tokens de entrenamiento y composición del dataset no están disponibles en la información proporcionada.

## Capacidades

- Extracción de datos de gráficas en formato CSV mediante la etiqueta `<chart2csv>`, con soporte para 12 idiomas.
- Generación de resúmenes de gráficas mediante `<chart2summary>`.
- Generación de código Python que recrea una gráfica.
- Extracción de datos de cada panel en figuras multi-panel y resumen del conjunto.
- Conversión de tablas recortadas complejas, incluidas celdas combinadas, a HTML (`<tables_html>`) o OTSL (`<tables_otsl>`), con soporte de chino y japonés.
- Extracción de pares clave-valor definidos por un esquema JSON en facturas, recibos y formularios.
- Descripción y resumen de imágenes, figuras, diagramas y fotos; respuesta a preguntas sencillas sobre imágenes de documentos.
- Extracción de elementos de interfaz (bounding box, clase y texto) de capturas de pantalla de aplicaciones web y de escritorio.
- Respuesta a preguntas en lenguaje natural sobre imágenes.
- Capacidad multilingüe en 12 idiomas.
- Soporte de tool calling, agentes o modo de razonamiento: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de facturas y recibos: el modelo extrae campos definidos por un esquema JSON de facturas escaneadas, lo que permite alimentar sistemas de contabilidad sin transcripción manual.
- Extracción de series temporales de gráficas en informes: con `<chart2csv>` se convierte una gráfica de un PDF a CSV estructurado, útil para análisis financiero o científicos sobre documentos publicados.
- Conversión de tablas complejas de PDF a HTML: con `<tables_html>` o `<tables_otsl>` se manejan tablas con celdas combinadas que los extractores genéricos no resuelven, integrándose en pipelines de ingestión documental.
- Enriquecimiento de pipelines Docling: el convertidor procesa el texto y el layout de la página y Granite Vision añade la información de los elementos visuales (gráficas, diagramas, tablas), mejorando la calidad del documento estructurado resultante.
- Automatización de formularios en escritorio: la extracción de elementos de interfaz de capturas de pantalla permite construir agentes que localizan campos y botones en aplicaciones sin API.
- Resumen de figuras científicas: el modelo describe y resume diagramas y figuras de artículos, lo que facilita la revisión rápida de literatura técnica.
- Procesamiento local en macOS: al estar en formato MLX, se puede ejecutar en Apple Silicon sin conexión a red ni APIs externas, lo que resulta adecuado para documentos con requisitos de privacidad.
- Indexación multimodal de documentos: combinado con Granite Embedding Vision, las descripciones y extracciones generadas permiten buscar contenido visual en un corpus documental.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a BF16 (divergencia KL media y acuerdo top-1) en WikiText-2, chat y texto reservado:

| Versión | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 3,50 GB | 0,036985 | 90,84 % | 0,037632 | 93,30 % | 0,033137 | 90,52 % |
| Xylolabs MLX 6-bit | 4,29 GB | 0,005763 | 96,63 % | 0,004199 | 97,52 % | 0,003533 | 97,01 % |
| Xylolabs MLX 8-bit | 5,08 GB | 0,002268 | 97,83 % | 0,001563 | 98,55 % | 0,001554 | 97,90 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 5,1 GB en disco con pesos de 8 bits; la memoria necesaria en ejecución será algo superior a esa cifra, aunque no se proporciona un dato medido.
- GPU recomendadas: el formato MLX está orientado a Apple Silicon (chips M). No se mencionan GPU NVIDIA en la información disponible.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente para alojar los 5,1 GB de pesos más el estado de inferencia.
- Opciones de despliegue: `mlx-vlm` (>=0.8.6) mediante `python -m mlx_vlm.generate`; también se enlaza la guía de Model Zoo de Xylolabs. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs/granite-vision-5.0-4b-MLX-8bit | 4B (no verificado) | No disponible | Apache-2.0 | Hugging Face, MLX | Cuantización 8 bits para Apple Silicon |
| Xylolabs/granite-vision-5.0-4b-MLX-6bit | 4B (no verificado) | No disponible | Apache-2.0 | Hugging Face, MLX | 4,29 GB; KL 0,005763 en WikiText-2 |
| Xylolabs/granite-vision-5.0-4b-MLX-4bit | 4B (no verificado) | No disponible | Apache-2.0 | Hugging Face, MLX | 3,50 GB; KL 0,036985 en WikiText-2 |
| ibm-granite/granite-vision-5.0-4b | 4B | No disponible | Apache-2.0 | Hugging Face | Modelo base en BF16 del que deriva esta cuantización |
| Granite Docling v2 (2B / 500M) | 2B y 500M | No disponible | No disponible | Hugging Face | Modelo complementario para conversión de páginas completas, no extracción de elementos visuales |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el modelo responde a preguntas abiertas sobre imágenes y describe figuras; no se documentan tasas de alucinación, pero como VLM generativo existe riesgo en descripciones y extracciones sin validación posterior.
- Limitaciones de idioma: el multilingüismo de gráficas cubre 12 idiomas, pero las tablas solo añaden chino y japonés; no se especifica cobertura multilingüe para el resto de tareas.
- Formatos retirados: la salida JSON de tablas (`<tables_json>`) se elimina en 5.0 en favor de HTML y OTSL, lo que rompe flujos que la usaran en 4.1.
- Restricciones de licencia: Apache-2.0, permite uso comercial con las obligaciones de atribución y aviso correspondientes; el autor incluye un archivo NOTICE adicional.
- Caveats para producción: esta cuantización depende de `mlx-vlm` y de hardware Apple Silicon; el recuento de parámetros del repositorio figura como no verificado por parte de Hugging Face; la longitud de contexto no está documentada, lo que dificulta planificar cargas de documentos extensos.

## Enlaces

- [Hugging Face: Xylolabs/granite-vision-5.0-4b-MLX-8bit](https://huggingface.co/Xylolabs/granite-vision-5.0-4b-MLX-8bit)
- [Modelo base: ibm-granite/granite-vision-5.0-4b](https://huggingface.co/ibm-granite/granite-vision-5.0-4b)
- [Versión 4 bits](https://huggingface.co/Xylolabs/granite-vision-5.0-4b-MLX-4bit)
- [Versión 6 bits](https://huggingface.co/Xylolabs/granite-vision-5.0-4b-MLX-6bit)
- [Guía de ejecución en Model Zoo](https://modelzoo.xylolabs.com/m/granite-vision-5.0-4b-mlx-8bit/)
- [Repositorio Neywa-Labs/mlx-vlm](https://github.com/Neywa-Labs/mlx-vlm)
- [Granite Docling v2 (2B)](https://huggingface.co/ibm-granite/granite-docling-v2-2b)
- [Granite Embedding Vision](https://huggingface.co/ibm-granite/granite-embedding-748m-vision-r2)
- [Docling](https://github.com/docling-project/docling)
- [BENCHMARKS.md](./BENCHMARKS.md) · [accuracy-by-size.csv](./accuracy-by-size.csv) (incluidos en el repositorio)

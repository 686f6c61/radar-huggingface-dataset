# Xylolabs/granite-docling-v2-2b-MLX-8bit

## Resumen

Granite Docling V2 2B es un modelo vision-language compacto desarrollado por el equipo Docling de IBM, diseñado específicamente para convertir imágenes de páginas de documentos en DocLang, un lenguaje de marcado que registra el tipo, la posición y el orden de lectura de cada elemento junto con su contenido. El modelo es la evolución de SmolDocling y Granite-Docling 258M, y su objetivo es resolver el problema del parseo estructurado de documentos: extraer encabezados, párrafos, listas, tablas con celdas combinadas, fórmulas LaTeX, código, imágenes con sus pies y texto impreso, además de encabezados y pies de página, todo en una sola generación.

La versión aquí presentada es una cuantización MLX de 8 bits publicada por Xylolabs sobre el modelo base `ibm-granite/granite-docling-v2-2b`, con el codificador de visión y los conectores mantenidos en BF16. Con un tamaño de pesos de 2,78 GB, está pensada para ejecutarse en Apple Silicon mediante `mlx-vlm`. El modelo destaca por su precisión: un 95,8% de contenido 1 − NED agrupado sobre 20.502 páginas de diez benchmarks, por delante de sistemas más del doble de grandes, y por su velocidad (unas 10 páginas por segundo en una H100 con vLLM y decodificación especulativa MTP).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 2B (según nombre del modelo base); recuento sin verificar |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica también versiones de 4 y 6 bits |
| Idiomas soportados | no disponibles en metadatos; la model card menciona soporte multilingüe reforzado en chino, japonés, coreano, hindi, ruso y árabe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX); tamaño del repo 2,8 GB |

## Arquitectura y entrenamiento

El modelo base es un vision-language de 2B parámetros que procesa una imagen de página y genera DocLang como salida autorregresiva. La model card no detalla la arquitectura interna (tipo de transformer, número de capas, mecanismo de atención), por lo que esos datos no están disponibles. Sí se indica que la cuantización MLX de 8 bits mantiene el codificador de visión y los conectores en BF16, mientras que los pesos del modelo de lenguaje se cuantizan a 8 bits.

En cuanto al entrenamiento, la información disponible no especifica el número de tokens ni la composición del dataset. La model card menciona que el modelo incluye decodificación especulativa MTP (multi-token prediction) para acelerar la inferencia, y que puede pedirse al modelo que decodifique solo lo necesario (por ejemplo, solo tablas o solo fórmulas), lo que reduce el trabajo de generación. La evaluación de la cuantización se realizó en NVIDIA H200 con PyTorch y transformers, comparando contra BF16 en WikiText-2, chat, texto reservado y un prompt de página DocLang.

## Capacidades

- Generación de texto estructurado en DocLang a partir de imágenes de páginas.
- Extracción de encabezados, párrafos, listas, tablas con celdas combinadas y de cabecera, fórmulas LaTeX, código y pies de página.
- Detección de imágenes con su tipo, pie de foto y texto impreso dentro de ellas; el prompt `[<detailed>]` añade una descripción.
- Registro de la posición (bounding box) y el orden de lectura de cada elemento.
- Exportación del resultado a Markdown, HTML o JSON mediante `docling-core`.
- Decodificación selectiva: se puede pedir solo tablas, solo fórmulas o solo texto con cajas.
- Soporte multilingüe, especialmente reforzado en chino, japonés, coreano, hindi, ruso y árabe, y en páginas mixtas chino-inglés.
- Lectura de texto manuscrito y formularios, con menor precisión que el texto impreso.
- Ejecución en Transformers, vLLM y MLX; decodificación especulativa MTP para acelerar la inferencia.
- No se menciona soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Digitalización de archivos y bibliotecas: el modelo convierte imágenes de páginas escaneadas en DocLang y luego a Markdown o JSON, preservando estructura, tablas y fórmulas; su precisión del 95,8% en 1 − NED lo hace adecuado para corpus históricos y documentos técnicos.
- Extracción de tablas financieras y científicas: con la decodificación selectiva de tablas, se obtienen celdas combinadas y cabeceras sin generar el resto del contenido, lo que acelera pipelines de ingesta de informes.
- Procesamiento de artículos científicos: extrae fórmulas LaTeX, código y figuras con sus pies, facilitando la conversión de PDFs a formatos reutilizables en bases de conocimiento.
- Automatización de formularios y documentos manuscritos: su capacidad de lectura de manuscritos permite procesar formularios y notas, aunque con menor precisión que el texto impreso, por lo que conviene validar la salida.
- Ingesta multilingüe para RAG: al soportar chino, japonés, coreano, hindi, ruso y árabe, puede alimentar pipelines de recuperación aumentada sobre documentos en varios idiomas.
- Procesamiento a gran escala en servidores: con vLLM y decodificación especulativa MTP alcanza unas 10 páginas por segundo en una H100, lo que permite digitalizar lotes grandes en producción.
- Ejecución local en Apple Silicon: la versión MLX de 8 bits (2,78 GB) permite parsear documentos en un Mac sin GPU dedicada, útil para prototipos y flujos de trabajo personales.

## Benchmarks y rendimiento

La model card reporta precisión del modelo base: 95,8% de contenido 1 − NED agrupado sobre 20.502 páginas de diez benchmarks, frente al 23,3% de distancia de edición de Granite-Docling 258M (que baja al 4,2%). No se detallan resultados por benchmark individual.

Para la cuantización MLX de 8 bits, la model card incluye una tabla de divergencia KL frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | DocLang tokens |
|---|---:|---:|---:|---:|---:|---:|---|
| MLX 4-bit | 1,91 GB | 0,209362 | 0,406345 | 0,274151 | 0,296619 | 71,62% | 70/70 |
| MLX 6-bit | 2,35 GB | 0,036515 | 0,015450 | 0,067129 | 0,039698 | 91,06% | 70/70 |
| MLX 8-bit | 2,78 GB | 0,015944 | 0,004485 | 0,001504 | 0,007311 | 97,29% | 70/70 |

## Requisitos de hardware

- VRAM estimada: el repo ocupa 2,8 GB en disco; la inferencia en MLX requiere memoria unificada suficiente para cargar los pesos (aproximadamente 3 GB más overhead).
- GPU recomendadas: Apple Silicon para la versión MLX; para el modelo base, la model card cita NVIDIA H100 con vLLM (unas 10 páginas por segundo con MTP, unas 7 sin él).
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada; no se dispone de datos para GPUs NVIDIA de consumo.
- Opciones de despliegue: `mlx-vlm` (requerido para esta cuantización), Transformers, vLLM y MLX.
- Latencia y throughput: aproximadamente 10 páginas por segundo en una H100 con vLLM y decodificación especulativa MTP; aproximadamente 7 sin ella. No hay datos de latencia para la versión MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Docling V2 2B (este) | 2B | no disponible | 95,8% 1 − NED en 20.502 paginas | Apache-2.0 | Hugging Face, MLX, vLLM |
| Granite-Docling 258M | 258M | no disponible | 23,3% de distancia de edicion (inferior) | no disponible | Hugging Face |
| Granite Docling V2 500M | 500M | no disponible | 94,0% 1 − NED, ~18,5 paginas/s en H100 | no disponible | Hugging Face |
| SmolDocling-256M-preview | 256M | no disponible | no disponible | no disponible | Hugging Face |

La model card menciona además comparaciones con dots.mocr, MinerU 2.5 Pro, Chandra, Unlimited-OCR 2, LightOnOCR 3 y Nemotron 3.5 Parse, pero sin cifras detalladas en la información disponible.

## Limitaciones y advertencias

- La lectura de texto manuscrito es menos precisa que la de texto impreso; conviene validar la salida en documentos manuscritos.
- No se dispone de datos sobre sesgos del modelo ni sobre tasas de alucinación.
- La longitud de contexto no está documentada, lo que dificulta planificar el procesamiento de páginas muy densas.
- La cuantización de 8 bits introduce una divergencia KL media de 0,007311 frente a BF16 y una concordancia Top-1 del 97,29%; las versiones de 4 y 6 bits tienen mayor pérdida (Top-1 de 71,62% y 91,06% respectivamente).
- La licencia Apache-2.0 permite uso comercial, pero debe revisarse el archivo NOTICE para conocer las modificaciones respecto al modelo base.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La versión MLX requiere `mlx-vlm` con soporte para `granite_docling`; no funcionará con versiones antiguas.
- El modelo está especializado en parseo de documentos; no se documentan capacidades generales de conversación, tool calling ni agentes.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Xylolabs/granite-docling-v2-2b-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Versión MLX 4-bit: https://huggingface.co/Xylolabs/granite-docling-v2-2b-MLX-4bit
- Versión MLX 6-bit: https://huggingface.co/Xylolabs/granite-docling-v2-2b-MLX-6bit
- Informe técnico: https://arxiv.org/abs/2611.37727
- Benchmark Explorer: https://docling.ai/benchmarks
- Demo: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Repositorio Docling: https://github.com/docling-project/docling
- Docling Core: https://github.com/docling-project/docling-core
- Hermano 500M: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- SmolDocling: https://huggingface.co/docling-project/SmolDocling-256M-preview
- Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M

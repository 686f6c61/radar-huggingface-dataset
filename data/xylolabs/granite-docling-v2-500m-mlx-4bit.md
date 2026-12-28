# Xylolabs/granite-docling-v2-500m-MLX-4bit

## Resumen

Granite Docling V2 500M es un modelo de visión-lenguaje de 500 millones de parámetros desarrollado por el equipo Docling de IBM, diseñado específicamente para convertir imágenes de páginas de documentos en DocLang, un lenguaje de marcado que preserva la estructura del documento (tipos de elemento, posiciones, orden de lectura y contenido). Es el miembro pequeño y rápido de la familia Granite Docling V2 y sucede a SmolDocling y Granite-Docling 258M.

La ficha que nos ocupa es la cuantización MLX de 4 bits publicada por Xylolabs, que reduce los pesos a 0,53 GB manteniendo el codificador visual y los conectores en BF16. Está pensada para entornos con memoria limitada en Apple Silicon mediante `mlx-vlm`.

Su relevancia radica en que combina una precisión superior a su tamaño (94,0 % de contenido 1 − NED en 20.502 páginas de diez benchmarks) con un presupuesto de visión adaptativo que usa 64 tokens por tile en páginas normales y 256 en páginas densas, además de soporte multilingüe mejorado y lectura de manuscritos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language transformer con router de densidad adaptativo (familia Granite Docling V2) |
| Parámetros totales | 500M (modelo base); cuantización MLX 4-bit de 0,53 GB |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit MLX (pesos < 4,5 bpw); codificador visual y conectores en BF16 |
| Idiomas soportados | no disponibles en la ficha; la model card del base menciona inglés, chino, japonés, coreano, hindi, ruso y árabe, además de páginas mixtas chino-inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un vision-language transformer de 500M parámetros que procesa una imagen de página y genera DocLang, un formato que registra tipo de elemento, caja delimitadora y orden de lectura junto con el contenido. Incorpora un router de densidad aprendido que decide el presupuesto de tokens visuales: 64 tokens por tile en páginas ordinarias y 256 tokens por tile cuando detecta páginas densas (periódicos, impresión CJK pequeña). La cuantización de Xylolabs aplica 4 bits a los pesos del transformer manteniendo el codificador visual y los conectores en BF16.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La model card del modelo base cita un informe técnico (arXiv:2611.37727) y un explorador de benchmarks, pero la información proporcionada no detalla el proceso de entrenamiento.

## Capacidades

- Conversión de imagen de página a DocLang con estructura completa: encabezados, párrafos, listas, tablas con celdas combinadas y de cabecera, fórmulas LaTeX, código, imágenes con pie y texto impreso dentro de ellas, y cabeceras y pies de página.
- Exportación del resultado a Markdown, HTML o JSON mediante `docling-core`.
- Presupuesto de visión adaptativo: 64 o 256 tokens por tile según la densidad de la página.
- Prompts selectivos para decodificar solo tablas, solo fórmulas o solo texto con cajas.
- Lectura de manuscritos y formularios, con precisión inferior a la del texto impreso.
- Capacidad multilingüe mejorada respecto a Granite-Docling 258M, especialmente en chino, japonés, coreano, hindi, ruso, árabe y páginas mixtas chino-inglés.
- Prompt `[<detailed>]` para añadir descripción de imágenes.
- No se menciona soporte de tool calling, agentes ni modo de razonamiento explícito.

## Casos de uso

- Digitalización de archivos empresariales: el modelo convierte páginas escaneadas en DocLang y luego a Markdown o JSON, preservando tablas, fórmulas y orden de lectura, lo que permite indexar documentos estructurados en un pipeline RAG.
- Extracción de tablas financieras: con un prompt selectivo de tablas, el modelo decodifica únicamente la estructura de celdas (incluidas combinadas y de cabecera), reduciendo tokens generados y facilitando la carga directa en hojas de cálculo.
- Procesamiento de artículos científicos: reconoce fórmulas LaTeX, código y figuras con sus pies, lo que permite reconstruir el documento en HTML o Markdown para repositorios de publicaciones.
- Lectura de formularios manuscritos: aunque el texto impreso es más preciso, el modelo puede extraer campos y notas manuscritas de formularios, útil en digitalización de expedientes.
- Procesamiento multilingüe de prensa y documentos CJK: el router de densidad re-codifica páginas densas a 256 tokens por tile, lo que mejora la lectura de periódicos y texto asiático pequeño.
- Despliegue en portátiles Apple Silicon: la cuantización MLX 4-bit de 0,53 GB permite ejecutar la conversión de páginas en un Mac con memoria limitada mediante `mlx-vlm`, sin GPU dedicada.
- Enriquecimiento de imágenes en documentos: con el prompt `[<detailed>]` se obtiene una descripción de cada imagen además de su tipo y pie, útil para accesibilidad o búsqueda semántica.

## Benchmarks y rendimiento

La model card del modelo base reporta 94,0 % de contenido 1 − NED agrupado sobre 20.502 páginas de diez benchmarks, por delante de Nemotron 3.5 Parse (0,6B) y Unlimited-OCR 2 (3,3B); la distancia de edición baja del 23,3 % con Granite-Docling 258M al 6,0 %. El modelo base alcanza unas 18,5 páginas por segundo en una H100 con vLLM y decodificación especulativa MTP, y unas 14 sin ella.

La cuantización MLX 4-bit de Xylolabs se evaluó frente a BF16 en H200 (PyTorch 2.15.0+cu132, transformers 5.27.0) con los siguientes resultados:

| Cuantización | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Tokens DocLang |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 0,53 GB | 0,070289 | 0,076327 | 0,124805 | 0,090474 | 83,42 % | 24/72 |
| Xylolabs MLX 6-bit | 0,63 GB | 0,005002 | 0,005738 | 0,024364 | 0,011701 | 95,05 % | 72/72 |
| Xylolabs MLX 8-bit | 0,72 GB | 0,000328 | 0,000319 | 0,008482 | 0,003043 | 98,57 % | 72/72 |

## Requisitos de hardware

- VRAM estimada: 0,53 GB de pesos en 4-bit MLX; el consumo real depende de la imagen de entrada y del presupuesto de tokens visuales (64 o 256 por tile).
- GPU recomendadas: el modelo base se evaluó en H100 con vLLM (18,5 páginas/s con MTP, 14 sin él) y la cuantización en H200 para medir precisión; para la versión MLX se requiere Apple Silicon.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada mediante `mlx-vlm`; no está pensada para CUDA.
- Opciones de despliegue: `mlx-vlm` (requiere soporte `granite_docling`), `python -m mlx_vlm.generate`; el modelo base soporta Transformers y vLLM.
- Latencia y throughput: no disponibles para la versión MLX 4-bit; para el base, 18,5 páginas/s en H100 con vLLM y MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Docling V2 500M (base) | 500M | no disponible | 94,0 % contenido 1 − NED en 10 benchmarks | Apache-2.0 | Hugging Face |
| Granite-Docling 258M | 258M | no disponible | 23,3 % de distancia de edición (frente al 6,0 % de V2) | no disponible | Hugging Face |
| SmolDocling-256M-preview | 256M | no disponible | no disponible | no disponible | Hugging Face |
| Nemotron 3.5 Parse | 0,6B | no disponible | por debajo de Granite Docling V2 500M | no disponible | no disponible |
| Unlimited-OCR 2 | 3,3B | no disponible | por debajo de Granite Docling V2 500M | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantización 4-bit degrada notablemente la fidelidad: Top-1 del 83,42 % y solo 24 de 72 tokens DocLang correctos, frente a 72/72 en 6-bit y 8-bit. Para producción con requisitos de estructura conviene usar 6-bit o 8-bit.
- La model card advierte de que la cuantización 4-bit está pensada para entornos con memoria limitada.
- El texto manuscrito se lee con menor precisión que el texto impreso.
- No se dispone de información sobre sesgos del modelo ni sobre riesgos de alucinación en la información proporcionada.
- La longitud de contexto no está documentada.
- La licencia Apache-2.0 permite uso comercial, pero debe revisarse el archivo NOTICE para conocer la revisión fuente y las modificaciones introducidas por Xylolabs.
- El modelo está orientado exclusivamente a análisis de documentos; no se documentan capacidades de conversación general ni de tool calling.
- El alcance del recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- https://huggingface.co/Xylolabs/granite-docling-v2-500m-MLX-4bit
- https://huggingface.co/ibm-granite/granite-docling-v2-500m
- https://huggingface.co/Xylolabs/granite-docling-v2-500m-MLX-6bit
- https://huggingface.co/Xylolabs/granite-docling-v2-500m-MLX-8bit
- https://huggingface.co/ibm-granite/granite-docling-v2-2b
- https://huggingface.co/docling-project/SmolDocling-256M-preview
- https://huggingface.co/ibm-granite/granite-docling-258M
- https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- https://arxiv.org/abs/2611.37727
- https://arxiv.org/abs/2305.03393
- https://docling.ai/benchmarks
- https://github.com/docling-project/docling
- https://github.com/docling-project/docling-core
- https://github.com/Neywa-Labs/mlx-vlm
- https://modelzoo.xylolabs.com/m/granite-docling-v2-500m-mlx-4bit/
- https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg

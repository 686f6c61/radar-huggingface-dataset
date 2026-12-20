# Xylolabs/granite-docling-v2-2b-MLX-6bit

## Resumen

Granite Docling V2 2B es un modelo compacto de visión y lenguaje (VLM) desarrollado por el equipo Docling de IBM, cuyo propósito es convertir la imagen de una página en DocLang, un lenguaje de marcado que registra el tipo, la posición y el orden de lectura de cada elemento, junto con su contenido. En una sola generación produce encabezados, párrafos, listas, tablas con celdas combinadas y de cabecera, fórmulas en LaTeX, código, imágenes con pies y texto incrustado, además de cabeceras y pies de página. El resultado se puede exportar a Markdown, HTML o JSON mediante `docling-core`.

Este repositorio concreto, `Xylolabs/granite-docling-v2-2b-MLX-6bit`, es una cuantización de 6 bits en formato MLX del modelo base `ibm-granite/granite-docling-v2-2b`, con el codificador visual y los conectores mantenidos en BF16. Está pensado para ejecutarse en Apple Silicon mediante `mlx-vlm`. Es relevante ahora porque ofrece un equilibrio entre tamaño (2,35 GB) y fidelidad frente al modelo BF16 (KL medio de 0,0397 y 91,06 % de acuerdo top-1 en las pruebas del autor), lo que permite desplegar análisis de documentos en equipos con memoria limitada sin renunciar a la precisión del modelo original.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (base `granite-docling`, librería `mlx-vlm`); codificador visual y conectores en BF16 |
| Parametros totales | 2B (según el nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits (MLX); el autor publica también variantes de 4 y 8 bits |
| Idiomas soportados | No disponibles en la ficha; la model card del modelo base menciona mayor precisión que Granite-Docling 258M en chino, japonés, coreano, hindi, ruso y árabe, además de páginas mixtas chino-inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, cuantización de 6 bits) |

## Arquitectura y entrenamiento

El modelo base es un VLM compacto de 2B parámetros que toma una imagen de página y genera una secuencia DocLang. En esta cuantización de Xylolabs, los pesos lineales del modelo de lenguaje se comprimen a 6 bits en MLX, mientras que el codificador visual y los conectores permanecen en BF16 para preservar la calidad de la extracción de características visuales. El tamaño final del repositorio es de 2,4 GB (2,35 GB de pesos). La model card del modelo base menciona decodificación especulativa MTP (multi-token prediction) como innovación de rendimiento, aunque no se detallan los datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) en la información disponible.

El autor de la cuantización publica mediciones de fidelidad frente a BF16 en NVIDIA H200 con PyTorch 2.15.0+cu132 y `transformers 5.27.0`, sobre WikiText-2, chat, texto reservado y una página DocLang. Para la variante de 6 bits: KL medio de 0,039698, acuerdo top-1 del 91,06 % y 70/70 tokens DocLang correctos.

## Capacidades

- Conversión de páginas a DocLang con estructura completa: encabezados, párrafos, listas, tablas (con celdas combinadas y de cabecera), fórmulas LaTeX, código, imágenes con pies y texto incrustado, cabeceras y pies de página.
- Cada elemento incluye tipo y caja delimitadora (bounding box), y se preserva el orden de lectura.
- Descripción de imágenes mediante el prompt `[<detailed>]`.
- Generación selectiva: se puede pedir solo tablas, solo fórmulas o solo texto con cajas, y el modelo no decodifica el resto.
- Capacidades multilingües mejoradas frente a Granite-Docling 258M, especialmente en chino, japonés, coreano, hindi, ruso y árabe, y en páginas mixtas chino-inglés.
- Lectura de texto manuscrito y formularios, con menor precisión que el texto impreso.
- Exportación del resultado a Markdown, HTML o JSON mediante `docling-core`.
- No se documentan en la información disponible capacidades de tool calling, agentes ni modo de razonamiento explícito.

## Casos de uso

- Digitalización de archivos corporativos: convertir facturas, contratos y formularios escaneados en JSON o Markdown estructurado con `docling-core`, aprovechando que el modelo conserva tipos de elemento, cajas y orden de lectura.
- Extracción de tablas financieras: pedir únicamente tablas con el prompt adecuado para obtener celdas combinadas y de cabecera sin decodificar el resto de la página, lo que reduce el tiempo de generación.
- Procesamiento de literatura científica: extraer fórmulas en LaTeX, código y figuras con sus pies de página en PDFs de investigación, manteniendo la estructura para su posterior indexación.
- Construcción de pipelines RAG sobre documentos: generar Markdown limpio con estructura jerárquica que alimente bases vectoriales, mejorando la recuperación frente a extracción de texto plano.
- Digitalización de documentos multilingües: procesar páginas en chino, japonés, coreano, hindi, ruso o árabe, así como documentos mixtos chino-inglés, con mayor precisión que la generación anterior de 258M.
- Lectura de formularios manuscritos: capturar notas y formularios rellenados a mano, con la advertencia de que el texto impreso sigue siendo más preciso.
- Despliegue local en Apple Silicon: ejecutar el análisis de documentos en un Mac mediante `mlx-vlm` con 2,35 GB de pesos, sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

El autor de la cuantización publica métricas de fidelidad frente a BF16 (no benchmarks de tarea):

| Variante | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 | Tokens DocLang |
|---|---:|---:|---:|---:|---:|---:|---|
| Xylolabs MLX 4-bit | 1,91 GB | 0,209362 | 0,406345 | 0,274151 | 0,296619 | 71,62 % | 70/70 |
| Xylolabs MLX 6-bit | 2,35 GB | 0,036515 | 0,015450 | 0,067129 | 0,039698 | 91,06 % | 70/70 |
| Xylolabs MLX 8-bit | 2,78 GB | 0,015944 | 0,004485 | 0,001504 | 0,007311 | 97,29 % | 70/70 |

Medido en NVIDIA H200 (PyTorch 2.15.0+cu132, `transformers 5.27.0`) frente a BF16.

La model card del modelo base reporta, como dato de rendimiento de tarea, un 95,8 % de contenido 1 − NED agrupado sobre 20.502 páginas de diez benchmarks, y una velocidad de aproximadamente 10 páginas por segundo en una H100 con vLLM y decodificación especulativa MTP (aproximadamente 7 sin ella).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,35 GB de pesos en 6 bits, más overhead de activaciones y del codificador visual en BF16; no se publica una cifra exacta de VRAM total.
- GPU recomendadas: el formato MLX está orientado a Apple Silicon; el modelo base se ejecuta en NVIDIA H100/H200 con vLLM y en Transformers.
- Cabe en GPU de consumo: sí, por tamaño de pesos (2,35 GB), aunque el formato MLX requiere hardware Apple; para CUDA habría que usar el modelo base o convertirlo.
- Opciones de despliegue: `mlx-vlm` (requerido para esta cuantización, con soporte `granite_docling`), Transformers, vLLM y MLX según la model card del modelo base.
- Latencia y throughput: no se publican cifras para esta cuantización MLX; el modelo base reporta unas 10 páginas/s en H100 con vLLM y MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs granite-docling-v2-2b-MLX-6bit | 2B (cuantizado a 6 bits) | No disponible | 91,06 % top-1 vs BF16; 70/70 tokens DocLang | Apache-2.0 | Hugging Face (MLX) |
| ibm-granite/granite-docling-v2-2b | 2B | No disponible | 95,8 % contenido 1 − NED en 20.502 páginas | Apache-2.0 | Hugging Face |
| ibm-granite/granite-docling-v2-500m | 500M | No disponible | 94,0 % contenido 1 − NED; ~18,5 páginas/s en H100 | Apache-2.0 | Hugging Face |
| Granite-Docling 258M | 258M | No disponible | Distancia de edición del 23,3 % (frente al 4,2 % de V2 2B) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La cuantización a 6 bits introduce degradación frente a BF16: KL medio de 0,0397 y 91,06 % de acuerdo top-1, inferior a la variante de 8 bits (97,29 %).
- La lectura de texto manuscrito es menos precisa que la de texto impreso, según la model card del modelo base.
- Los idiomas exactamente soportados por esta cuantización no están documentados; las mejoras multilingües citadas provienen del modelo base.
- Riesgo de alucinación en la descripción de imágenes y en la reconstrucción de estructuras complejas no evaluado en la información disponible.
- El formato MLX limita el despliegue a Apple Silicon; para CUDA o servidores x86 es necesario usar el modelo base en Transformers o vLLM.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar el archivo NOTICE del repositorio para conocer la revisión de origen y las modificaciones aplicadas.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- No se publican datos de longitud de contexto, por lo que páginas muy densas o de gran resolución podrían exceder la ventana efectiva.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-docling-v2-2b-MLX-6bit
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Variante 4-bit: https://huggingface.co/Xylolabs/granite-docling-v2-2b-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/granite-docling-v2-2b-MLX-8bit
- Informe técnico: https://arxiv.org/abs/2611.37727
- Benchmark Explorer: https://docling.ai/benchmarks
- Demo: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Repositorio Docling: https://github.com/docling-project/docling
- Docling Core: https://github.com/docling-project/docling-core
- Hermano de 500M: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- SmolDocling: https://huggingface.co/docling-project/SmolDocling-256M-preview
- Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M

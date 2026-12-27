# Xylolabs/granite-docling-v2-500m-Tenstorrent-Tensix

## Resumen

Granite Docling V2 500M es un modelo de vision-lenguaje (VLM) de 500 millones de parámetros desarrollado por el equipo Docling de IBM para conversión de documentos: transforma la imagen de una página en DocLang, un lenguaje de marcado que registra tipo de elemento, posición, orden de lectura y contenido (títulos, párrafos, listas, tablas con celdas combinadas, fórmulas LaTeX, código, imágenes con pies y texto incrustado, cabeceras y pies de página). Sustituye a SmolDocling y Granite-Docling 258M.

La variante reseñada, `granite-docling-v2-500m-Tenstorrent-Tensix`, es una cuantización independiente de Xylolabs pensada para aceleradores Tenstorrent (Tensix/Blackhole), con pesos empaquetados en `bfloat8_b` (bfp8) y `bfloat4_b` (bfp4). Es relevante para desarrolladores que despliegan parsing de documentos en hardware no NVIDIA con memoria muy limitada: el export bfp8 ocupa 0,76 GB y el bfp4 0,62 GB.

Admite ventana amplia y un router de densidad que asigna 64 tokens por tile en páginas normales y 256 en páginas densas (periódicos, CJK de cuerpo pequeño). Importante: el runtime publicado (`tensix-runner`) solo procesa texto, no imágenes ni documentos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) con router de densidad adaptativo y soporte DocLang; no disponible el detalle interno de capas |
| Parámetros totales | 500 M (modelo base); 307 matrices empaquetadas en la exportación Tensix |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | `bfloat8_b` (bfp8) y `bfloat4_b` (bfp4); capas no cuantizadas (embeddings, router, norms, biases, convoluciones de patch) en BF16 |
| Idiomas soportados | no disponibles en la información proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors empaquetados por tiles (`bfp8-packed/`, `bfp4-packed/`); verificación y desempaquetado a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

La ficha no documenta la arquitectura interna del modelo base ni los datos de entrenamiento (tokens, composición del dataset, RLHF/DPO). Se conoce que es un VLM de 500 M en pipeline `image-text-to-text` que genera DocLang, con un router de densidad aprendido que decide entre 64 o 256 tokens visuales por tile, y que su salida incluye bounding boxes por elemento.

En la variante Tensix, 307 matrices se empaquetan como `bfloat8_b` o `bfloat4_b`; en el export bfp4, 220 matrices del decodificador de texto usan `bfloat4_b` calibrado por activaciones y 87 matrices de visión/conector se mantienen en `bfloat8_b`. El resto de capas (embeddings, router, norms, biases y convoluciones de patch) permanece en BF16. La verificación de tiles y el desempaquetado se hacen con la herramienta `tensix-bfp-gptq`.

## Capacidades

- Conversión de página completa a DocLang con tipos de elemento, bounding boxes y orden de lectura.
- Extracción de títulos, párrafos, listas, tablas con celdas combinadas y de cabecera, fórmulas LaTeX, código y pies de página.
- Detección de imágenes y transcripción de su pie y del texto impreso dentro de ellas.
- Presupuesto visual adaptable: 64 tokens/tile en páginas normales, 256 en páginas densas (periódicos, CJK pequeño).
- Exportación del resultado a Markdown, HTML o JSON mediante `docling-core`.
- Inferencia en Tenstorrent Blackhole mediante `tensix-runner` (actualmente solo texto).

## Casos de uso

- Digitalización de archivos corporativos: poblar un buscador con Markdown/JSON estructurado a partir de PDFs escaneados, usando tipos de elemento y bounding boxes para citar la posición exacta.
- Extracción de tablas financieras: conservar celdas combinadas y cabeceras para alimentar hojas de cálculo o bases de datos con el esquema DocLang.
- Procesado de artículos científicos: capturar fórmulas LaTeX y código como bloques tipados y ordenados, exportables a Markdown.
- Parsing de periódicos y documentos CJK: el router activa 256 tokens/tile en páginas densas, evitando pixelaciones de cuerpo pequeño.
- Extracción de metadatos de facturas y albaranes: cabeceras, pies y texto en imágenes de sellos o logotipos.
- Despliegue en hardware no NVIDIA: en placas Tenstorrent Blackhole los exports bfp8 (0,76 GB) y bfp4 (0,62 GB) caben en memoria local con menor huella que BF16.
- Verificación y estudio de cuantización: `tensix-bfp-gptq` permite verificar o desempaquetar a BF16 y medir degradación respecto al base.

## Benchmarks y rendimiento

Exactitud de las cuantizaciones (medido en NVIDIA H200, PyTorch 2.15.0+cu132, TF32 desactivado, frente a BF16):

| Export | Tamaño | WikiText-2 KL | top-1 | Held-out KL | top-1 | DocLang tokens | Step-0 PCC |
|---|---:|---:|---:|---:|---:|---|---:|
| bfp8-packed | 0,76 GB | 0,002714 | 96,46 % | 0,005591 | 95,80 % | 27/71 | 0,999683 |
| bfp4-packed | 0,62 GB | 0,094048 | 80,88 % | 0,200792 | 79,08 % | 34/71 | 0,981763 |

Accuracy del modelo base reportada por IBM: 94,0 % de content 1 − NED agrupado sobre 20.502 páginas de diez benchmarks, por delante de Nemotron 3.5 Parse (0,6B) y Unlimited-OCR 2 (3,3B); la distancia de edición baja del 23,3 % de Granite-Docling 258M al 6,0 %.

## Requisitos de hardware

- Memoria: bfp8 0,76 GB; bfp4 0,62 GB; BF16 aproximadamente 1,0 GB.
- Hardware objetivo: un chip Tenstorrent Blackhole; no se documenta rendimiento en GPU.
- GPU consumer: cabe en cualquier GPU con ≥2 GB de VRAM para pruebas BF16/pruebas en PyTorch; el runtime de inferencia oficial de esta variante es Tensix.
- Despliegue: `tensix-runner` v0.2.1 o superior (solo texto en este modelo); verificación/desempaquetado con `tensix-bfp-gptq`; `transformers` para BF16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| Granite-Docling 258M | 258 M | no disponible | 23,3 % edit distance | Apache-2.0 |
| Granite Docling V2 500M (base) | 500 M | no disponible | 94,0 % 1 − NED, 6,0 % edit distance | Apache-2.0 |
| SmolDocling-256M-preview | 256 M | no disponible | no disponible | no disponible |
| Nemotron 3.5 Parse | 600 M | no disponible | por debajo de Granite Docling V2 500M | no disponible |
| Unlimited-OCR 2 | 3,3 B | no disponible | por debajo de Granite Docling V2 500M | no disponible |

## Limitaciones y advertencias

- `tensix-runner` no lee imágenes ni documentos en este modelo; solo texto. Para parsing real hay que usar el modelo base o ampliar el runtime.
- El export bfp4 degrada notablemente: top-1 de 80,88 % en WikiText-2 y 34/71 tokens DocLang concordantes frente a 27/71 de bfp8.
- El peso empaquetado por tiles es específico de Tensix; fuera de ese hardware hay que desempaquetar a BF16.
- Sesgos y riesgo de alucinación: no documentados en la información disponible.
- Idiomas: no disponibles.
- Licencia Apache-2.0 igual que el modelo base; proyecto comunitario no afiliado a Tenstorrent.
- Contexto máximo no documentado: páginas muy extensas pueden requerir comprobación empírica.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-docling-v2-500m-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Repositorio Tensix runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe técnico: https://arxiv.org/abs/2611.37727
- Benchmark explorer: https://docling.ai/benchmarks
- Demo: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Docling: https://github.com/docling-project/docling
- Docling core: https://github.com/docling-project/docling-core
- Modelo hermano 2B: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- SmolDocling: https://huggingface.co/docling-project/SmolDocling-256M-preview
- Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M

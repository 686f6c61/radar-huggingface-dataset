# Xylolabs/granite-docling-v2-500m-MLX-8bit

## Resumen

Granite Docling V2 500M es un modelo de visión-lenguaje de 500 millones de parámetros desarrollado por el equipo Docling de IBM, especializado en la conversión de imágenes de páginas de documentos a DocLang, un lenguaje de marcado que registra el tipo, la posición y el orden de lectura de cada elemento junto con su contenido. Sucede a SmolDocling y a Granite-Docling 258M, y en esta ficha se documenta la versión cuantizada a 8 bits en formato MLX publicada por Xylolabs para ejecución en hardware Apple Silicon.

El modelo resuelve el problema del parseo estructurado de documentos: en una sola generación extrae encabezados, párrafos, listas, tablas con celdas combinadas y de cabecera, fórmulas en LaTeX, código, imágenes con sus pies y el texto impreso en su interior, además de cabeceras y pies de página. El resultado puede exportarse a Markdown, HTML o JSON mediante `docling-core`.

Es relevante ahora porque combina una precisión superior a su tamaño (94,0 % de contenido 1 − NED agrupado sobre 20.502 páginas de diez benchmarks) con un presupuesto de visión adaptativo y una velocidad de aproximadamente 18,5 páginas por segundo en una H100 con vLLM y decodificación especulativa MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (image-text-to-text); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 500M (modelo base ibm-granite/granite-docling-v2-500m) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit MLX (encoder de vision y conectores en BF16); existen variantes MLX 4-bit y 6-bit del mismo autor |
| Idiomas soportados | No disponibles en metadatos; la model card del modelo base destaca mejora en chino, japones, coreano, hindi, ruso y arabe, ademas de ingles y paginas mixtas chino-ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 8-bit), 0,72 GB |
| Libreria | mlx (mlx-vlm) |
| Pipeline | image-text-to-text |
| Tamano del repo | 0,7 GB |
| Revision base | 5c755096c2bda47ca448794fb842f758dd959a58 |

## Arquitectura y entrenamiento

No se dispone de detalles del entrenamiento en la informacion proporcionada: no consta el numero de tokens, la composicion del dataset ni si se emplearon RLHF o DPO. La model card del modelo base menciona un router de densidad aprendido que lee 64 tokens por tile en paginas normales y re-codifica paginas densas (periodicos o impresion CJK pequena) a 256 tokens por tile, lo que constituye un presupuesto de vision adaptativo.

La innovacion tecnica destacable es la salida estructurada en DocLang: cada elemento incluye su tipo y su caja delimitadora, las tablas conservan la estructura completa de celdas y las matematicas en linea, subindices y superindices se marcan dentro del texto. Ademas, el modelo permite solicitar solo el tipo de contenido deseado (tablas, formulas o texto con cajas), de modo que no decodifica nada mas. La decodificacion especulativa MTP permite pasar de aproximadamente 14 a 18,5 paginas por segundo en una H100 con vLLM.

## Capacidades

- Generacion de texto estructurado a partir de imagenes de documentos (pipeline image-text-to-text).
- Parseo de estructura de documento: encabezados, parrafos, listas, tablas con celdas combinadas y de cabecera, codigo, formulas en LaTeX, imagenes con pies y texto interno, cabeceras y pies de pagina.
- Presupuesto de vision adaptativo: 64 tokens por tile en paginas ordinarias y 256 tokens por tile en paginas densas.
- Salida en DocLang exportable a Markdown, HTML o JSON con `docling-core`.
- Prompts selectivos: peticion de solo tablas, solo formulas o solo texto con cajas.
- Capacidades multilingues, con mejora notable frente a Granite-Docling 258M en chino, japones, coreano, hindi, ruso y arabe, y en paginas mixtas chino-ingles.
- Lectura de escritura a mano (notas y formularios), aunque el texto impreso sigue siendo mas preciso.
- El prompt `[<detailed>]` anade una descripcion de cada imagen.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Digitalizacion masiva de archivos: convertir lotes de PDF escaneados a Markdown o JSON estructurado con `docling-core`, aprovechando el rendimiento de aproximadamente 18,5 paginas por segundo en una H100 con vLLM y MTP.
- Extraccion de tablas financieras: solicitar unicamente las tablas para obtener celdas combinadas y de cabecera sin decodificar el resto de la pagina, lo que reduce tokens generados y latencia.
- Conversion de articulos cientificos: recuperar formulas en LaTeX junto con subindices y superindices marcados en el texto, listo para publicacion en HTML o Markdown.
- Procesamiento de prensa y paginas densas: el router de densidad re-codifica a 256 tokens por tile las paginas de periodico o de impresion CJK pequena, donde un presupuesto fijo de 64 tokens perderia detalle.
- Extraccion de documentacion multilingue: paginas en chino, japones, coreano, hindi, ruso o arabe, y paginas mixtas chino-ingles, con la mejora de precision frente a Granite-Docling 258M.
- Lectura de formularios manuscritos: digitalizacion de notas y formularios rellenados a mano, con la advertencia de que el texto impreso sigue siendo mas fiable.
- Ejecucion local en Mac: la version MLX 8-bit de 0,72 GB permite parsear documentos en equipos Apple Silicon mediante `mlx-vlm`, sin GPU dedicada.
- Indexacion para RAG: generar Markdown o JSON con cajas delimitadoras y orden de lectura para alimentar pipelines de recuperacion con metadatos de posicion.

## Benchmarks y rendimiento

Precision del modelo base (datos de la model card):

| Metrica | Valor |
|---|---|
| Contenido 1 − NED agrupado (20.502 paginas, 10 benchmarks) | 94,0 % |
| Distancia de edicion (modelo base) | 6,0 % (frente a 23,3 % de Granite-Docling 258M) |
| Comparacion | Por delante de Nemotron 3.5 Parse (0,6B) y Unlimited-OCR 2 (3,3B) |
| Rendimiento | ~18,5 paginas/s en una H100 con vLLM y MTP; ~14 sin MTP |

Fidelidad de la cuantizacion MLX 8-bit frente a BF16 (medida en NVIDIA H200, PyTorch 2.15.0+cu132, transformers 5.27.0):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | DocLang tokens |
|---|---:|---:|---:|---:|---:|---:|---|
| MLX 4-bit | 0,53 GB | 0,070289 | 0,076327 | 0,124805 | 0,090474 | 83,42 % | 24/72 |
| MLX 6-bit | 0,63 GB | 0,005002 | 0,005738 | 0,024364 | 0,011701 | 95,05 % | 72/72 |
| MLX 8-bit | 0,72 GB | 0,000328 | 0,000319 | 0,008482 | 0,003043 | 98,57 % | 72/72 |

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica una cifra de VRAM; los pesos MLX 8-bit ocupan 0,72 GB, con encoder de vision y conectores en BF16.
- GPU recomendadas: H100 (rendimiento de referencia con vLLM); los pesos MLX estan orientados a Apple Silicon.
- GPU de consumo: por tamano de pesos es viable en GPUs de consumo, pero esta variante concreta requiere MLX, por lo que su destino son equipos Apple Silicon; no se aportan mediciones en RTX.
- Opciones de despliegue: `mlx-vlm` para esta variante MLX; el modelo base se ejecuta en Transformers y vLLM.
- Latencia y throughput: aproximadamente 18,5 paginas por segundo en una H100 con vLLM y MTP, y aproximadamente 14 sin MTP (medido sobre el modelo base).
- Comando de ejemplo: `python -m mlx_vlm.generate --model Xylolabs/granite-docling-v2-500m-MLX-8bit --image page.png --prompt "<doclang>" --max-tokens 1024`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Docling V2 500M (esta variante MLX 8-bit) | 500M | No disponible | 94,0 % contenido 1 − NED; KL medio 0,003043 en 8-bit | Apache-2.0 | Hugging Face, mlx-vlm |
| Granite-Docling 258M | 258M | No disponible | Distancia de edicion 23,3 % (frente a 6,0 %) | No disponible | Hugging Face |
| SmolDocling-256M-preview | 256M | No disponible | No disponible | No disponible | Hugging Face |
| Nemotron 3.5 Parse | 0,6B | No disponible | Por debajo de Granite Docling V2 500M en contenido 1 − NED | No disponible | No disponible |
| Unlimited-OCR 2 | 3,3B | No disponible | Por debajo de Granite Docling V2 500M en contenido 1 − NED | No disponible | No disponible |
| Granite Docling V2 2B (hermano mayor) | 2B | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Riesgo de alucinacion en contenido impreso pequeno o degradado: la model card no reporta tasas de alucinacion, y la precision de la cuantizacion 4-bit cae a 83,42 % de Top-1 y 24/72 tokens DocLang, por lo que no es recomendable para produccion.
- La cuantizacion 8-bit mantiene 98,57 % de Top-1 y 72/72 tokens DocLang, pero sigue existiendo divergencia frente a BF16 (KL medio 0,003043).
- La lectura de escritura a mano es menos fiable que la de texto impreso, segun la propia model card.
- El alcance multilingue se describe de forma cualitativa; no se publican metricas por idioma en la informacion disponible.
- El modelo esta orientado a documentos: no se documentan capacidades de razonamiento general, codigo o tool calling.
- Esta variante depende de MLX y de `mlx-vlm` con soporte `granite_docling`; no es directamente desplegable en vLLM ni en llama.cpp.
- La longitud de contexto no esta disponible, lo que impide planificar paginas de gran densidad sin pruebas previas.
- Licencia Apache-2.0, coincidente con el modelo base; debe revisarse el fichero NOTICE para conocer la revision de origen y las modificaciones introducidas por la cuantizacion.
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de pesos ni la VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-docling-v2-500m-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Revision base: https://huggingface.co/ibm-granite/granite-docling-v2-500m/tree/5c755096c2bda47ca448794fb842f758dd959a58
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/granite-docling-v2-500m-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/granite-docling-v2-500m-MLX-6bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/granite-docling-v2-500m-mlx-8bit/
- mlx-vlm (fork): https://github.com/Neywa-Labs/mlx-vlm
- Informe tecnico: https://arxiv.org/abs/2611.37727
- Benchmark Explorer: https://docling.ai/benchmarks
- Demo: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Docling: https://github.com/docling-project/docling
- docling-core: https://github.com/docling-project/docling-core
- Hermano 2B: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- SmolDocling: https://huggingface.co/docling-project/SmolDocling-256M-preview
- Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M
- Paper referenciado: https://arxiv.org/abs/2305.03393

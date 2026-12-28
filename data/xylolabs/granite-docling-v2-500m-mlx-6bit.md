# Xylolabs/granite-docling-v2-500m-MLX-6bit

## Resumen

Granite Docling V2 500M es un modelo de visión-lenguaje de 500 millones de parámetros desarrollado por el equipo Docling de IBM, especializado en la conversión de imágenes de páginas de documentos a DocLang, un lenguaje de marcado que registra el tipo, la posición y el orden de lectura de cada elemento junto con su contenido. La versión aquí descrita es una cuantización de 6 bits en formato MLX publicada por Xylolabs, pensada para ejecución en Apple Silicon mediante la librería `mlx-vlm`, con el codificador visual y los conectores mantenidos en BF16.

El modelo resuelve el problema del análisis estructural de documentos: extrae encabezados, párrafos, listas, tablas con celdas combinadas y de cabecera, fórmulas en LaTeX, código, imágenes con sus pies y texto impreso interno, además de cabeceras y pies de página. Su relevancia actual radica en que ofrece una precisión declarada superior a su tamaño (94,0 % de contenido 1 − NED sobre 20.502 páginas de diez benchmarks, por delante de Nemotron 3.5 Parse de 0,6B y Unlimited-OCR 2 de 3,3B) con un presupuesto visual adaptativo que consume 64 tokens por tesela en páginas normales y 256 en páginas densas.

Esta ficha cubre la cuantización MLX de 6 bits (0,63 GB), que según las mediciones del autor mantiene una divergencia KL media de 0,0117 frente a BF16 y un 95,05 % de acuerdo top-1, con 72/72 tokens DocLang correctos en la prueba de página.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (image-text-to-text) con router de densidad visual adaptativo |
| Parametros totales | 500M (modelo base); parametros activos: no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits MLX (vision encoder y conectores en BF16); existen variantes 4-bit y 8-bit del mismo autor |
| Idiomas soportados | Multilingue; mejora notable en chino, japones, coreano, hindi, ruso y arabe, y en paginas mixtas chino-ingles (lista completa no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 0,63 GB |

## Arquitectura y entrenamiento

El modelo base `ibm-granite/granite-docling-v2-500m` es un modelo de visión-lenguaje de 500 millones de parámetros que convierte una imagen de página en DocLang, un formato de marcado con tipos de elemento, cajas delimitadoras y orden de lectura. Su innovación principal es un router de densidad aprendido que lee 64 tokens por tesela en páginas ordinarias y re-codifica páginas densas (periódicos, impresión CJK pequeña) a 256 tokens por tesela, lo que ajusta el coste computacional a la complejidad de cada página. El modelo decodifica únicamente lo que se le pide mediante el prompt: solo tablas, solo fórmulas o texto con cajas.

Sucede a SmolDocling y a Granite-Docling 258M. Los detalles de composición del dataset de entrenamiento, número de tokens y si hubo RLHF o DPO no están disponibles en la información proporcionada. La cuantización MLX de 6 bits de Xylolabs mantiene el codificador visual y los conectores en BF16 y cuantiza el resto del modelo, con la revisión fuente `5c755096c2bd` documentada en el archivo NOTICE.

## Capacidades

- Conversión de imagen de página a DocLang con tipo, posición y orden de lectura de cada elemento.
- Extracción de encabezados, párrafos, listas, tablas (incluidas celdas combinadas y de cabecera), fórmulas LaTeX, código y cabeceras y pies de página.
- Lectura de imágenes: conserva tipo, pie de imagen y texto impreso interno; el prompt `[<detailed>]` añade una descripción.
- Exportación del resultado a Markdown, HTML o JSON mediante `docling-core`.
- Prompts selectivos: solicitar solo tablas, solo fórmulas o texto con cajas, sin decodificar el resto.
- Presupuesto visual adaptativo: 64 o 256 tokens por tesela según la densidad de la página.
- Multilingüe, con mejora sustancial sobre Granite-Docling 258M en chino, japonés, coreano, hindi, ruso, árabe y páginas mixtas chino-inglés.
- Lectura de escritura manuscrita (notas y formularios), aunque con menor precisión que el texto impreso.
- No se mencionan capacidades de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Digitalización de archivos administrativos: el modelo convierte escaneos de expedientes en DocLang y, mediante `docling-core`, en Markdown o JSON estructurado, preservando cajas delimitadoras y orden de lectura para su indexación posterior.
- Extracción de tablas financieras: con un prompt selectivo de tablas, el modelo devuelve únicamente la estructura de celdas (incluidas combinadas y de cabecera) sin decodificar párrafos, lo que reduce el coste de generación en informes anuales.
- Procesamiento de artículos científicos: lee fórmulas en LaTeX, código y figuras con sus pies y texto interno, lo que permite reconstruir el documento en Markdown para bases de conocimiento técnicas.
- Análisis de prensa y documentos densos: el router de densidad re-codifica a 256 tokens por tesela páginas de periódico o con impresión CJK pequeña, manteniendo la precisión donde el presupuesto estándar de 64 tokens fallaría.
- Digitalización de formularios manuscritos: el modelo lee notas y formularios escritos a mano con precisión superior a Granite-Docling 258M, adecuado para la captura de campos en papel.
- Despliegue local en Apple Silicon: la cuantización MLX de 6 bits (0,63 GB) permite ejecutar el análisis de documentos en un Mac mediante `mlx-vlm` sin GPU dedicada.
- Enriquecimiento de pipelines RAG: la exportación a JSON con cajas y tipos de elemento facilita el troceado semántico de documentos antes de la indexación vectorial.

## Benchmarks y rendimiento

Precisión de la cuantización MLX de 6 bits frente a BF16, medida por el autor en NVIDIA H200 (PyTorch 2.15.0+cu132, transformers 5.27.0):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Tokens DocLang |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit | 0,53 GB | 0,070289 | 0,076327 | 0,124805 | 0,090474 | 83,42 % | 24/72 |
| **MLX 6-bit** | 0,63 GB | 0,005002 | 0,005738 | 0,024364 | 0,011701 | 95,05 % | 72/72 |
| MLX 8-bit | 0,72 GB | 0,000328 | 0,000319 | 0,008482 | 0,003043 | 98,57 % | 72/72 |

Rendimiento declarado del modelo base:

| Metrica | Valor |
|---|---|
| Contenido 1 − NED (20.502 paginas, 10 benchmarks) | 94,0 % |
| Distancia de edicion frente a Granite-Docling 258M | 6,0 % (frente a 23,3 %) |
| Rendimiento con vLLM + decodificacion especulativa MTP en H100 | ~18,5 paginas/s |
| Rendimiento con vLLM sin MTP en H100 | ~14 paginas/s |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos de esta cuantización ocupan 0,63 GB; el consumo total de memoria no está disponible en la información proporcionada.
- GPU recomendadas: el modelo base se ejecuta en NVIDIA H100 y H200 según las mediciones del autor; esta cuantización está orientada a Apple Silicon mediante MLX.
- Cabe en GPU de consumo: la cuantización MLX está pensada para memoria limitada en equipos Apple (la variante 4-bit se recomienda explícitamente para configuraciones con poca memoria); no se indican modelos concretos de GPU de consumo.
- Opciones de despliegue: `mlx-vlm` (requerido, con soporte `granite_docling`), `transformers` y vLLM para el modelo base.
- Latencia y throughput: ~18,5 páginas/s en una H100 con vLLM y decodificación especulativa MTP, ~14 sin MTP; no hay datos de throughput para MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Docling V2 500M (MLX 6-bit) | 500M | no disponible | 94,0 % 1 − NED; 95,05 % top-1 frente a BF16 | Apache-2.0 | Hugging Face, MLX |
| Nemotron 3.5 Parse | 0,6B | no disponible | Por debajo de Granite Docling V2 500M en 1 − NED | no disponible | no disponible |
| Unlimited-OCR 2 | 3,3B | no disponible | Por debajo de Granite Docling V2 500M en 1 − NED | no disponible | no disponible |
| Granite-Docling 258M | 258M | no disponible | Distancia de edicion 23,3 % frente a 6,0 % | no disponible | Hugging Face |

## Limitaciones y advertencias

- La lectura de texto manuscrito es menos precisa que la de texto impreso, aunque mejora respecto a Granite-Docling 258M.
- La cuantización de 6 bits introduce una divergencia KL media de 0,0117 y un 95,05 % de acuerdo top-1 frente a BF16; la variante 4-bit cae a 83,42 % de top-1 y solo 24/72 tokens DocLang correctos, por lo que no es adecuada para extracción estructural fiable.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación ni longitud de contexto máxima.
- La lista completa de idiomas soportados no está disponible; solo se detallan los idiomas con mejora destacada.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse el archivo NOTICE con la revisión fuente y las modificaciones.
- Requiere una versión de `mlx-vlm` con soporte `granite_docling`; las versiones anteriores no cargarán el modelo.
- El alcance del recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/granite-docling-v2-500m-MLX-6bit
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Variante 4-bit: https://huggingface.co/Xylolabs/granite-docling-v2-500m-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/granite-docling-v2-500m-MLX-8bit
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/granite-docling-v2-500m-mlx-6bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Informe tecnico: https://arxiv.org/abs/2611.37727
- Explorador de benchmarks: https://docling.ai/benchmarks
- Demo: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Proyecto Docling: https://github.com/docling-project/docling
- Hermano de 2B: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- SmolDocling: https://huggingface.co/docling-project/SmolDocling-256M-preview
- Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M
- docling-core: https://github.com/docling-project/docling-core

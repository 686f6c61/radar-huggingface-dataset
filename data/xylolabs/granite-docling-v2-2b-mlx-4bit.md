# Xylolabs/granite-docling-v2-2b-MLX-4bit

## Resumen

Granite Docling V2 2B es un modelo compacto de visión-lenguaje (VLM) desarrollado por el equipo Docling de IBM, especializado en la conversión de imágenes de páginas de documentos a DocLang, un lenguaje de marcado estructurado que registra el tipo, posición y orden de lectura de cada elemento junto con su contenido. Sucesor de SmolDocling y Granite-Docling 258M, el modelo genera en una sola pasada encabezados, párrafos, listas, tablas con celdas combinadas, fórmulas LaTeX, código, imágenes con sus pies y texto incrustado, además de cabeceras y pies de página.

La ficha que nos ocupa es la cuantización MLX en 4 bits realizada por Xylolabs sobre los pesos originales de `ibm-granite/granite-docling-v2-2b`, con el codificador visual y los conectores mantenidos en BF16. Ocupa 1,91 GB en disco y está pensada para entornos Apple Silicon con memoria limitada, ejecutándose mediante `mlx-vlm`. El modelo base presume de la mejor precisión de su categoría: 95,8 % de contenido (1 − NED) sobre 20.502 páginas de diez benchmarks, con una tasa de aproximadamente 10 páginas por segundo en una H100 con vLLM y decodificación especulativa MTP.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language model (no se detalla el backbone en la información disponible; el modelo base pertenece a la familia Granite) |
| Parámetros totales | El nombre indica 2B; el recuento de parámetros del repo está sin verificar y no se debe inferir del tamaño de pesos |
| Parámetros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4-bit MLX (pesos por debajo de 4,5 bpw; codificador visual y conectores en BF16). Existen variantes 6-bit y 8-bit del mismo autor |
| Idiomas soportados | No disponibles en la metadata; el modelo base destaca en chino, japonés, coreano, hindi, ruso y árabe además de inglés, y en páginas mixtas chino-inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX), 1,91 GB en disco |

## Arquitectura y entrenamiento

El modelo base es un VLM compacto de 2B parámetros que procesa una imagen de página y produce DocLang, un lenguaje de marcado que codifica tipo de elemento, bounding box, orden de lectura y contenido. La generación cubre encabezados, párrafos, listas, tablas con celdas combinadas y de cabecera, fórmulas LaTeX, código, imágenes con pie y texto interno, y cabeceras y pies de página. La salida puede exportarse a Markdown, HTML o JSON mediante `docling-core`. El modelo admite prompts dirigidos para decodificar solo lo solicitado (por ejemplo, solo tablas o solo fórmulas), y un prompt `[<detailed>]` que añade descripción a las imágenes.

La cuantización de Xylolabs aplica 4 bits a los pesos del modelo manteniendo el codificador visual y los conectores en BF16, lo que reduce el tamaño a 1,91 GB. La model card reporta métricas de fidelidad frente a BF16 medidas en NVIDIA H200 con PyTorch 2.15.0+cu132 y transformers 5.27.0: KL medio de 0,2966, Top-1 del 71,62 % y 70/70 tokens correctos en una página DocLang de prueba. Las variantes 6-bit (2,35 GB) y 8-bit (2,78 GB) del mismo autor alcanzan KL medio de 0,0397 y 0,0073, y Top-1 del 91,06 % y 97,29 % respectivamente. El modelo base incorpora decodificación especulativa MTP en vLLM, logrando unas 10 páginas por segundo en una H100 (aproximadamente 7 sin ella). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto estructurado a partir de imágenes de documentos en formato DocLang.
- Reconocimiento de layout: tipo de elemento, bounding box y orden de lectura.
- Extracción de tablas con estructura completa de celdas, incluidas celdas combinadas y de cabecera.
- Reconocimiento de fórmulas matemáticas en LaTeX, con marcado de matemáticas en línea, subíndices y superíndices.
- Detección y transcripción de código.
- Procesamiento de imágenes: tipo, pie de foto y texto impreso dentro de la imagen; descripción detallada con el prompt `[<detailed>]`.
- Reconocimiento de cabeceras y pies de página.
- Prompts selectivos para decodificar solo tablas, solo fórmulas o texto con cajas.
- Capacidades multilingües, con especial mejora en chino, japonés, coreano, hindi, ruso y árabe, y en páginas mixtas chino-inglés.
- Lectura de texto manuscrito (notas y formularios), con precisión inferior al texto impreso.
- Exportación de la salida a Markdown, HTML o JSON mediante `docling-core`.
- No se menciona soporte de tool calling, function calling ni modo agente en la información disponible.

## Casos de uso

- Digitalización de archivos corporativos: el modelo convierte páginas escaneadas en DocLang y, mediante `docling-core`, en Markdown o JSON indexable, preservando estructura, tablas y orden de lectura, lo que permite alimentar bases documentales o sistemas RAG sin perder jerarquía.
- Extracción de tablas financieras y técnicas: con el prompt selectivo de tablas, el modelo decodifica únicamente la estructura de celdas, incluidas celdas combinadas y de cabecera, reduciendo tokens generados y facilitando la carga directa en hojas de cálculo o bases de datos.
- Procesamiento de literatura científica: la detección de fórmulas LaTeX, código y figuras con pie permite convertir artículos en PDF a Markdown con matemáticas renderizables, útil para repositorios de conocimiento o pipelines de revisión.
- Automatización de formularios manuscritos: el modelo lee notas y formularios manuscritos mejor que su predecesor, lo que lo hace adecuado para digitalizar encuestas, partes de trabajo o registros de campo en entornos con poco personal.
- Procesamiento multilingüe de documentos: su rendimiento en chino, japonés, coreano, hindi, ruso y árabe, y en páginas mixtas chino-inglés, lo hace apto para digitalizar documentación internacional o contratos bilingües.
- Inferencia local en Apple Silicon: la cuantización MLX 4-bit de 1,91 GB permite ejecutar el modelo en portátiles y equipos de sobremesa con memoria unificada limitada mediante `mlx-vlm`, útil para prototipos, pruebas offline o procesamiento de documentos sensibles sin salida a la nube.
- Enriquecimiento de imágenes en documentos: con el prompt `[<detailed>]`, el modelo añade descripciones a las figuras además de transcribir el texto impreso, lo que mejora la accesibilidad y la búsqueda semántica sobre documentos técnicos.

## Benchmarks y rendimiento

La model card de la cuantización reporta métricas de fidelidad frente al modelo BF16, medidas en NVIDIA H200 con PyTorch 2.15.0+cu132 y transformers 5.27.0:

| Cuantización | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Tokens DocLang |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 1,91 GB | 0,209362 | 0,406345 | 0,274151 | 0,296619 | 71,62 % | 70/70 |
| Xylolabs MLX 6-bit | 2,35 GB | 0,036515 | 0,015450 | 0,067129 | 0,039698 | 91,06 % | 70/70 |
| Xylolabs MLX 8-bit | 2,78 GB | 0,015944 | 0,004485 | 0,001504 | 0,007311 | 97,29 % | 70/70 |

Para el modelo base, la información disponible indica un 95,8 % de contenido (1 − NED) agregado sobre 20.502 páginas de diez benchmarks, frente a un 23,3 % de distancia de edición de Granite-Docling 258M (que baja a 4,2 % en V2). No se proporcionan en la información disponible tablas detalladas por benchmark (MMLU, HumanEval, GSM8K u otros) ni comparativas numéricas completas con sistemas como dots.mocr, MinerU 2.5 Pro, Chandra, Unlimited-OCR 2, LightOnOCR 3 o Nemotron 3.5 Parse.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,91 GB de pesos en disco para la cuantización 4-bit; el consumo en memoria unificada será algo superior por el codificador visual en BF16 y los buffers de activación, pero no se da una cifra exacta en la información disponible.
- GPU recomendadas: la model card del modelo base reporta unas 10 páginas por segundo en una H100 con vLLM y decodificación especulativa MTP (aproximadamente 7 sin ella). Las métricas de fidelidad de la cuantización se midieron en H200.
- Compatibilidad con GPU de consumo: la cuantización MLX está orientada a Apple Silicon; no se indica compatibilidad con GPU NVIDIA de consumo en la información disponible.
- Opciones de despliegue: `mlx-vlm` (requerido, con soporte de `granite_docling`); el modelo base es compatible con Transformers, vLLM y MLX.
- Latencia y throughput: aproximadamente 10 páginas por segundo en H100 con vLLM y MTP para el modelo base; no se reportan cifras específicas para la cuantización MLX 4-bit.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Docling V2 2B (MLX 4-bit, esta ficha) | 2B (nombre) | No disponible | 95,8 % contenido (1 − NED) para el base; Top-1 71,62 % frente a BF16 en la cuantización 4-bit | Apache-2.0 | Hugging Face (Xylolabs) |
| Granite-Docling 258M | 258M | No disponible | 23,3 % de distancia de edición (frente a 4,2 % en V2) | Apache-2.0 (según la información del modelo base) | Hugging Face (ibm-granite) |
| Granite Docling V2 500M | 500M | No disponible | 94,0 % de contenido (1 − NED) a unas 18,5 páginas por segundo en H100 | No disponible | Hugging Face (ibm-granite) |
| SmolDocling-256M-preview | 256M | No disponible | Predecesor de la familia; sin cifras en la información disponible | No disponible | Hugging Face (docling-project) |

No se dispone de cifras comparativas detalladas frente a dots.mocr, MinerU 2.5 Pro, Chandra, Unlimited-OCR 2, LightOnOCR 3 ni Nemotron 3.5 Parse en la información proporcionada, más allá de la referencia cualitativa de la gráfica de precisión frente a velocidad del modelo base.

## Limitaciones y advertencias

- La cuantización 4-bit degrada notablemente la fidelidad frente a BF16: KL medio de 0,2966 y Top-1 del 71,62 %, frente a 0,0397 y 91,06 % en 6-bit y 0,0073 y 97,29 % en 8-bit. Para producción con requisitos de precisión conviene evaluar 6-bit u 8-bit.
- El modelo está especializado en parsing de documentos; no se documentan capacidades generales de razonamiento, código o matemáticas fuera del contexto de DocLang.
- La precisión en texto manuscrito es inferior a la de texto impreso, aunque mejor que la de Granite-Docling 258M.
- No se detallan sesgos conocidos, riesgos de alucinación específicos ni limitaciones de contexto en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero debe revisarse el archivo NOTICE para la revisión de origen y las modificaciones de la cuantización.
- El recuento de parámetros del repo está sin verificar; no debe inferirse el tamaño ni la VRAM a partir de él.
- El modelo requiere `mlx-vlm` con soporte de `granite_docling`; no se garantiza su funcionamiento con otras librerías en el formato MLX.
- La cuantización está orientada a Apple Silicon; para despliegues en GPU NVIDIA conviene usar los pesos originales en BF16 con Transformers o vLLM.

## Enlaces

- Hugging Face (cuantización MLX 4-bit): https://huggingface.co/Xylolabs/granite-docling-v2-2b-MLX-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/granite-docling-v2-2b-MLX-6bit
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/granite-docling-v2-2b-MLX-8bit
- Informe técnico: https://arxiv.org/abs/2611.37727
- Benchmark Explorer: https://docling.ai/benchmarks
- Demo: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Repositorio Docling: https://github.com/docling-project/docling
- Repositorio docling-core: https://github.com/docling-project/docling-core
- Hermano 500M: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- SmolDocling-256M-preview: https://huggingface.co/docling-project/SmolDocling-256M-preview
- Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq

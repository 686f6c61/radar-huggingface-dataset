# Xylolabs/granite-docling-v2-500m-MLX-4bit

## Resumen
Granite Docling V2 500M es un modelo multimodal de 500 millones de parámetros desarrollado por el equipo Docling de IBM, especializado en la conversión de imágenes de páginas de documentos en DocLang, un lenguaje de marcado que registra el tipo, la posición y el orden de lectura de cada elemento junto con su contenido. La ficha describe la cuantización MLX 4-bit publicada por Xylolabs a partir del modelo base `ibm-granite/granite-docling-v2-500m`, con los pesos cuantizados a 4 bits y el encoder de visión y los conectores mantenidos en BF16.

El modelo resuelve el problema de extraer estructura y contenido de documentos sin depender de pipelines de OCR fragmentados: una sola generación produce encabezados, párrafos, listas, tablas con celdas combinadas, fórmulas LaTeX, código, imágenes con sus pies y texto impreso, además de cabeceras y pies de página. La salida puede exportarse a Markdown, HTML o JSON con `docling-core`.

La relevancia de esta variante MLX 4-bit es su tamaño reducido (0,53 GB) y su ejecución en Apple Silicon mediante `mlx-vlm`, lo que permite procesar documentos en equipos con memoria limitada a costa de una pérdida de precisión medible frente a las cuantizaciones de 6 y 8 bits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo multimodal image-text-to-text con encoder de visión y conectores; cuantización MLX) |
| Parámetros totales | 500M (según el nombre del modelo base; no verificado en esta ficha) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4-bit MLX (pesos a 4 bits, encoder de visión y conectores en BF16) |
| Idiomas soportados | No disponibles en la metadata; la model card del modelo base menciona refuerzo multilingüe (chino, japonés, coreano, hindi, ruso, árabe y páginas mixtas chino-inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna del modelo base más allá de que se trata de un modelo multimodal de tipo image-text-to-text con encoder de visión y conectores, compatible con `mlx-vlm` y con el pipeline `image-text-to-text`. La model card del modelo base menciona un enrutador de densidad aprendido que adapta el presupuesto de visión: lee 64 tokens por tile en páginas ordinarias y re-codifica páginas densas (periódicos, impresión CJK pequeña) a 256 tokens por tile.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La cuantización MLX 4-bit fue realizada por Xylolabs a partir de la revisión `5c755096c2bd` del modelo base, manteniendo el encoder de visión y los conectores en BF16.

## Capacidades
- Conversión de imágenes de páginas a DocLang con tipo, posición y orden de lectura de cada elemento.
- Extracción de encabezados, párrafos, listas, tablas con celdas combinadas y de cabecera, fórmulas LaTeX, código, imágenes con pies y texto impreso, y cabeceras y pies de página.
- Exportación de la salida a Markdown, HTML o JSON mediante `docling-core`.
- Presupuesto de visión adaptativo mediante enrutador de densidad (64 o 256 tokens por tile).
- Prompt selectivo para pedir solo tablas, fórmulas o texto con cajas, sin decodificar el resto.
- Lectura de texto manuscrito y formularios (mejor que Granite-Docling 258M, aunque el texto impreso sigue siendo más preciso).
- Soporte multilingüe reforzado en chino, japonés, coreano, hindi, ruso y árabe, y en páginas mixtas chino-inglés.
- Modo `[<detailed>]` para añadir descripción de las imágenes.
- No se menciona soporte de tool calling, agentes ni modo de razonamiento explícito.

## Casos de uso
- Digitalización de archivos empresariales: el modelo convierte páginas escaneadas en DocLang y luego a Markdown o JSON, preservando tablas y fórmulas, lo que facilita la ingesta en sistemas de gestión documental.
- Extracción de tablas financieras: gracias a que mantiene la estructura completa de celdas combinadas y de cabecera, es adecuado para informes anuales y balances que deben volcarse a hojas de cálculo o bases de datos.
- Procesamiento de artículos científicos: la capacidad de extraer fórmulas LaTeX, código y figuras con sus pies permite construir corpus estructurados para búsqueda o entrenamiento.
- Atención al cliente y back office con documentos: digitalización de formularios manuscritos y contratos en equipos Apple Silicon con memoria limitada, usando la variante MLX 4-bit.
- Pipeline de OCR multilingüe: páginas mixtas chino-inglés, japonés o árabe se procesan con un único modelo, reduciendo la necesidad de motores OCR separados por idioma.
- Generación de datos de entrenamiento: la salida estructurada en DocLang con cajas delimitadoras sirve para anotar automáticamente corpus de visión y documento.
- Procesamiento por lotes en local: con 0,53 GB de pesos, es viable ejecutar la conversión en portátiles Apple Silicon sin GPU dedicada.

## Benchmarks y rendimiento
La model card de Xylolabs proporciona métricas de fidelidad de la cuantización frente a BF16, medidas en NVIDIA H200 con PyTorch 2.15.0+cu132 y transformers 5.27.0:

| Cuantización | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Tokens DocLang |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 0,53 GB | 0,070289 | 0,076327 | 0,124805 | 0,090474 | 83,42% | 24/72 |
| Xylolabs MLX 6-bit | 0,63 GB | 0,005002 | 0,005738 | 0,024364 | 0,011701 | 95,05% | 72/72 |
| Xylolabs MLX 8-bit | 0,72 GB | 0,000328 | 0,000319 | 0,008482 | 0,003043 | 98,57% | 72/72 |

La model card del modelo base reporta 94,0% de contenido (1 − NED agrupado) sobre 20.502 páginas de diez benchmarks, por delante de Nemotron 3.5 Parse (0,6B) y Unlimited-OCR 2 (3,3B), y una distancia de edición de 6,0% frente a 23,3% de Granite-Docling 258M. También indica unas 18,5 páginas por segundo en una H100 con vLLM y decodificación especulativa MTP, y unas 14 sin ella.

## Requisitos de hardware
- VRAM estimada: los pesos MLX 4-bit ocupan 0,53 GB; el encoder de visión y los conectores en BF16 añaden memoria adicional no cuantificada.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) por el uso de MLX; la model card del modelo base reporta mediciones en NVIDIA H200 y H100 con vLLM.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada; no se proporcionan datos para GPU NVIDIA de consumo en esta variante.
- Opciones de despliegue: `mlx-vlm` (requerido para esta cuantización); el modelo base soporta Transformers y vLLM.
- Latencia y throughput: no disponibles para la variante MLX 4-bit; el modelo base reporta ~18,5 páginas/s en H100 con vLLM y MTP, y ~14 sin MTP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Docling V2 500M (MLX 4-bit) | 500M | No disponible | 94,0% contenido (1 − NED) según modelo base; Top-1 83,42% frente a BF16 en esta cuantización | Apache-2.0 | Hugging Face (Xylolabs) |
| Granite Docling V2 500M (MLX 6-bit) | 500M | No disponible | Top-1 95,05% frente a BF16 | Apache-2.0 | Hugging Face (Xylolabs) |
| Granite Docling V2 500M (MLX 8-bit) | 500M | No disponible | Top-1 98,57% frente a BF16 | Apache-2.0 | Hugging Face (Xylolabs) |
| Granite-Docling 258M | 258M | No disponible | 23,3% de distancia de edición (peor que V2 500M) | No disponible | Hugging Face (IBM) |
| Nemotron 3.5 Parse | 0,6B | No disponible | Por debajo de V2 500M en 1 − NED | No disponible | No disponible |
| Unlimited-OCR 2 | 3,3B | No disponible | Por debajo de V2 500M en 1 − NED | No disponible | No disponible |

## Limitaciones y advertencias
- La cuantización 4-bit pierde precisión de forma notable: Top-1 del 83,42% frente a BF16 y solo 24 de 72 tokens DocLang correctos en la prueba de página, frente a 72/72 en 6 y 8 bits. Para producción con requisitos de fidelidad, se recomienda 6 u 8 bits.
- El texto manuscrito se lee peor que el texto impreso.
- No se dispone de información sobre sesgos, riesgo de alucinación específico ni longitud de contexto máxima.
- La metadata de idiomas no está disponible; el soporte multilingüe se infiere de la model card del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero debe revisarse el archivo NOTICE para conocer la revisión de origen y las modificaciones introducidas por Xylolabs.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Requiere `mlx-vlm` con soporte para `granite_docling`; no es directamente ejecutable con llama.cpp, Ollama o TGI.

## Enlaces
- Hugging Face (esta cuantización): https://huggingface.co/Xylolabs/granite-docling-v2-500m-MLX-4bit
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Cuantización MLX 6-bit: https://huggingface.co/Xylolabs/granite-docling-v2-500m-MLX-6bit
- Cuantización MLX 8-bit: https://huggingface.co/Xylolabs/granite-docling-v2-500m-MLX-8bit
- Informe técnico: https://arxiv.org/abs/2611.37727
- Benchmark Explorer: https://docling.ai/benchmarks
- Demo: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Repositorio Docling: https://github.com/docling-project/docling
- Hermano 2B: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Docling Core: https://github.com/docling-project/docling-core
- SmolDocling: https://huggingface.co/docling-project/SmolDocling-256M-preview
- Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M

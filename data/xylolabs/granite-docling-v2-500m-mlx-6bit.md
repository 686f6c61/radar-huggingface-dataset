# Xylolabs/granite-docling-v2-500m-MLX-6bit

## Resumen

Granite Docling V2 500M es un modelo de visión-lenguaje de IBM orientado a la conversión de páginas de documentos en DocLang, un lenguaje de marcado que registra el tipo de cada elemento, su posición y su orden de lectura junto con el contenido. Esta ficha describe la variante cuantizada a 6 bits en formato MLX publicada por Xylolabs a partir del checkpoint oficial `ibm-granite/granite-docling-v2-500m` (revisión `5c755096c2bd`), con el codificador visual y los conectores conservados en BF16.

El modelo resuelve el problema del parseo estructural de documentos: una sola generación devuelve encabezados, párrafos, listas, tablas con celdas combinadas y de cabecera, fórmulas en LaTeX, código, imágenes con su pie y el texto impreso en ellas, y cabeceras y pies de página. El resultado se puede exportar a Markdown, HTML o JSON mediante `docling-core`. Su relevancia radica en que, con unos 500 millones de parámetros, declara un 94,0 % de métrica de contenido 1 − NED agrupada sobre 20.502 páginas de diez benchmarks, por delante de Nemotron 3.5 Parse (0,6B) y Unlimited-OCR 2 (3,3B) según la model card.

La cuantización a 6 bits ocupa 0,63 GB en disco y, según las mediciones del autor de la cuantización, mantiene una KL media de 0,011701 frente al BF16, con un 95,05 % de coincidencia Top-1 y 72 de 72 tokens correctos en una prueba de página DocLang. La longitud de contexto, los parámetros activos y las cuantizaciones adicionales no están disponibles en la información proporcionada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (image-text-to-text) según el pipeline declarado; la arquitectura interna detallada no está disponible |
| Parametros totales | No disponible (el identificador del modelo indica 500M, dato no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 6 bits en MLX (pesos de 0,63 GB); codificador visual y conectores en BF16. El autor publica además variantes de 4 y 8 bits |
| Idiomas soportados | No disponibles en metadatos; la model card del modelo base menciona inglés, chino, japonés, coreano, hindi, ruso y árabe, y páginas mixtas chino-inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (librería `mlx`), cuantización de 6 bits |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de su condición de modelo de imagen y texto con salida en DocLang. Sí describe dos componentes técnicos destacables. El primero es un enrutador de densidad aprendido que aplica un presupuesto de visión adaptativo: procesa 64 tokens por tile en páginas convencionales y re-codifica páginas densas, como periódicos o texto CJK de cuerpo pequeño, a 256 tokens por tile. El segundo es la propia estructura de la salida: cada elemento lleva su tipo y su caja delimitadora, las tablas conservan la estructura completa de celdas y las matemáticas en línea, subíndices y superíndices se marcan dentro del texto.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del conjunto de datos ni sobre si hubo fases de ajuste fino con RLHF o DPO. El modelo es una continuación de SmolDocling y Granite-Docling 258M del equipo de Docling en IBM, y su model card reporta mejoras considerables frente a Granite-Docling 258M en idiomas distintos del inglés, en páginas mixtas y en escritura manuscrita. El modelo se ejecuta en Hugging Face Transformers y vLLM, y la cuantización MLX requiere `mlx-vlm` con soporte de `granite_docling`.

## Capacidades

- Generación de texto estructurado en DocLang a partir de una imagen de página, con tipos de elemento, cajas delimitadoras y orden de lectura.
- Parseo de documentos completo: encabezados, párrafos, listas, tablas con celdas combinadas y de cabecera, fórmulas en LaTeX, código, pies de imagen, cabeceras y pies de página.
- Exportación del resultado a Markdown, HTML o JSON mediante `docling-core`.
- Prompt selectivo: se puede pedir solo tablas, solo fórmulas o solo texto con cajas, y el modelo no decodifica el resto.
- Capacidad multilingüe reforzada fuera del inglés según el modelo base, en particular chino, japonés, coreano, hindi, ruso y árabe.
- Lectura de escritura manuscrita, formularios incluidos, con precisión inferior al texto impreso.
- Descripción de imágenes mediante el prompt `[<detailed>]`, que añade texto descriptivo de las figuras.
- Interfaz multimodal de entrada de imagen y texto a texto, con pipeline `image-text-to-text`.
- Soporte de tool calling, modo de razonamiento o agentes: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de archivo con fidelidad estructural: el modelo convierte cada página escaneada en DocLang y la salida se exporta a JSON con cajas para integrar el documento en un sistema de gestión documental con búsqueda por posición y orden de lectura.
- Extracción de tablas financieras: con el prompt selectivo orientado a tablas, devuelve la estructura de celdas combinadas y de cabecera sin decodificar el resto de la página, lo que reduce el coste y el ruido en informes anuales y facturas.
- Transcripción de fórmulas técnicas: en artículos científicos y libros de texto, las fórmulas se emiten como LaTeX y las marcas de subíndice y superíndice se conservan dentro del texto, lo que permite reconstruir la notación sin post-procesado manual.
- Procesamiento de periódicos y prensa con letra pequeña: el enrutador de densidad adaptativo re-codifica estas páginas a 256 tokens por tile, que es el caso de uso declarado para ese modo.
- Digitalización de documentos en chino, japonés, coreano, hindi, ruso o árabe y páginas mixtas chino-inglés: la model card reporta mejoras sustanciales sobre Granite-Docling 258M en estos idiomas.
- Lectura de formularios manuscritos: captura de notas y campos rellenos a mano, con la salvedad de que la precisión es inferior a la del texto impreso.
- Extracción de figuras con contexto: el prompt `[<detailed>]` añade una descripción de cada imagen además de su tipo, su pie y el texto impreso en ella, útil para catálogos y material docente.
- Aceleración de pipelines Docling existentes: al ser compatible con `docling-core` y con las salidas de las versiones anteriores, puede sustituir al modelo de 258M en un flujo ya montado sin cambiar el formato de exportación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card aporta dos conjuntos de datos propios:

Rendimiento del modelo base, según la model card: 94,0 % de contenido 1 − NED agrupado sobre 20.502 páginas de diez benchmarks, por delante de Nemotron 3.5 Parse (0,6B) y Unlimited-OCR 2 (3,3B); la distancia de edición baja del 23,3 % con Granite-Docling 258M al 6,0 %. Velocidad: unas 18,5 páginas por segundo en una H100 con vLLM y decodificación especulativa MTP, y unas 14 sin ella.

Fidelidad de la cuantización MLX, medida por el autor de la cuantización en NVIDIA H200 (PyTorch 2.15.0+cu132, transformers 5.27.0) frente a BF16:

| Variante | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Tokens DocLang |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 0.53 GB | 0.070289 | 0.076327 | 0.124805 | 0.090474 | 83.42% | 24/72 |
| Xylolabs MLX 6-bit | 0.63 GB | 0.005002 | 0.005738 | 0.024364 | 0.011701 | 95.05% | 72/72 |
| Xylolabs MLX 8-bit | 0.72 GB | 0.000328 | 0.000319 | 0.008482 | 0.003043 | 98.57% | 72/72 |

## Requisitos de hardware

- VRAM estimada: no disponible como medición. El repositorio ocupa 0,6 GB y los pesos de 6 bits pesan 0,63 GB; a ello hay que sumar activaciones, caché KV y el codificador visual en BF16, cuyo tamaño no se detalla.
- GPU recomendadas: el modelo base se ejecuta en H100 y H200 (las mediciones de velocidad y de cuantización se hicieron en esas tarjetas). La variante MLX está pensada para ejecutarse en Apple Silicon con `mlx-vlm`.
- GPU de consumo: no disponible. No se indica compatibilidad con RTX 4090 u otras tarjetas de consumo; la variante MLX no es ejecutable en GPU NVIDIA.
- Opciones de despliegue: `mlx-vlm` para esta cuantización (comando `python -m mlx_vlm.generate --model Xylolabs/granite-docling-v2-500m-MLX-6bit --image page.png --prompt "<doclang>" --max-tokens 1024`); Hugging Face Transformers y vLLM para el modelo base.
- Latencia y throughput: aproximadamente 18,5 páginas por segundo en una H100 con vLLM y decodificación especulativa MTP, y unas 14 páginas por segundo sin ella (datos del modelo base). No hay cifras para la variante MLX en Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| Xylolabs MLX 6-bit (este) | 500M según el identificador, no verificado | Apache-2.0 | Hugging Face, librería mlx | 0,63 GB, 95,05 % Top-1 frente a BF16, 72/72 tokens DocLang |
| ibm-granite/granite-docling-v2-500m | 500M según el identificador | Apache-2.0 | Hugging Face, Transformers y vLLM | Checkpoint base en BF16 del que deriva esta cuantización |
| Granite-Docling 258M | 258M | No disponible en la información | Hugging Face | Predecesor directo; distancia de edición del 23,3 % frente al 6,0 % de la V2 |
| SmolDocling-256M-preview | 256M | No disponible en la información | Hugging Face (docling-project) | Predecesor de la familia |
| Nemotron 3.5 Parse (0,6B) | 0,6B | No disponible en la información | No disponible | Por debajo de Granite Docling V2 500M en la métrica 1 − NED de la model card |
| Unlimited-OCR 2 (3,3B) | 3,3B | No disponible en la información | No disponible | Por debajo de Granite Docling V2 500M en la métrica 1 − NED de la model card |

## Limitaciones y advertencias

- Riesgo de alucinación: no se documenta en la información proporcionada; al ser un modelo de extracción de documentos, conviene validar la salida en documentos con tablas complejas o tipografías degradadas.
- Escritura manuscrita: el propio modelo base advierte de que el texto impreso sigue siendo más preciso que el manuscrito.
- Procesamiento de tablas y elementos estructurales: no hay cifras desglosadas de precisión por tipo de elemento en la información disponible.
- Idiomas: los metadatos no listan idiomas soportados; la lista de idiomas procede de la descripción del modelo base y no de una verificación de esta cuantización.
- Licencia: Apache-2.0 permite uso comercial; el aviso del repositorio remite a `NOTICE` para la revisión de origen y las modificaciones, que conviene revisar antes de redistribuir.
- Ejecución: esta variante de 6 bits solo se ejecuta con `mlx-vlm` en Apple Silicon; para desplegar en GPU NVIDIA hay que usar el checkpoint base en Transformers o vLLM.
- Estado del repositorio: 36 descargas y 0 likes en el momento de la consulta, creado el 20 de diciembre de 2026; la variante de 4 bits del mismo autor queda muy por detrás en fidelidad (83,42 % Top-1, 24/72 tokens DocLang), por lo que no es una alternativa neutra en coste.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-docling-v2-500m-MLX-6bit
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m/tree/5c755096c2bda47ca448794fb842f758dd959a58
- Variante 4 bits: https://huggingface.co/Xylolabs/granite-docling-v2-500m-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/granite-docling-v2-500m-MLX-8bit
- Informe técnico: https://arxiv.org/abs/2611.37727
- Paper de referencia citado en los tags: https://arxiv.org/abs/2305.03393
- Explorador de benchmarks: https://docling.ai/benchmarks
- Demo: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Repositorio Docling: https://github.com/docling-project/docling
- Repositorio docling-core: https://github.com/docling-project/docling-core
- Hermano de 2B: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- SmolDocling-256M-preview: https://huggingface.co/docling-project/SmolDocling-256M-preview
- Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M
- Repositorio del autor de la cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq

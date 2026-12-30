# Xylolabs/granite-docling-v2-2b-MLX-8bit

## Resumen

Granite Docling V2 2B es un modelo de visión-lenguaje compacto de 2.000 millones de parámetros desarrollado por el equipo Docling de IBM, diseñado para convertir la imagen de una página en DocLang, un lenguaje de marcado que registra el tipo, la posición y el orden de lectura de cada elemento junto con su contenido. Sucedea SmolDocling y Granite-Docling 258M y resuelve el problema del parseo estructurado de documentos: extrae encabezados, párrafos, listas, tablas con celdas combinadas y de cabecera, fórmulas en LaTeX, código, imágenes con sus leyendas y el texto impreso en ellas, además de cabeceras y pies de página, en una sola generación.

La versión aquí reseñada es una cuantización de 8 bits en formato MLX realizada por Xylolabs a partir de `ibm-granite/granite-docling-v2-2b`, con el codificador visual y los conectores mantenidos en BF16. Ocupa 2,78 GB en disco y se ejecuta en Apple Silicon mediante `mlx-vlm`, lo que permite el parseo de documentos en equipos locales sin GPU dedicada.

Es relevante ahora porque el modelo base lidera su categoría con un 95,8 % de contenido 1 − NED agrupado sobre 20.502 páginas de diez benchmarks, por delante de sistemas de más del doble de tamaño, y porque esta cuantización conserva el 97,28 % de acuerdo Top-1 con el modelo en BF16 (KL medio de 0,006883), un coste de calidad muy bajo para una reducción de tamaño sustancial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (transformer multimodal), formato MLX; detalles internos del backbone no disponibles |
| Parametros totales | 2B (según nombre del modelo base; recuento sin verificar en el repo) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica también variantes de 4 y 6 bits |
| Idiomas soportados | No disponibles en metadatos; la model card del modelo base destaca mejoras sobre inglés en chino, japonés, coreano, hindi, ruso y árabe, y en páginas mixtas chino-inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 2,78 GB en repo de 2,8 GB |

## Arquitectura y entrenamiento

El modelo sigue la familia Granite Docling: un modelo de visión-lenguaje que recibe una imagen de página y emite DocLang como salida autorregresiva. El codificador visual y los conectores se conservan en BF16 en esta cuantización, mientras que los pesos del modelo de lenguaje se cuantizan a 8 bits con MLX. La generación es controlable por prompt: se puede pedir solo tablas, solo fórmulas o texto con cajas delimitadoras, y el modelo no decodifica los elementos no solicitados.

Los datos de entrenamiento (número de tokens, composición del dataset y si hubo RLHF o DPO) no están disponibles en la información proporcionada. La model card cita dos artículos: el informe técnico en arXiv:2611.37727 y una referencia adicional en arXiv:2305.03393. Entre las innovaciones destacadas por el autor están la limpieza del formato de salida con `docling-core` y el soporte de decodificación especulativa MTP en vLLM, que eleva el rendimiento de unas 7 a unas 10 páginas por segundo en una H100.

## Capacidades

- Parseo de documentos a DocLang: encabezados, párrafos, listas, tablas (con celdas combinadas y de cabecera), fórmulas en LaTeX, código y bloques de imagen.
- Estructura explícita: cada elemento incluye tipo y caja delimitadora, y el orden de lectura se preserva en la salida.
- Descripción de imágenes: las imágenes conservan tipo, leyenda y texto impreso; el prompt `[<detailed>]` añade una descripción.
- Lectura de escritura manual: mejora respecto a Granite-Docling 258M, con menor precisión que el texto impreso.
- Multilingüe: mejoras notables sobre el predecesor en chino, japonés, coreano, hindi, ruso y árabe.
- Generación selectiva: se puede pedir únicamente una clase de elemento (tablas, fórmulas, texto con cajas).
- Exportación de la salida a Markdown, HTML o JSON mediante `docling-core`.
- Conversacional y multimodal (`image-text-to-text`), con plantilla de chat de Granite.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Modo de razonamiento explícito: no disponible.

## Casos de uso

- Digitalización de archivos administrativos: el modelo convierte páginas escaneadas en DocLang con estructura y cajas, exportable a JSON o Markdown con `docling-core`, lo que permite indexar expedientes con metadatos de posición y tipo de elemento.
- Extracción de tablas financieras: pide únicamente las tablas y obtiene la estructura completa de celdas combinadas y de cabecera, adecuado para informes anuales y estados contables donde el orden de las celdas importa.
- Procesamiento de literatura científica: extrae fórmulas en LaTeX, leyendas de figuras y texto impreso dentro de imágenes, lo que facilita construir bases de datos de artículos con ecuaciones recuperables.
- Acceso a documentos en equipos locales: al ser una cuantización MLX de 8 bits de 2,78 GB, se ejecuta en Apple Silicon sin GPU dedicada mediante `mlx-vlm`, útil para flujos de trabajo con datos sensibles que no pueden salir del equipo.
- Pipeline a gran escala con vLLM: con decodificación especulativa MTP alcanza unas 10 páginas por segundo en una H100, lo que permite procesar lotes de decenas de miles de páginas en horas.
- Extracción multilingüe: páginas mixtas chino-inglés o documentos en árabe, ruso, hindi, japonés o coreano, donde el predecesor 258M rendía notablemente peor.
- Lectura de formularios manuscritos: extracción de notas y formularios escritos a mano, con la advertencia de que el texto impreso sigue siendo más fiable.

## Benchmarks y rendimiento

Resultados de fidelidad de la cuantización publicados por Xylolabs contra el modelo en BF16, medidos en NVIDIA DGX Spark (GB10) sobre WikiText-2, chat con la plantilla de Granite y texto reservado; el prompt DocLang de página se ejecutó en NVIDIA H200.

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | DocLang tokens |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (menos de 4,5 bpw) | 1,91 GB | 0,333407 | 0,327831 | 0,274151 | 0,311796 | 71,94 % | 70/70 |
| MLX 6-bit | 2,35 GB | 0,029347 | 0,067993 | 0,067129 | 0,054823 | 90,68 % | 70/70 |
| MLX 8-bit (esta version) | 2,78 GB | 0,011059 | 0,008086 | 0,001505 | 0,006883 | 97,28 % | 70/70 |

Rendimiento del modelo base según su model card: 95,8 % de contenido 1 − NED agrupado sobre 20.502 páginas de diez benchmarks; la distancia de edición baja del 23,3 % con Granite-Docling 258M al 4,2 %. Velocidad: unas 10 páginas por segundo en una H100 con vLLM y decodificación especulativa MTP, unas 7 sin ella.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 2,78 GB en 8 bits; en Apple Silicon la memoria unificada necesaria supera ese tamaño en función de la longitud de contexto y del búfer de visión, sin cifra oficial publicada.
- GPUs recomendadas: las mediciones del autor se realizaron en NVIDIA DGX Spark (GB10) y NVIDIA H200; la model card del modelo base cita H100 para el rendimiento de 10 páginas por segundo.
- GPU de consumo: no hay datos publicados para RTX 4090 u otras tarjetas de consumo en esta versión MLX; el formato MLX está orientado a Apple Silicon.
- Opciones de despliegue: `mlx-vlm` (recomendado para esta cuantización), y para el modelo base o equivalentes, Transformers, vLLM y MLX.
- Latencia y throughput: aproximadamente 10 páginas por segundo en una H100 con vLLM y MTP, aproximadamente 7 sin decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Docling V2 2B (base) | 2B | No disponible | 95,8 % contenido 1 − NED; 4,2 % edit distance | Apache-2.0 | Hugging Face, Transformers, vLLM, MLX |
| Granite-Docling 258M | 258M | No disponible | 23,3 % edit distance (más de cinco veces peor) | Apache-2.0 (según su model card, no verificada aquí) | Hugging Face |
| SmolDocling-256M-preview | 256M | No disponible | Predecesor; sin cifras en la información disponible | No disponible en la información proporcionada | Hugging Face |
| Granite Docling V2 500M | 500M | No disponible | No disponible | No disponible en la información proporcionada | Hugging Face (hermano citado en la model card) |
| Xylolabs MLX 8-bit (esta version) | 2B | No disponible | 97,28 % Top-1 frente a BF16; KL medio 0,006883 | Apache-2.0 | Hugging Face, `mlx-vlm` |

## Limitaciones y advertencias

- La cuantización introduce una pérdida medible de fidelidad: 97,28 % de acuerdo Top-1 con BF16 implica que aproximadamente 2,7 de cada 100 tokens difieren en la distribución top-1 respecto al modelo original.
- El recuento de parámetros del repo está sin verificar; los 2B proceden del nombre del modelo base y no deben usarse para inferir el tamaño de los pesos ni la VRAM.
- La model card señala que la escritura manuscrita sigue siendo menos precisa que el texto impreso.
- La longitud de contexto no está publicada, lo que limita la planificación de páginas muy densas o documentos de varias páginas por generación.
- Los sesgos conocidos y el riesgo de alucinación en la descripción de imágenes no están documentados en la información disponible.
- Los idiomas soportados no aparecen en los metadatos; las afirmaciones multilingües provienen de la model card del modelo base y están orientadas a documentos, no a conversación general.
- El formato MLX limita el despliegue a Apple Silicon; para GPU NVIDIA debe usarse el modelo base o el formato equivalente en Transformers o vLLM.
- Licencia Apache-2.0: uso comercial permitido con las obligaciones de atribución y aviso correspondientes; debe revisarse el archivo NOTICE del repo para las modificaciones de la cuantización.
- El soporte de tool calling y de agentes no está confirmado para esta versión, por lo que no conviene asumirlo en diseños de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-docling-v2-2b-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- Variante 4-bit: https://huggingface.co/Xylolabs/granite-docling-v2-2b-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/granite-docling-v2-2b-MLX-6bit
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/granite-docling-v2-2b-mlx-8bit/
- Repositorio mlx-vlm de Neywa-Labs: https://github.com/Neywa-Labs/mlx-vlm
- Informe técnico: https://arxiv.org/abs/2611.37727
- Referencia adicional: https://arxiv.org/abs/2305.03393
- Explorador de benchmarks: https://docling.ai/benchmarks
- Demo: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Proyecto Docling: https://github.com/docling-project/docling
- Docling core: https://github.com/docling-project/docling-core
- Hermano 500M: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Predecesor SmolDocling: https://huggingface.co/docling-project/SmolDocling-256M-preview
- Predecesor Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M
- Documentos del repo: `BENCHMARKS.md`, `accuracy-by-size.csv`, `LICENSE` y `NOTICE` en la raíz del repositorio de Hugging Face

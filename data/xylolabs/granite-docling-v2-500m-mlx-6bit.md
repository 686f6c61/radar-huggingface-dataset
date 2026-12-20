# Xylolabs/granite-docling-v2-500m-MLX-6bit

## Resumen

Granite Docling V2 500M es un modelo de visión-lenguaje de IBM (equipo Docling) especializado en conversión de imágenes de páginas a DocLang, un lenguaje de marcado que conserva el tipo, la posición y el orden de lectura de cada elemento junto con su contenido. Con 500 millones de parámetros, es el miembro pequeño de la familia Granite Docling V2 y sustituye a SmolDocling-256M y Granite-Docling 258M.

La versión aquí descrita, `Xylolabs/granite-docling-v2-500m-MLX-6bit`, es una cuantización de 6 bits en formato MLX (0,63 GB) del modelo base `ibm-granite/granite-docling-v2-500m`, con el codificador visual y los conectores mantenidos en BF16. Está pensada para ejecución en Apple Silicon mediante `mlx-vlm`.

Su relevancia radica en la combinación de tamaño reducido y precisión estructural: según la model card, alcanza un 94,0 % de contenido (1 − NED) sobre 20.502 páginas de diez benchmarks, por delante de Nemotron 3.5 Parse (0,6B) y Unlimited-OCR 2 (3,3B), con un presupuesto visual adaptativo que lee 64 tokens por tile en páginas normales y 256 en páginas densas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (image-text-to-text) con codificador visual y conectores; router de densidad visual adaptativo |
| Parametros totales | 500M (según nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX); el repositorio base ofrece también variantes MLX de 4 y 8 bits de Xylolabs |
| Idiomas soportados | no disponibles en metadatos; la model card menciona mejora en chino, japonés, coreano, hindi, ruso y árabe, además de inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 6 bits; codificador visual y conectores en BF16) |

## Arquitectura y entrenamiento

El modelo base es un vision-lenguaje de 500M parámetros que convierte una imagen de página en DocLang, un formato de marcado que registra tipo de elemento, caja delimitadora, orden de lectura y contenido. Incluye un router de densidad aprendido que decide entre 64 tokens por tile en páginas ordinarias y 256 tokens por tile en páginas densas (periódicos, impresión CJK pequeña). La model card no detalla la composición del dataset de entrenamiento ni si hubo RLHF o DPO.

La cuantización de Xylolabs aplica 6 bits a los pesos del modelo de lenguaje manteniendo el codificador visual y los conectores en BF16. La evaluación de precisión se realizó en una NVIDIA H200 con PyTorch 2.15.0+cu132 y transformers 5.27.0 frente al modelo BF16, midiendo divergencia KL en WikiText-2, chat, texto reservado y un prompt DocLang.

## Capacidades

- Conversión de imagen de página a DocLang con tipos de elemento, cajas delimitadoras y orden de lectura.
- Extracción de encabezados, párrafos, listas, tablas (incluidas celdas combinadas y de cabecera), fórmulas LaTeX, código, imágenes con pies y texto impreso dentro de ellas, y encabezados y pies de página.
- Exportación del resultado a Markdown, HTML o JSON mediante `docling-core`.
- Prompt selectivo: se puede pedir solo tablas, solo fórmulas o solo texto con cajas, y el modelo no decodifica el resto.
- Lectura de imágenes con tipo, pie y texto interno; el prompt `[<detailed>]` añade descripción.
- Reconocimiento de escritura manuscrita (notas y formularios), con menor precisión que el texto impreso.
- Multilingüe, con mejoras notables en chino, japonés, coreano, hindi, ruso y árabe, y en páginas mixtas chino-inglés.
- Decodificación especulativa MTP para acelerar la inferencia.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de archivos y bibliotecas: convertir páginas escaneadas en Markdown o JSON estructurado con cajas y orden de lectura, aprovechando la salida DocLang y su exportación con `docling-core`.
- Extracción de tablas financieras o técnicas: el modelo conserva la estructura completa de celdas, incluidas combinadas y de cabecera, lo que permite reconstruir tablas complejas sin postprocesado heurístico.
- Procesamiento de artículos científicos: extracción conjunta de fórmulas LaTeX, código, figuras con pies y referencias en una sola pasada.
- Pipeline de RAG documental: generar Markdown limpio con estructura y metadatos de posición para indexar documentos heterogéneos (informes, manuales, periódicos).
- Digitalización multilingüe: páginas en chino, japonés, coreano, hindi, ruso o árabe, y documentos mixtos chino-inglés, donde el modelo supera a Granite-Docling 258M.
- Lectura de formularios manuscritos: extracción de notas y campos rellenados a mano, con la advertencia de que el texto impreso sigue siendo más preciso.
- Despliegue en Apple Silicon: la cuantización MLX de 6 bits (0,63 GB) permite ejecutar el modelo en portátiles y equipos de sobremesa con chip Apple mediante `mlx-vlm`, sin GPU dedicada.
- Extracción selectiva en producción: pedir solo tablas o solo fórmulas reduce el número de tokens decodificados y acelera el pipeline cuando no se necesita la página completa.

## Benchmarks y rendimiento

Datos de la model card del modelo base y de la cuantización:

| Metrica | Valor |
|---|---|
| Contenido (1 − NED), 20.502 páginas, 10 benchmarks | 94,0 % |
| Distancia de edición frente a Granite-Docling 258M | 6,0 % (frente a 23,3 %) |
| Rendimiento en H100 con vLLM y MTP | ~18,5 páginas/s |
| Rendimiento en H100 sin MTP | ~14 páginas/s |

Precisión de la cuantización MLX 6 bits frente a BF16 (medida en H200):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | DocLang tokens |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit | 0,53 GB | 0,070289 | 0,076327 | 0,124805 | 0,090474 | 83,42 % | 24/72 |
| MLX 6-bit | 0,63 GB | 0,005002 | 0,005738 | 0,024364 | 0,011701 | 95,05 % | 72/72 |
| MLX 8-bit | 0,72 GB | 0,000328 | 0,000319 | 0,008482 | 0,003043 | 98,57 % | 72/72 |

La model card indica que el modelo base supera a Nemotron 3.5 Parse (0,6B) y Unlimited-OCR 2 (3,3B) en precisión de contenido.

## Requisitos de hardware

- VRAM estimada: 0,63 GB de pesos en MLX 6 bits; el codificador visual y los conectores en BF16 añaden memoria adicional no cuantificada.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) mediante MLX; para el modelo base en PyTorch, GPU NVIDIA (la model card reporta mediciones en H100 y H200).
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada; en NVIDIA de consumo no se indica soporte MLX.
- Opciones de despliegue: `mlx-vlm` (requerido para esta cuantización, con soporte `granite_docling`); el modelo base soporta Transformers y vLLM.
- Latencia y throughput: ~18,5 páginas/s en una H100 con vLLM y decodificación especulativa MTP; ~14 páginas/s sin MTP. No se reportan cifras para Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Granite Docling V2 500M (este) | 500M | no disponible | 94,0 % contenido (1 − NED); ~18,5 páginas/s en H100 | Apache-2.0 | Hugging Face (base y cuantizaciones MLX) |
| Granite Docling V2 2B | 2B | no disponible | El más preciso de la familia según la model card (~10 páginas/s) | Apache-2.0 | Hugging Face |
| Nemotron 3.5 Parse | 0,6B | no disponible | Por debajo del 94,0 % según la model card | no disponible | no disponible |
| Unlimited-OCR 2 | 3,3B | no disponible | Por debajo del 94,0 % según la model card | no disponible | no disponible |
| Granite-Docling 258M (anterior) | 258M | no disponible | Distancia de edición 23,3 % frente a 6,0 % | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- La cuantización de 6 bits introduce divergencia respecto al BF16: Mean KL de 0,011701 y Top-1 del 95,05 %, con una caída de precisión superior a la de 8 bits (Mean KL 0,003043, Top-1 98,57 %).
- El recuento de parámetros de 500M procede del nombre del modelo base y no está verificado en los metadatos.
- No se dispone de longitud de contexto ni de lista de idiomas oficial en los metadatos del repositorio.
- La lectura de texto manuscrito es menos precisa que la de texto impreso.
- Riesgo de alucinación en elementos visuales poco legibles (fórmulas, tablas densas, impresión CJK pequeña); la model card no reporta tasas de error por categoría.
- La cuantización MLX solo es ejecutable con `mlx-vlm` en Apple Silicon; no es portable a PyTorch ni a vLLM sin reconvertir.
- Licencia Apache-2.0: permite uso comercial, pero debe conservarse el aviso de licencia y el fichero NOTICE con la revisión de origen y las modificaciones.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una cuantización de terceros sin validación independiente publicada.

## Enlaces

- Repositorio de la cuantización: https://huggingface.co/Xylolabs/granite-docling-v2-500m-MLX-6bit
- Modelo base: https://huggingface.co/ibm-granite/granite-docling-v2-500m
- Variante 4-bit de Xylolabs: https://huggingface.co/Xylolabs/granite-docling-v2-500m-MLX-4bit
- Variante 8-bit de Xylolabs: https://huggingface.co/Xylolabs/granite-docling-v2-500m-MLX-8bit
- Informe técnico: https://arxiv.org/abs/2611.37727
- Benchmark Explorer: https://docling.ai/benchmarks
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ibm-granite/granite-docling-v2-playground
- Repositorio Docling: https://github.com/docling-project/docling
- Repositorio docling-core: https://github.com/docling-project/docling-core
- Hermano 2B: https://huggingface.co/ibm-granite/granite-docling-v2-2b
- SmolDocling-256M: https://huggingface.co/docling-project/SmolDocling-256M-preview
- Granite-Docling 258M: https://huggingface.co/ibm-granite/granite-docling-258M
- Referencia arXiv adicional: https://arxiv.org/abs/2305.03393

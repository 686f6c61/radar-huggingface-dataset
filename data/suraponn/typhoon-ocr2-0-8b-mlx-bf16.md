# Suraponn/typhoon-ocr2-0.8b-MLX-bf16

## Resumen

Typhoon OCR V2 0.8B MLX bf16 es una conversión a formato MLX del modelo Typhoon OCR V2 0.8B, un parser de documentos desarrollado por Typhoon AI (SCB 10X) especializado en tailandés e inglés. Dado una imagen de una página, el modelo devuelve los elementos de maquetación en orden de lectura, cada uno con su categoría, su caja delimitadora (bbox) y su texto: las tablas se emiten como HTML, las fórmulas como LaTeX y el resto del texto como Markdown. Además, responde preguntas sobre el documento y extrae información clave en JSON.

La relevancia de esta versión concreta radica en que permite ejecutar el modelo en hardware Apple Silicon mediante MLX, con pesos en bfloat16 sin cuantización. El modelo base cuenta con 852.985.920 parámetros y una arquitectura del tipo qwen3_5 (transformer multimodal imagen-texto), con una ventana de contexto no especificada en la información disponible. El repositorio ocupa 1,7 GB.

El modelo está pensado para pipelines de digitalización de documentos, extracción estructurada de información y parsing de PDFs escaneados o fotografiados, con especial atención al tailandés, un idioma con escasa cobertura en modelos OCR generalistas. La licencia es Apache 2.0, aunque el uso queda sujeto a los términos y condiciones de OpenTyphoon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal imagen-texto (qwen3_5) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 sin cuantizar en este repo; variantes MLX 8-bit affine (group size 64) y 4-bit affine (group size 64) en repos separados |
| Idiomas soportados | tailandés (th), inglés (en) |
| Licencia | Apache 2.0 (sujeta a los términos de OpenTyphoon) |
| Formato de pesos | safetensors (MLX), bfloat16 |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de tipo imagen-texto basado en la arquitectura qwen3_5, con 852,9 millones de parámetros. Procesa una imagen de página junto con un prompt textual y genera una secuencia estructurada (un objeto JSON) que contiene los elementos de maquetación con su bbox, categoría y contenido. El modelo base Typhoon OCR V2 0.8B fue entrenado por Typhoon AI; los detalles completos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) se encuentran en la model card principal del modelo base y en el informe técnico arXiv:2611.27494, no reproducidos en esta conversión.

Esta versión concreta es una conversión de pesos a MLX con mlx-vlm en bfloat16, sin cuantización, realizada por el usuario Suraponn. El modelo fue entrenado con un conjunto fijo de prompts, por lo que el prompt de parsing de página completa debe usarse exactamente como se especifica en la model card para obtener resultados óptimos. El modelo soporta un modo de razonamiento (etiquetas think) que la model card recomienda mantener desactivado para esta tarea.

## Capacidades

- Parsing de documentos: extracción de elementos de maquetación (header, title, text, figure, table, formula, figure_caption, table_caption, formula_caption, figure_footnote, table_footnote, page_footnote, footer) con bbox y texto en orden de lectura.
- Conversión de tablas a HTML y de fórmulas a LaTeX; el resto del texto se emite en Markdown.
- Respuesta a preguntas sobre el contenido de un documento (document QA).
- Extracción de información clave en formato JSON estructurado.
- Procesamiento bilingüe tailandés-inglés, con especial énfasis en la precisión sobre tailandés.
- Entrada de imágenes de hasta 16,7 MP (recomendado), con escalado previo obligatorio para texto pequeño.
- Soporte de conversación multi-turno (pipeline image-text-to-text).
- No se ha documentado soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Digitalización de archivos tailandeses: conversión de PDFs escaneados y fotografías de documentos en tailandés a Markdown estructurado, aprovechando su precisión específica en este idioma (77,1 en MDPBench Thai con bf16).
- Extracción de tablas financieras: el modelo emite tablas como HTML, lo que permite integrarlas directamente en pipelines de datos y hojas de cálculo sin post-procesado manual de la estructura.
- Procesamiento de documentos científicos y técnicos: las fórmulas se devuelven en LaTeX, lo que facilita su reutilización en publicaciones, wikis o sistemas de gestión de conocimiento.
- Extracción de datos estructurados en JSON: obtención de campos clave (fechas, importes, nombres) de facturas, formularios y contratos para alimentar bases de datos o sistemas ERP.
- Document QA en atención al cliente: responder preguntas sobre manuales, pólizas o contratos bilingües tailandés-inglés sin necesidad de extraer previamente todo el texto.
- Ejecución local en Mac: al estar en formato MLX, permite desplegar el parser en un portátil o Mac de sobremesa con Apple Silicon sin GPU dedicada, útil para prototipado y procesamiento de documentos sensibles que no deben salir del dispositivo.
- Preprocesado para RAG: generar Markdown limpio y estructurado a partir de documentos escaneados para indexarlos en sistemas de recuperación aumentada.

## Benchmarks y rendimiento

Resultados en MDPBench (320 páginas tailandesas e inglesas, digitales y fotografiadas), decodificación greedy, thinking desactivado, imágenes de hasta 16,7 MP:

| Pesos | Tamaño | MDPBench ↑ | MDPBench Thai ↑ |
|---|---|---|---|
| Pesos originales (bf16, vLLM) | – | 77,4 | 77,2 |
| Este repo (bfloat16, sin cuantización) | 1,73 GB | 76,3 | 77,1 |
| MLX 8-bit affine (group size 64) | 1,02 GB | 77,4 | 77,6 |
| MLX 4-bit affine (group size 64) | 645 MB | 67,6 | 64,3 |

Las puntuaciones MLX se obtuvieron con `mlx_vlm.server` (mlx 0.32.4, mlx-vlm 0.7.12) sobre una NVIDIA H100 con la build CUDA de MLX en Linux, no en hardware Apple. El autor recomienda la versión 8-bit por su mejor relación precisión/tamaño y desaconseja la 4-bit para documentos tailandeses (caída de unos 13 puntos).

## Requisitos de hardware

- VRAM estimada: los pesos bf16 ocupan aproximadamente 1,73 GB; con overhead de activaciones y procesamiento de imágenes de hasta 16,7 MP, se recomienda al menos 4-6 GB de memoria unificada o VRAM.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16; el autor validó en NVIDIA H100 mediante la build CUDA de MLX. En Apple Silicon, funciona en chips M1 o superiores con memoria unificada suficiente.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (RTX 3050, RTX 4060, etc.) y en Mac con Apple Silicon.
- Opciones de despliegue: `mlx_vlm.server` (endpoint compatible con OpenAI), Python con `mlx_vlm.load` y `generate`. Para el modelo base original, vLLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MDPBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Typhoon OCR V2 0.8B MLX bf16 (este repo) | 852,9 M | no disponible | 76,3 / 77,1 (Thai) | Apache 2.0 | Hugging Face, MLX |
| Typhoon OCR V2 0.8B MLX 8-bit | 852,9 M | no disponible | 77,4 / 77,6 (Thai) | Apache 2.0 | Hugging Face, MLX |
| Typhoon OCR V2 0.8B MLX 4-bit | 852,9 M | no disponible | 67,6 / 64,3 (Thai) | Apache 2.0 | Hugging Face, MLX |
| Typhoon OCR V2 0.8B original (bf16, vLLM) | 852,9 M | no disponible | 77,4 / 77,2 (Thai) | Apache 2.0 | Hugging Face, vLLM |

No se dispone de datos de benchmarks de otros modelos OCR comparables (por ejemplo, alternativas generalistas) en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta tailandés e inglés; otros idiomas no están cubiertos.
- Requiere un prompt fijo y exacto para el parsing de página completa; desviarse de él puede degradar los resultados.
- Es obligatorio escalar las imágenes para que el lado largo tenga al menos 1.600 píxeles; con imágenes pequeñas la precisión cae, especialmente en tailandés.
- El modo de razonamiento (etiquetas think) debe permanecer desactivado para esta tarea.
- La versión 4-bit pierde unos 13 puntos en tailandés; no se recomienda para documentos en ese idioma.
- Las puntuaciones MLX se validaron en Linux con CUDA, no en hardware Apple; el comportamiento en Mac no está verificado por el autor.
- Riesgo de alucinación en textos manuscritos, degradados o con tipografías inusuales; no se han publicado análisis específicos de sesgos.
- El uso está sujeto a los términos y condiciones de OpenTyphoon, además de la licencia Apache 2.0.
- Repositorio con 180 descargas y 0 likes; ecosistema de validación limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Suraponn/typhoon-ocr2-0.8b-MLX-bf16
- Modelo base: https://huggingface.co/typhoon-ai/typhoon-ocr2-0.8b
- Variante MLX 8-bit: https://huggingface.co/typhoon-ai/typhoon-ocr2-0.8b-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/typhoon-ai/typhoon-ocr2-0.8b-MLX-4bit
- Informe técnico: https://arxiv.org/abs/2611.27494
- MLX: https://github.com/ml-explore/mlx
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Términos y condiciones de OpenTyphoon: https://opentyphoon.ai/tac

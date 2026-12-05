# typhoon-ai/typhoon-ocr2-0.8b-MLX-4bit

## Resumen

Typhoon OCR V2 0.8B es un modelo de visión-lenguaje especializado en el parseo de documentos, desarrollado por el equipo Typhoon (OpenTyphoon) y distribuido con licencia Apache 2.0. Dada una imagen de una página, devuelve los elementos de maquetación en orden de lectura, cada uno con su categoría, su caja delimitadora (bbox) y su texto, formateando tablas como HTML, fórmulas como LaTeX y el resto de texto como Markdown. Está orientado a documentos en tailandés e inglés, un nicho poco cubierto por los modelos OCR generalistas.

Esta ficha concreta corresponde a la conversión a MLX en cuantización 4 bits afín con grupo de tamaño 64, realizada con mlx-vlm, lo que reduce el peso del repositorio a unos 645 MB. El modelo base sin cuantizar tiene 852.985.920 parámetros y se apoya en la arquitectura qwen3_5 según las etiquetas del repositorio. La relevancia de esta variante es que permite ejecutar OCR de documentos con un modelo de menos de mil millones de parámetros en hardware de Apple Silicon mediante el stack MLX.

El modelo añade además capacidades de pregunta-respuesta sobre documentos y extracción de información estructurada en JSON, lo que lo sitúa en el espacio de herramientas de document parsing más que en el de un OCR puro de transcripción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (vision-lenguaje, transformer multimodal) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afín, group size 64 (esta variante); existen variantes MLX bf16 y 8-bit del mismo modelo base |
| Idiomas soportados | tailandés (th), inglés (en) |
| Licencia | apache-2.0 (sujeta a los OpenTyphoon Terms and Conditions) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un vision-lenguaje de la familia qwen3_5 con aproximadamente 853 millones de parámetros, especializado mediante entrenamiento para el parseo de documentos. La model card remite a la ficha del modelo base (typhoon-ocr2-0.8b) para los detalles de entrenamiento y al informe técnico (arXiv:2611.27494) para el método y la evaluación. En la información disponible no se detallan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal no está en la arquitectura sino en la formulación de la tarea: el modelo fue entrenado sobre un conjunto fijo de prompts y produce una única salida JSON con la lista de elementos de maquetación, cada uno con bbox, categoría y contenido formateado según su tipo. Esta conversión a MLX aplica cuantización afín de 4 bits con grupo de 64, lo que reduce el peso a 645 MB a costa de una pérdida de precisión notable, especialmente en tailandés.

## Capacidades

- Parseo de maquetación de página completa: extrae elementos con categoría (header, title, text, figure, table, formula, figure_caption, table_caption, formula_caption, figure_footnote, table_footnote, page_footnote, footer), bbox y texto.
- Conversión de tablas a HTML y de fórmulas a LaTeX; el resto de texto se emite en Markdown.
- Ordenación de los elementos en orden de lectura humano.
- Respuesta a preguntas sobre el contenido de un documento.
- Extracción de información clave en formato JSON.
- Soporte bilingüe tailandés-inglés.
- Modo thinking disponible en mlx-vlm mediante la etiqueta de arranque correspondiente, aunque el autor recomienda mantenerlo desactivado para este modelo.
- No se documenta soporte de tool calling ni de razonamiento multi-paso más allá del modo thinking.

## Casos de uso

- Digitalización de archivos administrativos tailandeses: el modelo extrae texto, tablas y sellos en orden de lectura, lo que permite convertir expedientes escaneados en Markdown estructurado para su indexación posterior.
- Extracción de tablas financieras: al emitir las tablas en HTML, se pueden parsear directamente con librerías como pandas o BeautifulSoup para poblar bases de datos sin postprocesado manual de la maquetación.
- Procesamiento de documentación técnica con fórmulas: la salida en LaTeX permite reconstruir ecuaciones en entornos de publicación científica o en wikis internas.
- Pregunta-respuesta sobre contratos y pólizas: la capacidad de responder preguntas sobre una página permite construir asistentes de consulta documental acotados a un expediente concreto.
- Extracción de campos estructurados en JSON: útil para pipelines de ingesta donde se necesitan datos normalizados (fechas, importes, nombres) a partir de facturas o formularios.
- OCR en local sobre Apple Silicon: la variante MLX 4-bit permite ejecutar el modelo en un Mac sin GPU dedicada, adecuado para herramientas de escritorio de digitalización de documentos con requisitos de privacidad.
- Preprocesado en pipelines RAG: la conversión de páginas a Markdown con estructura preservada mejora la calidad de los fragmentos que se indexan en un sistema de recuperación.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre MDPBench (320 páginas en tailandés e inglés, digitales y fotografiadas), con decodificación greedy, thinking desactivado e imágenes de hasta 16,7 MP:

| Pesos | Tamaño | MDPBench ↑ | MDPBench Thai ↑ |
|---|---|---|---|
| Pesos originales (bf16, vLLM) | – | 77,4 | 77,2 |
| typhoon-ocr2-0.8b-MLX-bf16 | 1,73 GB | 76,3 | 77,1 |
| typhoon-ocr2-0.8b-MLX-8bit | 1,02 GB | 77,4 | 77,6 |
| typhoon-ocr2-0.8b-MLX-4bit (este repo) | 645 MB | 67,6 | 64,3 |

La caída de la variante 4-bit es de casi 10 puntos en la métrica global y de unos 13 puntos en tailandés respecto a la versión de 8 bits. El autor recomienda explícitamente la versión de 8 bits y desaconseja la de 4 bits para documentos en tailandés. Las mediciones se realizaron con la build CUDA de MLX sobre una NVIDIA H100, no sobre hardware Apple.

## Requisitos de hardware

- Peso del repositorio: 645 MB en 4 bits, lo que permite cargarlo en memoria unificada de cualquier Mac con al menos 2-3 GB libres.
- VRAM estimada para inferencia: en torno a 1-2 GB adicionales para el procesamiento de imágenes de hasta 16,7 MP.
- GPU recomendadas: Apple Silicon (M1 o superior) es el objetivo natural del stack MLX; el autor validó las métricas en una NVIDIA H100 con la build CUDA de MLX.
- Cabe holgadamente en GPUs de consumo, incluidas RTX 3060 y superiores, siempre que se use una build de MLX compatible.
- Opciones de despliegue: `mlx_vlm.server` (endpoint compatible con OpenAI), uso directo en Python con `mlx_vlm.load` y `generate`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para esta variante MLX.
- Configuración recomendada: `--min-pixels 2048 --max-pixels 16777216 --max-tokens 16384`, temperatura 0 y ampliación previa de la imagen para que el lado largo alcance al menos 1600 píxeles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formatos |
|---|---|---|---|---|---|
| typhoon-ocr2-0.8b-MLX-4bit | 853 M | no disponible | th, en | apache-2.0 | safetensors (MLX) |
| typhoon-ocr2-0.8b-MLX-8bit | 853 M | no disponible | th, en | apache-2.0 | safetensors (MLX) |
| typhoon-ocr2-0.8b (base, bf16) | 853 M | no disponible | th, en | apache-2.0 | safetensors |

No se dispone en la información proporcionada de datos sobre modelos comparables de otros autores (por ejemplo, OCR generalistas multilingües) que permitan una comparación de rendimiento fiable, por lo que se omite.

## Limitaciones y advertencias

- Pérdida de precisión significativa en 4 bits: 67,6 en MDPBench global y 64,3 en tailandés, frente a 77,4 y 77,6 de la variante 8 bits. El autor desaconseja esta cuantización para documentos en tailandés.
- Requiere ampliar las imágenes antes de la inferencia: el modelo lee mal las imágenes pequeñas, especialmente el texto tailandés; el lado largo debe alcanzar al menos 1600 píxeles.
- El prompt de parseo es fijo: el modelo fue entrenado con un conjunto concreto de prompts y se debe usar el prompt de la model card tal cual para el parseo de página completa.
- Cobertura lingüística limitada a tailandés e inglés; no se documenta soporte de otros idiomas.
- Riesgo de alucinación en textos degradados o de baja resolución: no se han publicado métricas específicas de fidelidad de transcripción en la información disponible.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada.
- Restricciones de licencia: aunque los pesos son Apache 2.0, el uso está sujeto a los OpenTyphoon Terms and Conditions, que conviene revisar antes de un despliegue comercial.
- Las métricas se obtuvieron sobre la build CUDA de MLX en una H100; el autor no ha verificado el comportamiento en hardware Apple, por lo que el rendimiento real en un Mac puede diferir.
- La configuración del procesador del repositorio limita las imágenes a 4 MP por defecto; es necesario sobrescribir el límite para aprovechar la resolución completa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/typhoon-ai/typhoon-ocr2-0.8b-MLX-4bit
- Modelo base: https://huggingface.co/typhoon-ai/typhoon-ocr2-0.8b
- Variante MLX bf16: https://huggingface.co/typhoon-ai/typhoon-ocr2-0.8b-MLX-bf16
- Variante MLX 8-bit: https://huggingface.co/typhoon-ai/typhoon-ocr2-0.8b-MLX-8bit
- Informe técnico: https://arxiv.org/abs/2611.27494
- MLX: https://github.com/ml-explore/mlx
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Términos y condiciones de OpenTyphoon: https://opentyphoon.ai/tac

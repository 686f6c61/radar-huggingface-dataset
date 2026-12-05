# typhoon-ai/typhoon-ocr2-2b-MLX-4bit

## Resumen

Typhoon OCR V2 2B es un modelo de visión-lenguaje especializado en el parseo de documentos, desarrollado por SCB 10X (equipo Typhoon) y publicado originalmente como `typhoon-ai/typhoon-ocr2-2b`. Dada la imagen de una página, devuelve los elementos de maquetación en orden de lectura, cada uno con su categoría, su caja delimitadora (bbox) y su texto, formateando tablas en HTML, fórmulas en LaTeX y el resto de texto en Markdown. Además responde preguntas sobre el documento y extrae información clave en JSON.

Esta ficha cubre la variante `typhoon-ai/typhoon-ocr2-2b-MLX-4bit`, una conversión del modelo base a formato MLX con cuantización afina de 4 bits y tamaño de grupo 64, pensada para ejecución en Apple Silicon mediante la librería `mlx-vlm`. El modelo base emplea una arquitectura `qwen3_5` (visión-lenguaje) con 2.213.241.664 parámetros totales, y está orientado a documentos en tailandés e inglés, un nicho poco cubierto por los OCR generalistas.

La relevancia de esta variante es práctica: reduce el peso de los pesos de 4,45 GB (bf16) a 1,74 GB, lo que permite desplegar un parser de documentos completo en un Mac. No obstante, el propio autor advierte que la cuantización a 4 bits degrada la precisión de forma notable en tailandés (unos 10 puntos en MDPBench Thai), por lo que recomienda la variante de 8 bits para uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje transformer (familia `qwen3_5`, tag de Hugging Face) |
| Parametros totales | 2.213.241.664 (2,21 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card usa `max_tokens` de 16384 para la salida) |
| Tipos de cuantizacion | 4 bits afina, group size 64 (esta variante); existen bf16 y 8 bits afina en el mismo repositorio de autor |
| Idiomas soportados | tailandés (th) e inglés (en) |
| Licencia | Apache 2.0 (sujeta ademas a los OpenTyphoon Terms and Conditions) |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |
| Tamano del repositorio | 1,7 GB (pesos 4 bits: 1,74 GB) |
| Pipeline | image-text-to-text |
| Resolucion de imagen | hasta 16,7 MP recomendados; el processor config limita a 4 MP por defecto |

## Arquitectura y entrenamiento

El modelo base es un vision-lenguaje de la familia `qwen3_5` con 2,21 mil millones de parámetros, orientado a la comprensión de imágenes de página completa y a la generación estructurada de JSON. La model card de esta variante no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo fases de RLHF o DPO; remite a la model card del modelo base y al informe técnico (arXiv:2611.27494) para esos datos.

La innovación destacable de esta variante concreta no está en el entrenamiento, sino en el proceso de conversión: los pesos originales en bf16 se transforman a MLX y se cuantizan con cuantización afina de 4 bits y tamaño de grupo 64. El modelo se entrenó con un conjunto fijo de prompts; para el parseo de página completa debe usarse exactamente el prompt publicado, que especifica el formato de bbox `[x1, y1, x2, y2]`, las trece categorías de maquetación permitidas y las reglas de formateo (HTML para tablas, LaTeX para fórmulas, Markdown para el resto). El modelo admite un modo de razonamiento (etiquetas think) que, según el autor, debe permanecer desactivado para esta tarea.

## Capacidades

- Parseo de maquetación de página completa: devuelve los elementos en orden de lectura con categoría, bbox y texto.
- Trece categorías de maquetación: header, title, text, figure, table, formula, figure_caption, table_caption, formula_caption, figure_footnote, table_footnote, page_footnote y footer.
- Conversión de tablas a HTML y de fórmulas a LaTeX; el resto de texto en Markdown.
- Extracción literal del texto de la imagen, sin traducción ni reescritura.
- Respuesta a preguntas sobre el contenido de un documento (document QA).
- Extracción de información clave en formato JSON.
- Capacidades multilingües limitadas a tailandés e inglés.
- Procesamiento de imágenes digitales y fotografías de páginas (MDPBench incluye ambas).
- Modo de razonamiento (etiquetas think) disponible pero desaconsejado para esta tarea.

## Casos de uso

- Digitalización de archivos administrativos tailandeses: el modelo está entrenado específicamente para tailandés e inglés y devuelve la maquetación estructurada, lo que permite convertir expedientes escaneados en JSON procesable sin OCR genérico ni post-procesado manual de columnas.
- Extracción de tablas financieras: al emitir las tablas como HTML, se pueden insertar directamente en un pipeline de parseo (BeautifulSoup, pandas.read_html) para poblar bases de datos sin reconstruir la estructura a mano.
- Conversión de artículos científicos a Markdown: las fórmulas salen en LaTeX y las figuras con sus leyendas categorizadas, lo que facilita alimentar repositorios de documentación o sistemas RAG con contenido técnico fiel.
- Document QA sobre contratos o informes: dado que responde preguntas sobre el documento además de parsearlo, encaja en asistentes internos que responden consultas sobre páginas escaneadas concretas.
- Extracción de campos clave a JSON: para formularios y facturas, la capacidad de devolver un objeto JSON con la información relevante simplifica la integración con sistemas de gestión.
- Despliegue local en Mac para privacidad de datos: con 1,74 GB de pesos y `mlx-vlm`, se puede ejecutar en un portátil Apple Silicon sin enviar documentos sensibles a la nube, útil en entornos con requisitos de confidencialidad.
- Preprocesado para RAG multilingüe tailandés-inglés: la salida en Markdown con orden de lectura correcto sirve como etapa de chunking previa a la indexación vectorial.

## Benchmarks y rendimiento

Los datos publicados por el autor en la model card (MDPBench, 320 páginas tailandesas e inglesas, digitales y fotografiadas; decodificación greedy, thinking off, imágenes de hasta 16,7 MP):

| Pesos | Tamano | MDPBench ↑ | MDPBench Thai ↑ |
|---|---|---|---|
| Pesos originales (bf16, vLLM) | no disponible | 79,8 | 81,3 |
| MLX bf16 (sin cuantizar) | 4,45 GB | 78,9 | 80,0 |
| MLX 8 bits afina, group 64 | 2,68 GB | 79,3 | 80,6 |
| MLX 4 bits afina, group 64 (esta variante) | 1,74 GB | 73,3 | 70,5 |

Las puntuaciones MLX se obtuvieron con `mlx_vlm.server` (mlx 0.32.4, mlx-vlm 0.7.12) sobre la build CUDA de MLX en una NVIDIA H100, no en hardware Apple. El autor señala que las diferencias de unas décimas entre versiones están dentro de la variación entre ejecuciones.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos de esta variante ocupan 1,74 GB; con overhead de activaciones y procesamiento de imágenes de hasta 16,7 MP, se debe prever un margen adicional (no publicado de forma oficial).
- GPU recomendadas: el autor validó las cifras en una NVIDIA H100 con la build CUDA de MLX; el destino natural de esta variante es Apple Silicon (M1/M2/M3/M4), donde MLX ejecuta de forma nativa.
- Cabe en GPU de consumo: sí, en cualquier Mac con memoria unificada de 8 GB o más; en GPU discretas NVIDIA también es viable por tamaño, aunque el ecosistema MLX está orientado a Apple.
- Opciones de despliegue: `mlx_vlm.server` con endpoint compatible con OpenAI, o la API Python de `mlx-vlm` (`load`, `generate`). Para los pesos originales, vLLM.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de configuración: pasar `--max-pixels 16777216` (16,7 MP) y `--min-pixels 2048`; el processor config por defecto limita a 4 MP y el texto pequeño se lee peor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MDPBench Thai | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| typhoon-ocr2-2b-MLX-4bit (esta variante) | 2,21 B | no disponible | 70,5 | Apache 2.0 + OpenTyphoon T&C | Hugging Face, MLX |
| typhoon-ocr2-2b-MLX-8bit | 2,21 B | no disponible | 80,6 | Apache 2.0 + OpenTyphoon T&C | Hugging Face, MLX |
| typhoon-ocr2-2b (original bf16) | 2,21 B | no disponible | 81,3 | Apache 2.0 + OpenTyphoon T&C | Hugging Face, vLLM |
| OCR generalistas (p. ej. Qwen2.5-VL) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de resultados comparativos con otros modelos OCR en la información proporcionada; la única comparación documentada es interna, entre las distintas cuantizaciones del mismo modelo.

## Limitaciones y advertencias

- Degradación en tailandés por la cuantización a 4 bits: la puntuación MDPBench Thai cae a 70,5 frente a 80,6 de la versión de 8 bits, unos 10 puntos menos. El autor recomienda evitar esta variante para documentos en tailandés y usar la de 8 bits.
- Pérdida general de precisión: 73,3 frente a 79,3 en MDPBench global respecto a la versión de 8 bits.
- Dependencia de la resolución: el modelo lee mal las imágenes pequeñas, especialmente el texto tailandés; es obligatorio ampliar la imagen para que el lado largo tenga al menos 1.600 píxeles y configurar `--max-pixels` en 16,7 MP.
- Dependencia del prompt: el modelo se entrenó con un conjunto fijo de prompts; para el parseo completo debe usarse el prompt publicado literalmente.
- Cobertura lingüística limitada a tailandés e inglés; no se documenta soporte de otros idiomas.
- Riesgo de alucinación y de errores de transcripción en documentos de baja calidad, manuscritos o maquetaciones atípicas; la salida debe validarse en producción.
- Sesgos: no se documentan sesgos específicos en la información disponible.
- Restricciones de licencia: aunque los pesos son Apache 2.0, el uso está sujeto a los OpenTyphoon Terms and Conditions, que deben revisarse antes de un despliegue comercial.
- Validación en hardware: las métricas se obtuvieron en una H100 con la build CUDA de MLX; el autor no ha verificado las salidas en un Mac, por lo que el rendimiento real en Apple Silicon puede diferir.
- Modo de razonamiento: debe mantenerse desactivado (`--enable-thinking` no debe usarse) para esta tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/typhoon-ai/typhoon-ocr2-2b-MLX-4bit
- Modelo base: https://huggingface.co/typhoon-ai/typhoon-ocr2-2b
- Variante MLX bf16: https://huggingface.co/typhoon-ai/typhoon-ocr2-2b-MLX-bf16
- Variante MLX 8 bits: https://huggingface.co/typhoon-ai/typhoon-ocr2-2b-MLX-8bit
- Informe técnico (arXiv): https://arxiv.org/abs/2611.27494
- MLX: https://github.com/ml-explore/mlx
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Términos y condiciones OpenTyphoon: https://opentyphoon.ai/tac

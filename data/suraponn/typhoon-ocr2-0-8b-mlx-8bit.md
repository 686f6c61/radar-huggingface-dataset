# Suraponn/typhoon-ocr2-0.8b-MLX-8bit

## Resumen

Typhoon OCR V2 0.8B MLX 8bit es una conversión a formato MLX del modelo Typhoon OCR V2 0.8B, un parser de documentos especializado en tailandés e inglés desarrollado por el equipo de Typhoon (SCB 10X). El modelo original está construido sobre una arquitectura Qwen3.5 y su función principal es convertir imágenes de páginas (digitales o fotografiadas) en una representación estructurada: devuelve los elementos de maquetación en orden de lectura, cada uno con su categoría, su bounding box y su texto, con tablas en HTML, fórmulas en LaTeX y texto plano en Markdown.

Esta versión concreta, publicada por el usuario Suraponn, aplica cuantización afín de 8 bits con group size 64 sobre los pesos originales, reduciendo el tamaño del repositorio a 1,02 GB frente a los 1,73 GB de la versión bf16 sin pérdida apreciable de precisión según los datos del autor. Está pensada para ejecutarse con la librería mlx-vlm, lo que permite desplegarla en hardware Apple Silicon con una huella de memoria reducida.

El modelo resulta relevante porque cubre una necesidad muy concreta —el parsing de documentos tailandeses, un idioma con poca cobertura en modelos OCR open source— con un tamaño de 0,85 mil millones de parámetros que cabe en equipos de consumo. Además, ofrece capacidades de extracción de información en JSON y respuesta a preguntas sobre documentos, lo que lo hace útil en pipelines de digitalización y RAG documental.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5 |
| Parámetros totales | 852.985.920 (≈0,85 B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8-bit afín, group size 64 (esta versión); existe versión bf16 y 4-bit en el repo del autor original |
| Idiomas soportados | tailandés (th), inglés (en) |
| Licencia | Apache 2.0 (sujeta a los OpenTyphoon Terms and Conditions) |
| Formato de pesos | safetensors (MLX), librería mlx |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de la familia Qwen3.5 con 0,85 mil millones de parámetros, diseñado para recibir imágenes y texto y generar texto estructurado. La tarea de parsing de documentos requiere que el modelo localice elementos de maquetación (títulos, texto, tablas, figuras, fórmulas, pies de página, etc.), los ordene en orden de lectura humana y genere cada uno con su bounding box y su contenido formateado según la categoría. El modelo fue entrenado con un conjunto fijo de prompts, por lo que el prompt de parsing de página completa debe usarse tal cual se especifica en la model card.

Los detalles completos de entrenamiento (número de tokens, composición del dataset, si hubo RLHF o DPO) se encuentran en la model card del modelo original y en el informe técnico (arXiv:2611.27494), no en esta ficha de cuantización. La conversión a MLX se realizó con mlx-vlm aplicando cuantización afín de 8 bits con group size 64. El autor indica que el modelo debe usarse con el modo thinking desactivado, ya que mlx-vlm lo deja apagado por defecto salvo que se active explícitamente con `--enable-thinking`.

## Capacidades

- Parsing de documentos página completa: devuelve los elementos de maquetación en orden de lectura con categoría, bounding box y texto.
- Categorías de maquetación soportadas: header, title, text, figure, table, formula, figure_caption, table_caption, formula_caption, figure_footnote, table_footnote, page_footnote y footer.
- Formateo específico por tipo: tablas en HTML, fórmulas en LaTeX, texto y títulos en Markdown, figuras con texto vacío.
- Extracción de información clave en formato JSON.
- Respuesta a preguntas sobre el contenido de un documento (document QA).
- Soporte bilingüe tailandés e inglés, con especial énfasis en la precisión sobre texto tailandés.
- Entrada de imágenes de hasta 16,7 MP (se recomienda `--max-pixels 16777216` para texto pequeño).
- Salida en un único objeto JSON estructurado.
- No se menciona soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Digitalización de archivos tailandeses: el modelo convierte imágenes de páginas en Markdown estructurado, preservando el orden de lectura y las tablas en HTML, lo que facilita la migración de documentos escaneados a sistemas de gestión documental.
- Extracción de datos de facturas y formularios: mediante el prompt de extracción en JSON, se pueden obtener campos clave (importes, fechas, nombres) de documentos tailandeses sin necesidad de plantillas específicas por proveedor.
- Pipelines RAG sobre documentación: el parsing a Markdown con bounding boxes permite trocear documentos por elementos de maquetación y mantener la trazabilidad hacia la página y posición originales.
- Procesamiento de documentación técnica con fórmulas: la salida en LaTeX de las fórmulas permite reutilizar contenido científico o matemático en sistemas de publicación o bases de conocimiento.
- Digitalización de tablas para análisis de datos: la conversión de tablas a HTML facilita su posterior parseo a CSV o DataFrame en pipelines de extracción de datos financieros.
- Asistente de consulta documental: el modelo responde preguntas sobre una página concreta, útil en atención al cliente o soporte interno sobre manuales y contratos en tailandés.
- Despliegue local en Mac: gracias a la cuantización 8-bit y a mlx-vlm, se puede ejecutar en Apple Silicon con una huella de memoria de aproximadamente 1 GB, adecuado para prototipos y herramientas de escritorio.
- Preprocesado para OCR en producción: el servidor compatible con la API de OpenAI de mlx-vlm permite integrarlo como servicio HTTP en arquitecturas existentes.

## Benchmarks y rendimiento

Datos publicados en la model card de esta versión (MDPBench, 320 páginas tailandesas e inglesas, decodificación greedy, thinking off, imágenes de hasta 16,7 MP, ejecutado sobre build CUDA de MLX en una NVIDIA H100):

| Pesos | Tamaño | MDPBench ↑ | MDPBench Thai ↑ |
|---|---|---|---|
| Pesos originales (bf16, vLLM) | – | 77,4 | 77,2 |
| MLX bf16 (sin cuantización) | 1,73 GB | 76,3 | 77,1 |
| **Esta versión (8-bit afín, group size 64)** | 1,02 GB | 77,4 | 77,6 |
| MLX 4-bit (afín, group size 64) | 645 MB | 67,6 | 64,3 |

El autor señala que las diferencias de unas décimas entre versiones están dentro de la variación entre ejecuciones, y recomienda la versión 8-bit por igualar a bf16 con la mitad de tamaño. La versión 4-bit pierde unos 13 puntos en tailandés, por lo que se desaconseja para documentos en ese idioma. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 1 GB para los pesos en 8-bit; añadir memoria para el procesador de imagen y el KV cache según la resolución y la longitud de salida (hasta 16.384 tokens).
- GPU recomendadas: el autor ejecutó las pruebas en una NVIDIA H100 con build CUDA de MLX; para uso real se recomienda hardware Apple Silicon (M1, M2, M3, M4 y superiores) con al menos 8 GB de memoria unificada.
- Cabe en GPU de consumo: sí, en cualquier Apple Silicon con 8 GB o más; en GPUs NVIDIA consumer requiere el build CUDA de MLX, cuyo soporte no está verificado por el autor para este modelo.
- Opciones de despliegue: `mlx_vlm.server` (endpoint compatible con la API de OpenAI), la API Python de `mlx_vlm` (`load`, `generate`), y vLLM para los pesos originales bf16.
- Latencia y throughput: no disponibles en la información proporcionada. El autor advierte que las puntuaciones provienen de un build Linux CUDA de MLX sobre H100 y que no ha verificado las salidas en Mac, aunque los pesos son los mismos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas OCR | Licencia | Formato |
|---|---|---|---|---|---|
| Typhoon OCR V2 0.8B MLX 8bit (esta ficha) | 0,85 B | no disponible | th, en | Apache 2.0 + OpenTyphoon T&C | safetensors MLX |
| Typhoon OCR V2 0.8B (original bf16) | 0,85 B | no disponible | th, en | Apache 2.0 + OpenTyphoon T&C | safetensors |
| Typhoon OCR V2 0.8B MLX 4bit | 0,85 B | no disponible | th, en | Apache 2.0 + OpenTyphoon T&C | safetensors MLX |
| Typhoon OCR V2 0.8B MLX bf16 | 0,85 B | no disponible | th, en | Apache 2.0 + OpenTyphoon T&C | safetensors MLX |

No se dispone de datos de benchmarks de otros modelos OCR comparables en la información proporcionada, por lo que la comparación se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La licencia Apache 2.0 está sujeta a los OpenTyphoon Terms and Conditions; conviene revisarlos antes de un uso comercial.
- El modelo está entrenado con un conjunto fijo de prompts; usar el prompt de parsing exactamente como se especifica, ya que otros prompts pueden degradar la calidad.
- Las imágenes pequeñas se leen mal, especialmente el texto tailandés; es obligatorio ampliar la imagen para que su lado largo sea de al menos 1.600 píxeles.
- El procesador del repositorio limita las imágenes a 4 MP por defecto; hay que pasar `--max-pixels 16777216` para aprovechar la resolución completa.
- La versión 4-bit pierde unos 13 puntos en tailandés; no se recomienda para documentos en ese idioma.
- El modo thinking debe permanecer desactivado; activarlo puede alterar el formato de salida esperado.
- Solo cubre tailandés e inglés; no se garantiza calidad en otros idiomas.
- Riesgo de alucinación en texto pequeño, tablas complejas o documentos con maquetación atípica; conviene validar la salida en producción.
- Las puntuaciones de benchmarks provienen de un build CUDA de MLX en H100; el autor no ha verificado el comportamiento en hardware Apple.
- No se dispone de información sobre sesgos específicos del modelo en la documentación proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Suraponn/typhoon-ocr2-0.8b-MLX-8bit
- Modelo base: https://huggingface.co/typhoon-ai/typhoon-ocr2-0.8b
- Versión MLX bf16: https://huggingface.co/typhoon-ai/typhoon-ocr2-0.8b-MLX-bf16
- Versión MLX 4-bit: https://huggingface.co/typhoon-ai/typhoon-ocr2-0.8b-MLX-4bit
- Informe técnico: https://arxiv.org/abs/2611.27494
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Términos y condiciones OpenTyphoon: https://opentyphoon.ai/tac

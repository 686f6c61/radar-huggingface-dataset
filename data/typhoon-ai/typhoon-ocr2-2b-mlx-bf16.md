# typhoon-ai/typhoon-ocr2-2b-MLX-bf16

## Resumen

Typhoon OCR V2 2B MLX bf16 es la conversion a formato MLX (Apple MLX, vía mlx-vlm) del modelo Typhoon OCR V2 2B, un parser de documentos desarrollado por Typhoon AI (Opentyphoon) para tailandés e inglés. Dada una imagen de una página, el modelo devuelve los elementos de maquetación en orden de lectura, cada uno con su categoría, su caja delimitadora (bbox) y el texto contenido; las tablas se emiten como HTML, las fórmulas como LaTeX y el resto del texto como Markdown. Además responde preguntas sobre un documento y extrae información clave en JSON.

El modelo base tiene 2.213.241.664 parámetros y arquitectura Qwen3.5 (según los tags del repositorio), y esta variante concreta se distribuye en bfloat16 sin cuantización, con un peso de 4,45 GB. Es relevante porque permite ejecutar un OCR estructurado con comprensión de maquetación en hardware de Apple Silicon mediante MLX, manteniendo una precisión muy cercana a la de los pesos originales servidos con vLLM.

La ficha se centra en esta conversión MLX; los detalles de entrenamiento, benchmarks completos y limitaciones se documentan en la model card del modelo base y en el informe técnico (arXiv:2611.27494).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5, según tags del repo |
| Parámetros totales | 2.213.241.664 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el servidor de ejemplo usa max-tokens 16384 para la salida) |
| Tipos de cuantización | bf16 sin cuantizar en este repo; variantes MLX 8-bit y 4-bit (affine, group size 64) en repos separados |
| Idiomas soportados | tailandés (th) e inglés (en) |
| Licencia | apache-2.0 (sujeto a los OpenTyphoon Terms and Conditions) |
| Formato de pesos | safetensors en formato MLX (bf16); repos separados con cuantización 8-bit y 4-bit |

## Arquitectura y entrenamiento

Se trata de un modelo multimodal de tipo image-text-to-text construido sobre Qwen3.5 (según los tags del repositorio) y convertido a MLX con mlx-vlm en bfloat16, sin cuantización. El modelo procesa la imagen de una página y genera una salida estructurada en un único objeto JSON: para cada elemento de maquetación emite bbox en formato [x1, y1, x2, y2], categoría (header, title, text, figure, table, formula, figure_caption, table_caption, formula_caption, figure_footnote, table_footnote, page_footnote, footer) y el texto, con tablas en HTML, fórmulas en LaTeX y texto en Markdown, ordenado en orden de lectura humano.

El modelo fue entrenado con un conjunto fijo de prompts, por lo que la model card recomienda usar el prompt de parsing de página completa exactamente como se proporciona. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos se remiten a la model card del modelo base y al informe técnico. La evaluación de esta conversión MLX se realizó con decodificación greedy, thinking desactivado e imágenes de hasta 16,7 MP, sobre la compilación Linux CUDA de MLX en una NVIDIA H100 (los autores no disponían de hardware Apple para la evaluación).

## Capacidades

- Parsing de documentos: extracción de elementos de maquetación con bbox, categoría y texto en orden de lectura.
- Conversión de tablas a HTML y de fórmulas a LaTeX.
- Extracción de texto en Markdown para el resto de categorías.
- Respuesta a preguntas sobre el contenido de un documento.
- Extracción de información clave en formato JSON.
- Procesamiento de documentos digitales y fotografías de páginas (según el conjunto de evaluación MDPBench).
- Soporte bilingüe tailandés e inglés.
- Modo thinking disponible en mlx-vlm (se activa con `--enable-thinking`), aunque la model card recomienda mantenerlo desactivado para este modelo.
- Entrada de imagen con control de resolución mediante min-pixels y max-pixels.

## Casos de uso

- Digitalización de archivos tailandeses: el modelo convierte imágenes de páginas escaneadas en Markdown estructurado con orden de lectura, lo que permite indexar documentos históricos o administrativos en tailandés para búsqueda posterior.
- Extracción de tablas financieras: al emitir tablas en HTML, se pueden integrar directamente en pipelines de ingesta de datos para poblar bases de datos o hojas de cálculo a partir de informes en PDF fotografiados.
- Conversión de fórmulas científicas: la salida en LaTeX facilita la reutilización de ecuaciones de artículos y apuntes en editores científicos o sistemas de documentación técnica.
- Preguntas y respuestas sobre documentos: el modelo responde consultas sobre el contenido de una página, útil para asistentes de atención al usuario que necesiten localizar datos concretos en contratos o formularios.
- Extracción de campos en JSON: la capacidad de devolver información clave estructurada permite automatizar la captura de datos de facturas, formularios y documentos administrativos en sistemas de gestión.
- Procesamiento local en Mac: al estar en formato MLX, se puede ejecutar en Apple Silicon sin depender de la nube, lo que resulta adecuado para flujos con documentos confidenciales que no deben salir del dispositivo.
- Enriquecimiento de pipelines RAG: el Markdown estructurado generado sirve como entrada limpia para sistemas de recuperación aumentada, preservando la jerarquía de títulos y el orden de lectura.

## Benchmarks y rendimiento

Resultados en MDPBench (320 páginas tailandesas e inglesas, digitales y fotografiadas), con decodificación greedy, thinking desactivado e imágenes de hasta 16,7 MP:

| Pesos | Tamaño | MDPBench ↑ | MDPBench Thai ↑ |
|---|---|---|---|
| Pesos originales (bf16, vLLM) | – | 79,8 | 81,3 |
| Este repo (bfloat16, sin cuantización) | 4,45 GB | 78,9 | 80 |
| typhoon-ocr2-2b-MLX-8bit (8-bit affine, group size 64) | 2,68 GB | 79,3 | 80,6 |
| typhoon-ocr2-2b-MLX-4bit (4-bit affine, group size 64) | 1,74 GB | 73,3 | 70,5 |

Las diferencias de unas décimas entre versiones están dentro de la variación entre ejecuciones. La model card recomienda la versión de 8 bits por su relación precisión/tamaño y desaconseja la de 4 bits para documentos en tailandés, donde la puntuación cae unos 10 puntos.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 4,45 GB en bf16; la variante 8-bit ocupa 2,68 GB y la 4-bit 1,74 GB.
- GPU recomendadas: los autores evaluaron con una NVIDIA H100 usando la compilación Linux CUDA de MLX; el destino natural del formato MLX es Apple Silicon (Mac con chip M-series).
- Cabe en GPU de consumo: sí, con 4,45 GB en bf16 cualquier GPU con al menos 8 GB de VRAM puede alojarlo; en Apple Silicon, un Mac con memoria unificada de 16 GB o más es suficiente.
- Opciones de despliegue: mlx-vlm (`mlx_vlm.server` con endpoint compatible con OpenAI) y la API Python de mlx-vlm (`load` y `generate`). Para los pesos originales, vLLM.
- Configuración recomendada: `--min-pixels 2048 --max-pixels 16777216 --max-tokens 16384`; ampliar la imagen para que su lado largo tenga al menos 1.600 píxeles antes de enviarla.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | MDPBench | MDPBench Thai | Licencia |
|---|---|---|---|---|---|
| typhoon-ocr2-2b-MLX-bf16 (este repo) | 2,21 B | MLX bf16 | 78,9 | 80 | apache-2.0 |
| typhoon-ocr2-2b-MLX-8bit | 2,21 B | MLX 8-bit | 79,3 | 80,6 | apache-2.0 |
| typhoon-ocr2-2b-MLX-4bit | 2,21 B | MLX 4-bit | 73,3 | 70,5 | apache-2.0 |
| typhoon-ocr2-2b (original, vLLM) | 2,21 B | bf16 | 79,8 | 81,3 | apache-2.0 |

No se dispone de datos de benchmarks de otros modelos OCR comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre tailandés e inglés; no se documenta soporte para otros idiomas.
- El modelo fue entrenado con un conjunto fijo de prompts; usar el prompt de parsing exactamente como se indica para obtener resultados correctos.
- Lee mal las imágenes pequeñas, especialmente el texto tailandés; es necesario ampliar la imagen para que su lado largo tenga al menos 1.600 píxeles.
- El processor config del repo limita las imágenes a 4 MP; hay que pasar `--max-pixels 16777216` para aprovechar la resolución de evaluación.
- La model card desaconseja la variante 4-bit para documentos en tailandés por la caída de precisión.
- Mantener el modo thinking desactivado, según la recomendación del autor.
- La evaluación de esta conversión MLX se hizo en Linux CUDA sobre H100; los pesos son los mismos en un Mac, pero los autores no han verificado las salidas en hardware Apple.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; conviene validar las extracciones en producción.
- El uso está sujeto a los OpenTyphoon Terms and Conditions además de la licencia apache-2.0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/typhoon-ai/typhoon-ocr2-2b-MLX-bf16
- Modelo base: https://huggingface.co/typhoon-ai/typhoon-ocr2-2b
- Variante MLX 8-bit: https://huggingface.co/typhoon-ai/typhoon-ocr2-2b-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/typhoon-ai/typhoon-ocr2-2b-MLX-4bit
- Informe técnico: https://arxiv.org/abs/2611.27494
- MLX: https://github.com/ml-explore/mlx
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Términos y condiciones de OpenTyphoon: https://opentyphoon.ai/tac

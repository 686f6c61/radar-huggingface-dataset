# Remidesbois/poneglyph-mlateon-retrieval-fr

## Resumen

Poneglyph · mLateOn es un modelo de recuperación de información en francés basado en arquitectura ColBERT (late-interaction multi-vector). Lo desarrolla el usuario Remidesbois como fine-tuning de lightonai/mLateOn (mmBERT-base, 307M parámetros) mediante destilación listwise. Resuelve un problema muy concreto: encontrar una página del manga One Piece a partir de la descripción informal de una escena en francés, incluyendo errores tipográficos, jerga SMS o ausencia de nombres de personajes.

El modelo no compara consultas contra imágenes, sino contra descripciones textuales de páginas. Codifica consultas y documentos por separado en un vector de 128 dimensiones por token y puntúa con MaxSim, de modo que los vectores de las páginas pueden precalcularse y almacenarse; en tiempo de búsqueda solo se codifica la consulta. Está pensado para rerankear unas pocas decenas de páginas candidatas devueltas por un recuperador de primera etapa.

Con 306.941.184 parámetros de pesos completos, el checkpoint se distribuye en safetensors con cabezas de proyección (1_Dense, 2_Dense, 3_Dense) para PyLate/Sentence Transformers, además de un encoder de consultas en ONNX fp32 para servir en CPU sin PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mmBERT-base) con late interaction estilo ColBERT, multi-vector de 128 dimensiones por token |
| Parametros totales | 306.941.184 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Consultas truncadas a 64 tokens; documentos truncados a 600 tokens (longitudes usadas en el fine-tuning) |
| Tipos de cuantizacion | fp32 (ONNX query encoder); tabla de embeddings en float16 (onnx/embeddings_fp16.npy); no se documentan cuantizaciones adicionales |
| Idiomas soportados | Francés (fr); el formato de documento incluye una frase corta en inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors + cabezas 1_Dense, 2_Dense, 3_Dense), ONNX (onnx/query_fp32.onnx), npy float16 para embeddings |

## Arquitectura y entrenamiento

El modelo parte de lightonai/mLateOn (mmBERT-base, 307M parámetros) y aplica un fine-tuning de recuperación con interacción tardía: cada token produce un vector de 128 dimensiones y la similitud entre consulta y documento se calcula con MaxSim (suma de máximos por token de consulta). Esta separación entre codificación y puntuación permite precomputar los vectores de todas las páginas del corpus y realizar la búsqueda solo con la codificación de la consulta.

El entrenamiento se realizó por destilación listwise. El formato de documento usado en el fine-tuning antepone dos títulos cortos de evento (uno en francés y otro en inglés) a la descripción de la página, seguidos de metadatos opcionales (escena, arco, personajes) y la descripción en francés. Según la model card, el modelo funciona sobre descripciones sin ese prefijo pero pierde aproximadamente 4 puntos de precisión en primera posición. Existe un segundo formato, llamado timeline, que sustituye la línea de escena por los títulos de las páginas vecinas (Avant y Après); el modelo no fue entrenado con él pero lo maneja de forma similar.

## Capacidades

- Recuperación de información multi-vector en francés mediante late interaction (ColBERT/MaxSim).
- Reranking de documentos candidatos: puntuación de pares consulta-documento con scores MaxSim brutos.
- Búsqueda sobre colecciones completas mediante el índice PLAID de PyLate.
- Tolerancia a consultas informales: errores tipográficos, ortografía SMS, ausencia de nombres de personajes y mezcla parcial de inglés.
- Codificación separada de consultas y documentos, lo que permite indexación offline del corpus.
- Encoder de consultas en ONNX fp32 ejecutable en CPU con onnxruntime y tokenizers, sin dependencia de PyTorch.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente; es exclusivamente un modelo de embeddings para recuperación y reranking.

## Casos de uso

- Búsqueda de escenas de One Piece por descripción informal: el usuario escribe una descripción aproximada de una escena y el modelo rerankea las páginas candidatas devueltas por un retriever de primera etapa, con tolerancia a errores tipográficos y jerga.
- Reranking de resultados de un buscador léxico o denso: se recuperan unas decenas de páginas candidatas con BM25 o un bi-encoder y el modelo las reordena con MaxSim, aprovechando su ventana de 600 tokens por documento.
- Indexación offline de un corpus de páginas: los vectores de las páginas se calculan una sola vez y se almacenan en un índice PLAID, de modo que en producción solo se codifica la consulta (64 tokens), reduciendo el coste por búsqueda.
- Servicio de búsqueda en CPU sin PyTorch: el encoder de consultas ONNX fp32 con tabla de embeddings float16 permite desplegar la búsqueda en entornos con onnxruntime y tokenizers únicamente.
- Asistente de lectura para comunidades de manga en francés: permite localizar el capítulo o la página concreta a partir de recuerdos imprecisos del lector, sin necesidad de conocer nombres de personajes o arcos.
- Catalogación y anotación de páginas: el formato de documento con título, arco y personajes permite usar el modelo para validar o sugerir metadatos de páginas a partir de descripciones existentes.
- Búsqueda multilingüe parcial: el formato de documento incluye una frase corta en inglés, lo que facilita consultas con mezcla de inglés y francés sobre un corpus descrito en francés.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precisión en primera posición (711 consultas held-out) | 76.5 % con el modelo fine-tuneado frente a 69.1 % del modelo base, con el mismo formato de documento |
| Pérdida por usar descripción sin prefijo de títulos | Aproximadamente 4 puntos de precisión en primera posición |
| Manejo del formato timeline (no visto en entrenamiento) | Rendimiento similar al formato entrenado, según la model card |

No se han publicado resultados de benchmarks estándar (MMLU, BEIR, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1.2 GB solo para pesos (307M parámetros), más overhead de activaciones; en float16 rondaría 0.6 GB.
- El encoder de consultas ONNX fp32 con tabla de embeddings float16 está diseñado para ejecutarse en CPU con onnxruntime, sin GPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) con amplio margen, dado el tamaño del modelo.
- GPU recomendadas para indexación masiva del corpus: A100, H100 o RTX 4090 para procesar documentos de hasta 600 tokens en lote.
- Opciones de despliegue: PyLate (models.ColBERT y rank.rerank), Sentence Transformers, onnxruntime para el encoder de consultas, Text Embeddings Inference (el tag text-embeddings-inference está presente en el repositorio) y endpoints compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| poneglyph-mlateon-retrieval-fr | 307M | 64 tokens consulta / 600 tokens documento | ColBERT multi-vector, fine-tuning en francés para One Piece | Apache 2.0 | Hugging Face |
| lightonai/mLateOn (modelo base) | 307M | No disponible | mmBERT-base multilingüe | No disponible en la información | Hugging Face |
| poneglyph-f2llm-v2-160m-retrieval | 160M | No disponible | Retrieval (familia Poneglyph) | No disponible en la información | Hugging Face |
| poneglyph-lightonocr3-page-fr | No disponible | No disponible | OCR de páginas en francés (familia Poneglyph) | No disponible en la información | Hugging Face |

El modelo supera a su base mLateOn en 7.4 puntos de precisión en primera posición sobre 711 consultas held-out, con el mismo formato de documento. No se dispone de comparativas con otros modelos de retrieval en francés en la información proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado específicamente para descripciones de páginas de One Piece en francés; su rendimiento fuera de ese dominio no está documentado.
- Los scores son sumas MaxSim brutas, no probabilidades: crecen con el número de tokens de la consulta y solo son comparables entre documentos de la misma consulta.
- Pérdida de aproximadamente 4 puntos de precisión en primera posición si se usan descripciones sin el prefijo de dos títulos de evento.
- El formato timeline (títulos de páginas vecinas) no fue visto en entrenamiento; aunque la model card indica que funciona de forma similar, no hay garantía formal.
- Truncamiento fijo: consultas a 64 tokens y documentos a 600 tokens; descripciones más largas se recortan.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos en el ranking cuando la consulta es ambigua.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base mLateOn tiene condiciones propias que deben verificarse antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- No hay benchmarks estándar publicados que permitan comparar con modelos de retrieval generalistas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remidesbois/poneglyph-mlateon-retrieval-fr
- Pesos safetensors: https://huggingface.co/Remidesbois/poneglyph-mlateon-retrieval-fr/blob/main/model.safetensors
- Encoder ONNX: https://huggingface.co/Remidesbois/poneglyph-mlateon-retrieval-fr/blob/main/onnx/query_fp32.onnx
- Embeddings float16: https://huggingface.co/Remidesbois/poneglyph-mlateon-retrieval-fr/blob/main/onnx/embeddings_fp16.npy
- Modelo base: https://huggingface.co/lightonai/mLateOn
- Modelo relacionado: https://huggingface.co/Remidesbois/poneglyph-f2llm-v2-160m-retrieval
- Modelo relacionado: https://huggingface.co/Remidesbois/poneglyph-lightonocr3-page-fr
- Documentación de PyLate: https://lightonai.github.io/pylate/

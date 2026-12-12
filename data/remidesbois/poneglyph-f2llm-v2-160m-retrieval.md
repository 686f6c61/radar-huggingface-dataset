# Remidesbois/poneglyph-f2llm-v2-160m-retrieval

## Resumen

Poneglyph F2LLM-v2 160M es un modelo de embeddings de texto denso especializado en la recuperación semántica de páginas del manga One Piece a partir de consultas en francés. Lo desarrolla Remidesbois como parte del proyecto One Piece Indexer, y se obtiene mediante fine-tuning del modelo base codefuse-ai/F2LLM-v2-160M sobre descripciones de páginas, metadatos, texto OCR de bocadillos, registros de búsqueda y retroalimentación explícita de la base de datos del proyecto.

El modelo resuelve un problema muy concreto: dado un texto libre en francés, devolver las páginas del manga más relevantes semánticamente. Con 159 millones de parámetros, un backbone Qwen3 de 9 capas y embeddings de 640 dimensiones, es lo bastante ligero para ejecutarse en navegador mediante ONNX y Transformers.js, y a la vez ofrece una calidad de recuperación notable: Hit@10 de 0,944 y MRR@10 de 0,755 en el split de test, frente a 0,800 y 0,610 del modelo base sin ajustar.

Es relevante ahora porque demuestra cómo un modelo base de embeddings multilingüe puede especializarse con muy pocos datos (1.060 páginas y 4.432 pares consulta-página) para superar ampliamente a su versión genérica en un dominio concreto, manteniendo un tamaño apto para despliegue en cliente y en infraestructura modesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3Model (9 capas, hidden size 640, vocabulario 151.936, max positions 40.960) |
| Parametros totales | 159.185.024 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 40.960 posiciones en config; max_seq_length de 512 en sentence-transformers |
| Tipos de cuantizacion | no disponible (pesos almacenados en FP32, 637 MB; export ONNX incluido) |
| Idiomas soportados | fr (francés) |
| Licencia | no disponible en el repo; el modelo base declara apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder denso basado en Qwen3Model con 9 capas y dimensión oculta de 640. Usa last-token pooling seguido de un módulo de normalización L2, produciendo embeddings de 640 dimensiones que deben normalizarse antes de la búsqueda por coseno o producto interno. La configuración de sentence-transformers fija max_seq_length en 512 y define dos prompts: uno de consulta con la instrucción "Instruct: Given a question, retrieve passages that can help answer the question.\nQuery: " y otro de documento vacío. Se construyó con sentence-transformers 5.2.0, transformers 5.7.0 y PyTorch 2.10.0+cu130.

El entrenamiento se realizó sobre 1.060 páginas y 4.432 pares consulta-página, con una época, batch size de 8, learning rate de 2e-5 (warm-up de 56 pasos), longitud máxima de 512 y función de pérdida MultipleNegativesRankingLoss. La mezcla de datos incluye consultas sintéticas de escenas de página, consultas de personajes, arcos y palabras clave, positivos de retroalimentación de búsqueda, positivos del primer resultado de registros de búsqueda y citas de bocadillos OCR cuando estaban disponibles. La evaluación se hizo con splits a nivel de página, de modo que las consultas generadas para una misma página no se filtran entre train, eval y test.

## Capacidades

- Generación de embeddings de texto denso para búsqueda semántica y similitud de frases.
- Recuperación de páginas de manga a partir de consultas en lenguaje natural en francés.
- Codificación de descripciones de página, metadatos y texto OCR de bocadillos.
- Soporte de instrucciones de consulta específicas del modelo (prompt de query) y de documento sin prompt.
- Inferencia en navegador y en Node local mediante el export ONNX y Transformers.js.
- Integración con Sentence Transformers, Text Embeddings Inference y endpoints compatibles.
- Capacidades multilingües: limitadas al francés según la model card.

## Casos de uso

- Buscador semántico de páginas de One Piece: el modelo indexa descripciones y texto OCR de cada página y devuelve las más relevantes para una consulta en francés, con Hit@10 de 0,944 en test.
- Motor de búsqueda en navegador: gracias al export ONNX y Transformers.js, puede ejecutarse íntegramente en el cliente sin enviar consultas a un servidor, usando los 640 dimensiones de embedding para búsqueda por coseno local.
- Indexación de fan wikis y bases de datos de manga: permite construir un índice vectorial sobre descripciones de páginas y recuperar entradas relacionadas por personaje, arco o palabra clave.
- Enriquecimiento de registros de búsqueda: los embeddings permiten agrupar y deduplicar consultas similares de usuarios para analítica y mejora del producto.
- Sistemas de recomendación de contenido: a partir de una página o consulta, recuperar páginas semánticamente cercanas para sugerir lectura o navegación relacionada.
- Asistente de consulta sobre corpus OCR: combinar el encoder con un lector de texto para responder preguntas sobre el contenido de bocadillos citados en las páginas recuperadas.
- Prototipado rápido en infraestructura modesta: con 159M de parámetros y 637 MB en FP32, cabe en CPU y en GPUs de consumo para pruebas y despliegues pequeños.

## Benchmarks y rendimiento

Modelo ajustado (este repositorio):

| Split | Consultas | Hit@1 | Hit@5 | Hit@10 | MRR@10 | NDCG@10 | Known bad@10 |
|---|---:|---:|---:|---:|---:|---:|---:|
| eval | 518 | 0,670 | 0,894 | 0,959 | 0,761 | 0,803 | 0,000 |
| test | 485 | 0,654 | 0,891 | 0,944 | 0,755 | 0,798 | 0,002 |

Modelo base sin ajustar (mismos splits):

| Split | Consultas | Hit@1 | Hit@5 | Hit@10 | MRR@10 | NDCG@10 | Known bad@10 |
|---|---:|---:|---:|---:|---:|---:|---:|
| eval | 518 | 0,552 | 0,728 | 0,820 | 0,632 | 0,673 | 0,000 |
| test | 485 | 0,520 | 0,713 | 0,800 | 0,610 | 0,653 | 0,002 |

En el split de test, el fine-tuning aporta +13,4 pp en Hit@1, +17,8 pp en Hit@5, +14,4 pp en Hit@10, +0,145 en MRR@10 y +0,145 en NDCG@10 respecto al modelo base.

Benchmark histórico de contexto de producción (split distinto, no comparable con las tablas anteriores):

| Variante | Consultas | Hit@10 | MRR@10 | NDCG@10 |
|---|---:|---:|---:|---:|
| F2LLM 160M text document | 75 | 0,813 | 0,533 | 0,584 |
| current Voyage DB | 73 | 0,932 | 0,650 | 0,693 |
| current Gemini DB | 75 | 0,200 | 0,115 | 0,121 |
| current dual DB | 75 | 0,747 | 0,413 | 0,478 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un encoder de 159M de parámetros, los pesos en FP32 ocupan unos 637 MB; en FP16 rondaría los 320 MB, más memoria para activaciones y batch.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para lotes pequeños; A100, H100 o RTX 4090 no son necesarias pero ofrecen mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: Sentence Transformers, Text Embeddings Inference (tag text-embeddings-inference), Transformers.js con el export ONNX, y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hit@10 (test) | MRR@10 (test) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Poneglyph F2LLM-v2 160M (este) | 159M | 512 (max_seq_length) | 0,944 | 0,755 | no disponible (base apache-2.0) | Hugging Face |
| codefuse-ai/F2LLM-v2-160M (base) | ~160M | 512 | 0,800 | 0,610 | apache-2.0 | Hugging Face |
| current Voyage DB (histórico) | no disponible | no disponible | 0,932 | 0,650 | propietaria | Servicio comercial |
| current Gemini DB (histórico) | no disponible | no disponible | 0,200 | 0,115 | propietaria | Servicio comercial |

La comparación con Voyage y Gemini procede del benchmark histórico de contexto de producción, con un split distinto y no directamente comparable con las cifras de eval/test del modelo ajustado.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado exclusivamente para francés; el rendimiento en otros idiomas no está documentado.
- El dominio es muy específico (páginas de One Piece); su calidad fuera de ese corpus no está validada.
- El entrenamiento usó solo 1.060 páginas y 4.432 pares, lo que puede limitar la generalización a nuevas páginas o estilos de consulta no representados.
- La licencia del repositorio no está disponible; aunque el modelo base declara apache-2.0, conviene verificar los términos antes de uso comercial.
- La configuración de pooling lista word_embedding_dimension 1024 mientras el backbone tiene 640; hay que usar la forma real del embedding al construir el índice.
- El benchmark histórico incluye una métrica "Known bad@10" cuya definición no está documentada en la model card.
- Riesgo de alucinación no aplica directamente a un encoder de recuperación, pero sí el riesgo de recuperar páginas irrelevantes si la consulta cae fuera de la distribución de entrenamiento.
- La mezcla lingüística de las consultas más allá del francés y la proporción de cada fuente de datos no están documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remidesbois/poneglyph-f2llm-v2-160m-retrieval
- Pesos safetensors: https://huggingface.co/Remidesbois/poneglyph-f2llm-v2-160m-retrieval/blob/main/model.safetensors
- Export ONNX: https://huggingface.co/Remidesbois/poneglyph-f2llm-v2-160m-retrieval/blob/main/onnx/model.onnx
- Manifiesto de entrenamiento: https://huggingface.co/Remidesbois/poneglyph-f2llm-v2-160m-retrieval/blob/main/training_manifest.json
- Modelo base: https://huggingface.co/codefuse-ai/F2LLM-v2-160M
- Clasificador de páginas relacionado: https://huggingface.co/Remidesbois/poneglyph-mobilenetv3-page-classifier
- Lector relacionado: https://huggingface.co/Remidesbois/poneglyph-readernet
- OCR relacionado: https://huggingface.co/Remidesbois/poneglyph-trocr-large-fr

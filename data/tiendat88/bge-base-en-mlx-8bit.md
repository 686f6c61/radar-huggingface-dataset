# Tiendat88/bge-base-en-mlx-8bit

## Resumen
`Tiendat88/bge-base-en-mlx-8bit` es una conversión comunitaria a 8 bits en formato MLX del modelo de embeddings `BAAI/bge-base-en`, orientada a búsqueda semántica en equipos con Apple silicon. El modelo original es un encoder BERT de tipo "base" (12 capas, dimensión oculta 768), entrenado por BAAI para similitud de frases y recuperación de pasajes. Esta versión reduce el tamaño del repositorio a unos 116 MB (0,1 GB) frente a los 438 MB del original, con una pérdida mínima de calidad según las mediciones del autor.

El caso de uso principal es la generación de vectores de frases y pasajes para búsqueda semántica y recuperación (RAG, clustering, deduplicación) ejecutada localmente en Mac con chip Apple, mediante la librería `mlx-embeddings`. Al ser una cuantización de un modelo publicado con licencia MIT, su relevancia radica en permitir ejecutar un retriever denso consolidado sin GPU dedicada, a costa de una comprobación de calidad empírica limitada (solo inglés y corpora muestreados).

Se trata de una conversión no oficial: no está afiliada a los autores originales, no incluye card en castellano y presenta un recuento de descargas y "likes" nulo en el momento de la consulta. Toda la información de entrenamiento, límites y citación debe consultarse en el repositorio original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) |
| Parametros totales | No disponible (el recuento no está verificado; no se debe inferir del tamaño de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite de truncado usado en la evaluación y en el ejemplo de uso) |
| Tipos de cuantizacion | 8-bit (MLX); existe también una versión 6-bit del mismo autor |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | MLX (safetensors) |

## Arquitectura y entrenamiento
La arquitectura es un encoder BERT de la familia "base" del modelo original `BAAI/bge-base-en`: 12 capas de transformer, dimensión oculta 768 y pooler de clasificación enmascarada. Esta versión es una cuantización a 8 bits en MLX del modelo base, no un reentrenamiento: los pesos se comprimen y se mantiene el procedimiento de embedding del original, que toma el token CLS (el primer token) tras normalizar.

El autor advierte explícitamente de que no se debe usar `text_embeds` de la librería, porque aplica mean-pooling sobre esta arquitectura, lo que degrada la calidad; en su lugar, el ejemplo de uso extrae `last_hidden_state[:, 0]` y normaliza L2. Se detalla también la convención de prefijo de consulta del modelo BGE (`"Represent this sentence for searching relevant passages: "`). No se disponen de datos sobre el entrenamiento original (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada; remiten al repositorio `BAAI/bge-base-en`.

## Capacidades
- Generación de embeddings de frases y pasajes para similitud semántica (pipeline `sentence-similarity`).
- Recuperación densa de pasajes (dense retrieval) y búsqueda semántica, con el prefijo de consulta recomendado por BGE.
- Clustering, deduplicación y agrupación de textos por similitud coseno.
- Soporte de truncado a 512 tokens y padding a la derecha, tal como se muestra en el ejemplo de uso.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión ni audio: es exclusivamente un modelo de embedding.
- No se documenta soporte de tool calling, uso de agentes ni multi-step reasoning.
- Solo se ha medido y documentado el idioma inglés.

## Casos de uso
- Búsqueda semántica local en Mac: indexar el corpus con los embeddings de 8 bits y consultar por coseno; el modelo cabe en memoria en equipos Apple silicon y reduce el almacenamiento de vectores frente al original.
- Recuperación aumentada (RAG) en aplicaciones de escritorio: usar esta versión como retriever denso en un pipeline local, aplicando el prefijo BGE en la consulta y recortando documentos a 512 tokens.
- Deduplicación y agrupación de documentos: generar embeddings para calcular similitud coseno y agrupar o eliminar duplicados en conjuntos de texto en inglés.
- Clasificación débilmente supervisada: crear prototipos de clase con embeddings de ejemplos etiquetados y clasificar textos nuevos por vecino más cercano o centroide.
- Búsqueda de preguntas frecuentes (FAQs) en línea: mapear preguntas de usuario a respuestas de un catálogo preindexado sin salir del dispositivo del usuario.
- Detección de conflictos o coincidencias en catálogos: comparar descripciones de productos o entradas bibliográficas de forma semántica para unificar registros.
- Filtrado preliminar en pipelines de ingesta: seleccionar los pasajes más relevantes para un modelo generador aguas abajo, reduciendo el coste de contexto.

## Benchmarks y rendimiento

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| BAAI/bge-base-en (original) | 438 MB | 96,5 | 82,0 | – |
| bge-base-en-mlx-8bit | 116 MB | 96,3 | 82,0 | 1,0000 |
| bge-base-en-mlx-6bit | 89 MB | 96,3 | 81,7 | 0,9994 |

Notas sobre la medición, según el autor: XQuAD en emplea 600 consultas sobre 240 documentos; SciFact, 300 consultas sobre 2.000 documentos muestreados de un corpus de 5.183. Los corpus muestreados producen puntuaciones más altas que en el corpus completo, por lo que no son comparables con rankings públicos. Los textos se truncaron a 512 tokens y solo se midió inglés.

## Requisitos de hardware
- Tamaño del repositorio: 0,1 GB (116 MB), lo que permite cargarlo íntegramente en memoria en cualquier Mac reciente; no se dispone de VRAM medida.
- Orientado a Apple silicon (MLX); no se documenta soporte para GPU NVIDIA ni AMD.
- El original de 438 MB cabe ampliamente en una GPU de consumo; esta versión de 116 MB también cabe en cualquier equipo con Apple silicon, incluidos modelos de gama baja con memoria unificada.
- Despliegue: `mlx-embeddings` (recomendado por el autor, con `pip install mlx-embeddings`); opciones como Ollama o vLLM no se mencionan en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamano | Cuantizacion | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BAAI/bge-base-en | 438 MB | FP32/FP16 | 512 tokens | en | MIT | Hugging Face |
| Tiendat88/bge-base-en-mlx-8bit | 116 MB | 8-bit MLX | 512 tokens | en | MIT | Hugging Face |
| Tiendat88/bge-base-en-mlx-6bit | 89 MB | 6-bit MLX | 512 tokens | en | MIT | Hugging Face |

No se dispone de comparación con otros modelos de la categoría (por ejemplo, otros encoders de embeddings) en la información proporcionada.

## Limitaciones y advertencias
- Conversión comunitaria: no afiliada a los autores originales; el mantenimiento y la soporte dependen del autor del repositorio.
- Solo inglés: no se ha medido ni documentado el rendimiento en otros idiomas.
- Contexto limitado a 512 tokens: los documentos más largos deben dividirse en fragmentos, lo que afecta la calidad de recuperación en pasajes largos.
- Resultados de benchmark no comparables con rankings públicos: los corpus están muestreados y se truncan los textos, con lo que las puntuaciones son optimistas.
- Procedimiento de pooling específico: usar `text_embeds` de la librería (mean-pooling) en lugar del token CLS degrada la calidad; es un requisito técnico importante en producción.
- Riesgo de alucinación: no aplica estrictamente a un modelo de embeddings, pero los vectores no filtran información falsa del corpus; cualquier afirmación debe validarse en el documento recuperado.
- Licencia MIT: permite uso comercial con atribución del copyright y del permiso; el autor remite a `BAAI/bge-base-en` para los detalles y la citación.
- No hay métricas propias de latencia, throughput ni VRAM publicadas; deben medirse en el hardware de destino.
- No se documenta ningún tipo de sesgo; el comportamiento hereda el del modelo original BAAI.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Tiendat88/bge-base-en-mlx-8bit
- Modelo original: https://huggingface.co/BAAI/bge-base-en
- Versión 6-bit del mismo autor: https://huggingface.co/Tiendat88/bge-base-en-mlx-6bit
- Librería de inferencia: https://github.com/Blaizzy/mlx-embeddings

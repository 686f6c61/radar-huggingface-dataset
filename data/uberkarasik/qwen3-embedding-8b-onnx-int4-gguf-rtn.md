# UberKarasik/Qwen3-Embedding-8B-ONNX-INT4-GGUF-RTN

## Resumen

Qwen3-Embedding-8B-ONNX-INT4-GGUF-RTN es una exportación no oficial y experimental a ONNX Runtime del modelo de embeddings Qwen3-Embedding-8B, desarrollado originalmente por el equipo Qwen de Alibaba. La conversión la firma el usuario UberKarasik y su objetivo es ofrecer un artefacto ONNX con pesos cuantizados a INT4 que pueda ejecutarse con el operador `MatMulNBits` de ONNX Runtime, sin depender del runtime GGUF.

El proceso de conversión es poco convencional: parte de los pesos oficiales en formato GGUF `Q4_K_M`, los desquantiza y vuelve a cuantizar de forma simétrica por bloques a INT4 con redondeo al más cercano. No es una conversión sin pérdida ni una cuantización directa del checkpoint BF16 original, por lo que los embeddings resultantes pueden diferir de ambas fuentes. El modelo base es un transformer de 8.000 millones de parámetros especializado en extracción de características y generación de embeddings de 4.096 dimensiones.

La relevancia de esta ficha es acotada: el repositorio no registra descargas ni interacciones, y el propio autor lo etiqueta como experimental. Resulta útil como referencia técnica para quienes necesiten ejecutar Qwen3-Embedding-8B sobre ONNX Runtime con un grafo de aproximadamente 5,59 GB, pero no debe considerarse un sustituto validado del checkpoint oficial para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo de embeddings, derivado de Qwen3-Embedding-8B) |
| Parametros totales | 8.000 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT4 simetrica por bloques (block size 32, `accuracy_level=4`) en 252 proyecciones lineales; tabla de embeddings de tokens en FP16; resto del grafo sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`qwen8b.onnx` + `qwen8b.data` externo) + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-Embedding-8B, un transformer de 8.000 millones de parámetros orientado a extracción de características. Esta exportación concreta no entrena nada: reconstruye el grafo a partir de la topología del export ONNX de la comunidad (`onnx-community/Qwen3-Embedding-8B-ONNX`, commit `dee4132`), toma el tokenizador y la configuración del checkpoint oficial (`1d8ad4c`) y sustituye los pesos por una cuantización INT4 derivada del GGUF `Q4_K_M` oficial (SHA-256 `3fcd3feb...`).

La innovación técnica del artefacto es el pipeline de cuantización: desquantización del GGUF, cuantización simétrica por bloques de 32 elementos con redondeo al más cercano y `accuracy_level=4`, aplicada a 252 proyecciones lineales mediante el operador `com.microsoft::MatMulNBits`. La tabla de embeddings de tokens se mantiene en FP16. El grafo consume `input_ids` y `attention_mask` como tensores INT64 de rango 2, aplica last-token pooling y produce un vector de 4096 dimensiones normalizado en L2 por texto. El padding debe ser por la izquierda. No se documentan detalles sobre datos de entrenamiento, número de tokens ni fases de RLHF o DPO, ya que pertenecen al modelo base y no se reproducen en esta model card.

## Capacidades

- Generación de embeddings de texto de 4096 dimensiones, normalizados en L2, listos para similitud coseno.
- Extracción de características por texto individual o por lote (batch con left padding).
- Soporte de búsqueda semántica y recuperación de información mediante el formato de instrucciones del modelo original.
- Ejecución sobre ONNX Runtime con el execution provider de CPU (validado con las versiones 1.31.0 y 1.32.0).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de embeddings, no generativo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No incluye modo thinking, visión ni audio.

## Casos de uso

- Búsqueda semántica en corpus documentales: indexar fragmentos de texto como vectores de 4096 dimensiones y recuperar por similitud coseno, aprovechando la ejecución en ONNX Runtime sobre CPU sin GPU dedicada.
- Sistemas RAG ligeros: generar embeddings de consultas y pasajes en un pipeline ONNX para alimentar un almacén vectorial, con un grafo de 5,59 GB que cabe en memoria de servidor convencional.
- Deduplicación y clustering de documentos: calcular embeddings por lote y agrupar por distancia para detectar contenido repetido o temas afines.
- Clasificación de textos por similitud con prototipos: comparar cada embedding contra vectores de referencia etiquetados, útil para enrutado de tickets o moderación.
- Evaluación comparativa de cuantizaciones: servir como artefacto de referencia para medir la degradación de calidad de INT4 frente a BF16 y GGUF `Q4_K_M` en tareas de recuperación.
- Despliegue en entornos con restricciones de runtime: cuando la infraestructura solo admite ONNX Runtime y no dispone de llama.cpp ni de contenedores GGUF, este export ofrece una vía de ejecución alternativa.
- Cacheado de embeddings en pipelines por lotes: procesar grandes volúmenes de texto offline y almacenar los vectores, manteniendo cachés separadas de las de otras variantes del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recuperación (MTEB, BEIR u otras) ni comparaciones de latencia o throughput frente al checkpoint BF16 o al GGUF `Q4_K_M`. El autor advierte explícitamente de que los embeddings pueden diferir de ambas fuentes y de que este export no pretende ser más rápido que el runtime GGUF.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 5,59 GB para el grafo y los pesos externos, más el overhead del runtime y de los tensores de activación; en la práctica conviene reservar entre 7 y 9 GB de memoria.
- GPU recomendadas: no se documentan requisitos de GPU; la validación se realizó con el execution provider de CPU de ONNX Runtime.
- Cabe en GPU de consumo: sí, en términos de tamaño de pesos (por ejemplo, tarjetas con 8 GB o más), aunque no hay validación publicada con execution providers CUDA.
- Opciones de despliegue: ONNX Runtime (CPU validado); otros runtimes ONNX no están documentados. No es compatible con llama.cpp, Ollama ni vLLM al no distribuirse en GGUF ni en safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen3-Embedding-8B-ONNX-INT4-GGUF-RTN (este) | 8.000 M | no disponible | ONNX INT4 | Apache 2.0 | Experimental, sin descargas |
| Qwen/Qwen3-Embedding-8B (oficial BF16) | 8.000 M | no disponible | safetensors | Apache 2.0 | Checkpoint de referencia |
| Qwen/Qwen3-Embedding-8B-GGUF | 8.000 M | no disponible | GGUF (Q4_K_M y otras) | Apache 2.0 | Fuente de los pesos de esta conversión |
| onnx-community/Qwen3-Embedding-8B-ONNX | 8.000 M | no disponible | ONNX | Apache 2.0 | Export comunitario de topología, probablemente en mayor precisión |

La diferencia principal frente a las alternativas no está en parámetros ni en contexto, sino en el formato y la precisión: este artefacto es el único de la lista con pesos INT4 en ONNX, a costa de una doble cuantización y de la ausencia de validación externa.

## Limitaciones y advertencias

- Conversión no oficial y experimental: no está respaldada por el equipo Qwen ni por la comunidad ONNX.
- Doble cuantización: desquantizar `Q4_K_M` y recuantizar a INT4 introduce pérdida acumulada; los embeddings pueden diferir del BF16 y del GGUF original.
- Sin métricas de calidad publicadas: no hay evaluación de recuperación que cuantifique la degradación.
- Cero descargas y cero likes: no hay evidencia de uso en producción ni de validación por terceros.
- Solo se ha validado con el execution provider de CPU de ONNX Runtime 1.31.0 y 1.32.0; el comportamiento con CUDA u otros providers no está documentado.
- Requiere mantener `qwen8b.onnx`, `qwen8b.data` y `tokenizer.json` en el mismo directorio, ya que el grafo referencia los pesos por ruta relativa.
- Las cachés de embeddings deben mantenerse separadas de las de otras variantes del modelo para evitar mezclar espacios vectoriales distintos.
- No es un modelo generativo: no sirve para chat, código ni razonamiento; su único cometido es producir embeddings.
- Idiomas soportados no documentados en esta ficha; conviene consultar la model card del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el aviso de modificación y la atribución deben conservarse según `LICENSE` y `NOTICE`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/UberKarasik/Qwen3-Embedding-8B-ONNX-INT4-GGUF-RTN
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3-Embedding-8B
- Pesos GGUF oficiales: https://huggingface.co/Qwen/Qwen3-Embedding-8B-GGUF
- Export ONNX de la comunidad: https://huggingface.co/onnx-community/Qwen3-Embedding-8B-ONNX
- Guía de uso del modelo base (formato de instrucciones para recuperación): https://huggingface.co/Qwen/Qwen3-Embedding-8B#usage

# Sssale/noor-arabic-retrieval-v1-int8

## Resumen

`Sssale/noor-arabic-retrieval-v1-int8` es una conversión a ONNX con cuantización dinámica int8 del modelo de embeddings `omarelshehy/Arabic-Retrieval-v1.0`, un codificador BERT afinado para recuperación de información (retrieval) en árabe. No se trata de un modelo nuevo ni reentrenado: los pesos son los del autor original y solo cambia el formato de fichero y la precisión numérica. El modelo base de la cadena es `aubmindlab/bert-base-arabertv02` (AraBERT), del que hereda la arquitectura transformer encoder y el tokenizador.

El propósito de esta conversión es facilitar el despliegue en producción: un único fichero ONNX de 135,78 MB con cuantización int8 permite inferencia en CPU sin dependencias de PyTorch, integrándose en pipelines de búsqueda semántica, RAG o sistemas de recomendación textual en árabe. Genera embeddings de 768 dimensiones mediante mean pooling sobre la máscara de atención y normalización L2, con una longitud máxima de 512 tokens.

Es relevante porque el ecosistema de recuperación semántica en árabe está mucho menos cubierto que el inglés, y las alternativas multilingües genéricas suelen rendir peor en este idioma. Esta versión cuantizada reduce el coste de despliegue manteniendo una similitud coseno media de 0,967 frente a la referencia PyTorch, según las mediciones del propio conversor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT, AraBERT v02) |
| Parametros totales | no disponible (modelo BERT-base, ~110M estimados por la arquitectura del base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 dinámica (QUInt8, per-channel, `reduce_range=False`), exportación fp32 disponible como paso intermedio |
| Idiomas soportados | árabe (ar) |
| Licencia | AraBERT Software License Agreement (el modelo original es Apache-2.0) |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`, 135,78 MB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder tipo BERT, concretamente la variante AraBERT v02 (`bert-base-arabertv02`), con 768 dimensiones de embedding y 512 tokens de longitud máxima. El modelo original `omarelshehy/Arabic-Retrieval-v1.0` fue afinado desde AraBERT para la tarea de recuperación de pasajes en árabe, siguiendo el esquema de prefijos `<query>: ` y `<passage>: ` para distinguir consultas de documentos.

Esta conversión no introduce entrenamiento ni modificación de pesos. El proceso fue: exportación de los safetensors oficiales a ONNX fp32 (con coincidencia de coseno 1,0000 frente a la referencia PyTorch en el conjunto de comprobación) y posterior cuantización dinámica int8 con ONNX Runtime. La deriva medida del fichero int8 frente a la referencia es una similitud coseno media de 0,967 (mínimo 0,918). No se dispone de información sobre el dataset de entrenamiento original, el número de tokens utilizados ni si hubo RLHF o DPO; la model card remite a la ficha del modelo original para esos detalles.

## Capacidades

- Generación de embeddings de frases en árabe para similitud semántica y recuperación de información.
- Codificación de consultas y pasajes con prefijos específicos (`<query>: ` y `<passage>: `).
- Embeddings de 768 dimensiones con mean pooling sobre la máscara de atención y normalización L2.
- Búsqueda semántica y ranking de pasajes en corpus árabes.
- Compatible con Text Embeddings Inference (TEI) y endpoints compatibles, según las etiquetas del repositorio.
- Inferencia en CPU sin PyTorch gracias al formato ONNX.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica en corpus árabes: indexar documentos con embeddings de 768 dimensiones y recuperar los pasajes más relevantes para una consulta mediante similitud coseno, aprovechando el prefijo `<query>: ` para las consultas y `<passage>: ` para los documentos.
- RAG (generación aumentada por recuperación) sobre documentación en árabe: usar el modelo como recuperador en un pipeline que alimente a un LLM generador, desplegándolo en CPU con ONNX Runtime para reducir costes de infraestructura.
- Atención al cliente en árabe: emparejar preguntas de usuarios con artículos de base de conocimiento o FAQs preindexadas, con latencia baja al ejecutarse en CPU.
- Deduplicación y agrupación de textos: calcular similitud entre pares de documentos o titulares árabes para detectar duplicados o agrupar temáticamente.
- Moderación y clasificación por similitud: comparar mensajes entrantes con una lista de referencias etiquetadas para enrutar o filtrar contenido.
- Búsqueda en aplicaciones móviles o edge: el fichero de 135,78 MB y la inferencia ONNX permiten ejecutar el modelo en dispositivos sin GPU dedicada.
- Sistemas de recomendación textual: generar embeddings de artículos o productos en árabe y recomendar por proximidad semántica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de fidelidad de la conversión: similitud coseno media de 0,967 (mínimo 0,918) del fichero int8 frente a la referencia PyTorch en el conjunto de comprobación del conversor, y coincidencia de 1,0000 para el export fp32.

## Requisitos de hardware

- VRAM: no requiere GPU; el fichero ONNX int8 ocupa 135,78 MB y la inferencia puede ejecutarse en CPU.
- GPU recomendadas: cualquiera con soporte ONNX Runtime (A100, H100, RTX 4090, etc.) si se busca aceleración, aunque el modelo es pequeño y no las necesita.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU.
- Opciones de despliegue: ONNX Runtime, Text Embeddings Inference (TEI), endpoints compatibles; también puede convertirse a otros formatos si se requiere.
- Latencia y throughput: no disponibles en la información proporcionada. La cuantización int8 puede producir diferencias de salida según la arquitectura de CPU, por lo que conviene verificar en el dispositivo objetivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Formato |
|---|---|---|---|---|---|
| Sssale/noor-arabic-retrieval-v1-int8 | ~110M (BERT-base) | 512 | árabe | AraBERT | ONNX int8 |
| omarelshehy/Arabic-Retrieval-v1.0 | ~110M (BERT-base) | 512 | árabe | Apache-2.0 | safetensors |
| aubmindlab/bert-base-arabertv02 | ~110M (BERT-base) | 512 | árabe | AraBERT | safetensors |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión, no un modelo nuevo: cualquier limitación del modelo original (`omarelshehy/Arabic-Retrieval-v1.0`) se hereda íntegramente.
- La cuantización int8 introduce deriva: similitud coseno media de 0,967 y mínima de 0,918 frente a la referencia, con posibles variaciones según la arquitectura de CPU.
- Longitud máxima de 512 tokens; los textos más largos deben truncarse o dividirse en fragmentos.
- Solo árabe: no está pensado para otros idiomas.
- No se recomienda truncar el vector de 768 dimensiones, ya que el modelo no fue entrenado para ello y la calidad de recuperación baja según las pruebas del conversor.
- La evaluación del conversor eliminó las vocales árabes (tashkeel) de consultas y pasajes antes de codificar; conviene replicar ese preprocesamiento.
- Licencia AraBERT para esta conversión, más restrictiva que la Apache-2.0 del modelo original; revisar los términos antes de uso comercial.
- Riesgo de alucinación no aplica directamente (no genera texto), pero sí puede producir recuperaciones irrelevantes en dominios muy especializados.
- No se dispone de información sobre sesgos del modelo original en la documentación proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sssale/noor-arabic-retrieval-v1-int8
- Modelo original: https://huggingface.co/omarelshehy/Arabic-Retrieval-v1.0
- Modelo base AraBERT: https://huggingface.co/aubmindlab/bert-base-arabertv02
- Repositorio AraBERT: https://github.com/aub-mind/arabert
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0.txt

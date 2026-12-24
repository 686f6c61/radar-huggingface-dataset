# waynedare/mossy-ModernBERT-large

## Resumen

mossy-ModernBERT-large es un fork del modelo de codificador answerdotai/ModernBERT-large publicado por el usuario waynedare en Hugging Face. Se trata de una variante derivada del ModernBERT-large original, el codificador basado en arquitectura transformer con atención de longitud variable que sustituye a los BERT clásicos con mayor contexto y mejor eficiencia. El modelo se distribuye en formatos PyTorch, ONNX y safetensors, con un total de 395.881.664 parámetros en los metadatos del Hub y un tamaño de repositorio de 7,5 GB.

La relevancia de este fork reside en su base: ModernBERT-large es una alternativa moderna a los codificadores tradicionales para tareas de clasificación, recuperación y extracción de características, con soporte para secuencias mucho más largas que BERT. Sin embargo, el autor no ha documentado qué cambios concretos introduce respecto al modelo base ni la finalidad específica del fork, por lo que su uso en producción exige validación propia. La ficha recoge únicamente lo disponible en los metadatos y la model card proporcionados.

La información pública es muy escasa: no se publican resultados de benchmarks, idiomas soportados, detalles de entrenamiento diferencial ni demos. Cualquier evaluación debe partir de las especificaciones del modelo base declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer codificador (ModernBERT) |
| Parametros totales | 395.881.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; el modelo base ModernBERT-large soporta hasta 8192 tokens |
| Tipos de cuantizacion | variante cuantizada del modelo base declarada en los tags; formatos concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch, ONNX |

Notas adicionales de metadatos: pipeline no disponible, número de descargas 0, número de likes 0, modelo base answerdotai/ModernBERT-large con revisión fuente `45bb4654a4d5aaff24dd11d4781fa46d39bf8c13`, creado y actualizado el 2026-12-24.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del codificador answerdotai/ModernBERT-large. ModernBERT es un transformer de tipo encoder-only que incorpora atención con rotary positional embeddings (RoPE), alternancia entre atención local y global, y capas de embedding modernizadas para soportar secuencias largas con un coste computacional reducido frente a BERT. El inventario de parámetros del modelo base asciende a unos 395 millones, coherente con los 395.881.664 declarados en los metadatos del Hub.

No hay información en la model card sobre datos de entrenamiento, número de tokens, composición del dataset, técnicas de alineación (RLHF/DPO) ni sobre qué ajuste fino o modificación se ha aplicado en este fork. El tag de variante cuantizada del modelo base sugiere que el repositorio incluye pesos cuantizados, pero no se detalla el esquema (int8, int4, GPTQ, AWQ, etc.). El tamaño de 7,5 GB del repositorio indica que se almacenan múltiples formatos o precisiones del modelo.

## Capacidades

- Extracción de características y embeddings de texto, herencia directa del codificador ModernBERT-large.
- Clasificación de secuencias y etiquetado por token, si el fork conserva la cabeza o se acompaña de una cabeza estándar; no documentado.
- Procesamiento de secuencias largas, gracias a la arquitectura ModernBERT (hasta 8192 tokens en el modelo base).
- Compatibilidad con formatos ONNX y PyTorch, lo que facilita despliegue en entornos con runtime distinto de Hugging Face Transformers.
- Generación de texto, tool calling, agentes, razonamiento multi-paso, visión, audio y modo de pensamiento: no disponibles (no es un modelo generativo).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Clasificación de documentos largos: usar el modelo como codificador para tareas de moderación o categorización de textos de hasta 8192 tokens en el modelo base, aprovechando la atención global y local de ModernBERT.
- Recuperación de información (RAG): generar embeddings densos de fragmentos de documentación y consultas para un índice vectorial, con un coste de inferencia contenido frente a modelos generativos.
- Enrutado de peticiones: clasificar entradas del usuario en categorías para decidir a qué pipeline o modelo generativo derivarlas.
- Extracción de entidades y etiquetado de tokens: ajustar una cabeza de token classification sobre las representaciones congeladas del modelo para extracción de nombres, fechas o importes.
- Filtrado semántico en pipelines de datos: puntuar relevancia de pares consulta-documento para limpiar conjuntos de datos de entrenamiento.
- Despliegue en entornos con ONNX: integrar el modelo en un servidor de inferencia basado en ONNX Runtime cuando no se desea dependencia de PyTorch.
- Validación diferencial frente al modelo base: usar el fork junto a answerdotai/ModernBERT-large para medir si las modificaciones introducidas mejoran o degradan las puntuaciones en una tarea concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp32: unos 1,6 GB para los 395,9 M de parámetros, más memoria de activaciones según longitud de secuencia.
- VRAM estimada en fp16/bf16: unos 0,8 GB de pesos, más activaciones (que crecen con la longitud de contexto debido a la atención).
- VRAM estimada en cuantización int8: unos 0,4 GB de pesos.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (por ejemplo, RTX 3060, RTX 4060) es suficiente para inferencia con secuencias moderadas; en secuencias de 8192 tokens conviene una GPU con más VRAM por el coste de activaciones.
- GPU de datacenter: A100, H100 o L40S no son necesarias para inferencia puntual, pero ortientan un throughput alto en lotes grandes.
- Despliegue: Hugging Face Transformers (PyTorch), ONNX Runtime (por la presencia de ONNX), y potencialmente vLLM/TGI si se desea servir como codificador, aunque estas herramientas están más orientadas a modelos generativos; disponibilidad de soporte no documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| waynedare/mossy-ModernBERT-large | 395,9 M | no disponible en la ficha (modelo base: 8192) | Apache 2.0 | Hugging Face |
| answerdotai/ModernBERT-large | ~395 M | 8192 tokens | Apache 2.0 | Hugging Face |
| answerdotai/ModernBERT-base | ~149 M | 8192 tokens | Apache 2.0 | Hugging Face |
| google-bert/bert-large-uncased | ~340 M | 512 tokens | Apache 2.0 | Hugging Face |

La comparativa se limita a especificaciones básicas; no hay datos de rendimiento publicados para el fork que permitan contrastar su calidad frente a estas alternativas.

## Limitaciones y advertencias

- La model card no documenta cambios respecto al modelo base, por lo que no se conoce qué mejora o regresión introduce el fork.
- No se publican benchmarks, evaluación de sesgos ni análisis de alucinación; aunque un codificador no genera texto libre, sus embeddings y clasificadores pueden heredar sesgos del modelo base.
- No se documentan idiomas soportados; el modelo base ModernBERT está entrenado principalmente en inglés, por lo que el rendimiento en castellano u otros idiomas debe validarse.
- La variante cuantizada del modelo base está declarada en los tags, pero se desconoce el esquema y su impacto en precisión.
- El repositorio tiene 0 descargas y 0 likes: no hay validación comunitaria ni casos de uso contrastados.
- El tamaño del repositorio (7,5 GB) es grande para un modelo de 396 M de parámetros, lo que sugiere múltiples formatos duplicados; verificar qué ficheros son necesarios antes de descargar.
- Licencia Apache 2.0: permite uso comercial y modificación, con obligación de conservar avisos de licencia y atribución.
- Al ser un fork sin mantenimiento declarado, el autor podría archivarlo o modificarlo sin aviso; para producción conviene fijar una revisión concreta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/waynedare/mossy-ModernBERT-large
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Otros enlaces (paper, blog, repos, demos): no disponibles en la información proporcionada.

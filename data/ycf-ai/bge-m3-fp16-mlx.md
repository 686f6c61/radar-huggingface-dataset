# YCF-AI/bge-m3-fp16-MLX

## Resumen

bge-m3-fp16-MLX es una conversión del modelo de embeddings BAAI/bge-m3 al formato MLX, empaquetada en FP16 y publicada por YCF-AI. BGE-M3 es un encoder multilingüe desarrollado por el Beijing Academy of Artificial Intelligence (BAAI) dentro del ecosistema FlagEmbedding, diseñado para recuperación de información en primera etapa. Convierte consultas y pasajes en un espacio vectorial denso de 1024 dimensiones donde la similitud coseno se obtiene mediante producto escalar tras aplicar CLS pooling y normalización L2.

Esta variante concreta no reentrena el modelo: parte de los pesos originales en PyTorch, los deserializa de forma restringida, verifica el rango FP16 y convierte los 391 tensores a Safetensors en FP16. El paquete incluye únicamente el encoder denso; las cabezas sparse (lexical) y ColBERT del BGE-M3 original quedan excluidas, por lo que no ofrece recuperación híbrida ni multi-vector.

El interés de esta ficha radica en su orientación a Apple Silicon: la librería MLX permite ejecutar el modelo de forma nativa en chips M-series, con un peso de repositorio de 1,2 GB y 567.754.752 parámetros. Está pensado para integrarse en oMLX como servicio de embeddings compatible con el endpoint `/v1/embeddings`, con una ventana de contexto configurada de 8192 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (xlm-roberta), solo encoder denso |
| Parametros totales | 567.754.752 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configurado en oMLX, incluyendo tokens especiales) |
| Tipos de cuantizacion | FP16 (unico formato publicado); el autor menciona una version previa de 8 bits |
| Idiomas soportados | multilingue (heredado de BGE-M3); lista concreta no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16), libreria mlx |

## Arquitectura y entrenamiento

El modelo subyacente es BGE-M3, un encoder basado en la familia XLM-RoBERTa que produce representaciones densas de 1024 dimensiones. La arquitectura es un transformer encoder estándar; en esta conversión solo se conserva la rama densa, con CLS pooling y normalización L2 para que el producto escalar equivalga a la similitud coseno. No se requiere prefijo de consulta.

No hay reentrenamiento en esta versión. El autor documenta el proceso de conversión: deserialización restringida del `pytorch_model.bin` original, verificación del rango FP16 y conversión de los 391 tensores a Safetensors, actualizando el campo de precisión en `config.json` y manteniendo tokenizer y recursos de pooling. Se incluyen los hashes SHA-256 del fichero origen y del release para trazabilidad. No se dispone de información sobre el dataset de entrenamiento original de BGE-M3 en la documentación proporcionada.

## Capacidades

- Generación de embeddings densos de 1024 dimensiones para consultas y pasajes en un mismo espacio vectorial.
- Recuperación de información en primera etapa (dense retrieval) mediante similitud coseno vía producto escalar.
- Soporte multilingüe heredado del modelo base BGE-M3 (idiomas concretos no listados en la información disponible).
- Procesamiento de entradas largas hasta 8192 tokens según la configuración de oMLX.
- Integración como servicio de embeddings compatible con el endpoint `/v1/embeddings`.
- No incluye cabezas sparse ni ColBERT, por lo que no soporta recuperación léxica ni multi-vector.
- No soporta tool calling, agentes ni generación de texto: es un modelo de extracción de características.

## Casos de uso

- Búsqueda semántica en documentación técnica: indexar pasajes de hasta 8192 tokens y consultar con lenguaje natural; el modelo devuelve vectores normalizados listos para comparar por producto escalar.
- Recuperación aumentada (RAG) en aplicaciones locales sobre Apple Silicon: usar el encoder para construir el índice vectorial y para embeber las consultas, manteniendo todo el pipeline en el dispositivo.
- Deduplicación y clustering de textos multilingües: calcular embeddings de grandes lotes y agrupar por similitud coseno; la ventana de 8192 tokens permite procesar documentos completos sin truncar.
- Motor de búsqueda interna para bases de conocimiento corporativas: desplegar oMLX con `model_alias` BGE-M3 y consumir `/v1/embeddings` desde el backend de búsqueda.
- Filtrado de candidatos en pipelines de moderación o clasificación: precalcular embeddings de referencia y comparar entradas nuevas por similitud para descartar o priorizar casos.
- Prototipado de sistemas de recomendación basados en contenido: embeber descripciones de ítems y perfiles de usuario en el mismo espacio de 1024 dimensiones para recuperar ítems afines.
- Evaluación de calidad de recuperación en investigación: usar la alta fidelidad numérica documentada (coseno mínimo de 0,999924 frente a FP32 en textos de hasta 2048 tokens) para reproducir resultados de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye mediciones de rendimiento de inferencia, no de calidad de recuperación:

| Medicion | Condiciones | Resultado |
|---|---|---|
| Tiempo de proceso, 8 bits | M1 Ultra 64 GiB, oMLX 0.7.1, 315 entradas, ~73,8K tokens | 5,63–6,00 s |
| Tiempo de proceso, FP16 | M1 Ultra 64 GiB, oMLX 0.7.1, 315 entradas, ~73,8K tokens | 3,69–3,72 s |
| Fidelidad frente a FP32 | 365 textos de hasta 2048 tokens | coseno minimo 0,999924 |

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 1,2 GB en FP16; se recomienda reservar memoria adicional para lotes largos, según advierte el autor.
- Plataforma objetivo: Apple Silicon con la librería MLX; las mediciones publicadas se hicieron en un M1 Ultra de 64 GiB.
- GPU: no se documenta soporte para A100, H100 ni RTX 4090; el paquete está orientado a MLX, no a CUDA.
- Consumer GPU: no aplica en el formato actual; para GPUs NVIDIA habría que recurrir a la versión original de BAAI/bge-m3.
- Despliegue: oMLX 0.8.5 (según instrucciones de instalación) con Hugging Face CLI; el preset incluye `max_context_window` 8192, `ttl_seconds` 1800, `is_pinned` y `trust_remote_code` en false, y `embedding_batch_size` 16.
- Throughput estimado: aproximadamente 73,8K tokens en 3,69–3,72 s en M1 Ultra 64 GiB con oMLX 0.7.1, lo que equivale a unos 20K tokens/s en ese hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| YCF-AI/bge-m3-fp16-MLX | 567,8 M | 8192 | safetensors FP16, MLX | MIT | Solo encoder denso; sin cabezas sparse ni ColBERT |
| BAAI/bge-m3 (original) | no disponible en la informacion | no disponible en la informacion | PyTorch | MIT | Incluye recuperacion densa, sparse y multi-vector |
| Otros encoders de retrieval | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Solo contiene el encoder denso: no dispone de cabeza sparse ni ColBERT, por lo que no puede replicar la recuperación híbrida del BGE-M3 original.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- La lista concreta de idiomas soportados no está documentada en esta versión; se hereda del modelo base sin verificación específica.
- Riesgo de sesgos heredados del corpus de entrenamiento original de BGE-M3; no se documenta ninguna mitigación adicional.
- Advertencia del autor sobre memoria: los lotes largos requieren reservar memoria adicional aunque el modelo ocupe 1,2 GB.
- El índice vectorial debe reconstruirse si se cambia de espacio vectorial (por ejemplo, al pasar de la versión de 8 bits a FP16).
- La licencia MIT se hereda de la declaración de la model card de BAAI/bge-m3, que no incluye un fichero de licencia separado; el texto MIT incluido proviene de FlagEmbedding.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria.
- Fechas de creación y actualización del repositorio (2026-12-12) posteriores a las mediciones citadas (2026-10-21); conviene verificar la revisión concreta antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YCF-AI/bge-m3-fp16-MLX
- Modelo base: https://huggingface.co/BAAI/bge-m3/tree/5617a9f61b028005a4858fdac845db406aefb181
- Repositorio FlagEmbedding: https://github.com/FlagOpen/FlagEmbedding/blob/master/LICENSE
- Licencia MIT incluida en el paquete: LICENSE (dentro del repositorio del modelo)

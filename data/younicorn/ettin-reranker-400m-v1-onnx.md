# Younicorn/ettin-reranker-400m-v1-ONNX

## Resumen

Ettin-reranker-400m-v1-ONNX es la exportación a formato ONNX del modelo cross-encoder `cross-encoder/ettin-reranker-400m-v1`, un reranker de 400 millones de parámetros basado en la arquitectura ModernBERT. El repositorio, publicado por el usuario Younicorn, agrupa en un único lugar todas las precisiones cuantizadas del modelo (`fp16`, `fp8`, `int16`, `q8`, `q4f16`, `q4`, `mxfp4` y una variante propietaria `yd-q4sf16`), con los pesos externos en ficheros `*.onnx_data` junto a cada grafo.

El problema que resuelve es el de reordenar (reranking) una lista de pasajes candidatos según su relevancia para una consulta, una pieza clave en pipelines de recuperación aumentada (RAG) y búsqueda semántica. Su relevancia actual radica en que ofrece la misma calidad que el modelo original con tamaños que van desde 248 MB hasta 793 MB por variante, lo que permite desplegarlo tanto en servidores con GPU como en navegador (WebGPU/WASM) mediante cualquier runtime de ONNX Runtime.

El modelo está etiquetado como monolingüe en inglés (`en`) y su licencia es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (cross-encoder, encoder transformer) |
| Parámetros totales | ~400 M (según nombre del modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | fp16, fp8 (W8A8 E4M3), int16 (A16W8), q8 dinámico, q4f16, q4, mxfp4 (bloques de 32), yd-q4sf16 (4,5 bits de media) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es un cross-encoder basado en ModernBERT, una arquitectura de encoder transformer con mejoras sobre BERT clásico (atención alternativa, posición rotatoria, etc.). Al ser un cross-encoder, procesa conjuntamente la consulta y cada pasaje candidato y produce una puntuación de relevancia por par, en lugar de generar embeddings independientes como haría un bi-encoder. El repositorio exporta los grafos a ONNX y genera variantes cuantizadas mediante cuantización dinámica y esquemas de precisión reducida (FP8, MXFP4, int8/int16).

Los metadatos del modelo indican `loss: MSELoss` y `dataset_size: 143393475`, lo que sugiere un entrenamiento de reranking con objetivo de regresión sobre pares (consulta, pasaje) y etiquetas de relevancia. No se dispone de información detallada sobre la composición del dataset, número de tokens de entrenamiento ni si se empleó RLHF o DPO; esos datos no están disponibles en la información proporcionada.

## Capacidades

- Reranking de pasajes o documentos para una consulta dada (pipeline `text-ranking`).
- Puntuación de pares (query, passage) como cross-encoder, adecuada para reordenar resultados de un retriever inicial.
- Inferencia en múltiples precisiones (fp16, fp8, int8 dinámico, 4 bits, MXFP4) con fidelidad medida frente al grafo float32 de referencia.
- Ejecución en GPU (CUDA, TensorRT), CPU y navegador (WebGPU y WASM con onnxruntime-web 1.30+).
- Compatibilidad con text-embeddings-inference y endpoints compatibles, según las etiquetas del repositorio.
- Capacidades multilingües: limitadas al inglés, según la etiqueta de idioma.

## Casos de uso

- RAG en producción: reordenar los top-K candidatos devueltos por un retriever vectorial antes de pasarlos al generador, mejorando la precisión de la respuesta final al priorizar los pasajes más relevantes.
- Búsqueda empresarial: integrar el reranker sobre un motor de búsqueda léxico o vectorial para reordenar resultados antes de mostrarlos al usuario.
- Evaluación de sistemas de recuperación: usar las puntuaciones del cross-encoder para medir NDCG sobre conjuntos de evaluación (la model card reporta NDCG@10 en SQuAD-EN).
- Despliegue en navegador: las variantes WebGPU/WASM permiten ejecutar el reranker en el cliente, útil para búsqueda local sin enviar datos a un servidor.
- Servicio de alto rendimiento con TensorRT/CUDA: la variante `fp8` reduce memoria (674 MB) y mejora el throughput frente a `fp16` (13,3 queries/s frente a 8,0 en RTX 4070 Ti).
- Selección de contexto para asistentes de código o documentación: filtrar y ordenar fragmentos de documentación recuperados antes de construir el prompt final.
- Deduplicación y priorización de contenido: usar la puntuación de relevancia para descartar pasajes ruidosos en pipelines de ingesta o ETL.

## Benchmarks y rendimiento

La model card proporciona resultados de calidad y fidelidad por precisión (evaluación de reranking en SQuAD-EN, NDCG@10) y mediciones de velocidad y memoria en RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29.

| Precisión | Tamaño | NDCG@10 (SQuAD-EN) | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 793 MB | 97,50 % | 1,000 | 8,0 q/s (GPU) | 1.051 MB |
| fp8 | 397 MB | 97,32 % | 0,999 | 13,3 q/s | 674 MB |
| int16 | 554 MB | no disponible | 1,000 | no disponible | no disponible |
| q8 | 437 MB | 95,91 % | 1,000 | 0,075 q/s | 504 MB |
| yd-q4sf16 | 248 MB | 97,64 % | 0,995 | 7,7 q/s (GPU) | 525 MB |
| q4f16 | 249 MB | 97,05 % | 0,994 | 7,7 q/s (GPU) | 511 MB |
| q4 | 391 MB | 97,22 % | 0,995 | 0,054 q/s | 403 MB |
| mxfp4 | 287 MB | 97,31 % | 0,973 | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~400 MB y ~1,05 GB según precisión (memoria del proceso en carga ligera; un batch grande o el pool de memoria por defecto de ONNX Runtime consume más).
- GPU recomendadas por precisión: TensorRT/CUDA para `fp8` y `mxfp4` (este último pensado para GPU con cómputo FP4); CUDA o WebGPU para `fp16`, `q4f16` y `yd-q4sf16`; CPU para `q8`, `q4` e `int16`.
- Cabe en GPU consumer: sí. Medido en una RTX 4070 Ti (12 GB) con todas las precisiones de GPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), `onnxruntime-web` 1.30+ para WebGPU/WASM, TensorRT, text-embeddings-inference y endpoints compatibles.
- Latencia y throughput estimados: 8,0 queries/s (fp16, GPU), 7,7 q/s (q4f16 y yd-q4sf16, GPU), 13,3 q/s (fp8, TensorRT), 0,075 q/s (q8, CPU) y 0,054 q/s (q4, CPU). No se reportan datos de `int16` ni `mxfp4`.

## Comparativa con modelos similares

No se dispone de datos de comparación con otros rerankers en la información proporcionada.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Younicorn/ettin-reranker-400m-v1-ONNX | ~400 M | no disponible | Apache 2.0 | ONNX, múltiples precisiones |
| cross-encoder/ettin-reranker-400m-v1 | ~400 M | no disponible | Apache 2.0 | Modelo base (pesos PyTorch no detallados) |
| Otros rerankers | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está etiquetado como monolingüe en inglés (`en`); su rendimiento en otros idiomas, incluido el castellano, no está garantizado.
- La variante `mxfp4` no tiene kernel de cómputo FP4 en ONNX Runtime 1.29 en la máquina de pruebas; su calidad se midió decodificando a fp16, y no se reporta velocidad ni memoria. Está pensada para GPU con soporte FP4.
- Los grafos float32 de referencia no están publicados; la fidelidad se mide respecto a ellos, pero no son accesibles para el usuario.
- Las mediciones de memoria son del proceso en carga ligera; batches mayores o el pool por defecto de ONNX Runtime consumen más.
- En navegador, la variante prompt `onnxruntime-web` usa un proveedor WebGPU antiguo: las capas de 8 bits (`yd-q4sf16`) no cargan y algunos grafos `fp16` producen salidas incorrectas. Se requiere `onnxruntime-web/webgpu` 1.30 o superior.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse la atribución correspondiente y el modelo base hereda las condiciones de `cross-encoder/ettin-reranker-400m-v1`.
- Riesgo de alucinación: al ser un reranker y no un generador, no produce texto libre; el riesgo se limita a puntuaciones de relevancia potencialmente erróneas en dominios o idiomas fuera de su distribución de entrenamiento.
- No hay información disponible sobre sesgos de entrenamiento ni sobre el dataset utilizado (composición, dominio, sesgo de anotación).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/ettin-reranker-400m-v1-ONNX
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-400m-v1

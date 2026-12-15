# Younicorn/bge-reranker-v2-m3-ONNX

## Resumen

`Younicorn/bge-reranker-v2-m3-ONNX` es una colección de grafos ONNX del modelo de reranking `BAAI/bge-reranker-v2-m3`, publicado por el usuario Younicorn. El modelo base es un cross-encoder basado en arquitectura XLM-RoBERTa que puntúa pares consulta-documento para reordenar resultados de búsqueda. Este repositorio empaqueta múltiples precisiones (fp16, fp8, int8, mxfp4, q4f16 y q8) en un único lugar, con pesos externos (`*.onnx_data`) junto a cada grafo.

La relevancia de esta publicación radica en que permite ejecutar el reranker en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, WASM, TensorRT, NPU), sin depender de PyTorch. El autor publica métricas de fidelidad frente al grafo float32 de referencia y de rendimiento medidas en una RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29.

El repositorio ocupa 6,5 GB en total, pero cada precisión individual pesa entre 570 MB y 1.364 MB. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (cross-encoder para reranking) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int8 (W8A8 estatico), mxfp4 (4-bit float, bloques de 32), q4f16 (pesos 4-bit, computo fp16), q8 (int8 dinamico) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Libreria | onnx |
| Modelo base | BAAI/bge-reranker-v2-m3 |
| Tamano del repositorio | 6,5 GB |
| Descargas | 34 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo subyacente, `BAAI/bge-reranker-v2-m3`, es un cross-encoder basado en XLM-RoBERTa que recibe un par (consulta, documento) y produce una puntuación de relevancia. Este repositorio no entrena un modelo nuevo: exporta y cuantiza el modelo base a formato ONNX en seis precisiones distintas. Los grafos float32 de referencia se usaron para construir las variantes cuantizadas, pero no se publican.

El autor indica que las variantes que perdían calidad o no aportaban ganancia fueron eliminadas y no se listan. Cada precisión se caracteriza por su tamaño, las plataformas donde se ejecuta, la fidelidad de salida (similitud coseno frente al grafo float32 en entradas reales) y el rendimiento medido. La fidelidad se reporta mediante NDCG@10 en dos tareas de reranking: bitext-fr-en y squad-en.

## Capacidades

- Reranking de pares consulta-documento para búsqueda y recuperación de información.
- Puntuación de relevancia en pipelines de RAG (generación aumentada por recuperación).
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js.
- Despliegue en GPU (CUDA, TensorRT), CPU, NPU, WebGPU y WASM.
- Seis precisiones intercambiables en un mismo repositorio para ajustar calidad, memoria y velocidad.
- No se documentan capacidades de generación de texto, tool calling ni agentes: es un modelo de reranking, no un modelo generativo.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperación inicial con un modelo de embeddings, el cross-encoder puntúa y reordena los documentos candidatos para mejorar la precisión de los fragmentos que se pasan al LLM. La precisión `fp16` en GPU ofrece 16,4 queries/s con 1.311 MB de memoria.
- Búsqueda empresarial en producción: desplegado con ONNX Runtime sobre CPU o NPU usando `int8` o `q8`, con consumo de memoria de 316-325 MB, adecuado para entornos con recursos limitados aunque con menor throughput (0,14-0,18 queries/s).
- Aplicaciones web en el navegador: las precisiones `fp16`, `q4f16`, `int8` y `q8` se ejecutan en WebGPU o WASM, permitiendo reranking del lado del cliente con transformers.js sin backend dedicado.
- Servicios de alto rendimiento con TensorRT: la precisión `fp8` ofrece 21,7 queries/s (ganancia sobre `fp16` en TensorRT) con 570 MB de tamaño y 1.019 MB de memoria, para cargas con muchas consultas por segundo.
- Búsqueda multilingüe: el modelo base es XLM-RoBERTa y la evaluación incluye la tarea bitext-fr-en, lo que respalda su uso en reranking bilingüe francés-inglés; el resto de idiomas no está documentado en esta ficha.
- Evaluación de relevancia en conjuntos de datos: la métrica NDCG@10 reportada por precisión permite elegir la variante que mantiene calidad (fp16, int8, mxfp4, q4f16 y q8 alcanzan 100,00 % en bitext-fr-en) frente a la que ahorra memoria.

## Benchmarks y rendimiento

Métricas reportadas por el autor (NDCG@10 y velocidad medidas en RTX 4070 Ti 12 GB e Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Ejecuta en | Calidad (bitext-fr-en) | Calidad (squad-en) | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 1.136 MB | GPU, CPU, WebGPU, WASM | 100,00 % | 97,50 % | 16,4 queries/s (GPU) | 1.311 MB |
| fp8 | 570 MB | TensorRT, CUDA | 99,82 % | 97,58 % | 21,7 queries/s | 1.019 MB |
| int8 | 1.364 MB | NPU, TensorRT, CPU, WebNN, WASM | 100,00 % | 96,59 % | 0,14 queries/s | 325 MB |
| mxfp4 | 691 MB | TensorRT, CPU | 100,00 % | 97,12 % | no medido | no medido |
| q4f16 | 702 MB | GPU, CPU, WebGPU, WASM | 100,00 % | 97,15 % | 15,9 queries/s (GPU) | 891 MB |
| q8 | 570 MB | CPU, WASM | 100,00 % | 97,74 % | 0,18 queries/s | 316 MB |

Notas del autor: la velocidad y memoria de `fp8` son su ganancia sobre `fp16` en TensorRT aplicada a la fila de `fp16`. Los valores vacíos no se midieron en las condiciones propias de esa precisión. La memoria corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.

## Requisitos de hardware

- VRAM estimada: entre 316 MB (`q8`) y 1.311 MB (`fp16`) según precisión, en carga ligera.
- GPU recomendadas: RTX 4070 Ti (12 GB) fue el hardware de medida; cualquier GPU con CUDA suficiente para 1,3 GB de memoria puede ejecutar `fp16` y `q4f16`. `fp8` requiere TensorRT o CUDA.
- Cabe en GPU de consumo: sí, todas las precisiones caben en GPU de consumo; `int8` y `q8` están orientadas a CPU, NPU y WASM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), TensorRT, WebGPU, WASM, WebNN, transformers.js.
- Throughput estimado: 16,4 queries/s (`fp16` en GPU), 15,9 queries/s (`q4f16` en GPU), 21,7 queries/s (`fp8` en TensorRT); 0,14-0,18 queries/s en CPU para `int8` y `q8`.

## Comparativa con modelos similares

| Modelo | Arquitectura | Formato | Precisiones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/bge-reranker-v2-m3-ONNX | XLM-RoBERTa cross-encoder | ONNX | fp16, fp8, int8, mxfp4, q4f16, q8 | Apache 2.0 | Hugging Face (34 descargas) |
| BAAI/bge-reranker-v2-m3 | XLM-RoBERTa cross-encoder | PyTorch | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| Otras exportaciones ONNX de bge-reranker-v2-m3 | XLM-RoBERTa cross-encoder | ONNX | no disponible | Apache 2.0 | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de reranking, no generativo: no produce texto ni responde preguntas por sí mismo.
- Los grafos float32 de referencia no se publican; la fidelidad se mide frente a ellos pero no son reproducibles por el usuario.
- Los idiomas soportados no están documentados en esta ficha; solo se evalúa bitext-fr-en y squad-en.
- La longitud de contexto y el número de parámetros no están disponibles en la información proporcionada.
- Las métricas de velocidad y memoria se midieron en un hardware concreto (RTX 4070 Ti, i7-8700K, ONNX Runtime 1.29) y en carga ligera; no son extrapolables sin validación.
- `int8` y `q8` en CPU tienen throughput muy bajo (0,14-0,18 queries/s), no aptos para cargas de alta concurrencia.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `BAAI/bge-reranker-v2-m3`.
- Repositorio con 34 descargas y 0 likes: poca validación comunitaria; conviene auditar los grafos antes de usarlos en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/bge-reranker-v2-m3-ONNX
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3

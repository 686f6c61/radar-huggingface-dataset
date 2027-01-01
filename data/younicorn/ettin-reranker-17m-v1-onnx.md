# Younicorn/ettin-reranker-17m-v1-ONNX

## Resumen

Ettin-reranker-17m-v1-ONNX es la conversión a formato ONNX del cross-encoder cross-encoder/ettin-reranker-17m-v1, un modelo de reranking de 17 millones de parámetros basado en arquitectura ModernBERT. Lo publica el usuario Younicorn en Hugging Face y su propósito es ofrecer una versión lista para ejecutar en cualquier runtime compatible con ONNX (Python, C++, C#, transformers.js, onnxruntime-web) con múltiples precisiones empaquetadas en un único repositorio.

El modelo resuelve la tarea de reranking de texto: dada una consulta y un conjunto de pasajes candidatos, produce una puntuación de relevancia para cada par. Es una pieza habitual en pipelines de búsqueda y RAG para reordenar los resultados de un recuperador inicial antes de pasarlos a un generador. Su reducido tamaño (17 M de parámetros) y la disponibilidad de variantes cuantizadas en 4 y 8 bits lo hacen apto para despliegues en CPU, navegador y dispositivos con recursos limitados.

El repositorio, actualizado en diciembre de 2026, incluye los grafos `fp32`, `fp16`, `fp8`, `int16`, `int8`, `q4` y `mxfp4`, con métricas de fidelidad respecto al grafo de referencia en float32 y de velocidad y memoria medidas en una RTX 4070 Ti de 12 GB y un Intel i7-8700K.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (cross-encoder) |
| Parámetros totales | 17 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp32, fp16, fp8 (W8A8 E4M3), int16 (A16W8), int8 (W8A8 estático), q4 (4-bit weights, float32 compute), mxfp4 (MXFP4 weights, bloques de 32) |
| Idiomas soportados | inglés (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`*.onnx` + `*.onnx_data` externos) |

## Arquitectura y entrenamiento

El modelo base, cross-encoder/ettin-reranker-17m-v1, es un cross-encoder de 17 millones de parámetros construido sobre la arquitectura ModernBERT. Un cross-encoder procesa conjuntamente la consulta y cada pasaje candidato en la misma secuencia y devuelve una puntuación escalar de relevancia, a diferencia de los bi-encoders, que codifican consulta y pasaje por separado. El pipeline declarado es `text-ranking`.

En la información del repositorio se indica que el entrenamiento utilizó un tamaño de dataset de 143 393 475 y una función de pérdida MSE (`MSELoss`). No se detallan la composición del dataset, el número de tokens de entrenamiento ni si se aplicaron técnicas de ajuste adicionales como RLHF o DPO. La conversión a ONNX se ha realizado desde el modelo base y se publican todas las precisiones en un único repositorio, con el grafo float32 como referencia para medir la fidelidad de las demás variantes.

## Capacidades

- Reranking de pares (consulta, pasaje) para ordenar resultados de búsqueda o recuperación.
- Puntuación escalar de relevancia por pasaje, apta para pipelines de RAG y motores de búsqueda.
- Ejecución en múltiples backends ONNX Runtime: Python, C++, C#, transformers.js y onnxruntime-web.
- Ejecución en navegador mediante WebGPU (requiere onnxruntime-web 1.30 o superior importando `onnxruntime-web/webgpu`) y WASM.
- Variantes optimizadas para distintos hardware: GPU (fp16, fp8), CPU (q4, int8), NPU (int16, int8) y TensorRT (fp8, int8, mxfp4).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`) y con Text Embeddings Inference (`text-embeddings-inference`).
- No soporta generación de texto, tool calling, agentes ni visión: es un modelo exclusivamente de ranking.

## Casos de uso

- Reranking en pipelines RAG: se usa como segunda etapa después de un recuperador vectorial o BM25; dado que scorea cada par consulta-pasaje, se aplica solo a los top-k recuperados para reordenarlos por relevancia real antes de pasarlos al LLM.
- Búsqueda de documentación técnica en producción: el modelo puntúa pasajes candidatos en respuesta a consultas de un buscador corporativo; su tamaño de 17 M permite ejecutarlo en CPU con `q4` a 162 runs/s o con `int8` a 84,6 runs/s.
- Reranking en el navegador con WebGPU/WASM: la variante `fp16` (34 MB) o `fp32` (68 MB) puede cargarse en el cliente mediante onnxruntime-web 1.30+, útil para asistentes web que no envían la consulta al servidor.
- Deduplicación y priorización de resultados en SQuAD-like QA: el modelo reporta ndcg10 de 95,14 % en el split `squad-en` con `fp32`, lo que lo hace adecuado para pipelines de question answering extractivo donde hay que seleccionar el pasaje más probable.
- Despliegue en dispositivos edge con NPU: la variante `int16` (56 MB) está pensada para NPU, CPU y WebNN, permitiendo reranking local en hardware sin GPU dedicada.
- Servicio de ranking de baja latencia en GPU: con `fp8` se alcanzan 306,9 runs/s y 183 MB de memoria en la RTX 4070 Ti de pruebas, adecuado para motores de búsqueda con muchas consultas por segundo.

## Benchmarks y rendimiento

Los datos disponibles son los publicados en la model card del repositorio. Las mediciones de velocidad y memoria se realizaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel Core i7-8700K con ONNX Runtime 1.29. La fidelidad es la similitud coseno respecto al grafo float32 sobre entradas reales.

| Precisión | Tamaño | Plataforma | Calidad (squad-en, ndcg10) | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp32 | 68 MB | GPU, CPU, WebGPU, WASM | 95,14 % | referencia | 191,6 runs/s (GPU) | 267 MB |
| fp16 | 34 MB | GPU, CPU, WebGPU, WASM | 94,61 % | 1,000 | 203,8 runs/s (GPU) | 237 MB |
| fp8 | 17 MB | TensorRT, CUDA | 94,54 % | 0,999 | 306,9 runs/s | 183 MB |
| int16 | 56 MB | NPU, CPU, WebNN, WASM | 94,08 % | 1,000 | no disponible | no disponible |
| int8 | 17 MB | NPU, TensorRT, CPU, WebNN, WASM | no disponible | 0,951 | 84,6 runs/s (CPU) | 40 MB |
| q4 | 54 MB | CPU, WASM | 95,21 % | 0,991 | 162,0 runs/s | 63 MB |
| mxfp4 | 28 MB | TensorRT, CPU | 94,59 % | 0,988 | no disponible | no disponible |

Notas de la model card: la velocidad y la memoria de `fp8` se obtuvieron aplicando su ganancia sobre `fp16` medida en TensorRT a la fila de `fp16`. Para `mxfp4`, ONNX Runtime 1.29 no dispone de kernel que calcule floats de 4 bits en la máquina de pruebas, por lo que la calidad se midió decodificando los mismos pesos a float16 y no se reportan velocidad ni memoria. Las variantes que perdían calidad o no aportaban mejora fueron eliminadas.

## Requisitos de hardware

- VRAM estimada: 267 MB (fp32), 237 MB (fp16), 183 MB (fp8) y 63 MB (q4) en carga ligera según la model card; con lotes grandes o el pool de memoria por defecto de ONNX Runtime el consumo aumenta.
- GPU de pruebas: NVIDIA RTX 4070 Ti de 12 GB. Por el tamaño de los grafos, el modelo cabe holgadamente en cualquier GPU consumer (GTX 1660, RTX 3060, RTX 4090), aunque no se ha publicado medición específica en otras tarjetas.
- CPU: probado en Intel Core i7-8700K con `q4` (162 runs/s, 63 MB) e `int8` (84,6 runs/s, 40 MB).
- NPU y WebNN: la variante `int16` (56 MB) está orientada a NPU, CPU y WebNN; no se reportan cifras de velocidad.
- Navegador: WebGPU con onnxruntime-web 1.30+ importando `onnxruntime-web/webgpu`; la importación clásica de `onnxruntime-web` usa un proveedor WebGPU más antiguo donde algunos grafos `fp16` producen salidas incorrectas. WASM funciona con ambas importaciones.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, onnxruntime-web, TensorRT (para fp8, int8, mxfp4), Text Embeddings Inference y endpoints de Hugging Face.
- Throughput observado: 191,6 runs/s en fp32, 203,8 en fp16 y 306,9 en fp8 sobre GPU; 162 en q4 y 84,6 en int8 sobre CPU. Una "run" es una llamada de todos los componentes sobre entradas grabadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Younicorn/ettin-reranker-17m-v1-ONNX | 17 M | ONNX (7 precisiones) | inglés | apache-2.0 | Versión cuantizada y portable del modelo base |
| cross-encoder/ettin-reranker-17m-v1 | 17 M | no disponible en esta ficha | inglés | apache-2.0 | Modelo base original; sin datos de precisión ONNX |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos de otros rerankers comparables |

## Limitaciones y advertencias

- El modelo está entrenado y etiquetado solo para inglés (`en`); el rendimiento en castellano u otros idiomas no está garantizado.
- No se indican los sesgos del dataset de entrenamiento (143 393 475 ejemplos), por lo que los sesgos de género, raza o dominio son desconocidos.
- Como todo reranker neural, puede producir puntuaciones sobreestimadas en pasajes superficialmente similares a la consulta; se recomienda calibrar umbrales en el caso de uso concreto.
- `int8` muestra una fidelidad de 0,951 respecto a `fp32`, notablemente inferior al resto (0,988-1,000); su uso puede degradar el orden final en casos límite.
- `mxfp4` requiere GPUs que computen FP4; en ONNX Runtime 1.29 no hay kernel de 4-bit floats, por lo que su rendimiento real en producción no está verificado.
- En navegador, el uso de la importación clásica de `onnxruntime-web` puede dar salidas incorrectas con grafos `fp16`; es obligatorio usar `onnxruntime-web/webgpu` 1.30 o superior para WebGPU.
- El tamaño de contexto del modelo no está documentado en la información disponible; hay que consultarlo en la ficha del modelo base antes de usarlo con pasajes largos.
- Aunque la licencia es apache-2.0 y permite uso comercial, conviene revisar las condiciones del modelo base y del dataset original en la ficha de cross-encoder/ettin-reranker-17m-v1.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/ettin-reranker-17m-v1-ONNX
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-17m-v1
- ONNX Runtime: https://onnxruntime.ai
- onnxruntime-web (documentación de WebGPU): https://onnxruntime.ai/docs/tutorials/web/

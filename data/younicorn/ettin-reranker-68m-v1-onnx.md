# Younicorn/ettin-reranker-68m-v1-ONNX

## Resumen

Younicorn/ettin-reranker-68m-v1-ONNX es una publicacion de grafos ONNX del modelo cross-encoder/ettin-reranker-68m-v1, un reranker basado en arquitectura ModernBERT de 68 millones de parametros. Lo publica el usuario Younicorn y su proposito es ofrecer el modelo base en multiples precisiones cuantizadas dentro de un unico repositorio, de modo que cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlo directamente sin conversion adicional.

El modelo resuelve la tarea de reranking de pares consulta-documento: recibe una consulta y un pasaje y devuelve una puntuacion de relevancia, lo que permite reordenar los resultados de un recuperador inicial en pipelines de busqueda y RAG. La relevancia actual del repositorio radica en que agrupa ocho precisiones (fp16, fp8, int16, int8, mxfp4, q4, q4f16 y yd-q4sf16) con tamanos desde 43 MB hasta 147 MB, cubriendo despliegues en GPU, CPU, NPU, WebGPU y WASM.

El repositorio ocupa 1,0 GB y se distribuye bajo licencia Apache 2.0, heredada del modelo base. No se proporcionan datos sobre idiomas soportados ni sobre el pipeline de la libreria en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (cross-encoder) |
| Parametros totales | 68 millones (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8 estatico), mxfp4 (bloques de 32), q4, q4f16, yd-q4sf16 (Youni Dynamic, 4,5 bits de media) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es un cross-encoder basado en ModernBERT de 68 millones de parametros, disenado para puntuar la relevancia de un par consulta-pasaje. El repositorio no incluye informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden al modelo base cross-encoder/ettin-reranker-68m-v1 y no se detallan en la model card proporcionada.

La aportacion tecnica del repositorio es la exportacion a ONNX en ocho precisiones, con grafos organizados como `onnx/{component}_{precision}.onnx` y pesos externos adyacentes. Las variantes que perdian calidad o no aportaban ganancia fueron eliminadas. Los grafos en float32 son la referencia a partir de la cual se construyen las demas precisiones y no se publican. La precision `yd-q4sf16` (Youni Dynamic) usa 4,5 bits de media con computo en float16.

## Capacidades

- Reranking de pares consulta-documento mediante cross-encoder, devolviendo una puntuacion de relevancia por par.
- Ejecucion en multiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, NPU y TensorRT.
- Soporte de cuantizacion para despliegue en GPU (fp16, fp8, q4f16, yd-q4sf16), CPU (int8, q4, mxfp4) y aceleradores (int16, int8 en NPU/WebNN).
- No se documentan capacidades de generacion de texto, tool calling, agentes ni vision; el modelo es exclusivamente de puntuacion de relevancia.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Reranking en pipelines RAG: el modelo puntua los pasajes recuperados por un buscador vectorial o BM25 y los reordena antes de pasarlos al LLM generador, mejorando la precision del contexto inyectado.
- Busqueda empresarial sobre documentacion interna: integrado en un motor de busqueda, reordena los resultados iniciales con un coste de inferencia bajo gracias a sus 68 millones de parametros y a las variantes int8/q4 para CPU.
- Despliegue en navegador con transformers.js: las variantes fp16, q4f16 e int8 con soporte WASM/WebGPU permiten ejecutar el reranker en cliente sin servidor.
- Sistemas de recomendacion de contenido textual: puntuar la afinidad entre una consulta de usuario y candidatos (articulos, productos descritos en texto) para ordenar la lista final.
- Filtrado de resultados en motores de busqueda de bajo recurso: la variante yd-q4sf16 de 43 MB cabe en entornos con memoria muy limitada y mantiene una fidelidad de 96,94 % respecto al grafo float32.
- Evaluacion offline de recuperadores: usar el reranker como juez de relevancia para calcular metricas como nDCG@10 sobre conjuntos de validacion.
- Servicio de reranking en produccion con TensorRT: la variante fp8 ofrece 39,7 queries/s en una RTX 4070 Ti, adecuada para cargas de busqueda de alto trafico.

## Benchmarks y rendimiento

Los datos de calidad y rendimiento publicados en la model card corresponden a la metrica de reranking sobre SQuAD en ingles (nDCG@10, en porcentaje) y a la fidelidad coseno frente al grafo float32, medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29.

| Precision | Tamano | Calidad (nDCG@10, %) | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 137 MB | 96,80 | 24,2 queries/s (GPU) | 349 MB |
| fp8 | 69 MB | 96,89 | 39,7 queries/s | 256 MB |
| int16 | 147 MB | 96,33 | no medida | no medida |
| int8 | 147 MB | 96,47 | 0,25 queries/s | 170 MB |
| mxfp4 | 75 MB | 96,74 | no medida | no medida |
| q4 | 126 MB | 96,90 | 0,31 queries/s | 139 MB |
| q4f16 | 76 MB | 96,94 | 18,9 queries/s (GPU) | 279 MB |
| yd-q4sf16 | 43 MB | 96,94 | 24,6 queries/s (GPU) | 249 MB |

La velocidad y memoria de fp8 son su ganancia sobre fp16 en TensorRT aplicada a la fila de fp16. Las celdas vacias indican que no se midieron en las condiciones propias de esa precision.

## Requisitos de hardware

- VRAM estimada: entre 139 MB (q4) y 349 MB (fp16) en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: RTX 4070 Ti (12 GB) es la referencia medida; cualquier GPU con CUDA para fp16, fp8, q4f16 y yd-q4sf16; TensorRT para fp8, int8 y mxfp4.
- Cabe en GPU de consumo: si, con margen amplio en cualquier GPU moderna; las variantes q4f16 (76 MB) e yd-q4sf16 (43 MB) son las mas ligeras para GPU.
- CPU: las variantes int8 (0,25 queries/s), q4 (0,31 queries/s), int16 y mxfp4 estan orientadas a CPU; el rendimiento en CPU es bajo en comparacion con GPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, WebGPU, WASM, WebNN, NPU y TensorRT.
- Latencia y throughput: 24,2 queries/s en fp16, 39,7 queries/s en fp8, 18,9 queries/s en q4f16 y 24,6 queries/s en yd-q4sf16, medidos en RTX 4070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (nDCG@10, %) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/ettin-reranker-68m-v1-ONNX | 68 M | no disponible | 96,80-96,94 (segun precision) | Apache 2.0 | Hugging Face (ONNX) |
| cross-encoder/ettin-reranker-68m-v1 | 68 M | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros rerankers de ~68 M | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible es con el modelo base del que deriva, que no publica metricas en la informacion proporcionada. No se han identificado en la busqueda web modelos comparables adicionales.

## Limitaciones y advertencias

- El modelo es un reranker de proposito especifico: no genera texto ni responde preguntas, solo puntua pares consulta-pasaje.
- La calidad se ha medido unicamente en SQuAD en ingles; no hay datos sobre rendimiento en castellano ni en otros idiomas.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la fidelidad coseno reportada sin el modelo original.
- Las variantes orientadas a CPU (int8, q4) tienen un throughput muy bajo (0,25-0,31 queries/s), insuficiente para cargas de produccion de alto trafico sin GPU.
- El repositorio ocupa 1,0 GB en disco al contener todas las precisiones; en despliegue conviene descargar solo la variante necesaria.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones del mismo.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto del modelo base en la documentacion proporcionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/ettin-reranker-68m-v1-ONNX
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-68m-v1

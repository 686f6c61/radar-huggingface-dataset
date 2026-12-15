# Younicorn/ettin-reranker-17m-v1-ONNX

## Resumen

Younicorn/ettin-reranker-17m-v1-ONNX es una exportación a formato ONNX del cross-encoder `cross-encoder/ettin-reranker-17m-v1`, un modelo de reranking de 17 millones de parámetros basado en la arquitectura ModernBERT. Lo publica el usuario Younicorn y su propósito es ofrecer el modelo en múltiples precisiones cuantizadas dentro de un único repositorio, de modo que cualquier runtime de ONNX (Python, C++, C#, transformers.js, WebGPU, WASM, TensorRT o NPU) pueda cargarlo directamente sin conversiones adicionales.

El valor diferencial de esta ficha es la matriz de precisiones: incluye grafos en fp32, fp16, fp8, int16, int8, mxfp4 y q4, con métricas medidas de fidelidad frente al grafo fp32 de referencia, velocidad y memoria en una RTX 4070 Ti de 12 GB y un Intel i7-8700K. La calidad de reranking en SQuAD-en (nDCG@10) se mantiene entre el 94,08 % y el 95,21 % en todas las variantes, lo que permite elegir el compromiso entre tamaño, latencia y precisión según el entorno de despliegue.

Es relevante ahora porque los rerankers de 17M parámetros son ideales para etapas de reordenación en pipelines RAG y búsqueda híbrida, donde el coste por consulta debe ser mínimo y la latencia muy baja. La disponibilidad de variantes cuantizadas listas para CPU, WASM y TensorRT facilita desplegarlo tanto en servidores como en navegador o dispositivos con NPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (cross-encoder) |
| Parametros totales | 17M (según nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8 estático), mxfp4 (4-bit float, bloques de 32), q4 (4-bit weights, cómputo fp32) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es `cross-encoder/ettin-reranker-17m-v1`, un cross-encoder basado en ModernBERT de 17 millones de parámetros. Un cross-encoder procesa conjuntamente la consulta y el documento candidato y produce una puntuación de relevancia, lo que lo hace adecuado para la fase de reranking tras una recuperación inicial. Esta exportación no aporta información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO); esos datos corresponden a la model card original de `cross-encoder/ettin-reranker-17m-v1`, no disponible en la información proporcionada.

La innovación de esta publicación es la exportación multi-precisión a ONNX: cada grafo se publica como `onnx/{component}_{precision}.onnx` con sus pesos externos adyacentes, y se han eliminado las variantes que perdían calidad o no aportaban ganancia. Se incluye el grafo fp32 como referencia a partir del cual se construyen las demás precisiones. Las mediciones se realizaron con ONNX Runtime 1.29 en una NVIDIA RTX 4070 Ti (12 GB) con CUDA y en un Intel i7-8700K para las precisiones orientadas a CPU.

## Capacidades

- Reranking de pares consulta-documento mediante cross-encoder, con puntuación de relevancia.
- Ejecución en múltiples backends de ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, TensorRT y NPU.
- Selección de precisión según entorno: fp32/fp16 para GPU y CPU, fp8 para TensorRT/CUDA, int16/int8 para NPU, CPU, WebNN y WASM, mxfp4 para TensorRT y CPU, q4 para CPU y WASM.
- No es un modelo generativo: no soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (los idiomas del modelo base no se detallan en la información proporcionada).
- Sin capacidades de visión ni audio.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperación inicial con un retriever vectorial o BM25, el modelo reordena los candidatos según su relevancia a la consulta; su tamaño de 17M permite ejecutarlo en CPU con la variante int8 (56 MB, 67 MB de memoria) a bajo coste por consulta.
- Búsqueda en navegador con transformers.js o WASM: las variantes fp16 (34 MB) e int8 (56 MB) corren en WebGPU y WASM, lo que permite reranking en cliente sin servidor.
- Servicios de búsqueda de baja latencia en GPU: la variante fp8 alcanza 70,7 queries/s en TensorRT/CUDA con 183 MB de memoria, adecuada para APIs de búsqueda con alto QPS.
- Despliegue en dispositivos con NPU: las variantes int16 e int8 están orientadas a NPU y WebNN, útiles en portátiles y edge con aceleradores de inferencia.
- Filtrado de candidatos en sistemas de recomendación de contenido: el cross-encoder puntúa pares usuario-elemento o consulta-documento para ordenar resultados antes de mostrarlos.
- Evaluación offline de colecciones documentales: con 95,21 % de nDCG@10 en SQuAD-en (variante q4) y 95,14 % en fp32, sirve para medir relevancia en experimentos de recuperación sin requerir GPU dedicada.
- Integración en entornos C++/C#: al publicarse como grafos ONNX con pesos externos, se carga directamente en aplicaciones de escritorio o servicios .NET sin dependencias de Python.

## Benchmarks y rendimiento

Calidad de reranking medida en SQuAD-en (nDCG@10, %) y fidelidad (similitud coseno frente al grafo fp32), junto con velocidad y memoria en RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Calidad (nDCG@10, %) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 34 MB | GPU, CPU, WebGPU, WASM | 94,61 | 47,0 queries/s (GPU) | 237 MB |
| fp32 | 68 MB | GPU, CPU, WebGPU, WASM | 95,14 | 49,1 queries/s (GPU) | 267 MB |
| fp8 | 17 MB | TensorRT, CUDA | 94,54 | 70,7 queries/s | 183 MB |
| int16 | 56 MB | NPU, CPU, WebNN, WASM | 94,08 | no disponible | no disponible |
| int8 | 56 MB | NPU, TensorRT, CPU, WebNN, WASM | 94,24 | 1,9 queries/s | 67 MB |
| mxfp4 | 28 MB | TensorRT, CPU | 94,59 | no disponible | no disponible |
| q4 | 54 MB | CPU, WASM | 95,21 | 2,2 queries/s | 63 MB |

Notas de la model card: la velocidad y memoria de fp8 son su ganancia sobre fp16 en TensorRT aplicada a la fila de fp16; las celdas vacías indican que no se midió en las condiciones de esa precisión; la memoria corresponde a carga ligera, y lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.

## Requisitos de hardware

- VRAM estimada: entre 63 MB y 267 MB según precisión (q4: 63 MB; int8: 67 MB; fp8: 183 MB; fp16: 237 MB; fp32: 267 MB), en carga ligera.
- GPU recomendadas: cualquier GPU con soporte CUDA para fp16/fp32; TensorRT para fp8 y mxfp4. Las mediciones se hicieron en una RTX 4070 Ti (12 GB).
- Cabe holgadamente en cualquier GPU consumer, incluida una RTX 4090, RTX 4070 Ti o GPUs de gama baja, dado su tamaño inferior a 300 MB en memoria.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, WASM, WebNN, TensorRT y NPU.
- Latencia y throughput: 47,0 queries/s (fp16, GPU), 49,1 queries/s (fp32, GPU), 70,7 queries/s (fp8, TensorRT/CUDA), 1,9 queries/s (int8, CPU) y 2,2 queries/s (q4, CPU), medidos en RTX 4070 Ti e i7-8700K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (nDCG@10 SQuAD-en) | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/ettin-reranker-17m-v1-ONNX | 17M | no disponible | 94,08–95,21 % según precisión | apache-2.0 | ONNX (multi-precisión) |
| cross-encoder/ettin-reranker-17m-v1 | 17M | no disponible | no disponible en la información | apache-2.0 | safetensors/PyTorch (modelo base) |
| Otros rerankers de la familia Ettin | no disponible | no disponible | no disponible | apache-2.0 (según modelo base) | no disponible |

No se dispone de datos de benchmarks de modelos comparables alternativos en la información proporcionada; la única comparación directa es con su modelo base `cross-encoder/ettin-reranker-17m-v1`, del que esta publicación es una exportación ONNX multi-precisión.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para generación de texto, chat, tool calling ni razonamiento; su única función es puntuar pares consulta-documento.
- Los idiomas soportados no están documentados en la información disponible; no se garantiza rendimiento fuera del inglés, dado que la evaluación se hizo en SQuAD-en.
- La longitud de contexto no está documentada en la información proporcionada; conviene consultar la model card del modelo base antes de usarlo con documentos largos.
- Las métricas de velocidad y memoria se midieron en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- Las celdas de velocidad y memoria vacías en int16 y mxfp4 indican que no se midieron en sus propias condiciones; no deben inferirse valores.
- La licencia apache-2.0 permite uso comercial, pero se hereda del modelo base `cross-encoder/ettin-reranker-17m-v1`; conviene verificar los términos de ese modelo base.
- Riesgo de sesgo y alucinación: no hay información específica en la model card; al ser un cross-encoder, el riesgo se limita a puntuaciones de relevancia sesgadas según los datos de entrenamiento del modelo base.
- El repositorio tiene un tamaño de 0,4 GB y solo 45 descargas y 0 likes en el momento de la consulta; es una publicación reciente (creada el 12 de diciembre de 2026) sin validación comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/ettin-reranker-17m-v1-ONNX
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-17m-v1

# Younicorn/ettin-reranker-32m-v1-ONNX

## Resumen

Ettin-reranker-32m-v1-ONNX es la exportación a formato ONNX del modelo cross-encoder/ettin-reranker-32m-v1, un reranker (cross-encoder) de 32 millones de parámetros basado en la arquitectura ModernBERT. Lo publica el usuario Younicorn y su propósito es ofrecer el modelo en múltiples precisiones cuantizadas dentro de un único repositorio, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlo directamente, tanto en servidor como en navegador.

El modelo resuelve la tarea de reordenación (reranking) de documentos o pasajes candidatos dada una consulta, una etapa habitual en pipelines de búsqueda y RAG. Su relevancia radica en que agrupa en un solo repositorio variantes fp32, fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4, con métricas de calidad (nDCG@10 sobre SQuAD-en), velocidad y memoria medidas por el autor, lo que facilita elegir el compromiso adecuado entre precisión, latencia y huella de memoria.

Con 32 millones de parámetros, un contexto derivado de ModernBERT y licencia Apache 2.0, está pensado para despliegues donde el coste por consulta y la latencia importan, incluyendo entornos de navegador con WebGPU o WASM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (cross-encoder) |
| Parametros totales | 32 millones (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | fp32, fp16, fp8 (E4M3, W8A8), int16 (A16W8), int8 estático (W8A8), q8 dinámico, yd-q4sf16 (4,5 bits de media, cómputo fp16), mxfp4 (4 bits en bloques de 32) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es cross-encoder/ettin-reranker-32m-v1, un cross-encoder basado en ModernBERT de 32 millones de parámetros. La exportación ONNX mantiene la arquitectura del modelo original y publica un grafo por componente y precisión bajo la ruta `onnx/{component}_{precision}.onnx`, con los pesos externos en archivos `*.onnx_data` adyacentes.

La model card indica que el modelo base se entrenó con un conjunto de datos de 143.393.475 ejemplos y función de pérdida MSELoss, según las etiquetas del repositorio. No se detalla en la información disponible la composición del dataset, si hubo fases de RLHF/DPO ni innovaciones técnicas adicionales del entrenamiento. La model card del repositorio ONNX se centra en las precisiones publicadas y en sus métricas de fidelidad y rendimiento, no en el proceso de entrenamiento.

## Capacidades

- Reranking de pasajes o documentos para una consulta dada (pipeline `text-ranking`).
- Puntuación de pares consulta-documento mediante cross-encoder.
- Ejecución en múltiples precisiones con calidad medida frente al grafo fp32 de referencia (similitud coseno y nDCG@10).
- Ejecución en GPU (CUDA, TensorRT), CPU, NPU, WebNN, WebGPU y WASM según la precisión.
- Integración directa con ONNX Runtime en Python, C++, C# y transformers.js.
- Compatible con text-embeddings-inference y endpoints compatibles según las etiquetas del repositorio.
- Soporte en navegador con onnxruntime-web 1.30 o posterior (WebGPU y WASM).
- No se documentan capacidades de generación de texto, tool calling, agentes ni multimodalidad; es un modelo exclusivamente de ranking.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperación inicial (por ejemplo, búsqueda vectorial o BM25), el cross-encoder reordena los candidatos según su relevancia a la consulta, mejorando la precisión del contexto entregado al modelo generador. Su tamaño de 32 millones de parámetros permite ejecutarlo con baja latencia.
- Búsqueda en navegador: con la variante `yd-q4sf16` (20 MB) o `q8` (32 MB) y onnxruntime-web 1.30+, el reranker puede ejecutarse en WebGPU o WASM del cliente, evitando enviar consultas y documentos a un servidor.
- Búsqueda empresarial y motores internos: integración en un servicio de búsqueda documental donde se reordenen los resultados de una primera fase de recuperación; las variantes `int8` y `q8` reducen la memoria a 106 MB y 48 MB respectivamente.
- Despliegue en CPU sin GPU: las variantes `q8` (0,91 consultas/s en CPU) e `int8` (0,72 consultas/s en CPU) permiten servir el reranker en máquinas sin acelerador, con calidad nDCG@10 del 95,61 % y 95,73 % respectivamente.
- Inferencia de alto rendimiento en GPU: la variante `fp8` alcanza 73,5 consultas/s en TensorRT y `fp16` 44,9 consultas/s en GPU, adecuadas para servicios con muchas consultas por segundo.
- Evaluación y benchmarking de sistemas de recuperación: al publicarse el grafo fp32 de referencia junto a las variantes cuantizadas, se puede medir el impacto de cada cuantización en un pipeline concreto antes de fijar la precisión de producción.
- Despliegue en dispositivos con NPU: las variantes `int16` e `int8` están orientadas a NPU, CPU, WebNN y WASM, útiles en entornos de borde.

## Benchmarks y rendimiento

La model card publica métricas de calidad (reranking sobre SQuAD-en, nDCG@10 en %) y de velocidad y memoria, medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precisión | Tamaño | Ejecuta en | Calidad (nDCG@10, %) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 128 MB | GPU, CPU, WebGPU, WASM | 95,96 | 36,3 consultas/s (GPU) | 335 MB |
| fp16 | 64 MB | GPU, CPU, WebGPU, WASM | 95,96 | 44,9 consultas/s (GPU) | 267 MB |
| fp8 | 33 MB | TensorRT, CUDA | 96,22 | 73,5 consultas/s | 234 MB |
| int16 | 91 MB | NPU, CPU, WebNN, WASM | 95,80 | no disponible | no disponible |
| int8 | 91 MB | NPU, TensorRT, CPU, WebNN, WASM | 95,73 | 0,72 consultas/s (CPU) | 106 MB |
| q8 | 32 MB | CPU, WASM | 95,61 | 0,91 consultas/s | 48 MB |
| yd-q4sf16 | 20 MB | GPU, CPU, WebGPU, WASM | 95,78 | 43,6 consultas/s (GPU) | 225 MB |
| mxfp4 | 46 MB | TensorRT, CPU | 95,34 | no disponible | no disponible |

Notas de la model card: la velocidad y memoria de `fp8` son su ganancia sobre `fp16` en TensorRT aplicada a la fila de `fp16`; la calidad de `mxfp4` se midió decodificando los mismos pesos a float16, porque ONNX Runtime 1.29 no dispone de kernel para cómputo de 4 bits en la máquina de pruebas. No se publican resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: entre 48 MB y 335 MB según precisión (`q8` 48 MB, `int8` 106 MB, `yd-q4sf16` 225 MB, `fp8` 234 MB, `fp16` 267 MB, `fp32` 335 MB), medidos con carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.
- GPU recomendadas: el autor midió en una NVIDIA RTX 4070 Ti (12 GB); las variantes GPU (fp32, fp16, fp8, yd-q4sf16) caben con holgura en cualquier GPU consumer con CUDA. `fp8` requiere TensorRT o CUDA.
- ¿Cabe en GPU consumer? Sí; el modelo es de 32 millones de parámetros y todas las precisiones ocupan menos de 400 MB de memoria en carga ligera.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web 1.30+ (WebGPU y WASM), transformers.js, TensorRT, text-embeddings-inference y endpoints compatibles según las etiquetas del repositorio.
- Latencia y throughput: en la RTX 4070 Ti, 36,3 consultas/s en fp32, 44,9 en fp16, 73,5 en fp8 y 43,6 en yd-q4sf16; en CPU i7-8700K, 0,91 consultas/s en q8 y 0,72 en int8.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables (parámetros, contexto, rendimiento, licencia) para construir una comparativa fiable. El único punto de referencia documentado es el propio modelo base cross-encoder/ettin-reranker-32m-v1 (misma arquitectura y licencia Apache 2.0), del que esta exportación ONNX es una versión cuantizada.

## Limitaciones y advertencias

- Idioma: el modelo está etiquetado únicamente para inglés (`language: ["en"]`); el rendimiento en otros idiomas no está documentado.
- Sesgos: no se documentan sesgos conocidos en la información disponible, pero un modelo entrenado sobre datos en inglés puede heredar sesgos de esos datos.
- Alucinación: al ser un reranker y no un modelo generativo, no produce texto; el riesgo se limita a puntuaciones de relevancia erróneas.
- Licencia: Apache 2.0, permisiva para uso comercial, con las obligaciones habituales de atribución.
- Compatibilidad en navegador: con la importación antigua de onnxruntime-web, las capas de 8 bits (`yd-q4sf16`) no cargan y algunos grafos `fp16` dan salidas incorrectas; se requiere onnxruntime-web 1.30 o posterior para WebGPU.
- `mxfp4`: no hay kernel de cómputo de 4 bits en ONNX Runtime 1.29; la calidad se midió decodificando a float16 y no se ofrecen cifras de velocidad ni memoria. Está pensado para GPU con cómputo FP4.
- Memoria: las cifras de memoria corresponden a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- Variantes descartadas: el autor eliminó las precisiones que perdían calidad o no aportaban ganancia, por lo que la lista de precisiones es la disponible.
- Longitud de contexto: no se especifica en la información proporcionada; debe consultarse la model card del modelo base antes de usarlo con documentos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/ettin-reranker-32m-v1-ONNX
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-32m-v1

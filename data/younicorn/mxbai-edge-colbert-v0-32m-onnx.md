# Younicorn/mxbai-edge-colbert-v0-32m-ONNX

## Resumen

`Younicorn/mxbai-edge-colbert-v0-32m-ONNX` es un repositorio de grafos ONNX derivados de `mixedbread-ai/mxbai-edge-colbert-v0-32m`, un modelo de recuperación de información basado en ColBERT (multi-vector) y arquitectura ModernBERT, con 32 millones de parámetros. Lo publica el usuario Younicorn y su propósito es ofrecer el modelo base en múltiples precisiones (fp32, fp16, fp8, int16, q8, q4, yd-q4sf16 y mxfp4) dentro de un único repositorio, de modo que cualquier programa compatible con ONNX Runtime pueda cargar directamente la variante adecuada a su hardware.

El modelo resuelve el problema de la búsqueda semántica y el reranking en inglés con un coste computacional muy bajo: es un encoder ligero que produce representaciones multi-vector (estilo ColBERT) para calcular similitud entre consultas y documentos. Su relevancia actual radica en que permite ejecutar búsqueda neuronal de alta calidad en CPU, navegador (WebGPU/WASM) o GPU de gama media, con un tamaño por precisión que va desde 30 MB (q4) hasta 131 MB (fp32).

El repositorio ocupa 0,7 GB en total y está publicado bajo licencia Apache 2.0, heredada del modelo base. La model card documenta calidad (NDCG@10 en reranking SQuAD-en), velocidad y memoria para cada precisión, medidas en una RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) con cabeza ColBERT multi-vector |
| Parametros totales | 32 M (modelo base `mxbai-edge-colbert-v0-32m`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | fp32, fp16, fp8 (E4M3, W8A8), int16 (A16W8), q8 dinámico, q4, yd-q4sf16 (4,5 bits medios, cómputo fp16), mxfp4 (bloques de 32) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/{componente}_{precision}.onnx` con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es un encoder ModernBERT de 32 millones de parámetros con cabeza de tipo ColBERT, que genera embeddings multi-vector por token en lugar de un único vector por documento. Esta representación permite puntuar la relevancia consulta-documento mediante MaxSim, lo que mejora el reranking frente a modelos bi-encoder de un solo vector manteniendo un coste de inferencia reducido.

El repositorio no entrena un modelo nuevo: exporta el modelo original a grafos ONNX en distintas precisiones. La model card indica que las variantes que perdían calidad o no aportaban ganancia fueron eliminadas, y que el grafo fp32 se publica como referencia del que se derivan las demás precisiones. No se proporcionan en la información disponible datos sobre el conjunto de entrenamiento, número de tokens, ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Extracción de características y generación de embeddings multi-vector para similitud de frases y búsqueda semántica.
- Reranking de documentos mediante puntuación ColBERT (MaxSim sobre embeddings por token).
- Ejecución en múltiples backends: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU y WASM.
- Soporte de cuantización dinámica y de precisión mixta para despliegue en CPU, GPU, NPU y navegador.
- Compatible con PyLate y con Text Embeddings Inference (etiquetas `PyLate` y `text-embeddings-inference`).
- Capacidades multilingües: limitadas al inglés (`en`).
- No dispone de generación de texto, tool calling, agentes ni modo de razonamiento: es un modelo de embeddings, no un LLM.

## Casos de uso

- Búsqueda semántica en producción con presupuesto de CPU: usando la variante `q8` (33 MB, 46 MB de memoria) o `q4` (85 MB, 94 MB de memoria) se puede desplegar un índice de recuperación neuronal en servidores sin GPU, a costa de una velocidad de 0,54-0,58 consultas/s medida en el i7-8700K de referencia.
- Reranking de resultados de un buscador léxico (BM25): la variante `fp16` (66 MB) alcanza 95,66 % de NDCG@10 en SQuAD-en a 28,3 consultas/s en GPU, adecuada como segunda etapa de un pipeline de búsqueda.
- Búsqueda en el navegador sin servidor: los grafos `fp16`, `yd-q4sf16` y `fp32` funcionan con WebGPU y WASM (onnxruntime-web 1.30 o superior), permitiendo búsqueda semántica local en aplicaciones web.
- Reranking de alta velocidad en GPU: `fp8` en TensorRT/CUDA ofrece 43,7 consultas/s con 95,33 % de NDCG@10 y 234 MB de memoria, para escenarios de alto QPS.
- Despliegue en dispositivos con NPU o WebNN: la variante `int16` (A16W8, 91 MB) está pensada para NPU, CPU, WebNN y WASM.
- Sistemas de recuperación aumentada (RAG) ligeros: al ser un encoder de 32 M de parámetros, puede integrarse en pipelines de RAG en inglés donde el coste de embedding debe ser mínimo.
- Evaluación comparativa de cuantizaciones: el repositorio incluye todas las precisiones con métricas de fidelidad (coseno frente a fp32), útil para seleccionar el compromiso calidad/velocidad/memoria.

## Benchmarks y rendimiento

La model card proporciona métricas de calidad (reranking SQuAD-en, NDCG@10, %) y de rendimiento por precisión, medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precisión | Tamaño | Calidad (NDCG@10, %) | Velocidad | Memoria |
|---|---|---|---|---|
| fp32 | 131 MB | 95,17 | 17,5 consultas/s (GPU) | 335 MB |
| fp16 | 66 MB | 95,66 | 28,3 consultas/s (GPU) | 267 MB |
| fp8 | 33 MB | 95,33 | 43,7 consultas/s | 234 MB |
| int16 | 91 MB | 95,47 | no disponible | no disponible |
| q8 | 33 MB | 94,32 | 0,58 consultas/s (CPU) | 46 MB |
| yd-q4sf16 | 30 MB | 95,59 | 25,9 consultas/s (GPU) | 235 MB |
| q4 | 85 MB | 94,44 | 0,54 consultas/s (CPU) | 94 MB |
| mxfp4 | 46 MB | 95,15 | no disponible | no disponible |

Notas de la model card: la velocidad y memoria de `fp8` son su ganancia sobre `fp16` en TensorRT aplicada a la fila de `fp16`; la calidad de `mxfp4` se midió decodificando los pesos a fp16 porque ONNX Runtime 1.29 no tiene kernel para FP4 en la máquina de pruebas. La fidelidad se define como la similitud coseno de las salidas frente al grafo fp32. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 234 MB (`fp8`) y 335 MB (`fp32`) según la memoria de proceso medida en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime consume más.
- GPU recomendadas: cualquier GPU con CUDA para `fp16`/`fp8`/`yd-q4sf16`; TensorRT para `fp8` y `mxfp4`; la medición de referencia se hizo en una RTX 4070 Ti de 12 GB.
- Cabe en GPU de consumo: sí, con amplio margen; también en CPU y en navegador.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), onnxruntime-web (WebGPU y WASM, versión 1.30 o superior), TensorRT, WebNN y Text Embeddings Inference.
- Latencia y throughput: 17,5-43,7 consultas/s en GPU según precisión; 0,54-0,58 consultas/s en CPU para `q4`/`q8` sobre i7-8700K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/mxbai-edge-colbert-v0-32m-ONNX | 32 M | no disponible | ColBERT multi-vector, ONNX | Apache 2.0 | Hugging Face |
| mixedbread-ai/mxbai-edge-colbert-v0-32m | 32 M | no disponible | ColBERT multi-vector (modelo base) | Apache 2.0 | Hugging Face |
| Otros modelos ColBERT de 30-110 M | no disponible | no disponible | ColBERT multi-vector | no disponible | no disponible |

La comparativa con alternativas concretas no está disponible en la información proporcionada; el único comparable documentado es el modelo base del que se derivan estos grafos.

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no es apto para búsqueda multilingüe.
- Es un modelo de embeddings y reranking, no un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- La longitud de contexto no está documentada en la información disponible; conviene verificarla en la model card del modelo base antes de usarlo con documentos largos.
- Riesgo de alucinación no aplica en el sentido generativo, pero la puntuación de relevancia puede degradarse fuera del dominio de entrenamiento del modelo base.
- Las variantes `q4` y `q8` pierden aproximadamente 0,7-0,9 puntos de NDCG@10 frente a fp32 y su throughput en CPU es bajo (menos de 1 consulta/s en la máquina de referencia).
- `mxfp4` requiere GPUs con cómputo FP4; en ONNX Runtime 1.29 no hay kernel y no se reportan velocidad ni memoria.
- En navegador, la importación simple de `onnxruntime-web` usa el proveedor WebGPU antiguo: las capas de 8 bits (`yd-q4sf16`) no cargan y algunos grafos `fp16` dan salidas incorrectas; es necesario onnxruntime-web 1.30 o superior con `onnxruntime-web/webgpu`.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene revisar sus términos.
- El repositorio tiene pocas descargas (88) y 0 likes en el momento de la consulta; es una conversión de terceros, no oficial de mixedbread-ai.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/mxbai-edge-colbert-v0-32m-ONNX
- Modelo base: https://huggingface.co/mixedbread-ai/mxbai-edge-colbert-v0-32m

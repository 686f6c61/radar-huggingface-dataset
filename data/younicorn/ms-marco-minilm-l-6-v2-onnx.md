# Younicorn/ms-marco-MiniLM-L-6-v2-ONNX

## Resumen

`Younicorn/ms-marco-MiniLM-L-6-v2-ONNX` es una conversion a formato ONNX del cross-encoder `cross-encoder/ms-marco-MiniLM-L6-v2`, un modelo BERT de tipo MiniLM entrenado para reranking de pasajes en busqueda de informacion. El autor (Younicorn) publica en un unico repositorio los grafos ONNX en varias precisiones (fp32, fp16, fp8, mxfp4, q4f16 y q8), junto con sus pesos externos (`*.onnx_data`), de modo que cualquier programa con ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente sin depender de PyTorch.

El modelo resuelve la tarea de reordenar candidatos recuperados por un sistema de busqueda (por ejemplo, tras una etapa de retrieval con BM25 o un bi-encoder) puntuando pares consulta-documento. Su relevancia practica esta en que empaqueta todas las precisiones en un solo repositorio con mediciones de calidad, velocidad y memoria sobre hardware concreto, lo que facilita elegir el compromiso adecuado para despliegue en GPU, CPU o navegador.

El repositorio ocupa 0,3 GB, se distribuye bajo licencia Apache 2.0 (heredada del modelo base) y no incluye informacion sobre idiomas soportados ni pipeline declarado en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT MiniLM (transformer encoder, cross-encoder para reranking) |
| Parametros totales | no disponible (modelo base MiniLM-L-6-v2, tamano no indicado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, fp8 (E4M3, W8A8), mxfp4 (4-bit float, bloques de 32), q4f16 (pesos 4-bit, computo fp16), q8 (int8 dinamico) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en la arquitectura MiniLM-L-6-v2 de BERT, con 6 capas y dimension oculta reducida, disenado para recibir un par (consulta, pasaje) y producir una puntuacion de relevancia. Al ser un cross-encoder, la atencion se aplica conjuntamente sobre consulta y documento, lo que lo hace mas preciso que un bi-encoder para reranking, a costa de no poder precomputar embeddings de documentos.

La informacion proporcionada no detalla el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO u otras tecnicas). El trabajo especifico de este repositorio es la exportacion a ONNX en multiples precisiones, con la grafica fp32 como referencia y el resto derivadas de ella. Las variantes que perdian calidad o no aportaban mejora fueron descartadas y no se listan. Las mediciones se realizaron con ONNX Runtime 1.29 sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K.

## Capacidades

- Reranking de pasajes para busqueda de informacion: puntua pares consulta-documento y permite reordenar resultados de una etapa previa de retrieval.
- Ejecucion en multiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y WASM.
- Despliegue en GPU, CPU y navegador segun la precision elegida.
- Seleccion de precision con calidad medida: todas las variantes mantienen un ndcg10 en reranking squad-en entre 95,22 % y 95,77 %.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento, coherente con su naturaleza de cross-encoder de reranking.

## Casos de uso

- Reranking en pipelines RAG: tras recuperar los N candidatos con un bi-encoder o BM25, el modelo puntua cada par consulta-pasaje y reordena los resultados antes de pasarlos al LLM generador. Su calidad de reranking (ndcg10 ~95,7 % en squad-en) lo hace adecuado para esta segunda etapa.
- Busqueda empresarial en CPU: con la variante `q8` (23 MB, 37 MB de memoria, 1,6 queries/s en CPU) se puede desplegar reranking en servidores sin GPU o en entornos con recursos limitados.
- Reranking en navegador con transformers.js: las variantes `fp16`, `fp32` y `q4f16` corren en WebGPU/WASM, permitiendo busqueda local en aplicaciones web sin backend.
- Servicio de reranking de baja latencia en GPU: con `fp16` o `fp8` se alcanzan 49-57 queries/s en una RTX 4070 Ti, adecuado para APIs de busqueda con trafico moderado.
- Despliegue en TensorRT: las variantes `fp8` y `mxfp4` estan pensadas para TensorRT, utiles cuando se integra el reranker en un pipeline de inferencia ya basado en TensorRT.
- Evaluacion offline de sistemas de recuperacion: el grafo `fp32` actua como referencia de fidelidad para comparar el impacto de cuantizar el reranker en un sistema completo.
- Integracion en aplicaciones C++ o C#: al ser ONNX con pesos externos, se carga directamente desde aplicaciones nativas sin dependencia de Python.

## Benchmarks y rendimiento

Datos de la model card, medidos con ONNX Runtime 1.29 sobre RTX 4070 Ti (12 GB) e Intel i7-8700K. La calidad es ndcg10 en reranking squad-en (%); la fidelidad es la similitud coseno de las salidas frente al grafo fp32.

| Precision | Tamano | Ejecuta en | Calidad (ndcg10, %) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 46 MB | GPU, CPU, WebGPU, WASM | 95,69 | 49,1 queries/s (GPU) | 253 MB |
| fp32 | 91 MB | GPU, CPU, WebGPU, WASM | 95,69 | 49,3 queries/s (GPU) | 257 MB |
| fp8 | 23 MB | TensorRT, CUDA | 95,77 | 57,2 queries/s | 225 MB |
| mxfp4 | 30 MB | TensorRT, CPU | 95,64 | no disponible | no disponible |
| q4f16 | 30 MB | GPU, CPU, WebGPU, WASM | 95,22 | 48,9 queries/s (GPU) | 181 MB |
| q8 | 23 MB | CPU, WASM | 95,77 | 1,6 queries/s | 37 MB |

Notas de la model card: la velocidad y memoria de `fp8` corresponden a su ganancia sobre `fp16` en TensorRT aplicada a la fila `fp16`; una celda vacia indica que no se midio en las condiciones de esa precision; la memoria es la del proceso en carga ligera y aumenta con lotes mayores o con el pool de memoria por defecto de ONNX Runtime.

## Requisitos de hardware

- VRAM estimada: entre 181 MB (`q4f16`) y 257 MB (`fp32`) de memoria de proceso en carga ligera segun la model card; el consumo real crece con el tamano de lote y el pool de memoria de ONNX Runtime.
- GPU recomendadas: las mediciones se hicieron en una RTX 4070 Ti (12 GB); `fp8` y `mxfp4` requieren TensorRT/CUDA (mxfp4 tambien CPU).
- Cabe en GPU consumer: si, con margen amplio en cualquier GPU con CUDA y al menos ~300 MB de VRAM libre; las variantes `fp16`, `fp32` y `q4f16` tambien corren en WebGPU/WASM.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; TensorRT para `fp8` y `mxfp4`; CPU/WASM para `q8` y `mxfp4`.
- Latencia y throughput: 48,9-57,2 queries/s en GPU segun precision; 1,6 queries/s en CPU con `q8` (i7-8700K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (ndcg10 squad-en) | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/ms-marco-MiniLM-L-6-v2-ONNX | no disponible | no disponible | 95,22-95,77 % segun precision | Apache 2.0 | ONNX (multiples precisiones) |
| cross-encoder/ms-marco-MiniLM-L6-v2 | no disponible | no disponible | no disponible en esta ficha | Apache 2.0 | PyTorch/safetensors (formato no confirmado en la informacion) |
| Otras variantes ONNX del mismo base | no disponible | no disponible | no disponible | Apache 2.0 | ONNX |

La informacion proporcionada no incluye datos de benchmarks de modelos alternativos, por lo que la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Es un cross-encoder de reranking, no un modelo generativo: no produce texto ni responde preguntas directamente.
- La calidad reportada (ndcg10 squad-en) corresponde a un conjunto en ingles; no hay datos sobre rendimiento en castellano ni en otros idiomas.
- Las variantes cuantizadas (`q4f16`, `mxfp4`) muestran ligeras perdidas de calidad frente a `fp32` (95,22 % y 95,64 % frente a 95,69 %).
- La variante `q8` en CPU es lenta (1,6 queries/s), lo que puede ser insuficiente para servicios con trafico alto.
- La memoria indicada es en carga ligera; con lotes grandes o pools de memoria por defecto de ONNX Runtime el consumo aumenta.
- No se documentan sesgos conocidos del modelo base en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- El repositorio tiene muy pocas descargas (42) y ningun like, lo que sugiere que es una publicacion reciente y poco validada por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/ms-marco-MiniLM-L-6-v2-ONNX
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-6-v2

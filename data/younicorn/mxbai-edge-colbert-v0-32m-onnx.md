# Younicorn/mxbai-edge-colbert-v0-32m-ONNX

## Resumen

`Younicorn/mxbai-edge-colbert-v0-32m-ONNX` es una conversión a ONNX del modelo de recuperación y reranking `mixedbread-ai/mxbai-edge-colbert-v0-32m`, publicado por el usuario Younicorn. El modelo original es un ColBERT de tipo late-interaction basado en la arquitectura ModernBERT, con 32 millones de parámetros, diseñado para búsqueda semántica y reranking de documentos mediante representaciones multi-vector por token en lugar de un único embedding por pasaje.

La relevancia de esta conversión radica en que empaqueta el modelo en múltiples precisiones ONNX (fp32, fp16, fp8, int16, mxfp4, q4, q8 y una cuantización propietaria `yd-q4sf16`) dentro de un único repositorio de 0,7 GB, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, WASM) puede cargar los grafos directamente sin depender de PyTorch. Se incluyen métricas de fidelidad (similitud coseno frente al grafo fp32) y de calidad (nDCG@10 en reranking sobre SQuAD en inglés) para cada precisión.

El modelo está pensado para despliegues en el borde (edge) y entornos con recursos limitados, donde el tamaño reducido (entre 30 MB y 131 MB por variante) y el soporte de CPU, GPU y WebGPU permiten ejecutar reranking de baja latencia sin infraestructura de servidor dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (ColBERT, late interaction multi-vector) |
| Parametros totales | 32 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | fp32, fp16, fp8 (E4M3, W8A8), int16 (A16W8), mxfp4 (bloques de 32), q4 (pesos 4-bit, computo fp32), q8 (int8 dinamico), yd-q4sf16 (Youni Dynamic, 4,5 bits de media, computo fp16) |
| Idiomas soportados | no disponible (la evaluacion de calidad se realizo sobre SQuAD en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `mixedbread-ai/mxbai-edge-colbert-v0-32m` emplea la arquitectura ModernBERT, una variante moderna del transformer encoder que incorpora rotatory position embeddings (RoPE), atención con ventana deslizante alternada y capas de normalización actualizadas. Sobre esa columna vertebral, el modelo implementa el esquema ColBERT de interacción tardía: en lugar de producir un único vector por documento, genera un embedding por cada token y calcula la relevancia mediante MaxSim entre los vectores de la consulta y los del pasaje. Este diseño permite un reranking más fino que los modelos bi-encoder clásicos a costa de un mayor coste de almacenamiento de índices.

La conversión a ONNX no ha implicado reentrenamiento: los grafos se derivan del modelo original y se publican en ocho precisiones distintas, midiendo la fidelidad de cada una como similitud coseno frente al grafo fp32 de referencia. El autor indica que las variantes que perdían calidad o no aportaban ganancia fueron descartadas. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si se aplicaron técnicas de RLHF o DPO en el modelo original.

## Capacidades

- Recuperación semántica y reranking de documentos mediante representaciones multi-vector por token (late interaction).
- Generación de embeddings por token compatibles con el esquema ColBERT para indexación y búsqueda.
- Ejecución en múltiples backends de ONNX Runtime: CPU, GPU con CUDA, TensorRT (para fp8 y mxfp4), WebGPU, WASM y WebNN.
- Soporte de cuantización agresiva (hasta 30 MB en `yd-q4sf16` y 33 MB en `fp8`/`q8`) con pérdida de calidad medida y acotada.
- No es un modelo generativo: no produce texto, no soporta tool calling, ni agentes, ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles en la información proporcionada; la única evaluación publicada es en inglés.

## Casos de uso

- Reranking en pipelines de búsqueda web o empresarial: el modelo puede reordenar los resultados de un primer recuperador (BM25 o bi-encoder) usando MaxSim sobre representaciones por token, con la ventaja de que la variante `fp16` (66 MB) cabe en cualquier GPU consumer y ofrece 28,3 queries/s en una RTX 4070 Ti.
- Búsqueda semántica en el navegador: las variantes `fp16`, `fp32`, `q4` y `q8` se ejecutan en WebGPU y WASM, lo que permite integrar reranking directamente en aplicaciones web sin backend, usando transformers.js u ONNX Runtime Web.
- Despliegue en dispositivos de borde o sin GPU: las variantes `q4` (85 MB, 94 MB de memoria) y `q8` (33 MB, 46 MB de memoria) están pensadas para CPU y WASM, adecuadas para entornos con menos de 100 MB de RAM disponible.
- Reranking de alta velocidad en servidor con TensorRT: la variante `fp8` (33 MB, 43,7 queries/s) y `mxfp4` (46 MB) aprovechan TensorRT para maximizar el throughput en GPUs NVIDIA, con una calidad de 95,33 % nDCG@10 frente al 95,66 % de `fp16`.
- Sistemas de preguntas y respuestas sobre corpus documentales: el modelo base está evaluado en reranking sobre SQuAD en inglés, por lo que encaja en pipelines de QA extractivo donde se necesita reordenar pasajes candidatos antes de pasar a un modelo generador.
- Clasificación y filtrado de documentos por relevancia en flujos de ingesta: al ser un modelo de 32 M de parámetros con variantes de 30-131 MB, puede ejecutarse en paralelo en pipelines de ETL para puntuar y priorizar documentos sin coste elevado de infraestructura.
- Prototipado rápido de motores de búsqueda: la disponibilidad de todas las precisiones en un mismo repositorio permite comparar latencia, memoria y calidad sin cambiar de modelo ni de código de carga.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de calidad (nDCG@10 en reranking sobre SQuAD en inglés) y de rendimiento medidas por el autor en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Calidad (nDCG@10, %) | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 66 MB | 95,66 | 28,3 queries/s (GPU) | 267 MB |
| fp32 | 131 MB | 95,17 | 17,5 queries/s (GPU) | 335 MB |
| fp8 | 33 MB | 95,33 | 43,7 queries/s | 234 MB |
| int16 | 91 MB | 95,47 | no disponible | no disponible |
| mxfp4 | 46 MB | 95,15 | no disponible | no disponible |
| q4 | 85 MB | 94,44 | 0,54 queries/s | 94 MB |
| q8 | 33 MB | 94,32 | 0,58 queries/s | 46 MB |
| yd-q4sf16 | 30 MB | 95,59 | 25,9 queries/s (GPU) | 235 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es generativo y no se evalúa en esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 46 MB y 335 MB según la precisión y el pool de memoria de ONNX Runtime (los valores de memoria de la tabla son el consumo del proceso en carga ligera; lotes mayores o el pool por defecto incrementan el uso).
- GPU recomendadas: el autor midió en una NVIDIA RTX 4070 Ti (12 GB); por el tamaño reducido, cualquier GPU con soporte CUDA debería ser suficiente. Las variantes `fp8` y `mxfp4` requieren TensorRT o CUDA.
- Cabe en GPU consumer: sí, con amplio margen; incluso las variantes más grandes (fp32, 131 MB) caben en GPUs con 2 GB o menos.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, ONNX Runtime Web (WebGPU, WASM), WebNN para NPU, TensorRT para `fp8` y `mxfp4`.
- Latencia y throughput estimados: 28,3 queries/s en `fp16` sobre RTX 4070 Ti; 43,7 queries/s en `fp8`; 25,9 queries/s en `yd-q4sf16`; 0,54-0,58 queries/s en `q4`/`q8` sobre CPU (i7-8700K). No se proporcionan latencias en milisegundos ni datos de throughput para `int16` ni `mxfp4`.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento de modelos comparables (otros ColBERT, bi-encoders o rerankers de tamaño similar) que permitan una comparativa cuantitativa. La única referencia disponible es el propio modelo base `mixedbread-ai/mxbai-edge-colbert-v0-32m`, del que esta conversión deriva y del que se conserva la licencia Apache 2.0.

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/mxbai-edge-colbert-v0-32m-ONNX | 32 M (base) | no disponible | Apache 2.0 | ONNX (8 precisiones) | Hugging Face |
| mixedbread-ai/mxbai-edge-colbert-v0-32m | 32 M | no disponible | Apache 2.0 | PyTorch (safetensors) | Hugging Face |

## Limitaciones y advertencias

- El modelo no es generativo: no produce texto, no admite instrucciones en lenguaje natural ni tool calling; solo sirve para recuperación y reranking.
- La evaluación de calidad publicada se limita a reranking sobre SQuAD en inglés; no hay datos sobre otros idiomas ni dominios.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe el riesgo de recuperar pasajes irrelevantes si el corpus o la consulta quedan fuera de la distribución de entrenamiento.
- La cuantización introduce pérdida de calidad medible: `q8` y `q4` bajan a 94,32 % y 94,44 % de nDCG@10 frente al 95,66 % de `fp16`; `yd-q4sf16` mantiene 95,59 % con 30 MB.
- Las variantes `fp8` y `mxfp4` dependen de TensorRT o CUDA, por lo que no son portables a CPU, WASM o WebGPU.
- Los valores de memoria y velocidad corresponden a una carga ligera en hardware concreto (RTX 4070 Ti, i7-8700K); lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original antes de desplegarlo en producción.
- El repositorio tiene un número muy bajo de descargas (35) y ningún "like", lo que sugiere que la conversión no ha sido ampliamente validada por la comunidad.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/mxbai-edge-colbert-v0-32m-ONNX
- Modelo base: https://huggingface.co/mixedbread-ai/mxbai-edge-colbert-v0-32m
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.

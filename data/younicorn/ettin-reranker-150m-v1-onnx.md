# Younicorn/ettin-reranker-150m-v1-ONNX

## Resumen

Ettin-reranker-150m-v1-ONNX es la conversión a formato ONNX del cross-encoder `cross-encoder/ettin-reranker-150m-v1`, un modelo de reranking de 150 millones de parámetros basado en la arquitectura ModernBERT. Lo publica el usuario Younicorn en Hugging Face y su propósito es ofrecer el mismo modelo de reranking en múltiples precisiones numéricas dentro de un único repositorio, de forma que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlo directamente sin depender de PyTorch.

El modelo resuelve la segunda fase de un pipeline de recuperación de información: dado un conjunto de documentos candidatos recuperados por un buscador (por ejemplo, BM25 o un retriever denso), el cross-encoder puntúa cada par consulta-documento y permite reordenarlos por relevancia. Al ser un cross-encoder, procesa consulta y documento conjuntamente, lo que típicamente mejora la precisión frente a bi-encoders a costa de mayor coste computacional por par.

La relevancia de esta versión concreta está en el despliegue: incluye nueve precisiones distintas (fp16, fp8, int16, mxfp4, q4, q4f16, q8 y dos variantes propietarias "Youni Dynamic") con tamaños que van de 94 MB a 300 MB, lo que permite ejecutar el reranker en GPU, CPU, WebGPU, NPU o TensorRT según el hardware disponible. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (cross-encoder para reranking) |
| Parámetros totales | 150 millones (según nombre del modelo base) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16, fp8 (E4M3 W8A8), int16 (A16W8), mxfp4, q4, q4f16, q8 (int8 dinámico), yd-q4sf16, yd-q4xf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafo + pesos externos en ficheros `.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es `cross-encoder/ettin-reranker-150m-v1`, un cross-encoder de 150 millones de parámetros construido sobre ModernBERT, la arquitectura transformer actualizada de BERT que incorpora rotary positional embeddings, atención con Flash Attention y alternancia de capas locales y globales. La función del modelo es recibir un par (consulta, documento) y producir una puntuación de relevancia. No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, el número de tokens utilizados ni si hubo fases de ajuste con RLHF o DPO.

Esta publicación concreta no reentrena el modelo: convierte los pesos del modelo base a grafos ONNX en distintas precisiones. Según la model card, los grafos float32 son la referencia a partir de la cual se construyen los demás y no se publican. Las variantes que perdían calidad fueron eliminadas y no se listan. Las dos variantes "Youni Dynamic" (yd-q4sf16 con 4,5 bits de media y yd-q4xf16 con 5,3 bits de media) son esquemas de cuantización propios del autor de la conversión, con cómputo en float16.

## Capacidades

- Reranking de pares consulta-documento: puntuación de relevancia para reordenar resultados de búsqueda.
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C#, transformers.js y otros entornos compatibles.
- Despliegue en GPU (CUDA), WebGPU, CPU, wasm, NPU (int16) y TensorRT (fp8, mxfp4).
- Nueve precisiones disponibles en un mismo repositorio, con pesos externos adjuntos.
- No se documentan capacidades de generación de texto, tool calling, agentes ni multimodalidad; es un modelo discriminativo de puntuación, no generativo.

## Casos de uso

- Reranking en motores de búsqueda: tras una primera fase de recuperación (BM25 o embeddings), el modelo reordena los candidatos por relevancia usando la variante q8 o q4 en CPU, adecuada para servicios con muchos pares por segundo.
- Búsqueda semántica en aplicaciones web: la variante q4f16 o fp16 puede cargarse en el navegador mediante WebGPU y transformers.js, permitiendo reranking en el cliente sin enviar consultas al servidor.
- Sistemas RAG (generación aumentada por recuperación): el reranker filtra y ordena los fragmentos recuperados antes de pasarlos al modelo generativo, mejorando la calidad del contexto; la variante fp16 con 962 MB de VRAM es viable en GPUs de consumo.
- Búsqueda documental interna en empresas: despliegue en CPU con q4 (214 MB) o q8 (150 MB) para entornos sin GPU, con latencia y uso de memoria reducidos.
- Servicios de alto rendimiento con TensorRT: las variantes fp8 y mxfp4 están pensadas para GPUs con soporte FP8/FP4, orientadas a throughput elevado en pipelines de producción.
- Despliegue en dispositivos edge o NPU: la variante int16 (267 MB, A16W8) está diseñada para NPUs, útil en escenarios de inferencia local con bajo consumo.
- Evaluación y prototipado: las variantes "Youni Dynamic" (94 MB y 109 MB) permiten probar el reranker en entornos con memoria muy limitada o en wasm.

## Benchmarks y rendimiento

La model card proporciona la métrica de calidad del reranking sobre el dataset squad-en (ndcg10, mayor es mejor) para cada precisión, medida en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo las precisiones solo para CPU.

| Precisión | Tamaño | Ejecuta en | ndcg10 (squad-en) | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 300 MB | GPU, WebGPU | 97,41 % | 16,1 items/s | 962 MB |
| fp8 | 151 MB | CUDA, TensorRT | 97,26 % | no disponible | no disponible |
| int16 | 267 MB | NPU | 97,14 % | no disponible | no disponible |
| mxfp4 | 137 MB | TensorRT (GPUs FP4) | 96,79 % | no disponible | no disponible |
| q4 | 214 MB | CPU | 97,53 % | no disponible | no disponible |
| q4f16 | 141 MB | GPU, WebGPU | 97,26 % | 16,2 items/s | 847 MB |
| q8 | 150 MB | CPU | 95,74 % | no disponible | no disponible |
| yd-q4sf16 | 94 MB | GPU, CPU, wasm | 97,07 % | 16,9 items/s | 741 MB |
| yd-q4xf16 | 109 MB | GPU, CPU, wasm | 97,59 % | 16,9 items/s | 757 MB |

No se han publicado en la información disponible resultados de benchmarks comparativos con otros rerankers (MMLU, HumanEval u otros no aplican a este tipo de modelo).

## Requisitos de hardware

- VRAM estimada: entre 741 MB (yd-q4sf16) y 962 MB (fp16) en las variantes medidas en GPU; las variantes CPU no requieren VRAM.
- GPU recomendadas: RTX 4070 Ti (medida de referencia en la model card); cualquier GPU con soporte CUDA para fp16 y q4f16; GPUs con FP8 para la variante fp8; GPUs con FP4 para mxfp4.
- Cabe en GPU de consumo: sí, todas las variantes GPU medidas caben en GPUs con 8 GB o menos de VRAM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, wasm, TensorRT y NPUs para int16.
- Latencia y throughput: 16,1 items/s (fp16), 16,2 items/s (q4f16) y 16,9 items/s (yd-q4sf16 y yd-q4xf16) en la RTX 4070 Ti; no se proporcionan cifras para el resto de precisiones.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento de modelos comparables (por ejemplo, otros cross-encoders de reranking como bge-reranker o mxbai-rerank), por lo que la comparación cuantitativa no está disponible. Como referencia estructural, el modelo base `cross-encoder/ettin-reranker-150m-v1` es la alternativa directa en formato PyTorch/safetensors, y esta publicación ONNX se diferencia por ofrecer múltiples precisiones y despliegue sin PyTorch.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| ettin-reranker-150m-v1-ONNX | 150 M | no disponible | Apache 2.0 | ONNX (9 precisiones) |
| cross-encoder/ettin-reranker-150m-v1 | 150 M | no disponible | Apache 2.0 | safetensors (modelo base) |
| Otros rerankers comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo discriminativo de reranking: no genera texto ni responde preguntas; solo puntúa pares consulta-documento.
- No se documentan los idiomas soportados; el único benchmark publicado es en inglés (squad-en), por lo que el rendimiento en castellano no está verificado.
- No se dispone de información sobre sesgos, riesgo de alucinación (limitado en un modelo de puntuación) ni robustez ante dominios distintos al de entrenamiento.
- Las cifras de velocidad y VRAM solo se han medido en una RTX 4070 Ti; no son extrapolables a otro hardware.
- Las variantes fp8, int16 y mxfp4 no tienen mediciones de velocidad ni VRAM publicadas.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones del mismo.
- El repositorio tiene 1,6 GB y solo 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente y sin validación comunitaria.
- Los grafos float32 de referencia no se publican, lo que limita la reproducibilidad exacta de las conversiones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/ettin-reranker-150m-v1-ONNX
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-150m-v1

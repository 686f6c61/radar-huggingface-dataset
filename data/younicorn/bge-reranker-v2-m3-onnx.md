# Younicorn/bge-reranker-v2-m3-ONNX

## Resumen

Younicorn/bge-reranker-v2-m3-ONNX es una conversión a formato ONNX del modelo de reranking BAAI/bge-reranker-v2-m3, publicado por el usuario Younicorn. El modelo base es un cross-encoder basado en XLM-RoBERTa desarrollado por el Beijing Academy of Artificial Intelligence (BAAI), diseñado para reordenar pasajes candidatos según su relevancia respecto a una consulta, una pieza clave en pipelines de recuperación aumentada por generación (RAG) y búsqueda semántica.

La aportación principal de esta versión es que empaqueta múltiples precisiones de cuantización en un único repositorio (fp16, fp8, int8, q8, q4f16 y mxfp4), lo que permite ejecutar el modelo con ONNX Runtime en Python, C++, C#, transformers.js, navegadores (WebGPU/WASM) o aceleradores como TensorRT y NPUs. El repositorio ocupa 6,5 GB e incluye los grafos ONNX junto con sus pesos externos.

Es relevante porque facilita el despliegue de un reranker multilingüe de calidad en entornos donde no se dispone de PyTorch o donde se necesita inferencia optimizada en CPU, GPU o navegador, con opciones de cuantización que reducen el tamaño hasta 570 MB manteniendo una fidelidad alta respecto al grafo float32 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (cross-encoder para reranking) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int8 (estático W8A8), q8 (dinámico), q4f16 (4-bit pesos, cómputo fp16), mxfp4 (MXFP4, bloques de 32) |
| Idiomas soportados | multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base BAAI/bge-reranker-v2-m3 es un cross-encoder construido sobre XLM-RoBERTa que recibe pares (consulta, pasaje) y produce una puntuación de relevancia. Al ser un cross-encoder, evalúa conjuntamente consulta y documento mediante atención cruzada, lo que ofrece mayor precisión que los bi-encoders a costa de un mayor coste computacional por par evaluado.

Esta versión ONNX no incluye información sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO). La model card se centra exclusivamente en la conversión a ONNX y en las métricas de fidelidad de cada precisión respecto al grafo float32 de referencia. Como innovación técnica destacable, el repositorio agrupa seis precisiones en un mismo espacio de nombres (`onnx/{component}_{precision}.onnx`) y documenta la fidelidad de cada una mediante similitud coseno frente a float32, además de métricas de NDCG@10 en dos tareas de reranking (bitext-fr-en y squad-en).

## Capacidades

- Reranking de pasajes: puntúa pares (consulta, documento) para reordenar resultados de recuperación.
- Clasificación de texto: pipeline `text-classification` según los metadatos del repositorio.
- Multilingüe: el modelo base está entrenado para múltiples idiomas (la model card indica `multilingual`).
- Ejecución multiplataforma: los grafos ONNX son cargables desde Python, C++, C#, transformers.js, WebGPU y WASM.
- Compatibilidad con Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles.
- Soporte de cuantización en múltiples precisiones para adaptarse a distintos hardware.
- No se documentan capacidades de generación de texto, tool calling, agentes ni visión (es un modelo de clasificación/reranking, no generativo).

## Casos de uso

- Reranking en pipelines RAG: tras una recuperación inicial con un bi-encoder (por ejemplo, bge-m3 o similar), el cross-encoder reordena los top-k pasajes por relevancia real antes de pasarlos al LLM generador, mejorando la precisión de las respuestas.
- Búsqueda semántica en producción: integrado en un motor de búsqueda para reordenar resultados de una primera fase de recuperación, con la ventaja de poder ejecutarse en CPU mediante las variantes int8/q8 si no hay GPU disponible.
- Despliegue en navegador: las variantes fp16, q4f16 y q8 pueden ejecutarse con onnxruntime-web (WebGPU o WASM, versión 1.30 o superior), permitiendo reranking local en aplicaciones web sin backend.
- Servicio de reranking con TensorRT: las variantes fp8 e int8 aprovechan TensorRT para maximizar el throughput en GPUs NVIDIA, con fp8 reportando 21,7 queries/s frente a 16,4 queries/s de fp16 en una RTX 4070 Ti.
- Sistemas multilingües: al estar basado en XLM-RoBERTa multilingüe, es adecuado para reranking en aplicaciones con usuarios de varios idiomas sin desplegar modelos separados por lengua.
- Evaluación de calidad de recuperación: usado como componente de evaluación offline para medir NDCG@10 de sistemas de búsqueda, tal como se documenta en las métricas del propio repositorio.
- Integración en endpoints compatibles con Text Embeddings Inference: el tag `endpoints_compatible` indica que puede servirse a través de infraestructuras TEI estándar.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad (similitud coseno respecto a float32) y de calidad de reranking (NDCG@10) por precisión, medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precisión | Tamaño | Calidad (NDCG@10 bitext-fr-en) | Calidad (NDCG@10 squad-en) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 1.136 MB | 100,00 % | 97,50 % | 16,4 queries/s (GPU) | 1.311 MB |
| fp8 | 570 MB | 99,82 % | 97,58 % | 21,7 queries/s | 1.019 MB |
| int8 | 1.364 MB | 100,00 % | 96,59 % | 0,14 queries/s (CPU) | 325 MB |
| q8 | 570 MB | 100,00 % | 97,74 % | 0,18 queries/s | 316 MB |
| q4f16 | 702 MB | 100,00 % | 97,15 % | 15,9 queries/s (GPU) | 891 MB |
| mxfp4 | 691 MB | 100,00 % | 97,12 % | no disponible | no disponible |

Notas de la model card: la velocidad y memoria de fp8 son su ganancia sobre fp16 en TensorRT aplicada a la fila de fp16. mxfp4 se midió decodificando sus pesos a float16 porque ONNX Runtime 1.29 no dispone de kernel para cómputo en 4-bit floats en la máquina de pruebas. Las celdas vacías indican que no se midió en las condiciones de esa precisión.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 316 MB (q8) y 1.311 MB (fp16) de memoria de proceso en carga ligera según las mediciones de la model card; un batch mayor o el pool de memoria por defecto de ONNX Runtime consume más.
- GPU recomendadas: cualquier GPU NVIDIA compatible con CUDA para fp16/fp8/int8; TensorRT para fp8 e int8; GPUs con soporte de cómputo FP4 para mxfp4 (según la model card, está pensado para GPUs que computan FP4).
- Cabe en GPU consumer: sí, las mediciones se realizaron en una RTX 4070 Ti (12 GB) con amplio margen; por los tamaños de memoria indicados, también cabría en GPUs con 4 GB o menos.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, onnxruntime-web 1.30 o superior (WebGPU y WASM), TensorRT, NPUs y WebNN para int8.
- Latencia y throughput estimados: en RTX 4070 Ti, 16,4 queries/s con fp16, 21,7 queries/s con fp8 y 15,9 queries/s con q4f16; en CPU (i7-8700K) 0,14 queries/s con int8 y 0,18 queries/s con q8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Multilingüe | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/bge-reranker-v2-m3-ONNX | no disponible (base XLM-RoBERTa) | no disponible | Sí | Apache 2.0 | ONNX (6 precisiones) |
| BAAI/bge-reranker-v2-m3 | no disponible | no disponible | Sí | Apache 2.0 | PyTorch/safetensors |
| Otros rerankers de la familia BAAI (bge-reranker-large, bge-reranker-base) | no disponible | no disponible | Parcial | Apache 2.0 | PyTorch/safetensors |

No se dispone de datos de benchmarks comparativos entre modelos en la información proporcionada; las únicas métricas disponibles son las de fidelidad y NDCG@10 de las distintas precisiones de esta conversión ONNX frente a su propio grafo float32 de referencia.

## Limitaciones y advertencias

- Es un modelo de reranking/clasificación, no un modelo generativo: no produce texto ni responde preguntas directamente.
- La model card no documenta sesgos conocidos ni riesgos de alucinación específicos; al ser un cross-encoder, su salida es una puntuación de relevancia, no texto libre, lo que reduce el riesgo de alucinación pero no lo elimina en el pipeline global.
- La longitud de contexto no está especificada en la información disponible; conviene consultar la model card del modelo base BAAI/bge-reranker-v2-m3 para conocer el límite real de tokens.
- La variante mxfp4 no tiene mediciones de velocidad ni memoria en la máquina de pruebas y requiere GPUs con cómputo FP4; en ONNX Runtime 1.29 no hay kernel nativo para 4-bit floats.
- En navegador, la model card advierte de que el import plano de `onnxruntime-web` usa un proveedor WebGPU antiguo en el que algunos grafos fp16 dan salidas incorrectas; es necesario usar `onnxruntime-web/webgpu` 1.30 o superior.
- Las precisiones que perdieron calidad o no aportaron ganancia fueron eliminadas del repositorio; los grafos float32 de referencia no se publican.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base BAAI/bge-reranker-v2-m3.
- El repositorio tiene 89 descargas y 0 likes en el momento de la consulta, lo que indica una adopción limitada y poca validación comunitaria de esta conversión concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/bge-reranker-v2-m3-ONNX
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- ONNX Runtime: https://onnxruntime.ai/
- ONNX Runtime Web (WebGPU): https://www.npmjs.com/package/onnxruntime-web
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference

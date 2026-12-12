# Younicorn/Qwen3-Reranker-0.6B-ONNX

## Resumen

Qwen3-Reranker-0.6B-ONNX es una conversión a formato ONNX del modelo de reranking Qwen/Qwen3-Reranker-0.6B, publicada por el usuario Younicorn. El modelo original lo desarrolla el equipo Qwen de Alibaba, y esta versión empaqueta en un único repositorio los grafos ONNX en múltiples precisiones (fp16, fp8, mxfp4, q4, q4f16, q8f16) junto con sus pesos externos, de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente.

La relevancia de esta ficha está en que desacopla el modelo del ecosistema PyTorch/transformers y lo lleva a un formato de inferencia portable y cuantizado, con métricas de calidad (NDCG@10) y de consumo de VRAM medidas sobre una RTX 4070 Ti. El objetivo es el reranking de pares consulta-documento en pipelines de recuperación de información, no la generación de texto libre.

El modelo base tiene 0,6 mil millones de parámetros y licencia Apache 2.0. La información disponible sobre arquitectura interna, contexto y datos de entrenamiento del modelo original no se detalla en la model card de esta conversión, por lo que se indica como no disponible cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3; detalles internos no disponibles en la model card) |
| Parametros totales | 0,6 mil millones (según nombre del modelo base) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), mxfp4 (4-bit float, bloques de 32), q4 (4-bit pesos, cómputo fp32), q4f16 (4-bit pesos, cómputo fp16), q8f16 (8-bit pesos, cómputo fp16) |
| Idiomas soportados | no disponible (la model card incluye evaluaciones en inglés y francés) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La model card de esta conversión no describe la arquitectura interna ni el proceso de entrenamiento del modelo base Qwen3-Reranker-0.6B. Se trata de un modelo de reranking, es decir, un cross-encoder que puntúa pares consulta-documento, y los grafos ONNX publicados corresponden a ese uso. El repositorio incluye seis precisiones; según el autor, las variantes que perdían calidad fueron eliminadas y no se listan. Los grafos float32 son la referencia a partir de la cual se construyen las demás y no se publican.

La innovación técnica de este repositorio es el empaquetado multi-precisión: cada componente se publica como `onnx/{component}_{precision}.onnx` con sus pesos externos al lado, lo que permite elegir el equilibrio entre tamaño, velocidad y VRAM sin cambiar de repositorio. No hay información sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reranking de pares consulta-documento: puntuación de relevancia para reordenar resultados de un recuperador previo.
- Evaluación en tareas de reranking bilingüe (inglés-francés) y en SQuAD en inglés, según las métricas NDCG@10 publicadas.
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, wasm y TensorRT según la precisión.
- Selección de precisión según hardware: CPU (q4), GPU/WebGPU (fp16, q4f16, q8f16), TensorRT y GPUs FP4 (fp8, mxfp4).
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Reranking en motores de búsqueda: reordenar los N mejores documentos recuperados por un retriever vectorial o BM25 antes de pasarlos al generador, usando la precisión q4f16 en GPU para mantener latencia baja.
- RAG en producción: insertar el reranker como etapa intermedia en un pipeline de recuperación aumentada, con fp16 en GPU de servidor o q8f16 en entornos con menos VRAM.
- Búsqueda multilingüe inglés-francés: aprovechar las métricas NDCG@10 publicadas en bitext-fr-en para sistemas de recuperación bilingües.
- Despliegue en el navegador: usar la variante q4f16 con WebGPU o q8f16 con wasm para reranking del lado del cliente sin backend dedicado.
- Servicios en C++ o C#: integrar los grafos ONNX en aplicaciones nativas de escritorio o servicios empresariales que no usan Python.
- Evaluación de calidad de recuperación: usar las precisiones como referencia para comparar pipelines de búsqueda con una métrica objetiva (NDCG@10) sobre SQuAD y bitext-fr-en.
- Prototipado en CPU: emplear la variante q4 (858 MB) en máquinas sin GPU para validar el comportamiento del reranker antes de desplegar en GPU.

## Benchmarks y rendimiento

Métricas publicadas en la model card de esta conversión (calidad = NDCG@10, mayor es mejor; velocidad y VRAM medidas en una NVIDIA RTX 4070 Ti de 12 GB con ONNX Runtime 1.29 y CUDA, salvo las precisiones solo CPU):

| precision | tamano | ejecuta en | bitext-fr-en (NDCG@10) | squad-en (NDCG@10) | velocidad | VRAM |
|---|---|---|---|---|---|---|
| fp16 | 1.194 MB | GPU, WebGPU | 98,52 % | 96,55 % | 6,8 items/s | 2.868 MB |
| fp8 | 597 MB | CUDA, TensorRT | 98,83 % | 96,64 % | no medida | no medida |
| mxfp4 | 545 MB | TensorRT (GPUs FP4), compiladores | 98,39 % | 96,51 % | no medida | no medida |
| q4 | 858 MB | CPU | 99,53 % | 96,44 % | no medida | no medida |
| q4f16 | 561 MB | GPU, WebGPU | 98,88 % | 96,95 % | 6,6 items/s | 1.733 MB |
| q8f16 | 781 MB | GPU, wasm | 98,51 % | 96,73 % | 6,4 items/s | 2.024 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 1.733 MB (q4f16) y 2.868 MB (fp16) para inferencia en GPU, según las mediciones del autor en una RTX 4070 Ti.
- GPU recomendadas: RTX 4070 Ti o superior para las variantes GPU medidas; GPUs con soporte FP4 para mxfp4; TensorRT para fp8 y mxfp4.
- Cabe en GPU de consumo: sí, todas las precisiones GPU caben en tarjetas de 4 GB o más; q4 funciona en CPU sin GPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, wasm, TensorRT.
- Latencia y throughput: 6,8 items/s en fp16, 6,6 items/s en q4f16 y 6,4 items/s en q8f16 sobre la RTX 4070 Ti; no hay datos de latencia por item ni de otras precisiones.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La model card no incluye comparaciones con otros rerankers ni con el modelo base en formato PyTorch. Los únicos puntos de referencia son las propias precisiones entre sí (ver tabla de benchmarks).

## Limitaciones y advertencias

- Modelo especializado en reranking: no está pensado para generación de texto libre ni para tareas conversacionales.
- Idiomas: la model card solo documenta evaluaciones en inglés y francés; el soporte real para otros idiomas es no disponible.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Alucinación: al ser un modelo de puntuación, el riesgo relevante es la asignación de relevancia incorrecta, no la generación de contenido falso.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3-Reranker-0.6B.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir exactamente las métricas de fidelidad declaradas.
- Las cifras de velocidad y VRAM solo están medidas para fp16, q4f16 y q8f16 en una RTX 4070 Ti; el resto son estimaciones o no están disponibles.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/Qwen3-Reranker-0.6B-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B

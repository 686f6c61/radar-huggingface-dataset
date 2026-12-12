# Younicorn/mxbai-rerank-large-v2-ONNX

## Resumen

mxbai-rerank-large-v2-ONNX es una distribucion en formato ONNX del modelo de reranking mixedbread-ai/mxbai-rerank-large-v2, publicada por el usuario Younicorn. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion del checkpoint original de Mixedbread AI a grafos ONNX en varias precisiones de cuantizacion, empaquetados en un unico repositorio. El objetivo es permitir el despliegue del reranker en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js) sin depender del stack de PyTorch.

El modelo base es un reranker de tipo cross-encoder construido sobre la arquitectura Qwen2, segun la etiqueta `qwen2` del repositorio. Su funcion es reordenar un conjunto de documentos candidatos en funcion de su relevancia respecto a una consulta, una pieza habitual en pipelines de recuperacion aumentada por generacion (RAG) y busqueda semantica de dos etapas. La relevancia practica de esta publicacion radica en la disponibilidad de variantes cuantizadas (fp16, q4, q4f16, q8f16) con metricas de calidad, velocidad y VRAM medidas sobre una GPU de consumo.

El repositorio ocupa 7,8 GB e incluye los pesos externos de cada grafo (`*.onnx_data`). La licencia es Apache 2.0, heredada del modelo original. No se especifican idiomas soportados ni pipeline en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (cross-encoder de reranking, segun tag `qwen2`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q4 (pesos 4 bits, computo fp32), q4f16 (pesos 4 bits, computo fp16), q8f16 (pesos 8 bits, computo fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es un reranker cross-encoder basado en Qwen2, segun la etiqueta de arquitectura del repositorio. En un cross-encoder, la consulta y el documento se procesan conjuntamente y el modelo produce una puntuacion de relevancia, a diferencia de los bi-encoders que generan embeddings independientes. Esto lo hace adecuado para la fase de reordenacion de un pipeline de recuperacion, no para la recuperacion inicial sobre grandes corpus.

Esta publicacion concreta no aporta informacion sobre el entrenamiento del modelo base: no se detallan el numero de tokens, la composicion del dataset ni si hubo ajuste con RLHF o DPO. La contribucion tecnica del repositorio es la conversion a ONNX y la cuantizacion en cuatro precisiones, con grafos float32 de referencia que no se publican. Las variantes que perdian calidad fueron descartadas y no se listan. Se mencionan ademas variantes mxfp4, fp8 e int16 sin metricas de velocidad ni VRAM medidas.

## Capacidades

- Reranking de documentos: asigna una puntuacion de relevancia a pares consulta-documento, pensado para reordenar resultados de un retriever previo.
- Evaluacion medida en tareas de reranking: bitext-fr-en y squad-en, con ndcg10 reportado por el autor.
- Ejecucion multiplataforma via ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, wasm.
- Despliegue en CPU (variante q4) y en GPU (fp16, q4f16, q8f16).
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision ni audio; es un modelo discriminativo de scoring.

## Casos de uso

- RAG de dos etapas: usar un bi-encoder para recuperar, por ejemplo, 50-100 candidatos y aplicar este reranker para reordenarlos antes de pasarlos al modelo generador; mejora la precision del contexto inyectado.
- Busqueda semantica en documentacion tecnica: reordenar resultados de un indice vectorial para que los fragmentos mas relevantes aparezcan primero.
- Atencion al cliente con base de conocimiento: puntuar articulos candidatos frente a la consulta del usuario y seleccionar los mas pertinentes antes de responder.
- Despliegue en CPU sin GPU: la variante q4 (1.632 MB) permite integrar el reranker en servicios con recursos limitados usando ONNX Runtime.
- Inferencia en navegador: las variantes compatibles con WebGPU y wasm permiten ejecutar el reranking en el cliente con transformers.js.
- Evaluacion de calidad de recuperacion: usar el modelo como juez de relevancia para medir y comparar pipelines de busqueda (ndcg, precision).
- Filtrado de resultados en motores de busqueda internos: reordenar coincidencias de un buscador lexico para mejorar la relevancia percibida.

## Benchmarks y rendimiento

Metricas publicadas por el autor, medidas sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA salvo en las precisiones solo-CPU. La calidad se expresa como ndcg10 (mayor es mejor).

| Precision | Tamano | Ejecuta en | Calidad (bitext-fr-en) | Calidad (squad-en) | Velocidad | VRAM |
|---|---|---|---|---|---|---|
| fp16 | 3.090 MB | GPU, WebGPU | ndcg10 100,00 % | ndcg10 96,90 % | 3,2 items/s | 5.373 MB |
| q4 | 1.632 MB | CPU | ndcg10 100,00 % | ndcg10 96,88 % | no disponible | no disponible |
| q4f16 | 1.206 MB | GPU, WebGPU | ndcg10 100,00 % | ndcg10 97,32 % | 3,1 items/s | 3.455 MB |
| q8f16 | 1.861 MB | GPU, wasm | ndcg10 100,00 % | ndcg10 96,90 % | 3,1 items/s | 4.131 MB |

No se han publicado resultados de benchmarks comparativos con otros rerankers en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 5.373 MB en fp16, 3.455 MB en q4f16 y 4.131 MB en q8f16, medidas sobre RTX 4070 Ti.
- La variante q4 esta pensada para CPU y no requiere GPU.
- Cabe en GPU de consumo: una RTX 4070 Ti de 12 GB ejecuta todas las variantes GPU con margen amplio; por VRAM, tarjetas de 6-8 GB deberian cubrir q4f16 y q8f16.
- Despliegue mediante ONNX Runtime en Python, C++, C#, transformers.js, WebGPU y wasm.
- Throughput medido: aproximadamente 3,1-3,2 items/s en las variantes GPU probadas.
- No se proporcionan latencias por item ni datos de rendimiento para mxfp4, fp8 o int16.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| mxbai-rerank-large-v2-ONNX (esta ficha) | Cross-encoder Qwen2 | no disponible | no disponible | Apache 2.0 | ONNX |
| mixedbread-ai/mxbai-rerank-large-v2 | Cross-encoder Qwen2 | no disponible | no disponible | Apache 2.0 | safetensors |
| BGE-reranker-v2-m3 | Cross-encoder | no disponible | no disponible | no disponible | safetensors, ONNX |
| Cohere Rerank | Reranker comercial (API) | no disponible | no disponible | propietaria | API |

Los datos de los modelos alternativos no estan disponibles en la informacion proporcionada; la comparacion se limita a categoria, licencia y formato de distribucion.

## Limitaciones y advertencias

- Es un modelo de reranking, no de generacion: no produce texto ni responde preguntas por si mismo.
- No se documentan sesgos conocidos, pero al derivar de un modelo base sin informacion de entrenamiento publicada en esta ficha, no pueden descartarse sesgos en los datos originales.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si de puntuaciones poco fiables fuera de la distribucion de entrenamiento.
- No se especifican idiomas soportados; las unicas evaluaciones publicadas son en frances-ingles (bitext-fr-en) e ingles (squad-en).
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente sin validacion comunitaria.
- Los grafos float32 de referencia no se publican, lo que dificulta reproducir las metricas de fidelidad.
- No se ofrecen metricas para las variantes mxfp4, fp8 e int16, por lo que su calidad no esta verificada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/mxbai-rerank-large-v2-ONNX
- Modelo base: https://huggingface.co/mixedbread-ai/mxbai-rerank-large-v2

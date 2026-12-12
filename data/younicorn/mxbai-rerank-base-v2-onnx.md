# Younicorn/mxbai-rerank-base-v2-ONNX

## Resumen

mxbai-rerank-base-v2-ONNX es una distribucion en formato ONNX del modelo de reranking mixedbread-ai/mxbai-rerank-base-v2, publicada por el usuario Younicorn. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion del modelo base de Mixedbread AI a grafos ONNX en multiples precisiones, empaquetados en un unico repositorio. El objetivo es permitir su ejecucion en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js) sin depender de las librerias nativas de PyTorch.

El modelo subyacente es un reranker de la familia Qwen2, segun los tags del repositorio, orientado a la reordenacion de resultados de recuperacion en pipelines de busqueda semantica y RAG. La relevancia de esta publicacion radica en que ofrece variantes cuantizadas (fp16, fp8, mxfp4, q4, q4f16, q8f16) con metricas de calidad y velocidad medidas sobre una RTX 4070 Ti, lo que facilita desplegar reranking de calidad en entornos con recursos limitados o en navegador via WebGPU.

El repositorio ocupa 3,8 GB e incluye pesos externos en ficheros `.onnx_data` junto a cada grafo. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer (familia Qwen2, segun tags del repositorio) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), mxfp4, q4, q4f16, q8f16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`.onnx_data`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su pertenencia a la familia Qwen2 y su funcion de reranking. Se trata de un modelo de reordenacion que puntua pares consulta-documento, no de un modelo generativo. Los grafos ONNX se construyen a partir de una referencia en float32 (no publicada) y de ella derivan las precisiones publicadas; las variantes que perdian calidad fueron descartadas y no se listan.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La informacion de la model card se centra exclusivamente en el proceso de conversion y cuantizacion a ONNX, no en el entrenamiento del modelo original.

## Capacidades

- Reranking de pares consulta-documento: asigna una puntuacion de relevancia para reordenar resultados de recuperacion.
- Evaluado en tareas de reranking multilingue (bitext-fr-en) y en ingles (squad-en) con la metrica ndcg10.
- Ejecutable en multiples runtimes ONNX: Python, C++, C#, transformers.js.
- Soporte de aceleracion por GPU (CUDA, TensorRT, WebGPU) y ejecucion en CPU segun la precision.
- Variantes optimizadas para hardware especifico: fp8 para CUDA/TensorRT, mxfp4 para GPUs con soporte FP4, q4 para CPU, q8f16 para wasm.
- No se documentan capacidades de generacion de texto, tool calling, agentes ni vision; es un modelo exclusivamente de reranking.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperacion inicial por embeddings, el modelo reordena los candidatos por relevancia real frente a la consulta, mejorando la precision del contexto entregado al LLM generador.
- Busqueda semantica en produccion: integrado como segunda etapa de ranking en motores de busqueda, con la variante fp16 o q8f16 para equilibrar calidad y latencia en GPU.
- Despliegue en navegador: la variante q4f16 o fp16 con WebGPU permite ejecutar reranking en el cliente sin infraestructura de servidor, util para aplicaciones web con privacidad de datos.
- Sistemas embebidos o entornos sin PyTorch: al ser ONNX puro, se integra en aplicaciones C++ o C# que no pueden depender del ecosistema Python.
- Filtrado de resultados en atencion al cliente automatizada: reordena las respuestas candidatas de una base de conocimiento antes de presentarlas al usuario.
- Evaluacion offline de recuperadores: sirve como juez de relevancia para medir la calidad de un sistema de recuperacion existente sobre conjuntos como squad-en o bitext-fr-en.
- Servicios con GPU de gama media: la variante fp16 medida en una RTX 4070 Ti (12 GB) con 2.237 MB de VRAM y 7,9 items/s es viable en estaciones de trabajo consumer.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29:

| Precision | Tamano | Calidad bitext-fr-en (ndcg10) | Calidad squad-en (ndcg10) | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 990 MB | 100,00 % | 95,77 % | 7,9 items/s | 2.237 MB |
| fp8 | 495 MB | 100,00 % | 96,30 % | no disponible | no disponible |
| mxfp4 | 463 MB | 99,82 % | 95,84 % | no disponible | no disponible |
| q4 | 737 MB | 99,48 % | 96,56 % | no disponible | no disponible |
| q4f16 | 476 MB | 99,82 % | 96,53 % | 7,7 items/s | 2.267 MB |
| q8f16 | 654 MB | 100,00 % | 96,14 % | 7,8 items/s | 1.915 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos de reranking en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 1.915 MB (q8f16) y 2.267 MB (q4f16) en GPU, segun mediciones sobre RTX 4070 Ti.
- GPU recomendadas: RTX 4070 Ti o superior para las variantes GPU medidas; GPUs con soporte FP4 para mxfp4; GPUs con soporte FP8 para la variante fp8 via TensorRT.
- Cabe en GPU consumer: si, las variantes GPU ocupan menos de 2,3 GB de VRAM, por lo que caben en cualquier GPU consumer moderna con al menos 4 GB.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, TensorRT, WebGPU y wasm segun la variante. No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: 7,9 items/s en fp16, 7,7 items/s en q4f16 y 7,8 items/s en q8f16 sobre RTX 4070 Ti. Sin datos para fp8, mxfp4 ni variantes CPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros rerankers (por ejemplo, bge-reranker o Cohere Rerank) en la informacion proporcionada. La comparacion directa con el modelo base mixedbread-ai/mxbai-rerank-base-v2 en formato PyTorch tampoco se incluye en la model card.

| Modelo | Formato | Precisiones | Licencia | Disponibilidad |
|---|---|---|---|---|
| Younicorn/mxbai-rerank-base-v2-ONNX | ONNX | fp16, fp8, mxfp4, q4, q4f16, q8f16 | Apache 2.0 | Hugging Face |
| mixedbread-ai/mxbai-rerank-base-v2 | PyTorch (modelo base) | no disponible | Apache 2.0 | Hugging Face |
| Otros rerankers comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una conversion ONNX, no un modelo entrenado por el autor del repositorio; la calidad depende enteramente del modelo base de Mixedbread AI.
- No se documentan sesgos conocidos del modelo base en la informacion disponible.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede producir puntuaciones de relevancia erroneas en dominios fuera de su distribucion de entrenamiento.
- No se especifican los idiomas soportados; las evaluaciones publicadas solo cubren frances-ingles (bitext-fr-en) e ingles (squad-en).
- La longitud de contexto no esta documentada, lo que impide conocer el limite de tokens por par consulta-documento.
- Los grafos float32 de referencia no se publican, lo que limita la reproducibilidad de las comparaciones de fidelidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/mxbai-rerank-base-v2-ONNX
- Modelo base: https://huggingface.co/mixedbread-ai/mxbai-rerank-base-v2
- ONNX Runtime: https://onnxruntime.ai/
- Transformers.js: https://huggingface.co/docs/transformers.js

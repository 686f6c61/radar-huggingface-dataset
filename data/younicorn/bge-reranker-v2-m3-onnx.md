# Younicorn/bge-reranker-v2-m3-ONNX

## Resumen

Younicorn/bge-reranker-v2-m3-ONNX es una distribucion en formato ONNX del modelo de reranking BAAI/bge-reranker-v2-m3, desarrollado originalmente por el Beijing Academy of Artificial Intelligence (BAAI). Este repositorio, publicado por el usuario Younicorn, no introduce un modelo nuevo: empaqueta el mismo reranker en multiples grafos ONNX con distintas precisiones (fp16, fp8, int8, mxfp4, q4f16, q8 y q8f16) para facilitar su despliegue en entornos heterogeneos sin depender de PyTorch.

El modelo base es un cross-encoder basado en la arquitectura XLM-RoBERTa que puntua pares consulta-documento para reordenar resultados de recuperacion. La version ONNX mantiene esa funcion y anade portabilidad: los grafos se cargan directamente con ONNX Runtime desde Python, C++, C# o transformers.js, lo que simplifica su integracion en pipelines de busqueda y RAG.

La relevancia de esta ficha radica en que ofrece una via practica para ejecutar un reranker multilingue de calidad en produccion con distintas restricciones de hardware, desde CPU hasta GPU con FP4 o NPU. El repositorio ocupa 5,9 GB e incluye pesos externos junto a cada grafo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en XLM-RoBERTa (modelo base BAAI/bge-reranker-v2-m3) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int8 estatico (W8A8), mxfp4 (bloques de 32), q4f16, q8 dinamico, q8f16 |
| Idiomas soportados | no disponible (el modelo base es multilingue, pero la model card no lo detalla) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es un cross-encoder de la familia XLM-RoBERTa que recibe un par (consulta, documento) y produce una puntuacion de relevancia. A diferencia de los bi-encoders, que generan embeddings independientes, el cross-encoder procesa ambos textos conjuntamente, lo que mejora la precision del reordenamiento a costa de un mayor coste computacional por par evaluado.

La model card de este repositorio no documenta el proceso de entrenamiento del modelo base: no se indican numero de tokens, composicion del dataset ni si hubo RLHF o DPO. La innovacion de esta publicacion es exclusivamente de empaquetado: se generan grafos ONNX en siete precisiones a partir de un grafo float32 de referencia que no se publica, y se descartan las variantes que perdian calidad. Las precisiones cubren desde GPU y WebGPU (fp16, q4f16) hasta CPU (q8), pasando por CUDA/TensorRT (fp8, mxfp4) y NPU (int8).

## Capacidades

- Reranking de pares consulta-documento: asigna una puntuacion de relevancia a cada par, apto para reordenar resultados de un retriever inicial.
- Evaluacion de calidad de recuperacion: util para medir ndcg10 en tareas de reranking sobre datasets como bitext-fr-en y squad-en.
- Ejecucion multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js, wasm y WebGPU.
- Despliegue en CPU, GPU, NPU y aceleradores con soporte de FP4 o FP8, segun la precision elegida.
- Soporte multilingue heredado del modelo base (no detallado en la model card).
- No se documentan capacidades de generacion de texto, tool calling, agentes ni vision: es un modelo de scoring, no generativo.

## Casos de uso

- RAG en produccion: reordenar los documentos recuperados por un retriever vectorial antes de pasarlos al LLM, usando la variante fp16 en GPU para minimizar latencia y mantener precision.
- Busqueda empresarial en CPU: desplegar la variante q8 en servidores sin GPU para reordenar resultados de un buscador interno, con ndcg10 de 97,74 % en squad-en.
- Sistemas embebidos y edge: usar q4f16 o q8f16 con WebGPU o wasm para reranking en el navegador o en dispositivos con recursos limitados.
- Pipelines de evaluacion offline: integrar los grafos ONNX en scripts de evaluacion de recuperacion para medir ndcg10 de forma reproducible sin depender de PyTorch.
- Servicios multilingues de atencion al cliente: reranking de respuestas candidatas en varios idiomas aprovechando la base XLM-RoBERTa.
- Despliegue en aceleradores especializados: emplear int8 en NPU o mxfp4/fp8 en TensorRT para maximizar throughput en infraestructura dedicada.
- Integracion en aplicaciones .NET o C++: cargar los grafos directamente con ONNX Runtime en entornos donde no se dispone de Python.

## Benchmarks y rendimiento

Resultados medidos en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29, salvo las precisiones solo para CPU. La calidad se expresa como ndcg10 (mayor es mejor).

| Precision | Tamano | Ejecuta en | Calidad (bitext-fr-en / squad-en) | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 1.136 MB | GPU, WebGPU | 100,00 % / 97,50 % | 13,7 items/s | 2.000 MB |
| fp8 | 570 MB | CUDA, TensorRT | 99,82 % / 97,58 % | no disponible | no disponible |
| int8 | 1.364 MB | NPU, TensorRT, CPU | 100,00 % / 96,59 % | no disponible | no disponible |
| mxfp4 | 691 MB | TensorRT (FP4), compiladores | 100,00 % / 97,12 % | no disponible | no disponible |
| q4f16 | 702 MB | GPU, WebGPU | 100,00 % / 97,15 % | 12,8 items/s | 1.326 MB |
| q8 | 570 MB | CPU | 100,00 % / 97,74 % | no disponible | no disponible |
| q8f16 | 853 MB | GPU, wasm | 100,00 % / 97,32 % | 10,8 items/s | 1.463 MB |

## Requisitos de hardware

- VRAM estimada: 2.000 MB para fp16, 1.326 MB para q4f16 y 1.463 MB para q8f16, segun las mediciones del autor.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; RTX 4070 Ti fue el hardware de referencia. Para fp8 y mxfp4 se requiere hardware con soporte de FP8 o FP4 (TensorRT).
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna con 2 GB o mas de VRAM; las variantes q4f16 y q8f16 reducen aun mas el consumo.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, wasm y WebGPU; TensorRT para fp8 y mxfp4; NPU para int8.
- Latencia y throughput: 13,7 items/s en fp16, 12,8 items/s en q4f16 y 10,8 items/s en q8f16 (RTX 4070 Ti). No se publican cifras para fp8, int8, mxfp4 ni q8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/bge-reranker-v2-m3-ONNX | no disponible | no disponible | ONNX (multiples precisiones) | apache-2.0 | Hugging Face |
| BAAI/bge-reranker-v2-m3 | no disponible | no disponible | safetensors (PyTorch) | apache-2.0 | Hugging Face |
| BAAI/bge-reranker-v2-m3 (otras conversiones ONNX de terceros) | no disponible | no disponible | ONNX | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros rerankers en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de scoring, no generativo: no produce texto, codigo ni respuestas.
- La model card no documenta sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma del modelo base.
- No se detalla la longitud de contexto soportada; conviene consultar la model card de BAAI/bge-reranker-v2-m3.
- Las variantes fp8 y mxfp4 requieren hardware especifico (TensorRT, GPU con FP4/FP8); no son portables a cualquier entorno.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria.
- La licencia apache-2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar sus terminos.
- El grafo float32 de referencia no se publica, lo que limita la reproducibilidad de las conversiones.
- Al ser una conversion de terceros, no hay garantia de mantenimiento ni de paridad exacta con el modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/bge-reranker-v2-m3-ONNX
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3

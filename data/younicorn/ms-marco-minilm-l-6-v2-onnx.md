# Younicorn/ms-marco-MiniLM-L-6-v2-ONNX

## Resumen

Younicorn/ms-marco-MiniLM-L-6-v2-ONNX es una distribucion en formato ONNX del cross-encoder cross-encoder/ms-marco-MiniLM-L6-v2, un modelo de reranking de pasajes entrenado sobre el conjunto de datos MS MARCO. El modelo original esta basado en MiniLM-L6 (un transformer BERT de 6 capas y aproximadamente 22,7 millones de parametros) y se utiliza para reordenar candidatos recuperados por un sistema de recuperacion de primera fase (BM25, busqueda densa, etc.), asignando una puntuacion de relevancia a cada par consulta-documento.

Este repositorio no introduce un modelo nuevo ni reentrena pesos: su aportacion es empaquetar el cross-encoder en grafos ONNX en multiples precisiones (fp16, fp8, mxfp4, q4f16, q8, q8f16) con pesos externos, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlos directamente. Esto facilita el despliegue en produccion de un componente de reranking ligero, con opciones que van desde CPU pura hasta aceleracion en GPU y WebGPU.

Es relevante ahora porque el reranking es una etapa critica en pipelines RAG y de busqueda, y disponer de variantes cuantizadas con calidad medida (NDCG@10 en torno al 95 % en el dataset squad-en) y con requisitos de VRAM muy bajos (del orden de 400 a 1.200 MB) permite integrar el modelo en entornos con recursos limitados, incluidos navegadores y dispositivos de borde. El repositorio tiene un tamano de 0,2 GB y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (MiniLM-L6), cross-encoder de reranking |
| Parametros totales | no disponible (el modelo base MiniLM-L6 ronda los 22,7 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), mxfp4 (4-bit float, bloques de 32), q4f16 (pesos 4-bit, computo fp16), q8 (int8 dinamico), q8f16 (pesos 8-bit, computo fp16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es un cross-encoder basado en MiniLM-L6, una variante destilada de BERT con 6 capas. A diferencia de los bi-encoders, el cross-encoder procesa conjuntamente la consulta y el documento en una sola pasada, lo que permite capturar interacciones token a token entre ambos y produce una puntuacion de relevancia mas precisa, a costa de no poder precomputar representaciones. El modelo original fue entrenado sobre MS MARCO para la tarea de reranking de pasajes.

Este repositorio concreto no documenta el proceso de entrenamiento (no se indican numero de tokens, composicion del dataset ni si hubo RLHF/DPO), ya que se limita a la conversion del modelo base a ONNX. La innovacion tecnica del repositorio es la publicacion de grafos ONNX en seis precisiones distintas, con pesos externos adjuntos, y la eliminacion de las variantes que perdian calidad respecto al grafo float32 de referencia. El grafo float32 sirve como referencia de fidelidad pero no se publica.

## Capacidades

- Reranking de pasajes: asigna una puntuacion de relevancia a pares consulta-documento, pensado para reordenar resultados de un recuperador de primera fase.
- Ejecucion en multiples runtimes: los grafos ONNX son cargables desde Python, C++, C#, transformers.js y otros programas basados en ONNX Runtime.
- Despliegue heterogeneo: variantes para GPU (fp16, q4f16, q8f16), CUDA/TensorRT (fp8), GPUs con soporte FP4 (mxfp4) y CPU (q8).
- Soporte WebGPU y wasm: las variantes fp16, q4f16 y q8f16 estan indicadas para WebGPU, y q8f16 tambien para wasm.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision ni audio; es un modelo exclusivamente de scoring para ranking.

## Casos de uso

- Reranking en pipelines RAG: tras recuperar los N documentos candidatos con un indice vectorial o BM25, el cross-encoder reordena esos candidatos por relevancia real consulta-documento antes de pasarlos al modelo generador, mejorando la precision del contexto inyectado.
- Busqueda empresarial interna: integrado como segunda fase de un buscador sobre documentacion corporativa, reordena los resultados iniciales para que los documentos mas relevantes aparezcan primero.
- Reranking en el navegador: la variante q4f16 o fp16 con WebGPU permite ejecutar el reranking en el cliente, reduciendo costes de servidor y latencia de red en aplicaciones web de busqueda.
- Servicios de bajo coste en CPU: la variante q8 con int8 dinamico permite desplegar el reranking en servidores sin GPU, adecuado para cargas moderadas o entornos con presupuesto de infraestructura limitado.
- Sistemas de preguntas y respuestas sobre documentacion: combinado con un recuperador de primera fase, mejora la seleccion del pasaje que contiene la respuesta en tareas extractivas.
- Filtrado de candidatos en motores de recomendacion de contenido textual: puntuar pares usuario-item descritos en texto para priorizar los mas afines antes de una etapa mas costosa.
- Evaluacion y prototipado rapido: al estar en ONNX con multiples precisiones, permite comparar latencia y calidad entre configuraciones sin reentrenar ni reconvertir el modelo.

## Benchmarks y rendimiento

Los datos de la model card corresponden a la metrica de la tarea de reranking sobre el dataset squad-en (NDCG@10, mayor es mejor), medidos en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA salvo que la precision sea solo CPU.

| Precision | Tamano | Ejecuta en | Calidad (NDCG@10, squad-en) | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 46 MB | GPU, WebGPU | 95,69 % | 47,4 items/s | 441 MB |
| fp8 | 23 MB | CUDA, TensorRT | 95,77 % | 50,2 items/s | 1.181 MB |
| mxfp4 | 30 MB | TensorRT (GPUs FP4), compiladores | 95,64 % | 42,4 items/s | 762 MB |
| q4f16 | 30 MB | GPU, WebGPU | 95,22 % | 46,0 items/s | 421 MB |
| q8 | 23 MB | CPU | 95,77 % | 3,0 items/s | 411 MB |
| q8f16 | 36 MB | GPU, wasm | 95,69 % | 44,9 items/s | 427 MB |

No se proporcionan resultados de MMLU, HumanEval ni GSM8K, ya que el modelo no es generativo. La model card indica que las variantes que perdian calidad fueron eliminadas y no se listan, y que el grafo float32 de referencia no se publica.

## Requisitos de hardware

- VRAM estimada: entre 411 MB (q8) y 1.181 MB (fp8) segun la variante, con valores intermedios de 421 MB (q4f16), 427 MB (q8f16), 441 MB (fp16) y 762 MB (mxfp4).
- GPU recomendadas: cualquier GPU con soporte CUDA para fp16, fp8 y q4f16; TensorRT para fp8 y mxfp4 (este ultimo requiere GPUs con soporte FP4). La model card cita como referencia una RTX 4070 Ti de 12 GB.
- Cabe en GPU de consumo: si, todas las variantes caben ampliamente en GPUs de consumo; q4f16 (421 MB) y fp16 (441 MB) son las mas ligeras en memoria.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; WebGPU para navegador; wasm para q8f16; CUDA y TensorRT para las variantes aceleradas.
- Latencia y throughput: medidos en la RTX 4070 Ti de referencia, entre 42,4 y 50,2 items/s en GPU y 3,0 items/s en CPU con q8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (NDCG@10, squad-en) | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/ms-marco-MiniLM-L-6-v2-ONNX | no disponible (MiniLM-L6) | no disponible | 95,22-95,77 % | apache-2.0 | ONNX (multiples precisiones) |
| cross-encoder/ms-marco-MiniLM-L6-v2 (modelo base) | no disponible (MiniLM-L6) | no disponible | no disponible en esta ficha | apache-2.0 | safetensors / PyTorch |
| Otros cross-encoders de reranking de la familia MS MARCO | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye datos de benchmarks de alternativas comparables. El repositorio ONNX anade sobre el modelo base las variantes cuantizadas y el soporte multi-runtime, manteniendo la licencia Apache 2.0.

## Limitaciones y advertencias

- Es un modelo de scoring, no generativo: no produce texto, por lo que no sirve para tareas de generacion, razonamiento abierto ni codigo.
- Dependencia de la primera fase: su calidad final depende de que el recuperador inicial incluya los documentos relevantes entre los candidatos; el reranker no puede recuperar lo que no se le entrega.
- Coste por par: al ser un cross-encoder, requiere una pasada por cada par consulta-documento, lo que limita el numero de candidatos que se pueden reordenar en tiempo real.
- Idiomas: no se documentan los idiomas soportados; el modelo base esta entrenado sobre MS MARCO, predominantemente en ingles, por lo que el rendimiento en castellano no esta garantizado.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion proporcionada; al derivar de datos web de MS MARCO, puede heredar sesgos presentes en ellos.
- Alucinacion: no aplica en el sentido generativo, pero las puntuaciones pueden ser poco fiables fuera del dominio de entrenamiento.
- Licencia: Apache 2.0, permite uso comercial; conviene verificar las condiciones del modelo base y de los datasets de entrenamiento originales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopcion ni validacion por parte de la comunidad.
- El grafo float32 de referencia no se publica, lo que dificulta reproducir las mediciones de fidelidad indicadas en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/ms-marco-MiniLM-L-6-v2-ONNX
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.

# Younicorn/mxbai-rerank-base-v2-ONNX

## Resumen

`Younicorn/mxbai-rerank-base-v2-ONNX` es una conversion a ONNX del modelo de reranking `mixedbread-ai/mxbai-rerank-base-v2`, publicada por el usuario Younicorn. El modelo original de Mixedbread AI es un cross-encoder basado en la arquitectura Qwen2, orientado a la tarea de text-ranking: recibe una consulta y un conjunto de documentos candidatos y devuelve una puntuacion de relevancia para reordenarlos. La relevancia practica de esta version radica en que agrupa en un unico repositorio los grafos ONNX en varias precisiones (fp16, q4f16, q4 y mxfp4), de modo que cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js o navegador con WebGPU/WASM) puede cargarlos directamente hasta en cuantizacion de 4 bits.

La version cuantizada en q4f16 ocupa 348 MB frente a los 990 MB de la variante fp16, con una fidelidad de 0,984 respecto al grafo de referencia en float32 y un rendimiento medido de 7,6 consultas por segundo en una RTX 4070 Ti. El modelo soporta un conjunto amplio de idiomas (mas de 90 codigos ISO, incluido el castellano) y se distribuye bajo licencia Apache 2.0, lo que facilita su integracion en pipelines de recuperacion aumentada (RAG) y sistemas de busqueda. El contexto maximo y el numero exacto de parametros no se detallan en la model card de esta conversion, aunque al estar basada en Qwen2 de tamano base cabe esperar un orden de cientos de millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer, cross-encoder para reranking) |
| Parametros totales | no disponible (modelo base de tamano "base"; no se indica cifra exacta) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | fp16, q4f16 (4-bit weights, fp16 compute), q4 (4-bit weights, fp32 compute), mxfp4 (MXFP4, bloques de 32) |
| Idiomas soportados | mas de 90 codigos ISO, entre ellos af, ar, de, en, es, fr, it, ja, ko, pt, ru, zh y muchos mas |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`), un grafo por componente y precision (`onnx/{component}_{precision}.onnx`) |

## Arquitectura y entrenamiento

El modelo base `mixedbread-ai/mxbai-rerank-base-v2` es un cross-encoder construido sobre la arquitectura Qwen2 y especializado en text-ranking. En lugar de generar texto, el modelo puntua pares (consulta, documento) y produce una puntuacion de relevancia util para reordenar resultados. Esta conversion a ONNX conserva la arquitectura del modelo original y proporciona grafos separados por componente y precision, con pesos externos en archivos `.onnx_data` junto a cada grafo. Las variantes disponibles son fp16 (pesos y computo en float16), q4f16 (pesos de 4 bits con computo en float16), q4 (pesos de 4 bits con computo en float32) y mxfp4 (pesos en formato MXFP4 de OCP Microscaling, 4 bits en bloques de 32 con una escala compartida).

La model card de esta conversion no documenta el proceso de entrenamiento del modelo original: no se indican el numero de tokens, la composicion del dataset ni el uso de RLHF o DPO. Tampoco detalla innovaciones tecnicas adicionales mas alla de la propia cuantizacion. Los detalles de fidelity y calidad se midieron sobre el propio modelo ya convertido usando ONNX Runtime 1.29 en una RTX 4070 Ti (12 GB) y un Intel i7-8700K, con pruebas de ndcg10 en reranking bitext-fr-en y squad-en.

## Capacidades

- Reranking de texto: recibe consulta y documentos y devuelve puntuaciones de relevancia para reordenar resultados.
- Multilingue: soporta mas de 90 codigos ISO, incluyendo castellano, ingles, frances, aleman, arabe, chino, hindi, entre otros.
- Integracion via ONNX Runtime en Python, C++, C# y transformers.js.
- Ejecucion en navegador mediante ONNX Runtime Web con WebGPU (necesario onnxruntime-web 1.30 o superior) o WASM.
- Aceleracion por GPU con CUDA y por TensorRT para la variante mxfp4 (en GPUs con computo FP4).
- Compatible con `text-embeddings-inference` y endpoints de Hugging Face.
- No es un modelo generativo: no realiza tool calling, agentes, razonamiento multi-paso ni generacion libre de texto.

## Casos de uso

- Reordenado de resultados en sistemas RAG: tras una recuperacion vectorial inicial con un modelo bi-encoder, el reranker puntua cada fragmento recuperado frente a la consulta. El modelo q4f16 (348 MB) permite ejecutarlo en la misma GPU o CPU que el resto del pipeline de busqueda semantica.
- Busqueda documental empresarial: en un indice de miles de documentos internos, el reranker puede pasarse sobre los top-50 o top-100 candidatos devueltos por BM25 y mejorar la precision final sin reentrenar el indice.
- Atencion al cliente con respuestas citadas: al reordenar articulos de ayuda en funcion de la consulta del usuario, mejora la precision del fragmento empleado como contexto antes de pasarlo a un LLM generativo, reduciendo alucinaciones.
- Comercio electronico y busqueda de producto: puntuar resultados de un catalogo frente a la consulta del usuario para subir los productos mas relevantes. La licencia Apache 2.0 permite el uso comercial.
- Filtrado de contenido en pipelines de moderacion o clasificacion: usar el cross-encoder para asignar relevancia a candidatos generados por reglas heuristiques, ajustando el umbral segun ndcg o metricas de negocio.
- Procesamiento en el navegador: desplegando el grafo q4f16 con onnxruntime-web y WebGPU (runtime >= 1.30) puede ejecutarse el reranking en el cliente, utiles para busqueda local o privacy-sensitive sin envio de datos al servidor.
- Evaluacion o cotejo de hipotesis en investigacion: comparar respuestas candidatas generadas por distintos modelos frente a una pregunta de referencia, obteniendo una puntuacion comun para el ranking.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card reporta solo metricas internas de fidelity y calidad para cada variante del grafo ONNX:

| Precision | Tamano | Plataformas | Calidad (ndcg10) | Fidelidad vs float32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 990 MB | GPU, CPU, WebGPU, WASM | bitext-fr-en 100,00 %; squad-en 95,77 % | 1,000 | 7,9 consultas/s (GPU) | 1.323 MB |
| q4f16 | 348 MB | GPU, CPU, WebGPU, WASM | bitext-fr-en 99,82 %; squad-en 96,53 % | 0,984 | 7,6 consultas/s (GPU) | 715 MB |
| q4 | 737 MB | CPU, WASM | bitext-fr-en 99,48 %; squad-en 96,56 % | 0,993 | 0,057 consultas/s | 731 MB |
| mxfp4 | 463 MB | TensorRT, CPU | bitext-fr-en 99,82 %; squad-en 95,84 % | 0,982 | no medido | no medido |

Las mediciones se realizaron en una RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad es la similitud coseno frente al grafo float32, que actua como referencia y no se publica. Las metricas de calidad son ndcg10 en los datasets de reranking bitext-fr-en y squad-en. No hay cifras publicadas frente a modelos comparables.

## Requisitos de hardware

- VRAM estimada: maxima de 1.323 MB en fp16 (medicion propia del autor en carga ligera); 715 MB en q4f16; 731 MB en q4.
- GPUs recomendadas: cualquier GPU con CUDA es suficiente; en pruebas el modelo se ejecuto en una RTX 4070 Ti. La variante mxfp4 esta pensada para GPUs con computo FP4 (por ejemplo, TensorRT en hardware compatible).
- Cabe ampliamente en GPU de consumo: funciona en RTX 3060, 4070, 4090 e incluso GPUs de gama baja con 4 GB o menos, dado su reducido tamano en q4f16 (348 MB).
- Opciones de despliegue: cualquier runtime de ONNX (Python `onnxruntime`, C++, C#, `onnxruntime-web` para WebGPU/WASM), `text-embeddings-inference` y endpoints de Hugging Face.
- Latencia y throughput estimados: 7,9 consultas/s en fp16 y 7,6 consultas/s en q4f16 (GPU RTX 4070 Ti); 0,057 consultas/s en q4 en CPU. No se reportan cifras de throughput por lote.
- Nota: la variante mxfp4 no tiene todavia kernels en ONNX Runtime 1.29 para computo en 4-bit floats; su calidad se midio decodificando los pesos a float16, por lo que carece de datos de velocidad y memoria.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano aprox. | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/mxbai-rerank-base-v2-ONNX (este) | Cross-encoder ONNX para reranking | 348 MB (q4f16) / 990 MB (fp16) | no disponible | Apache 2.0 | ONNX Runtime, text-embeddings-inference, navegador |
| mixedbread-ai/mxbai-rerank-base-v2 | Cross-encoder original (referencia) | no disponible | no disponible | Apache 2.0 | safetensors, transformers |
| Otros modelos de reranking multilingues (p. ej. bge-reranker, Cohere Rerank) | Cross-encoder o API | no disponible | no disponible | varian | no disponible en la informacion proporcionada |

No se dispone de datos experimental es de comparacion frente a otros rerankers en la informacion suministrada. Cualitativamente, el principal diferencial de esta conversion es la disponibilidad de todos los formatos y precisiones en un unico repositorio y su capacidad para ejecutarse en navegador via WebGPU/WASM. El modelo original se distribuye via transformers; esta version cubre despliegues en entornos sin PyTorch (aplicaciones moviles, escritorio o web).

## Limitaciones y advertencias

- Sesgos: al heredarse del modelo base y del conjunto de datos de entrenamiento, no se documentan en la model card analisis de sesgos por idioma ni por dominio.
- Riesgo de alucinacion: aunque es un reranker y no un generador, puede asignar puntuaciones erroneas a documentos tecnicamente relacionados; las decisiones automaticas basadas en un umbral deben validarse empiricamente.
- Limitaciones de contexto: no se indica la longitud maxima de secuencia en la informacion disponible; documentos muy largos pueden requerir truncado y perder relevancia.
- Cobertura linguistica: aunque se listan mas de 90 idiomas, no se proporcionan metricas por idioma; la calidad en idiomas de bajos recursos puede ser inferior a la reportada en frances e ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, siempre que se conserve el aviso de licencia y se indique cambios si los hubiera.
- En navegador, usar `onnxruntime-web/webgpu` (>= 1.30): la importacion `onnxruntime-web` clasica aun usa el proveedor WebGPU antiguo y algunos grafos fp16 producen salidas incorrectas.
- La variante mxfp4 esta orientada a GPUs con computo FP4; en ONNX Runtime 1.29 no hay kernels para 4-bit floats, por lo que no se garantiza velocidad ni memoria hasta que el runtime y el hardware lo soporten.
- El grafo float32 de referencia no se publica; la fidelidad maxima obtenible es 1,000 (fp16).
- Medir con cargas mayores, batching distinto o el pool de memoria por defecto de ONNX Runtime incrementara el consumo de memoria respecto a las cifras reportadas.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/mxbai-rerank-base-v2-ONNX
- Modelo base: https://huggingface.co/mixedbread-ai/mxbai-rerank-base-v2

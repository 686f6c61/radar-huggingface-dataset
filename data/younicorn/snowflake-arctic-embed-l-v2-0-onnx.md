# Younicorn/snowflake-arctic-embed-l-v2.0-ONNX

## Resumen

Repositorio de grafos ONNX cuantizados del modelo de embeddings de texto Snowflake/snowflake-arctic-embed-l-v2.0, publicado por el usuario Younicorn. El modelo base es un encoder de la familia XLM-RoBERTa orientado a recuperacion de informacion (retrieval) y busqueda semantica, originalmente desarrollado por Snowflake. Este repositorio no contiene pesos en formato PyTorch ni safetensors, sino exportaciones ONNX de dicho modelo en multiples precisiones, con pesos externos adyacentes (`*.onnx_data`).

La relevancia de esta publicacion radica en que agrupa todas las precisiones en un unico repositorio (`onnx/{component}_{precision}.onnx`), de modo que cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlas directamente sin depender de PyTorch. El autor reporta mediciones de fidelidad (similitud coseno frente al grafo float32), velocidad y memoria sobre una RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. El repositorio ocupa 6,8 GB y tiene 32 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder XLM-RoBERTa (modelo base snowflake-arctic-embed-l-v2.0) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), q4, q4f16, q8, q8f16, yd-q4sf16 |
| Idiomas soportados | no disponibles (el modelo base es multilingue segun su origen, pero no se detalla en la informacion proporcionada) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Precisiones incluidas y tamano de cada una (segun la model card):

| Precision | Tamano | Ejecucion | Calidad (ndcg10) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 1.134 MB | GPU, CPU, WebGPU, WASM | bitext-fr-en 99,88 % · squad-en 87,73 % | 1363,6 queries/s (GPU) | 1.293 MB |
| fp8 | 569 MB | TensorRT, CUDA | bitext-fr-en 99,88 % · squad-en 86,86 % | no disponible | no disponible |
| int16 | 1.363 MB | NPU, CPU, WebNN, WASM | bitext-fr-en 99,88 % · squad-en 87,78 % | no disponible | no disponible |
| q4 | 1.220 MB | CPU, WASM | bitext-fr-en 99,88 % · squad-en 86,95 % | 11,5 queries/s | 1.201 MB |
| q4f16 | 700 MB | GPU, CPU, WebGPU, WASM | bitext-fr-en 100,00 % · squad-en 87,09 % | 1270,3 queries/s (GPU) | 889 MB |
| q8 | 569 MB | CPU, WASM | bitext-fr-en 99,88 % · squad-en 85,39 % | 18,9 queries/s | 333 MB |
| q8f16 | 851 MB | GPU, CPU, WASM | bitext-fr-en 99,88 % · squad-en 87,99 % | 1232,2 queries/s (GPU) | 1.033 MB |
| yd-q4sf16 | 355 MB | GPU, CPU, WASM | bitext-fr-en 100,00 % · squad-en 87,03 % | 1246,9 queries/s (GPU) | 561 MB |

## Arquitectura y entrenamiento

El modelo subyacente es un encoder XLM-RoBERTa (transformer bidireccional) especializado en embeddings de texto para recuperacion. Este repositorio no documenta el entrenamiento del modelo base: no se indican numero de tokens, composicion del dataset ni si hubo etapas de RLHF o DPO. Tampoco se describen innovaciones tecnicas del modelo original en la informacion disponible.

La aportacion tecnica de este repositorio es la exportacion a ONNX en distintas precisiones, cada una con su grafo (`onnx/{component}_{precision}.onnx`) y sus pesos externos. El autor indica que los grafos float32 son la referencia a partir de la cual se construyen las demas precisiones y que no se publican. Las variantes que perdian calidad o no aportaban nada fueron eliminadas y no aparecen listadas. La fidelidad de cada precision se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = identico). Las definiciones de cada precision son: fp16 (pesos y computo float16), fp8 (pesos y activaciones FP8 E4M3, W8A8), int16 (activaciones int16 y pesos int8, A16W8), q4 (pesos de 4 bits y computo float32), q4f16 (pesos de 4 bits y computo float16), q8 (int8 dinamico en pesos y activaciones), q8f16 (pesos de 8 bits y computo float16) e yd-q4sf16 (Youni Dynamic: 4,5 bits de media con computo float16).

## Capacidades

- Generacion de embeddings de texto para recuperacion de informacion y busqueda semantica (tarea principal del modelo base).
- Ejecucion en ONNX Runtime desde Python, C++, C# y transformers.js.
- Despliegue en GPU con CUDA, en CPU, en WebGPU, en WASM, en NPU, en WebNN y en TensorRT segun la precision elegida.
- Multilingue: el modelo base snowflake-arctic-embed-l-v2.0 es multilingue por su origen XLM-RoBERTa, aunque la informacion proporcionada no detalla la lista de idiomas.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento; se trata de un modelo de embeddings, no de un modelo generativo.

## Casos de uso

- Busqueda semantica en produccion: indexar documentos con el modelo y consultar por similitud vectorial. La precision fp16 o q8f16 permite procesar mas de 1.200 consultas por segundo en GPU, adecuado para picos de trafico.
- Recuperacion aumentada por generacion (RAG): generar embeddings de fragmentos de documentos y de consultas para alimentar un LLM con los pasajes mas relevantes. La fidelidad reportada (ndcg10 de 87,7 % en squad-en con fp16) respalda esta aplicacion.
- Busqueda multilingue: el modelo base XLM-RoBERTa permite recuperar documentos en un idioma a partir de consultas en otro; la model card reporta ndcg10 de 99,88 % en el conjunto bitext-fr-en con casi todas las precisiones.
- Clasificacion y deduplicacion de contenido: usar los embeddings como caracteristicas para agrupar documentos similares o detectar duplicados, ejecutandose en CPU con q8 (333 MB de memoria) cuando no hay GPU.
- Despliegue en navegador o en el borde: las variantes WASM y WebGPU (q4f16, q8f16, yd-q4sf16) permiten busqueda semantica en cliente sin servidor, con tamanos de 355 a 851 MB.
- Inferencia en dispositivos con NPU: la precision int16 (A16W8) esta pensada para NPU y WebNN, util en portatiles o dispositivos embebidos.
- Servicio de embeddings de alto rendimiento con TensorRT: la precision fp8 (569 MB) esta orientada a TensorRT y CUDA para maximizar throughput en GPU.
- Integracion en pipelines .NET o C++: al ser grafos ONNX con pesos externos, cualquier programa ONNX Runtime puede cargarlos sin dependencia de PyTorch.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados en la informacion disponible son las mediciones de la model card sobre una RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29, ya recogidas en la tabla de especificaciones. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 561 MB (yd-q4sf16) y 1.293 MB (fp16) segun la precision, medidos como memoria del proceso en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime consume mas.
- GPU recomendadas: el autor midio sobre una NVIDIA RTX 4070 Ti (12 GB); fp8 requiere TensorRT o CUDA. Cualquier GPU con CUDA puede ejecutar las variantes GPU.
- Cabe en GPU de consumo: si, con margen amplio; la variante mas grande (fp16) usa 1.293 MB de memoria, por lo que cabe en cualquier GPU consumer moderna.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js) en GPU CUDA, CPU, WebGPU, WASM, NPU, WebNN y TensorRT, segun la precision.
- Latencia y throughput: 1.363,6 queries/s en GPU con fp16, 1.270,3 con q4f16, 1.232,2 con q8f16 y 1.246,9 con yd-q4sf16; en CPU, 11,5 queries/s con q4 y 18,9 queries/s con q8.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia, el propio modelo base Snowflake/snowflake-arctic-embed-l-v2.0 es la alternativa directa en formato PyTorch/safetensors, mientras que este repositorio ofrece las mismas capacidades en ONNX cuantizado.

| Modelo | Formato | Precisiones | Licencia | Disponibilidad |
|---|---|---|---|---|
| Younicorn/snowflake-arctic-embed-l-v2.0-ONNX | ONNX | 8 (fp16 a yd-q4sf16) | apache-2.0 | Hugging Face |
| Snowflake/snowflake-arctic-embed-l-v2.0 | PyTorch/safetensors | no disponible | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no produce texto, razonamiento ni codigo.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos en la informacion disponible; al ser un encoder de recuperacion, el riesgo principal es recuperar pasajes irrelevantes.
- La lista de idiomas soportados no esta detallada en la informacion proporcionada.
- Los grafos float32 de referencia no se publican; las mediciones de calidad son relativas a ese grafo no disponible.
- Las mediciones de velocidad y memoria corresponden a un entorno concreto (RTX 4070 Ti, i7-8700K, ONNX Runtime 1.29) y a carga ligera; no son extrapolables sin validacion.
- La licencia apache-2.0 permite uso comercial, pero se hereda del modelo base; conviene verificar los terminos del modelo original.
- El repositorio tiene muy poca traccion (32 descargas, 0 likes) y fue creado en diciembre de 2026; no hay garantia de mantenimiento.
- Algunas celdas de velocidad y memoria estan vacias en la model card porque no se midieron en las condiciones propias de esa precision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/snowflake-arctic-embed-l-v2.0-ONNX
- Modelo base: https://huggingface.co/Snowflake/snowflake-arctic-embed-l-v2.0

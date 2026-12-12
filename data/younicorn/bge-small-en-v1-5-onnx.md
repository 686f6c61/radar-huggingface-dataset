# Younicorn/bge-small-en-v1.5-ONNX

## Resumen

Younicorn/bge-small-en-v1.5-ONNX es una redistribución en formato ONNX del modelo de embeddings BAAI/bge-small-en-v1.5, publicado por el usuario Younicorn. El modelo original, desarrollado por el Beijing Academy of Artificial Intelligence (BAAI), es un transformer BERT de pequeno tamano especializado en generacion de embeddings para recuperacion de informacion (retrieval), similitud semantica y tareas de ranking. Esta version no altera los pesos conceptualmente: empaqueta el mismo modelo base en grafos ONNX con varias precisiones (fp16, fp8, int16, q8f16 y una cuantizacion dinamica propia de 4.5 bits), lo que permite ejecutarlo en ONNX Runtime desde Python, C++, C#, WebGPU o transformers.js sin depender de PyTorch.

La relevancia de esta publicacion es practica: concentra en un unico repositorio todas las precisiones del modelo con pesos externos (`*.onnx_data`), de modo que un mismo pipeline puede elegir el grafo segun el hardware disponible (GPU, NPU, CPU o WebAssembly) sin reexportar el modelo. El autor reporta metricas de calidad (nDCG@10 en retrieval sobre bitext-fr-en y squad-en) y de rendimiento medidas en una RTX 4070 Ti, lo que facilita la seleccion de variante.

El repositorio tiene un tamano de 0.2 GB, licencia MIT (heredada del modelo base) y no registra descargas ni likes en el momento de la consulta. No se proporcionan datos sobre composicion del dataset de entrenamiento original ni sobre el proceso de cuantizacion mas alla de la descripcion de cada precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder), modelo base BAAI/bge-small-en-v1.5 |
| Parametros totales | no disponible (el modelo base bge-small-en-v1.5 tiene ~33M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q8f16 (pesos 8 bits, computo fp16), yd-q4sf16 (Youni Dynamic, 4.5 bits de media, computo fp16) |
| Idiomas soportados | no disponible (el modelo base esta orientado a ingles) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es BAAI/bge-small-en-v1.5, un encoder transformer de tipo BERT de la familia BGE (BAAI General Embedding), disenado para producir representaciones densas de frases y pasajes. Esta version ONNX no reentrena ni modifica el modelo: exporta los grafos a ONNX Runtime y genera variantes cuantizadas. El autor indica que los grafos float32 son la referencia a partir de la cual se construyen las demas precisiones y que no se publican; las variantes que perdian calidad fueron descartadas y no se listan.

La innovacion tecnica de esta publicacion es la cuantizacion `yd-q4sf16` (Youni Dynamic), que promedia 4.5 bits por peso manteniendo computo en float16 y alcanza 27 MB de tamano con una perdida de calidad medida de aproximadamente 1.5 puntos de nDCG@10 en bitext-fr-en respecto a fp16. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO; esos detalles corresponden a la model card original de BAAI, no incluida en la informacion proporcionada.

## Capacidades

- Generacion de embeddings densos para frases y pasajes, orientados a retrieval y similitud semantica.
- Busqueda semantica y recuperacion de documentos (el autor reporta nDCG@10 en retrieval sobre bitext-fr-en y squad-en).
- Ranking y re-ranking de candidatos en pipelines de RAG.
- Clustering y deduplicacion de textos por similitud coseno.
- Ejecucion multiplataforma via ONNX Runtime: Python, C++, C#, WebGPU, WebAssembly y transformers.js.
- Seleccion de precision segun hardware: GPU (fp16, fp8, q8f16), NPU (int16), CPU y wasm (q8f16, yd-q4sf16).
- No soporta generacion de texto, tool calling, agentes ni vision: es un modelo de embeddings, no un modelo generativo.

## Casos de uso

- Busqueda semantica en produccion: indexar documentos con el grafo `q8f16` o `yd-q4sf16` en CPU y consultar con `fp16` en GPU, usando la misma API de ONNX Runtime y sin dependencia de PyTorch.
- RAG sobre documentacion tecnica: generar embeddings de chunks y de la consulta del usuario con la variante `fp16` (nDCG@10 de 82.02 % en squad-en) para recuperar pasajes relevantes antes de pasarlos a un LLM generativo.
- Deduplicacion de catalogos: comparar embeddings de titulos y descripciones de productos con similitud coseno; la variante `yd-q4sf16` de 27 MB permite procesar lotes grandes en CPU con perdida de calidad acotada.
- Busqueda en el navegador: desplegar el grafo `q8f16` o `yd-q4sf16` mediante transformers.js/WebAssembly para busqueda semantica local sin enviar datos a un servidor.
- Clasificacion y clustering de tickets de soporte: agrupar incidencias por similitud de embeddings y enrutarlas a equipos especializados, ejecutando el modelo en una NPU con la variante `int16`.
- Filtrado previo en pipelines de moderacion: calcular similitud entre mensajes y una lista de patrones conocidos para priorizar revision humana, con throughput alto en GPU (hasta 7651 items/s en q8f16 segun el autor).
- Evaluacion de similitud entre pares de frases en tareas multilingues de recuperacion (el autor reporta resultados en bitext-fr-en, aunque el modelo base esta orientado a ingles).

## Benchmarks y rendimiento

Datos reportados por el autor en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo las precisiones indicadas como solo CPU. La calidad se mide como nDCG@10 en retrieval (mayor es mejor).

| Precision | Tamano | Ejecuta en | bitext-fr-en nDCG@10 | squad-en nDCG@10 | Velocidad (items/s) | VRAM |
|---|---|---|---|---|---|---|
| fp16 | 67 MB | GPU, WebGPU | 72.31 % | 82.02 % | 7102.5 | 467 MB |
| fp8 | 34 MB | CUDA, TensorRT | 71.99 % | 81.64 % | 5890.3 | 723 MB |
| int16 | 70 MB | NPU | 72.21 % | 81.82 % | 122.7 | 799 MB |
| q8f16 | 47 MB | GPU, wasm | 72.27 % | 82.05 % | 7651.4 | 437 MB |
| yd-q4sf16 | 27 MB | GPU, CPU, wasm | 70.80 % | 82.11 % | 6564.2 | 363 MB |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, MTEB) para esta version ONNX; los datos anteriores son los unicos reportados por el autor.

## Requisitos de hardware

- VRAM estimada: entre 363 MB (yd-q4sf16) y 799 MB (int16) segun las mediciones del autor en RTX 4070 Ti; el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA para fp16/fp8/q8f16; TensorRT para fp8; el autor midio en una RTX 4070 Ti de 12 GB.
- GPU consumer: si, cabe en GTX/RTX de gama media y baja; tambien en iGPU via WebGPU con las variantes adecuadas.
- NPU: la variante `int16` esta pensada para aceleradores NPU.
- CPU y navegador: `q8f16` y `yd-q4sf16` funcionan en CPU y WebAssembly; `yd-q4sf16` requiere WebGPU solo cuando ningun MatMul esta a 8 bits.
- Despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT para fp8; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un encoder de embeddings).
- Latencia y throughput: hasta 7651.4 items/s con q8f16 en la GPU medida; 122.7 items/s con int16 en NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/bge-small-en-v1.5-ONNX | no disponible (base ~33M) | no disponible | ONNX (multiples precisiones) | MIT | Hugging Face |
| BAAI/bge-small-en-v1.5 | no disponible (base ~33M) | no disponible | safetensors/PyTorch | MIT | Hugging Face |
| Otras variantes ONNX de bge-small-en-v1.5 | no disponible | no disponible | ONNX | MIT | Hugging Face |

No se dispone en la informacion proporcionada de datos de rendimiento de los modelos comparables ni de alternativas de la misma categoria con metricas verificables; la comparativa se limita a lo anterior.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- El modelo base esta orientado al ingles; los resultados en bitext-fr-en son del autor y no garantizan un rendimiento multilingue general.
- La cuantizacion yd-q4sf16 pierde aproximadamente 1.5 puntos de nDCG@10 en bitext-fr-en respecto a fp16; validar la variante elegida sobre el dominio propio antes de produccion.
- No se publican los grafos float32 de referencia, lo que dificulta reproducir la fidelidad declarada.
- Riesgo de sesgos heredados del corpus de entrenamiento original de BAAI, no documentado en esta ficha.
- El repositorio no registra descargas ni likes y fue creado en diciembre de 2026; no hay evidencia de mantenimiento ni de validacion independiente.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base BAAI/bge-small-en-v1.5.
- No se dispone de informacion sobre latencia en CPU ni en NPU mas alla de los datos del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/bge-small-en-v1.5-ONNX
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5

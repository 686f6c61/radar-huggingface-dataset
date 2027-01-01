# Younicorn/ettin-reranker-68m-v1-ONNX

## Resumen

Younicorn/ettin-reranker-68m-v1-ONNX es un paquete de grafos ONNX cuantizados del cross-encoder `cross-encoder/ettin-reranker-68m-v1`, un modelo de reranking de 68 millones de parametros basado en ModernBERT y entrenado para puntuar pares consulta-documento en tareas de recuperacion de informacion. El autor, Younicorn, publica todas las precisiones en un unico repositorio bajo la ruta `onnx/{component}_{precision}.onnx`, con los pesos externos anexos en ficheros `*.onnx_data`, de modo que cualquier programa que use ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente.

El modelo resuelve la segunda fase de un pipeline RAG: dado un conjunto de candidatos recuperados por un retriever, el cross-encoder evalua conjuntamente consulta y documento y devuelve una puntuacion de relevancia mas precisa que una similitud vectorial. La version en ONNX anade ocho precisiones distintas (fp16, fp8, int16, int8, yd-q4sf16, q4f16, q4 y mxfp4) que reducen el tamano del artefacto desde 147 MB hasta 43 MB, pensadas para despliegues en GPU de consumo, CPU, WebGPU, WASM y aceleradores TensorRT o NPU.

Su relevancia actual es practica: mantiene el rendimiento del modelo base (ndcg10 del 96,8-96,9 % en el conjunto squad-en) mientras permite ejecutar el reranker en navegador mediante onnxruntime-web 1.30 o mas y en entornos sin GPU dedicada. El repositorio ocupa 1,3 GB en total y la licencia es Apache 2.0, la misma del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ModernBERT (cross-encoder para text-ranking) |
| Parametros totales | 68 millones (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 estatico (W8A8), yd-q4sf16 (Youni Dynamic ~4,5 bits), q4f16, q4, mxfp4 (MXFP4, bloques de 32) |
| Idiomas soportados | ingles (`en` en los metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Libreria | onnx |
| Funcion de perdida | MSELoss |
| Tamano del dataset | 143.393.475 (segun metadatos) |
| Tamano del repositorio | 1,3 GB |
| Pipeline | text-ranking |
| Compatibilidad | text-embeddings-inference, endpoints compatibles |

## Arquitectura y entrenamiento

El componente base es `cross-encoder/ettin-reranker-68m-v1`, un cross-encoder construido sobre ModernBERT que procesa conjuntamente la consulta y el documento para producir una puntuacion de relevancia. Al ser un cross-encoder, no genera representaciones independientes reutilizables, sino que se invoca una vez por par, lo que le da mayor precision a costa de mayor coste computacional que un bi-encoder. Los metadatos del modelo indican que se entreno con una funcion de perdida MSE y sobre un conjunto de datos de aproximadamente 143 millones de muestras.

Esta version concreta no es un reentrenamiento sino un proceso de exportacion y cuantizacion: los grafos float32 de referencia no se publican y se generan a partir de ellos los grafos en cada precision. El autor documenta que las variantes que perdian calidad o no aportaban beneficio fueron descartadas y no aparecen listadas. La fidelidad medida es la similitud coseno de las salidas frente al grafo float32 sobre entradas reales, con valores entre 1,000 (fp16) y 0,988 (q4). La precision `yd-q4sf16` (Youni Dynamic) promedia 4,5 bits con computo en float16, y `mxfp4` almacena pesos como floats de 4 bits en bloques de 32 con una escala compartida segun el estandar OCP Microscaling.

## Capacidades

- Reranking de pasajes: puntua pares consulta-documento para reordenar los resultados de un retriever inicial en pipelines de busqueda y RAG.
- Scoring en lote: admite lotes de pares para amortizar costes en fases de reranking tras BM25 o busqueda vectorial.
- Ejecucion en navegador: funciona con onnxruntime-web 1.30 o superior mediante el proveedor WebGPU (`executionProviders: ["webgpu"]`) o por WASM. Las capas de 8 bits (`yd-q4sf16`) solo cargan con la importacion `onnxruntime-web/webgpu`.
- Despliegue en multiplataforma: los grafos se cargan desde Python, C++, C# y transformers.js sin modificar el modelo, al ser ONNX estandar.
- Compatibilidad con text-embeddings-inference y endpoints, segun los tags del repositorio.
- Aceleracion especifica: `fp8` orientado a TensorRT y CUDA; `int16` e `int8` para NPU, TensorRT, CPU, WebNN y WASM; `mxfp4` para GPUs con computo FP4.
- Idiomas: ingles (`language: ["en"]`).

## Casos de uso

- Reranking en pipelines RAG: tras recuperar con un retriever vectorial los 50-100 candidatos mas cercanos, el cross-encoder reordena por relevancia real usando su puntuacion conjunta consulta-documento, lo que reduce alucinaciones al pasar al LLM solo los pasajes mas pertinentes.
- Busqueda empresarial de documentacion: integrar el modelo en un buscador interno que combine BM25 con reranking; la variante `int8` (70 MB, 15 runs/s en CPU) permite ejecutarlo en servidores sin GPU.
- Asistentes de atencion al cliente con base de conocimiento: seleccionar la respuesta o articulo mas adecuado entre los recuperados antes de generar una contestacion, y devolver la puntuacion al usuario o a un sistema de derivacion.
- Extension de navegador o aplicacion web con reranking local: con `yd-q4sf16` (43 MB) y `onnxruntime-web/webgpu` el reranking puede ejecutarse en el cliente sin enviar consultas a un servidor, reduciendo latencia y coste de privacidad.
- Evaluacion de pares en pipelines de anotacion: puntuar pares consulta-documento en lotes para filtrar candidatos antes de revision humana, usando `q4f16` (52 MB, 45,2 runs/s en GPU) sobre una RTX de consumo.
- Clasificacion de relevancia de resultados en motores de busqueda de codigo o foros: ordenar fragmentos de documentacion, issues o hilos de soporte dado un titulo como consulta.
- Experimentacion academica con rerankers eficientes: comparar fidelidades y velocidades de las distintas precisiones publicadas en un mismo repositorio para decidir el equilibrio precision-coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta calidad de reranking en el conjunto squad-en (ndcg10) y metricas de despliegue medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Plataformas | ndcg10 squad-en | Fidelidad vs float32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 137 MB | GPU, CPU, WebGPU, WASM | 96,80 % | 1,000 | 80,6 runs/s (GPU) | 349 MB |
| fp8 | 69 MB | TensorRT, CUDA | 96,89 % | 0,999 | 132,2 runs/s | 256 MB |
| int16 | 147 MB | NPU, CPU, WebNN, WASM | 96,33 % | 0,999 | no disponible | no disponible |
| int8 | 70 MB | NPU, TensorRT, CPU, WebNN, WASM | no disponible | 0,994 | 15,0 runs/s (CPU) | 109 MB |
| yd-q4sf16 | 43 MB | GPU, CPU, WebGPU, WASM | 96,94 % | 0,997 | 78,3 runs/s (GPU) | 249 MB |
| q4f16 | 52 MB | GPU, CPU, WebGPU, WASM | 96,94 % | 0,997 | 45,2 runs/s (GPU) | 257 MB |
| q4 | 126 MB | CPU, WASM | 96,90 % | 0,988 | 25,5 runs/s | 139 MB |
| mxfp4 | 75 MB | TensorRT, CPU | 96,74 % | 0,990 | no disponible | no disponible |

Notas del autor: una "run" es una llamada de todos los componentes sobre entradas grabadas; la velocidad y memoria de `fp8` se derivan de la ganancia sobre `fp16` en TensorRT; la calidad de `mxfp4` se midio decodificando sus pesos a float16 porque ONNX Runtime 1.29 no dispone de kernel de computo FP4 en la maquina de pruebas. Los grafos float32 de referencia no se publican.

## Requisitos de hardware

- VRAM en inferencia: el modelo activo ocupa menos de 400 MB con `fp16` a carga ligera (349 MB segun el autor) y entre 109 y 257 MB en las variantes cuantizadas; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU de consumo: cabe ampliamente en cualquier GPU con 4 GB o mas; las mediciones del autor se hicieron en una RTX 4070 Ti (12 GB). La `yd-q4sf16` alcanza 78,3 runs/s y `fp16` 80,6 runs/s en esa GPU.
- GPU de datacenter: no se reportan mediciones en A100, H100 u otras GPUs profesionales; `fp8` con TensorRT y `mxfp4` en GPUs con computo FP4 son las variantes orientadas a aceleradores avanzados.
- CPU: `int8` ejecuta 15,0 runs/s con 109 MB de memoria, y `q4` 25,5 runs/s con 139 MB; ambos funcionan solo en procesador o WASM.
- WebGPU / WASM: requieren onnxruntime-web 1.30 o superior para el proveedor WebGPU correcto; las capas de 8 bits (`yd-q4sf16`) fallan con la importacion antigua (`onnxruntime-web`).
- NPU: las variantes `int16` e `int8` estan pensadas para NPU, WebNN y TensorRT; no hay velocidades publicadas en estas plataformas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, JS), transformers.js, text-embeddings-inference y endpoints compatibles; no se documenta soporte directo en vLLM, llama.cpp u Ollama para grafos ONNX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad squad-en | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/ettin-reranker-68m-v1-ONNX | 68 M | no disponible | ndcg10 96,8-96,9 % | Apache 2.0 | ONNX (multiples precisiones) |
| cross-encoder/ettin-reranker-68m-v1 | 68 M | no disponible | ndcg10 96,80 % (fp16) | Apache 2.0 | safetensors (formato original del modelo base) |
| Otros rerankers de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa relevante es frente al propio modelo base: esta version en ONNX ofrece fidelidad practicamente identica (similitud coseno 0,997-1,000 en las variantes mas precisas) con tamanos entre 43 y 147 MB, y permite ejecucion en GPU, CPU, WebGPU, WASM y NPU sin depender de PyTorch. No se han identificado en la informacion disponible otros rerankers comparables de 68 M con fines de comparacion tabulada.

## Limitaciones y advertencias

- Solo ingles: los metadatos declaran `en` como unico idioma. No hay soporte multilingue documentado.
- Es un cross-encoder: el coste de inferencia escala con el numero de pares consulta-documento, por lo que no debe usarse como retriever primario sobre corpus grandes sin una fase previa de recuperacion.
- Riesgo de alucinacion de relevancia: la puntuacion es una estimacion; en dominios muy especializados o con consultas ambiguas pueden aparecer falsos positivos o negativos, y se recomienda calibrar el umbral con datos propios.
- Longitud de contexto no publicada: no se conoce el maximo de tokens de entrada efectivo del modelo base en esta ficha; documentos largos podrian truncarse si se superan los limites del modelo subyacente.
- En navegador se exige onnxruntime-web 1.30 o superior; con la importacion antigua `onnxruntime-web` ciertos grafos `fp16` dan salidas incorrectas y las capas de 8 bits no cargan.
- `mxfp4` no dispone de kernel FP4 en ONNX Runtime 1.29: no hay velocidad ni memoria medidas, y su uso requiere GPUs con computo FP4; las pruebas de calidad se hicieron con pesos decodificados a float16.
- La velocidad de `fp8` es una extrapolacion de la ganancia medida en TensorRT sobre `fp16`, no una medicion directa de la fila.
- La memoria reportada es a carga ligera; con lotes grandes o pools de memoria predeterminados de ONNX Runtime, el consumo crece.
- Licencia Apache 2.0: permite uso comercial y modificacion con las obligaciones de atribucion y redistribucion de la licencia; no se han documentado restricciones adicionales del autor.
- Los grafos float32 de referencia no se publican, por lo que no se puede reproducir la comparacion de fidelidad sin reexportar desde el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/ettin-reranker-68m-v1-ONNX
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-68m-v1
- ONNX Runtime Web (para navegador, 1.30 o superior): https://onnxruntime.ai/docs/tutorials/web/ (referencia mencionada en la model card; no se facilito URL explicita)
- No se encontraron papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.

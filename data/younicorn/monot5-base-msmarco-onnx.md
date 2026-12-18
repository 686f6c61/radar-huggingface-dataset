# Younicorn/monot5-base-msmarco-ONNX

## Resumen

`Younicorn/monot5-base-msmarco-ONNX` es una conversion a ONNX del modelo de reranking `castorini/monot5-base-msmarco`, un T5-base afinado para la tarea de *text-ranking* (reordenacion de pasajes candidatos dada una consulta). El autor, Younicorn, publica en un unico repositorio los grafos ONNX en multiples precisiones (fp16, fp8, int16, q8, q4bf16, mxfp4 y una variante propietaria denominada yd-q4sbf16), con pesos externos en ficheros `*.onnx_data` adyacentes.

El objetivo es facilitar el despliegue del reranker en entornos heterogeneos: GPU con CUDA/TensorRT, CPU, NPU, WebNN, WebGPU y WASM, cargandolo directamente desde ONNX Runtime en Python, C++, C# o transformers.js. La relevancia actual radica en que el reranking es una pieza critica en pipelines RAG y de busqueda, y disponer de variantes cuantizadas de 183-317 MB permite ejecutarlo en hardware modesto o incluso en el navegador.

El repositorio ocupa 2.4 GB, tiene 82 descargas y 0 likes en el momento de la consulta, y se publico en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (encoder-decoder transformer) |
| Parametros totales | no disponible (modelo base T5-base, ~220M en el original; no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), q8 (int8 dinamico), yd-q4sbf16 (4.5 bits medios, compute bf16), q4bf16 (4 bits, compute bf16), mxfp4 (MXFP4, bloques de 32) |
| Idiomas soportados | no disponibles |
| Licencia | other (base-model-licence, heredada de castorini/monot5-base-msmarco) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es `castorini/monot5-base-msmarco`, un T5-base adaptado a la tarea de ranking mediante formulacion text2text: dado un par consulta-pasaje se genera una puntuacion de relevancia como texto ("true"/"false" o similar segun la formulacion original de monoT5). Esta variante ONNX no modifica la arquitectura ni el entrenamiento del original; unicamente exporta los grafos y aplica distintos esquemas de cuantizacion. Los grafos en float32 que sirven de referencia no se publican.

Las precisiones se generaron y midieron con ONNX Runtime 1.29 sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K. La fidelidad se reporta como similitud coseno frente al grafo float32 sobre entradas reales. La variante `mxfp4` almacena pesos como floats de 4 bits en bloques de 32 con una escala compartida (OCP Microscaling); en la maquina de pruebas no habia kernel para computar FP4, por lo que su calidad se midio decodificando los pesos a float16. La variante `yd-q4sbf16` es una cuantizacion dinamica propia del autor con 4.5 bits de media y computo en bfloat16.

## Capacidades

- Reranking de pasajes: puntua la relevancia de un pasaje respecto a una consulta, en el pipeline `text-ranking`.
- Generacion de texto text2text: heredada de la formulacion T5 del modelo base.
- Ejecucion multiplataforma via ONNX Runtime: Python, C++, C#, transformers.js, WebGPU (onnxruntime-web 1.30+) y WASM.
- Soporte de multiples precisiones en un mismo repositorio, seleccionables segun el hardware destino.
- No dispone de tool calling, modo agente, vision ni audio (no documentado).
- Capacidades multilingues: no disponibles (el modelo base es principalmente ingles, pero no se confirma en la informacion proporcionada).

## Casos de uso

- Reranking en pipelines RAG: tras una recuperacion inicial con un retriever (BM25 o embeddings), el modelo reordena los pasajes candidatos para mejorar la precision del contexto entregado al LLM. La variante `fp16` ofrece ~10.3 queries/s en GPU con ndcg10 de 95.74 % en squad-en.
- Busqueda empresarial en CPU: la variante `q8` (273 MB, 291 MB de memoria) permite desplegar el reranker en servidores sin GPU, a costa de ~0.25 queries/s.
- Reranking en el navegador: las variantes `fp16` (WebGPU/WASM) e `int16` (WebNN/WASM) permiten ejecutar el modelo en cliente con onnxruntime-web 1.30+, util para busqueda local o privacidad por diseno.
- Servicio de alta concurrencia en GPU: `fp8` en TensorRT/CUDA reduce el tamano a 206 MB con fidelidad 1.000 frente a float32 y ~10.8 queries/s, adecuado para despliegues con muchas consultas.
- Despliegue en NPU: la variante `int16` esta orientada a NPU y WebNN, con ndcg10 de 95.92 %, para dispositivos edge con acelerador neuronal.
- Evaluacion de relevancia en pipelines de datos: usar el modelo para puntuar y filtrar pares consulta-documento en la construccion de datasets o en la validacion de resultados de busqueda.
- Integracion en aplicaciones .NET o C++: al ser grafos ONNX estandar, se cargan directamente desde el runtime nativo sin dependencias de Python.

## Benchmarks y rendimiento

Datos publicados en la model card (medidos en RTX 4070 Ti 12 GB e i7-8700K con ONNX Runtime 1.29; calidad = ndcg10 en squad-en o fidelidad coseno frente a float32):

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 772 MB | GPU, CPU, WebGPU, WASM | ndcg10 95.74 % | 10.3 queries/s (GPU) | 1,045 MB |
| fp8 | 206 MB | TensorRT, CUDA | fidelidad 1.000 | 10.8 queries/s | 843 MB |
| int16 | 423 MB | NPU, CPU, WebNN, WASM | ndcg10 95.92 % | no disponible | no disponible |
| q8 | 273 MB | CPU, WASM | ndcg10 95.99 % | 0.25 queries/s | 291 MB |
| yd-q4sbf16 | 183 MB | CUDA | ndcg10 95.22 % | 10.0 queries/s | 417 MB |
| q4bf16 | 225 MB | CUDA | ndcg10 95.59 % | 10.0 queries/s | 461 MB |
| mxfp4 | 317 MB | TensorRT, CPU | ndcg10 95.71 % | no disponible | no disponible |

Notas de la model card: la velocidad y memoria de `fp8` son su ganancia sobre `fp16` en TensorRT aplicada a la fila `fp16`; la memoria medida es la del proceso en carga ligera. No hay `encoder_model` en `fp8` (usar el de `fp16`).

## Requisitos de hardware

- VRAM/memoria segun precision: desde 183 MB (`yd-q4sbf16`) hasta 772 MB (`fp16`) de pesos; memoria de proceso medida entre 291 MB (`q8`) y 1,045 MB (`fp16`).
- GPU recomendadas: RTX 4070 Ti (usada en las mediciones); cualquier GPU con CUDA para `fp16`, `fp8`, `yd-q4sbf16` y `q4bf16`; TensorRT para `fp8` y `mxfp4`.
- Consumer GPU: si, cabe holgadamente en cualquier GPU consumer moderna (12 GB o menos) e incluso en iGPU via WebGPU/WASM.
- CPU: `q8` (0.25 queries/s) e `int16` son las opciones para CPU; `fp16` tambien puede ejecutarse en CPU.
- NPU/WebNN: `int16` es la variante disenada para estos aceleradores.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web 1.30+ (WebGPU/WASM), transformers.js, TensorRT.
- Latencia/throughput: ~10 queries/s en GPU para las variantes de 4-16 bits; ~0.25 queries/s en CPU con `q8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (squad-en ndcg10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| monot5-base-msmarco-ONNX (este) | T5-base (~220M, no confirmado) | no disponible | 95.22-95.99 % segun precision | other (base-model-licence) | ONNX, multiples precisiones |
| castorini/monot5-base-msmarco (base) | T5-base | no disponible | referencia float32 (no publicada) | base-model-licence | PyTorch/Transformers |
| Otros rerankers comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Licencia heredada del modelo base (`base-model-licence`, enlazada a castorini/monot5-base-msmarco): es necesario revisar los terminos del modelo base antes de uso comercial.
- La calidad se ha medido unicamente en squad-en (ndcg10); no hay datos de otros dominios ni idiomas.
- El modelo base es principalmente para ingles; no se confirma soporte multilingue.
- `fp8` no incluye `encoder_model`: hay que usar el de `fp16`.
- `mxfp4` no tiene kernel de computo FP4 en ONNX Runtime 1.29 en la maquina de pruebas; su velocidad y memoria no estan medidas y esta pensado para GPUs con computo FP4.
- En navegador, la importacion `onnxruntime-web` estandar usa el proveedor WebGPU antiguo y puede dar salidas incorrectas con algunos grafos `fp16`; hay que importar `onnxruntime-web/webgpu` (1.30+) y usar `executionProviders: ["webgpu"]`.
- La memoria medida corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la fidelidad coseno localmente sin generarlos.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; al ser un reranker, el riesgo se manifiesta como puntuaciones erroneas en pares consulta-pasaje.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/monot5-base-msmarco-ONNX
- Modelo base: https://huggingface.co/castorini/monot5-base-msmarco
- Licencia (enlazada en la model card): https://huggingface.co/castorini/monot5-base-msmarco

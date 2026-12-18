# Younicorn/pplx-embed-v2-late-0.6b-ONNX

## Resumen

pplx-embed-v2-late-0.6b-ONNX es la conversion a formato ONNX del modelo de embeddings `perplexity-ai/pplx-embed-v2-late-0.6b`, publicado por el usuario Younicorn. Se trata de un modelo de extraccion de caracteristicas (feature-extraction) orientado a similitud de frases y reranking, con arquitectura basada en Qwen3.5 y aproximadamente 0.6 mil millones de parametros, disenado para tareas de recuperacion de informacion multilingue evaluadas en MTEB.

La relevancia de este repositorio radica en que empaqueta en un unico lugar ocho precisiones cuantizadas distintas (desde fp16 hasta mxfp4, pasando por int8, q8, q4 y variantes dinamicas), lo que permite ejecutar el mismo modelo en GPU, CPU, NPU, TensorRT y navegador (WebGPU y WASM) sin cambiar de codigo. El autor proporciona mediciones de fidelidad (similitud coseno frente al grafo float32), velocidad y memoria sobre un equipo concreto, lo que facilita la seleccion de la precision adecuada segun el hardware disponible.

El modelo hereda la licencia MIT del modelo base y esta pensado para cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3.5 (transformer), tarea de extraccion de caracteristicas / embeddings |
| Parametros totales | Aproximadamente 0.6 mil millones (segun el nombre del modelo base) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 (W8A8 estatico), q8 (int8 dinamico), yd-q4sf16 (4.5 bits promedio, computo fp16), q4f16 (pesos 4 bits, computo fp16), q4 (pesos 4 bits, computo fp32), mxfp4 (flotantes de 4 bits en bloques de 32) |
| Idiomas soportados | Multilingue (etiqueta `multilingual` en la model card; lista concreta no disponible) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es `perplexity-ai/pplx-embed-v2-late-0.6b`, construido sobre la familia Qwen3.5 y orientado a generacion de embeddings para similitud de frases y reranking. El repositorio de Younicorn no entrena un modelo nuevo: exporta los grafos a ONNX y genera ocho variantes de precision, cada una en `onnx/{component}_{precision}.onnx` con sus pesos externos adyacentes.

Las precisiones disponibles cubren un rango amplio de compromisos entre calidad y coste computacional. `fp16` usa pesos y computo en float16; `int16` combina activaciones int16 con pesos int8 (A16W8); `int8` emplea cuantizacion estatica W8A8; `q8` es int8 dinamico; `yd-q4sf16` (Youni Dynamic) usa 4.5 bits de media con computo fp16; `q4f16` usa pesos de 4 bits con computo fp16; `q4` usa pesos de 4 bits con computo fp32; y `mxfp4` emplea flotantes de 4 bits en bloques de 32 con una escala compartida (OCP Microscaling). Las variantes que perdian calidad o no aportaban nada fueron eliminadas. Los grafos float32 de referencia no se publican.

La fidelidad se mide como similitud coseno frente al grafo float32 sobre entradas reales (1 = identico). En reranking bitext-fr-en los valores de ndcg10 oscilan entre 99.38 % (fp16) y 99.82 % (int16, q4f16, q4); en reranking squad-en entre 96.61 % (yd-q4sf16) y 97.04 % (int8).

## Capacidades

- Generacion de embeddings de frases para similitud semantica y recuperacion de informacion.
- Reranking de pares consulta-documento (evaluado en bitext-fr-en y squad-en).
- Soporte multilingue (etiqueta `multilingual`; lista de idiomas concreta no disponible).
- Ejecucion en multiples backends mediante ONNX Runtime: GPU con CUDA, CPU, NPU, TensorRT, WebNN y WASM.
- Ejecucion en navegador mediante onnxruntime-web 1.30 o superior (WebGPU y WASM).
- Carga directa desde Python, C++, C# y transformers.js.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Busqueda semantica en produccion: el modelo genera embeddings para indexar y consultar documentos; con 0.6 B de parametros y variantes q8 (496 MB) o q4f16 (645 MB) puede desplegarse en servidores modestos o incluso en navegador.
- Reranking de resultados de recuperacion: la model card reporta ndcg10 de 99.38-99.82 % en bitext-fr-en y 96.61-97.04 % en squad-en, adecuado como segunda etapa tras un retriever inicial.
- Busqueda en navegador sin backend: las variantes WASM y WebGPU permiten ejecutar el modelo en cliente con onnxruntime-web 1.30+, util para aplicaciones web que no quieren enviar datos a un servidor.
- Despliegue en edge o NPU: las variantes int16 e int8 estan pensadas para NPU, WebNN y TensorRT, lo que facilita integrar embeddings en dispositivos con aceleradores dedicados.
- Clasificacion y agrupamiento de textos por similitud: los embeddings permiten clustering de documentos o deteccion de duplicados en pipelines multilingues.
- Sistemas de recomendacion basados en contenido: comparar embeddings de items y consultas para recuperar candidatos relevantes.
- Filtrado de datos para entrenamiento: usar el reranker para puntuar y filtrar pares de alta calidad en conjuntos multilingues.

## Benchmarks y rendimiento

Datos de la model card medidos en una NVIDIA RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29. La calidad se expresa como ndcg10 en reranking; la velocidad y la memoria corresponden a una carga ligera.

| Precision | Tamano | Ejecuta en | Calidad bitext-fr-en | Calidad squad-en | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 989 MB | GPU, CPU, WebGPU, WASM | 99.38 % | 96.65 % | 7.7 queries/s (GPU) | 1,325 MB |
| int16 | 1,260 MB | NPU, CPU, WebNN, WASM | 99.82 % | 96.85 % | no disponible | no disponible |
| int8 | 1,260 MB | NPU, TensorRT, CPU, WebNN, WASM | 99.46 % | 97.04 % | 0.17 queries/s (CPU) | 1,284 MB |
| q8 | 496 MB | CPU, WASM | 99.45 % | 96.78 % | 0.19 queries/s | 294 MB |
| yd-q4sf16 | 565 MB | GPU, CPU, WebGPU, WASM | 99.45 % | 96.61 % | 7.2 queries/s (GPU) | 867 MB |
| q4f16 | 645 MB | GPU, CPU, WebGPU, WASM | 99.82 % | 96.65 % | 7.2 queries/s (GPU) | 935 MB |
| q4 | 1,146 MB | CPU, WASM | 99.82 % | 96.98 % | 0.15 queries/s | 1,151 MB |
| mxfp4 | 638 MB | TensorRT, CPU | 99.63 % | 96.66 % | no disponible | no disponible |

Notas: en `mxfp4` la calidad se midio decodificando los pesos a float16 porque ONNX Runtime 1.29 no dispone de kernel para FP4 en el equipo de prueba; no se reportan velocidad ni memoria. Los campos vacios en la tabla original indican que no se midieron en las condiciones de esa precision.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 294 MB (q8 en CPU) y 1,325 MB (fp16 en GPU) segun la tabla de la model card; el repo completo ocupa 8.3 GB porque incluye todas las precisiones.
- GPU recomendadas: el autor midio sobre RTX 4070 Ti (12 GB) con CUDA; las variantes fp16, yd-q4sf16 y q4f16 corren en GPU. No se proporcionan datos para A100 ni H100.
- Cabe en GPU de consumo: si, las variantes cuantizadas (q4f16, yd-q4sf16, q8) caben en GPUs de consumo con 8-12 GB; las variantes int8 e int16 estan orientadas a NPU, TensorRT y CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebNN, WASM), TensorRT (int8, mxfp4), onnxruntime-web 1.30+ para WebGPU y WASM, transformers.js.
- Latencia y throughput: 7.7 queries/s en GPU (fp16), 7.2 queries/s en GPU (yd-q4sf16 y q4f16), 0.15-0.19 queries/s en CPU (q4, int8, q8). No se reportan latencias por consulta.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como alternativas de la misma categoria (embeddings multilingues de ~0.6 B) podrian considerarse modelos de la familia Qwen3-Embedding o BGE-M3, pero no hay resultados comparativos en la model card. Se indica "no disponible" para la comparativa cuantitativa.

## Limitaciones y advertencias

- El modelo es de extraccion de caracteristicas: no genera texto ni soporta razonamiento, tool calling o agentes.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar entradas largas con seguridad.
- La lista concreta de idiomas soportados no esta disponible; solo se indica `multilingual`.
- Los grafos float32 de referencia no se publican, por lo que la fidelidad se evalua frente a un grafo no accesible al usuario.
- La variante `mxfp4` solo tiene sentido en GPUs que computen FP4; en ONNX Runtime 1.29 no hay kernel y su calidad se midio decodificando a float16.
- En navegador, la importacion `onnxruntime-web` simple usa un proveedor WebGPU antiguo: las capas de 8 bits (`yd-q4sf16`) no cargan y algunos grafos `fp16` dan salidas incorrectas; es necesario `onnxruntime-web/webgpu` 1.30 o superior.
- Las mediciones de velocidad y memoria corresponden a un equipo concreto (RTX 4070 Ti, i7-8700K) y a una carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base `perplexity-ai/pplx-embed-v2-late-0.6b`.
- Riesgo de alucinacion: no aplica directamente al ser un modelo de embeddings, pero los resultados de similitud pueden ser erroneos en dominios fuera de la distribucion de entrenamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/pplx-embed-v2-late-0.6b-ONNX
- Modelo base: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-0.6b
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.

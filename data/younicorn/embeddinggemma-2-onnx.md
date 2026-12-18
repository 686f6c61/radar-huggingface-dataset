# Younicorn/embeddinggemma-2-ONNX

## Resumen

Younicorn/embeddinggemma-2-ONNX es un repositorio de grafos ONNX cuantizados del modelo google/embeddinggemma-2, un modelo de embeddings multimodales desarrollado por Google. El repositorio recopila en un unico lugar todas las precisiones disponibles (`fp16`, `q8f16`, `int16`, `q8`, `q4f16` y `mxfp4`), con pesos externos en ficheros `*.onnx_data` junto a cada grafo, de modo que cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlos directamente.

El modelo base es un modelo de embedding de proposito general que cubre texto, imagen, audio y video, con etiquetas de extraccion de caracteristicas para cada modalidad y soporte multilingue. La relevancia de esta variante radica en que permite ejecutar el modelo en entornos muy diversos: GPU con CUDA, CPU, WebGPU y WASM en navegador, y NPU/WebNN en el caso de `int16`, con tamanos que van de 610 MB (`mxfp4`) a 1.465 MB (`fp16`) por programa cargado.

La licencia es Apache 2.0, heredada del modelo base, y el repositorio ocupa 6,3 GB en total porque agrupa todas las precisiones. No se dispone de informacion sobre parametros totales, longitud de contexto ni datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/embeddinggemma-2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q8f16, int16 (A16W8), q8 (int8 dinamico), q4f16, mxfp4 (4-bit float, bloques de 32) |
| Idiomas soportados | multilingue (lista de idiomas no disponible) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tarea (pipeline) | feature-extraction |
| Tamano del repositorio | 6,3 GB |
| Libreria | onnx |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base google/embeddinggemma-2 en la informacion proporcionada: no se detalla si es un transformer denso, MoE o hibrido, ni el numero de parametros o capas. Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion destacable de este repositorio es la ingenieria de cuantizacion y empaquetado para ONNX Runtime. Se publican seis precisiones distintas, cada una orientada a un entorno de ejecucion concreto: `fp16` (pesos y computo float16, para GPU, CPU, WebGPU y WASM), `q8f16` (pesos de 8 bits con computo float16), `int16` (activaciones int16 y pesos int8, A16W8, para NPU, CPU, WebNN y WASM), `q8` (int8 dinamico en pesos y activaciones, para CPU y WASM), `q4f16` (pesos de 4 bits con computo float16) y `mxfp4` (pesos MXFP4, floats de 4 bits en bloques de 32 con una escala compartida, formato OCP Microscaling, para TensorRT y CPU). Las variantes que perdian calidad o no aportaban nada fueron eliminadas.

## Capacidades

- Generacion de embeddings multimodales: texto, imagen, audio y video, con etiquetas de extraccion de caracteristicas para cada modalidad (`image-feature-extraction`, `audio-feature-extraction`, `video-feature-extraction`, `feature-extraction`).
- Recuperacion de informacion (retrieval) en entornos multilingues.
- Clasificacion zero-shot sobre imagenes (medida en CIFAR-10 y STL-10 en la model card).
- Ejecucion en navegador mediante onnxruntime-web 1.30 o posterior, con proveedores WebGPU y WASM.
- Ejecucion en NPU y WebNN con la variante `int16`.
- No se menciona soporte de tool calling, agentes, razonamiento multi-paso ni modo thinking: es un modelo de embedding, no un modelo generativo de chat.

## Casos de uso

- Busqueda semantica multilingue en produccion: el modelo genera embeddings de consultas y documentos en varios idiomas, y la variante `q8f16` (920 MB) ofrece 1.384,6 queries/s en GPU con una fidelidad de ndcg10 del 99,83 % en bitext-fr-en, adecuada para indexar y consultar corpus grandes.
- Recuperacion aumentada (RAG) en aplicaciones de servidor: con `fp16` o `q8f16` sobre GPU CUDA se obtiene el maximo rendimiento (1.720,9 queries/s con `fp16` en una RTX 4070 Ti), lo que permite reindexar colecciones de documentos sin cuellos de botella.
- Busqueda multimodal en navegador: las variantes `fp16`, `q8f16`, `q4f16` y `q8` corren en WebGPU y WASM con onnxruntime-web 1.30+, lo que permite indexar y buscar imagenes o audio localmente en el cliente sin enviar datos al servidor.
- Clasificacion zero-shot de imagenes: los embeddings de imagen permiten clasificar sin entrenamiento especifico; la model card reporta top1 del 94,40 % en CIFAR-10 y del 98,20 % en STL-10 con `fp16`, `q8f16` e `int16`.
- Despliegue en dispositivos sin GPU: la variante `q8` (734 MB) corre en CPU y WASM a 27,1 queries/s con 1.403 MB de memoria, suficiente para busqueda semantica en equipos de escritorio o entornos edge.
- Procesamiento en NPU: la variante `int16` (1.187 MB) esta pensada para NPU, CPU, WebNN y WASM, con ndcg10 del 99,83 % en bitext-fr-en y 86,14 % en squad-en, para integrar embeddings en portatiles con acelerador neuronal.
- Extraccion de caracteristicas de audio y video: las etiquetas del repositorio incluyen extraccion de caracteristicas de audio y video, lo que permite construir indices de busqueda sobre contenido audiovisual.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad (similitud coseno frente al grafo float32 de referencia, donde 1 es identico) y rendimiento medido en una NVIDIA RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29:

| Precision | Tamano | Calidad (ndcg10 bitext-fr-en / squad-en; top1 CIFAR-10 / STL-10) | Velocidad | Memoria |
|---|---|---|---|---|
| `fp16` | 1.465 MB | 99,83 % / 85,87 %; 94,40 % / 98,20 % | 1.720,9 queries/s (GPU) | 2.611 MB |
| `q8f16` | 920 MB | 99,83 % / 86,20 %; 94,40 % / 98,20 % | 1.384,6 queries/s (GPU) | 2.061 MB |
| `int16` | 1.187 MB | 99,83 % / 86,14 %; 94,40 % / 98,20 % | no disponible | no disponible |
| `q8` | 734 MB | 99,71 % / 83,83 %; 93,20 % / 96,40 % | 27,1 queries/s (CPU) | 1.403 MB |
| `q4f16` | 629 MB | 99,88 % / 85,45 %; 94,00 % / 98,20 % | 1.031,6 queries/s (GPU) | 1.713 MB |
| `mxfp4` | 610 MB | 99,88 % / 84,85 %; 93,20 % / 97,80 % | no disponible | no disponible |

Notas de la model card: la memoria indicada es la que consume el proceso con carga ligera (lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas). El tamano es lo que carga un programa (un decoder fusionado o su par dividido, no ambos). La calidad de `mxfp4` se midio decodificando los mismos pesos a float16, porque ONNX Runtime 1.29 no tiene kernel para computar floats de 4 bits en la maquina de pruebas; por eso no se reportan velocidad ni memoria para esa precision.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1.403 MB (`q8`, CPU) y 2.611 MB (`fp16`, GPU) de memoria de proceso con carga ligera, segun la model card; lotes mayores incrementan el consumo.
- GPU recomendadas: la medicion se realizo en una NVIDIA RTX 4070 Ti (12 GB) con CUDA. Cualquier GPU con soporte CUDA puede ejecutar `fp16`, `q8f16` y `q4f16`; `mxfp4` esta pensado para GPU que computen FP4 (TensorRT).
- Cabe en GPU de consumo: si, con margen amplio; las precisiones GPU ocupan menos de 2,7 GB de memoria de proceso, por lo que caben en tarjetas de 4 GB o superiores.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web 1.30+ (WebGPU y WASM), WebNN y NPU para `int16`, TensorRT para `mxfp4`, y transformers.js en navegador.
- Latencia y throughput: 1.720,9 queries/s con `fp16` en GPU; 1.384,6 queries/s con `q8f16`; 1.031,6 queries/s con `q4f16`; 27,1 queries/s con `q8` en CPU. No hay datos de latencia individual ni de `int16` y `mxfp4`.
- Advertencia de navegador: con el importe plano `onnxruntime-web` (proveedor WebGPU antiguo), las capas de 8 bits (`q8f16`) no cargan y algunos grafos `fp16` dan salidas incorrectas; es necesario importar `onnxruntime-web/webgpu` 1.30 o posterior y crear la sesion con `executionProviders: ["webgpu"]`. WASM funciona desde cualquiera de los dos importes.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia interna del propio repositorio, la comparativa entre precisiones es la siguiente:

| Precision | Tamano | Entornos | ndcg10 squad-en | Velocidad GPU |
|---|---|---|---|---|
| `fp16` | 1.465 MB | GPU, CPU, WebGPU, WASM | 85,87 % | 1.720,9 queries/s |
| `q8f16` | 920 MB | GPU, CPU, WebGPU, WASM | 86,20 % | 1.384,6 queries/s |
| `q4f16` | 629 MB | GPU, CPU, WebGPU, WASM | 85,45 % | 1.031,6 queries/s |
| `q8` | 734 MB | CPU, WASM | 83,83 % | 27,1 queries/s (CPU) |
| `int16` | 1.187 MB | NPU, CPU, WebNN, WASM | 86,14 % | no disponible |
| `mxfp4` | 610 MB | TensorRT, CPU | 84,85 % | no disponible |

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos del modelo base en la informacion proporcionada.
- Riesgo de alucinacion: no aplica de forma directa al ser un modelo de embedding, pero la calidad de la recuperacion depende de la fidelidad de la cuantizacion; `q8` pierde 2,37 puntos de ndcg10 en squad-en frente a `q8f16` (83,83 % frente a 86,20 %) y 1,2 puntos de top1 en CIFAR-10.
- Limitaciones de contexto e idioma: la longitud de contexto y la lista concreta de idiomas no estan disponibles; solo se indica que el modelo es multilingue.
- Restricciones de licencia: Apache 2.0, la misma del modelo base google/embeddinggemma-2; permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- Los grafos float32 de referencia no se publican; las metricas de fidelidad se miden contra ellos pero no pueden reproducirse directamente con los ficheros del repositorio.
- `mxfp4` no tiene kernel de computo en ONNX Runtime 1.29 en la maquina de pruebas; su calidad se midio con pesos decodificados a float16 y no hay datos de velocidad ni memoria.
- En navegador es imprescindible usar onnxruntime-web 1.30 o posterior con el importe `onnxruntime-web/webgpu`; con el importe plano, `q8f16` no carga y algunos grafos `fp16` producen salidas incorrectas.
- El repositorio pesa 6,3 GB porque incluye todas las precisiones; en produccion conviene descargar solo los ficheros de la precision elegida.
- La memoria reportada corresponde a carga ligera; lotes grandes o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/embeddinggemma-2-ONNX
- Modelo base: https://huggingface.co/google/embeddinggemma-2

# Younicorn/granite-embedding-97m-multilingual-r2-ONNX

## Resumen

`Younicorn/granite-embedding-97m-multilingual-r2-ONNX` es una conversion a formato ONNX del modelo de embeddings `ibm-granite/granite-embedding-97m-multilingual-r2` de IBM, con 97 millones de parametros y arquitectura ModernBERT. El repositorio empaqueta en un unico lugar varias precisiones cuantizadas (`fp16`, `int16`, `q4f16`, `q4` y `mxfp4`) para que cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js) pueda cargar los grafos directamente, tanto en servidor como en navegador via WebGPU o WASM.

El modelo resuelve la tarea de generacion de embeddings de texto multilingues para recuperacion de informacion y similitud semantica. Su relevancia actual radica en la combinacion de tamano reducido (97M parametros, ficheros de 154 a 306 MB segun precision), soporte de 49 idiomas y compatibilidad con despliegue en entornos ligeros, incluidos navegadores y CPUs sin GPU dedicada, manteniendo una fidelidad alta respecto al grafo de referencia en float32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 97 millones (segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), q4f16, q4, mxfp4 |
| Idiomas soportados | 49: ar, az, bg, bn, ca, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr, hu, id, is, it, ja, ka, kk, km, ko, lt, lv, mr, ms, nl, no, pl, pt, ro, ru, sk, sl, sq, sr, sv, sw, te, th, tl, tr, uk, ur, uz, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es `granite-embedding-97m-multilingual-r2`, un encoder basado en ModernBERT orientado a extraccion de caracteristicas y generacion de embeddings. El repositorio de Younicorn no es un modelo entrenado desde cero, sino una exportacion a ONNX del modelo de IBM en cinco precisiones distintas, con los grafos organizados como `onnx/{component}_{precision}.onnx` y pesos externos adyacentes.

Segun la model card, las precisiones publicadas son: `fp16` (pesos y computo float16), `int16` (activaciones int16, pesos int8, esquema A16W8), `q4f16` (pesos de 4 bits, computo float16), `q4` (pesos de 4 bits, computo float32) y `mxfp4` (pesos MXFP4, floats de 4 bits en bloques de 32 con una escala compartida, OCP Microscaling). Las variantes que perdian calidad o no aportaban nada fueron eliminadas. Los grafos float32 de referencia no se publican. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de ajuste como RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion de informacion (pipeline `feature-extraction`).
- Soporte multilingue en 49 idiomas, incluidos espanol, ingles, frances, aleman, arabe, chino, japones, coreano, hindi y turco.
- Compatible con MTEB (mencionado en los tags) y con tareas de sentence-similarity.
- Ejecucion en ONNX Runtime en Python, C++, C# y transformers.js.
- Ejecucion en navegador mediante WebGPU (requiere onnxruntime-web 1.30 o superior) y WASM.
- Compatible con text-embeddings-inference y endpoints compatibles segun los tags del repositorio.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni vision.

## Casos de uso

- Busqueda semantica multilingue: indexar documentos en 49 idiomas y recuperar los mas relevantes para una consulta en cualquier idioma soportado, usando la precision `fp16` en GPU o `q4` en CPU.
- RAG (retrieval-augmented generation): generar embeddings de chunks de documentacion para alimentar un pipeline de recuperacion antes de pasar el contexto a un LLM generativo.
- Clasificacion y deduplicacion de textos: calcular similitud coseno entre pares de documentos para detectar duplicados o agrupar contenido tematicamente.
- Busqueda en navegador: desplegar el grafo `fp16` o `q4f16` con onnxruntime-web y WebGPU para ofrecer busqueda semantica local sin backend, por ejemplo en una aplicacion web de documentacion.
- Sistemas de recomendacion basados en contenido: representar items (articulos, productos, noticias) como vectores y recomendar por proximidad semantica.
- Moderacion y clustering de tickets de soporte: agrupar incidencias por similitud semantica en varios idiomas para enrutarlas automaticamente.
- Despliegue en CPU sin GPU: usar `q4` (292 MB, 129.5 queries/s medidos en un i7-8700K) para servicios de embeddings de bajo coste en entornos sin acelerador.

## Benchmarks y rendimiento

La model card proporciona mediciones de fidelidad (similitud coseno respecto al grafo float32) y velocidad sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Calidad (bitext-fr-en ndcg10) | Calidad (squad-en ndcg10) | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 195 MB | GPU, CPU, WebGPU, WASM | 99.17 % | 77.80 % | 2927.5 queries/s (GPU) | 411 MB |
| int16 | 306 MB | NPU, CPU, WebNN, WASM | 99.17 % | 77.70 % | no disponible | no disponible |
| q4f16 | 155 MB | GPU, CPU, WebGPU, WASM | 99.03 % | 76.98 % | 2276.3 queries/s (GPU) | 359 MB |
| q4 | 292 MB | CPU, WASM | 98.80 % | 76.39 % | 129.5 queries/s | 304 MB |
| mxfp4 | 154 MB | TensorRT, CPU | 99.04 % | 77.93 % | no disponible | no disponible |

Notas de la model card: la calidad de `mxfp4` se midio decodificando los pesos a float16, ya que ONNX Runtime 1.29 no tiene kernel para computar floats de 4 bits en la maquina de pruebas; por eso no se reporta velocidad ni memoria. La memoria indicada corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas. No se han publicado resultados de benchmarks MTEB completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 154 MB y 306 MB de pesos segun precision; el proceso completo ocupa entre 304 MB (`q4`) y 411 MB (`fp16`) en carga ligera.
- GPU recomendadas: cualquier GPU con CUDA para `fp16`, `q4f16` y `int16`; TensorRT para `mxfp4` en GPUs que computen FP4. La model card midio sobre una RTX 4070 Ti (12 GB).
- Cabe en cualquier GPU consumer: los grafos de 154 a 306 MB caben en GPUs de gama baja e integradas; `fp16` y `q4f16` corren en WebGPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web (WebGPU y WASM, version 1.30 o superior para WebGPU), text-embeddings-inference, TensorRT (para `mxfp4`).
- Latencia y throughput: 2927.5 queries/s en GPU con `fp16`, 2276.3 queries/s en GPU con `q4f16` y 129.5 queries/s en CPU con `q4` (i7-8700K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/granite-embedding-97m-multilingual-r2-ONNX | 97M | no disponible | 49 | Apache 2.0 | ONNX (5 precisiones) |
| ibm-granite/granite-embedding-97m-multilingual-r2 | 97M | no disponible | 49 | Apache 2.0 | safetensors (modelo base) |
| Otros modelos de embeddings multilingues de ~100M | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base de IBM, del que este repositorio es una exportacion ONNX cuantizada. No se dispone en la informacion proporcionada de datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no produce texto, no soporta tool calling ni razonamiento.
- La longitud de contexto no esta documentada en la informacion disponible; conviene verificar la model card del modelo base antes de usarlo con textos largos.
- `mxfp4` no tiene kernel de computo en ONNX Runtime 1.29 en la maquina de pruebas; su velocidad y memoria reales no estan medidas y depende de GPUs con soporte FP4.
- En navegador, la importacion `onnxruntime-web` estandar usa un proveedor WebGPU antiguo en el que algunos grafos `fp16` dan salidas incorrectas; hay que importar `onnxruntime-web/webgpu` (1.30 o superior).
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la comparacion de fidelidad sin el modelo base.
- La memoria reportada es en carga ligera; lotes grandes o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- Riesgo de sesgos y alucinacion: no documentado en la informacion disponible; al ser un modelo de similitud semantica, los sesgos se manifestarian en rankings de recuperacion.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, segun los terminos de la licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/granite-embedding-97m-multilingual-r2-ONNX
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-97m-multilingual-r2

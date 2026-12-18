# Younicorn/granite-embedding-311m-multilingual-r2-ONNX

## Resumen

`Younicorn/granite-embedding-311m-multilingual-r2-ONNX` es la conversion a ONNX del modelo de embeddings `ibm-granite/granite-embedding-311m-multilingual-r2` de IBM Granite, publicada por el usuario Younicorn. Se trata de un modelo de extraccion de caracteristicas (pipeline `feature-extraction`) orientado a similitud semantica y recuperacion de informacion, con arquitectura ModernBERT y 311 millones de parametros, que soporta 52 idiomas y tecnicas de representacion Matryoshka.

Su relevancia radica en que empaqueta en un unico repositorio nueve precisiones ONNX distintas (fp16, fp8, int16, int8, q8, yd-q4sf16, q4f16, q4 y mxfp4), lo que permite ejecutar el mismo modelo en GPU, CPU, NPU, WebGPU y WASM con ONNX Runtime, transformers.js o TensorRT. El repositorio ocupa 5,4 GB y esta licenciado bajo Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 311 millones (segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (W8A8, E4M3), int16 (A16W8), int8 (W8A8 estatico), q8 (int8 dinamico), yd-q4sf16 (4,5 bits de media, computo fp16), q4f16 (pesos 4 bits, computo fp16), q4 (pesos 4 bits, computo fp32), mxfp4 (floats de 4 bits en bloques de 32) |
| Idiomas soportados | 52: ar, az, bg, bn, ca, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr, hu, id, is, it, ja, ka, kk, km, ko, lt, lv, mr, ms, nl, no, pl, pt, ro, ru, sk, sl, sq, sr, sv, sw, te, th, tl, tr, uk, ur, uz, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`), multiples precisiones en `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

El modelo base es `ibm-granite/granite-embedding-311m-multilingual-r2`, un encoder de la familia ModernBERT con 311 millones de parametros, disenado para extraccion de embeddings de texto. La model card de la conversion ONNX no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden a la model card del modelo base de IBM y no estan disponibles en la informacion proporcionada.

La innovacion tecnica destacable de esta publicacion es la generacion de grafos ONNX en nueve precisiones distintas a partir de un grafo de referencia en float32 (no publicado), con metricas de fidelidad medidas como similitud coseno frente a la salida float32. Ademas, el modelo base utiliza embeddings Matryoshka, lo que permite truncar las representaciones a dimensiones menores manteniendo calidad razonable en tareas de similitud y recuperacion.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion de informacion (pipeline `feature-extraction`).
- Soporte multilingue en 52 idiomas, incluyendo espanol, ingles, frances, aleman, arabe, chino, japones, coreano, hindi y turco, entre otros.
- Embeddings Matryoshka: representaciones truncables a dimensiones reducidas.
- Evaluacion en MTEB (Multilingual Text Embeddings Benchmark) segun los tags del repositorio.
- Ejecucion en multiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y WASM (con onnxruntime-web 1.30 o superior).
- Compatible con TensorRT (precisiones fp8 y mxfp4) y con NPU/WebNN (int16, int8).
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.

## Casos de uso

- Busqueda semantica multilingue: indexar documentos en 52 idiomas y recuperar por similitud coseno sin depender de coincidencia de palabras clave; el modelo es adecuado por su cobertura idiomatica y su evaluacion en MTEB.
- RAG (retrieval-augmented generation): generar embeddings de chunks de documentacion para alimentar sistemas de preguntas y respuestas; la precision `fp16` ofrece 1157,2 queries/s en GPU con 853 MB de memoria.
- Deduplicacion y clustering de textos: agrupar articulos, tickets o resenas por similitud semantica usando los embeddings Matryoshka truncados para reducir coste de almacenamiento.
- Clasificacion zero-shot por similitud: comparar embeddings de consultas contra descripciones de categorias para enrutar tickets o correos sin entrenamiento supervisado.
- Ejecucion en navegador: desplegar busqueda semantica client-side con la precision `yd-q4sf16` (195 MB) via onnxruntime-web con WebGPU o WASM, sin enviar datos a un servidor.
- Despliegue en CPU para entornos sin GPU: usar `q8` (312 MB, 50,3 queries/s en CPU) o `int8` (43,2 queries/s) en servidores commodity o dispositivos edge.
- Sistemas de recomendacion basados en contenido: calcular similitud entre descripciones de productos o articulos para sugerencias relacionadas.

## Benchmarks y rendimiento

Metricas de calidad y rendimiento publicadas en la model card de la conversion ONNX (medidas en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Calidad (bitext-fr-en, ndcg10) | Calidad (squad-en, ndcg10) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 624 MB | 99,88 % | 82,07 % | 1157,2 q/s (GPU) | 853 MB |
| fp8 | 313 MB | 99,75 % | 81,55 % | 1917,1 q/s | 720 MB |
| int16 | 917 MB | 99,88 % | 82,10 % | no disponible | no disponible |
| int8 | 917 MB | 99,88 % | 80,75 % | 43,2 q/s (CPU) | 925 MB |
| q8 | 312 MB | 99,75 % | 80,72 % | 50,3 q/s | 348 MB |
| yd-q4sf16 | 195 MB | 99,75 % | 81,78 % | 1129,8 q/s (GPU) | 405 MB |
| q4f16 | 465 MB | 99,63 % | 82,33 % | 1206,9 q/s (GPU) | 659 MB |
| q4 | 865 MB | 99,88 % | 82,23 % | 39,8 q/s | 864 MB |
| mxfp4 | 462 MB | 99,75 % | 81,85 % | no disponible | no disponible |

La calidad se mide como similitud coseno frente a la salida del grafo float32 de referencia (1 = identico). La velocidad y memoria de `fp8` corresponden a su ganancia sobre `fp16` en TensorRT. Para `mxfp4`, la calidad se midio decodificando los pesos a float16 porque ONNX Runtime 1.29 no dispone de kernel para computar floats de 4 bits en la maquina de pruebas; no se publican velocidad ni memoria.

## Requisitos de hardware

- VRAM estimada: desde 195 MB (`yd-q4sf16`) hasta 917 MB (`int16`/`int8`) de tamano de pesos; el proceso completo consume entre 348 MB (`q8`) y 925 MB (`int8`) en carga ligera.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; las pruebas se realizaron en una RTX 4070 Ti de 12 GB. Para `fp8` y `mxfp4` se recomienda TensorRT en GPUs con soporte de FP8 o FP4.
- Cabe en GPU consumer: si, con margen amplio; incluso en GPUs de gama baja con 4 GB de VRAM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, C), transformers.js, onnxruntime-web (WebGPU con version 1.30 o superior; WASM desde cualquier importacion), TensorRT, WebNN y text-embeddings-inference segun los tags del repositorio.
- Latencia y throughput: hasta 1917,1 queries/s con `fp8` en GPU (RTX 4070 Ti), 1157,2 q/s con `fp16`, 1129,8 q/s con `yd-q4sf16` y 1206,9 q/s con `q4f16`; en CPU, 50,3 q/s con `q8` y 43,2 q/s con `int8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/granite-embedding-311m-multilingual-r2-ONNX | 311 M | no disponible | 52 | Apache 2.0 | ONNX (9 precisiones) |
| ibm-granite/granite-embedding-311m-multilingual-r2 | 311 M | no disponible | 52 | Apache 2.0 | safetensors (modelo base) |
| Otros modelos de embeddings multilingues (p. ej. familia BGE-M3, E5) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada; el unico comparable directo documentado es el modelo base de IBM, del que esta publicacion es una conversion cuantizada a ONNX.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce embeddings; no puede responder preguntas ni generar texto.
- La model card no documenta sesgos conocidos, tasas de alucinacion ni limitaciones especificas de idioma; al ser un encoder de similitud, el riesgo principal es la recuperacion de resultados semantica pero no factualmente correctos.
- La longitud de contexto no esta especificada en la informacion disponible; conviene consultar la model card del modelo base de IBM antes de usarlo con documentos largos.
- `mxfp4` esta pensado para GPUs que computan FP4; en ONNX Runtime 1.29 no hay kernel nativo y su calidad se midio decodificando a float16, sin datos de velocidad ni memoria.
- En navegador, el import `onnxruntime-web` clasico mantiene el proveedor WebGPU antiguo: las capas de 8 bits (`yd-q4sf16`) no cargan y algunos grafos `fp16` dan salidas incorrectas; es necesario usar `onnxruntime-web/webgpu` 1.30 o superior para WebGPU.
- El grafo float32 de referencia no se publica; las metricas de calidad son relativas a el, no absolutas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base de IBM.
- El repositorio tiene 97 descargas y 0 likes en el momento de la consulta; es una publicacion reciente (creada el 12 de diciembre de 2026) sin validacion comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/granite-embedding-311m-multilingual-r2-ONNX
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-311m-multilingual-r2

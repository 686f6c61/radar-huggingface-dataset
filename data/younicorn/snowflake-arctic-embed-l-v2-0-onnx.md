# Younicorn/snowflake-arctic-embed-l-v2.0-ONNX

## Resumen

`Younicorn/snowflake-arctic-embed-l-v2.0-ONNX` es una conversion a formato ONNX del modelo de embeddings de frases `Snowflake/snowflake-arctic-embed-l-v2.0`, publicado por el usuario Younicorn. El modelo base es un encoder XLM-RoBERTa de Snowflake entrenado para tareas de similitud semantica y recuperacion de informacion (feature-extraction / sentence-similarity), evaluado en MTEB y orientado a busquedas vectoriales multilingues.

La aportacion de este repositorio es empaquetar ocho precisiones distintas de los grafos ONNX (`fp16`, `q8f16`, `fp8`, `int16`, `q8`, `yd-q4sf16`, `q4f16` y `q4`) en un unico repositorio, con pesos externos en ficheros `*.onnx_data`, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js, WebGPU o WASM) pueda cargarlos directamente. El repositorio ocupa 8,0 GB en total y el autor documenta fidelidad coseno frente al grafo float32, calidad de recuperacion (`ndcg10`) y consumo de memoria para cada precision.

Es relevante ahora porque permite desplegar embeddings multilingues de alta calidad en entornos sin stack de PyTorch, incluyendo navegador (WebGPU/WASM) y CPU, con opciones cuantizadas de hasta 355 MB (`yd-q4sf16`) que mantienen calidad de recuperacion practicamente identica a float32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo XLM-RoBERTa (encoder), segun los tags del repositorio |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q8f16, fp8 (E4M3, W8A8), int16 (A16W8), q8 (int8 dinamico), yd-q4sf16 (4,5 bits de media, "Youni Dynamic"), q4f16, q4 |
| Idiomas soportados | 100+ idiomas segun la lista de la model card: af, ar, az, be, bg, bn, ca, ceb, cs, cy, da, de, el, en, es, et, eu, fa, fi, fr, gl, gu, he, hi, hr, ht, hu, hy, id, is, it, ja, jv, ka, kk, km, kn, ko, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, ne, nl, pa, pl, pt, qu, ro, ru, si, sk, sl, so, sq, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, yo, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`), grafo por componente y precision (`onnx/{component}_{precision}.onnx`) |

## Arquitectura y entrenamiento

El repositorio no describe el entrenamiento del modelo base, solo la conversion. Segun los metadatos, el modelo subyacente (`Snowflake/snowflake-arctic-embed-l-v2.0`) es un encoder XLM-RoBERTa, lo que implica una arquitectura transformer bidireccional orientada a producir embeddings de frases, no a generacion autoregresiva. El modelo base se evalua en MTEB y esta optimizado para recuperacion (retrieval) y similitud semantica entre frases.

La innovacion tecnica del repositorio es la conversion y cuantizacion a ONNX: se publican ocho precisiones derivadas de un grafo float32 de referencia (no publicado), con pesos externos y compatibilidad con ONNX Runtime 1.29 (version medida por el autor). El autor documenta que se eliminaron las variantes que perdian calidad o no aportaban mejora. La cuantizacion `yd-q4sf16` ("Youni Dynamic") usa 4,5 bits de media con computo float16; `fp8` aplica FP8 E4M3 a pesos y activaciones (W8A8) y solo es compatible con TensorRT y CUDA; `int16` usa activaciones int16 con pesos int8 (A16W8) y esta pensado para NPU, CPU, WebNN y WASM.

## Capacidades

- Generacion de embeddings densos para similitud semantica entre frases y recuperacion de informacion (pipeline `sentence-similarity`, tarea `feature-extraction`).
- Soporte multilingue en mas de 100 idiomas listados en la model card.
- Exportacion a ONNX compatible con multiples runtimes: ONNX Runtime en Python, C++, C# y transformers.js.
- Ejecucion en navegador con `onnxruntime-web` 1.30 o superior, mediante los proveedores WebGPU y WASM.
- Opciones de despliegue en GPU, CPU, NPU, WebGPU, WASM y WebNN segun la precision elegida.
- Integracion con Text Embeddings Inference (`text-embeddings-inference` aparece en los tags) y `endpoints_compatible`.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.

## Casos de uso

- Busqueda semantica multilingue en backend Python: cargar `onnx/q8f16` o `fp16` con ONNX Runtime en GPU para indexar y consultar documentos en mas de 100 idiomas, evitando la dependencia de PyTorch en produccion.
- Busqueda en navegador sin servidor: desplegar `onnx/yd-q4sf16` o `q4f16` con `onnxruntime-web` (WebGPU) para generar embeddings en cliente; el autor documenta 1.246,9 queries/s en GPU con `yd-q4sf16`, util para busquedas offline o con requisitos de privacidad.
- Deduplicacion y agrupacion de documentos: usar los embeddings para calcular similitud coseno entre textos y agrupar registros duplicados o casi duplicados en pipelines de limpieza de datos; la calidad `ndcg10` de 100,00 % en `bitext-fr-en` con `q4f16` y `yd-q4sf16` respalda su uso en recuperacion.
- RAG (generacion aumentada por recuperacion): emplear el modelo como componente de embeddings en un pipeline RAG, integrándolo con Text Embeddings Inference o con cualquier runtime ONNX, para indexar en vector stores y recuperar pasajes relevantes.
- Clasificacion y semantic matching en entornos CPU: usar `q8` (603 MB, 18,9 queries/s en CPU en la medicion del autor) o `int16` para sistemas con solo CPU, manteniendo fidelidad coseno de 0,998 y 0,999 respectivamente frente a float32.
- Extraccion de caracteristicas para modelos aguas abajo: utilizar los embeddings como entrada de clasificadores, rerankers o modelos de similitud de frases en entornos C# o C++ donde no haya soporte de PyTorch.
- Despliegue en dispositivos perifericos: la precision `int16` (A16W8) esta orientada a NPU, WebNN y WASM, lo que permite ejecutar el modelo en hardware sin GPU dedicada.

## Benchmarks y rendimiento

Los datos disponibles son los publicados por el autor, medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29 (GPU con CUDA, CPU para las precisiones orientadas a CPU):

| Precision | Tamano | Calidad (retrieval bitext-fr-en · squad-en) | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 1.134 MB | ndcg10 99,88 % · 87,73 % | 1,000 | 1.363,6 queries/s (GPU) | 1.293 MB |
| `q8f16` | 851 MB | ndcg10 99,88 % · 87,99 % | 1,000 | 1.232,2 queries/s (GPU) | 1.033 MB |
| `fp8` | 569 MB | ndcg10 99,88 % · 86,86 % | 0,992 | 1.796,7 queries/s (TensorRT) | 1.007 MB |
| `int16` | 1.363 MB | ndcg10 99,88 % · 87,78 % | 0,999 | no disponible | no disponible |
| `q8` | 603 MB | ndcg10 99,88 % · 85,39 % | 0,998 | 18,9 queries/s (CPU) | 619 MB |
| `yd-q4sf16` | 355 MB | ndcg10 100,00 % · 87,03 % | 0,968 | 1.246,9 queries/s (GPU) | 561 MB |
| `q4f16` | 700 MB | ndcg10 100,00 % · 87,09 % | 0,928 | 1.270,3 queries/s (GPU) | 889 MB |
| `q4` | 1.220 MB | ndcg10 99,88 % · 86,95 % | 0,885 | 11,5 queries/s (CPU) | 1.201 MB |

Notas del autor: la fidelidad es la similitud coseno de las salidas frente al grafo float32 en entradas reales (1 = identico); la velocidad y memoria de `fp8` son su ganancia sobre `fp16` en TensorRT aplicada a la fila `fp16`; una celda vacia indica que no se midio en las condiciones propias de esa precision. No se han publicado resultados de benchmarks del modelo base en MTEB en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria en inferencia: entre 561 MB (`yd-q4sf16`) y 1.363 MB (`int16`) segun la precision, en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.
- GPU recomendadas: cualquier GPU con soporte CUDA para `fp16`, `q8f16`, `q4f16`, `q4f16` y `yd-q4sf16`; GPU con TensorRT para `fp8` (el autor midio sobre RTX 4070 Ti de 12 GB).
- Cabe en GPU consumer: si, en tarjetas con al menos 2 GB de VRAM efectiva; todas las precisiones caben con holgura en una RTX 4070 Ti (12 GB) y en tarjetas de gama media.
- CPU: `q8`, `q4` y `int16` estan orientados a CPU; en el autor, `q8` alcanzo 18,9 queries/s y `q4` 11,5 queries/s en un i7-8700K.
- Navegador: WebGPU y WASM requieren `onnxruntime-web` 1.30 o superior; en la importacion `onnxruntime-web/webgpu` hay que crear la sesion con `executionProviders: ["webgpu"]`. Con la importacion generica `onnxruntime-web` (proveedor WebGPU antiguo) las capas de 8 bits (`q8f16`, `yd-q4sf16`) no cargan y algunos grafos `fp16` producen salidas incorrectas.
- Opciones de despliegue: cualquier runtime ONNX Runtime (Python, C++, C#, transformers.js), ONNX Runtime Web (WebGPU/WASM/WebNN), TensorRT para `fp8`, e integracion con Text Embeddings Inference segun los tags.
- Latencia y throughput: segun la tabla de benchmarks anterior; el pico documentado es 1.796,7 queries/s con `fp8` en TensorRT y 1.363,6 queries/s con `fp16` en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de recuperacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `snowflake-arctic-embed-l-v2.0` (base, PyTorch) | no disponible | no disponible | ndcg10 99,88 % · 87,73 % (squad-en, fp16 equivalente) | Apache 2.0 | Hugging Face (formato transformers) |
| `Younicorn/snowflake-arctic-embed-l-v2.0-ONNX` (este) | no disponible | no disponible | ndcg10 99,88 % · 87,73 % (`fp16`) | Apache 2.0 | ONNX, 8 precisiones |
| Otros encoders multilingues XLM-R | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de datos de benchmarks MTEB publicados para el modelo base en la informacion proporcionada, por lo que no es posible comparar con alternativas de forma cuantitativa.

## Limitaciones y advertencias

- Modelo no generativo: solo produce embeddings; no sirve para generacion de texto, tool calling ni agentes.
- Longitud de contexto y numero de parametros no documentados en el repositorio; hay que consultar la model card del modelo base antes de dimensionar.
- Riesgo de alucinacion no aplicable en sentido estricto, pero la similitud semantica puede devolver resultados irrelevantes en dominios especializados o en idiomas con poca representacion en el corpus de entrenamiento.
- Idiomas: la lista de 100+ idiomas proviene de los metadatos y de la model card; no hay evaluacion por idioma en la informacion disponible.
- `fp8` solo funciona en TensorRT/CUDA; no es portable a CPU, WASM ni WebNN.
- En navegador, usar `onnxruntime-web` 1.30 o superior: versiones anteriores o la importacion generica de WebGPU producen fallos de carga o salidas incorrectas en `q8f16`, `yd-q4sf16` y algunos `fp16`.
- La cuantizacion reduce la fidelidad a float32: `q4` baja a 0,885 y `q4f16` a 0,928; para aplicaciones sensibles conviene usar `fp16`, `q8f16` o `int16` (fidelidad 0,999-1,000).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base `Snowflake/snowflake-arctic-embed-l-v2.0` para atribucion y restricciones adicionales.
- El repositorio ocupa 8,0 GB por incluir ocho precisiones; en produccion conviene descargar solo el grafo y los pesos externos de la precision elegida. El autor indica que el grafo float32 de referencia no se publica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/snowflake-arctic-embed-l-v2.0-ONNX
- Modelo base: https://huggingface.co/Snowflake/snowflake-arctic-embed-l-v2.0
- No se proporcionan otros enlaces (papers, blogs, demos) en la informacion disponible.

# Younicorn/snowflake-arctic-embed-m-v2.0-ONNX

## Resumen

`Younicorn/snowflake-arctic-embed-m-v2.0-ONNX` es la conversion a ONNX de `Snowflake/snowflake-arctic-embed-m-v2.0`, un modelo de embeddings de frases basado en la familia GTE y optimizado para similitud semantica y recuperacion de informacion. Lo publica la cuenta Younicorn y no anade entrenamiento nuevo: empaqueta los grafos ONNX del modelo original en varias precisiones para que puedan ejecutarse directamente desde ONNX Runtime en Python, C++, C#, transformers.js o navegador.

El interes practico esta en el catalogo de precisiones y en los datos de fidelidad incluidos en la model card: desde `fp16` (613 MB, fidelidad 1.000 frente a float32) hasta `yd-q4xf16` (224 MB, fidelidad 0.998) y `q4` (833 MB, fidelidad 0.941). El tamano total del repositorio es de 4,8 GB e incluye los pesos externos `*.onnx_data`.

Al tratarse de un modelo de embeddings y no de un generador, no dispone de ventana de contexto conversacional: las especificaciones de contexto y parametros del modelo base no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de embeddings basado en GTE (familia snowflake-arctic-embed v2.0), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), yd-q4xf16 (Youni Dynamic, 5,3 bits de media), q4f16, q4 |
| Idiomas soportados | 75 idiomas (af, ar, az, be, bg, bn, ca, ceb, cs, cy, da, de, el, en, es, et, eu, fa, fi, fr, gl, gu, he, hi, hr, ht, hu, hy, id, is, it, ja, jv, ka, kk, km, kn, ko, ky, lo, lt, lv, mk, ml, mn, mr, ms, my, ne, nl, pa, pl, pt, qu, ro, ru, si, sk, sl, so, sq, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, yo, zh) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Pipeline | sentence-similarity / feature-extraction |
| Libreria | onnx |
| Tamano del repositorio | 4,8 GB |

## Arquitectura y entrenamiento

Este repositorio no contiene un modelo entrenado desde cero, sino la exportacion a ONNX del modelo `Snowflake/snowflake-arctic-embed-m-v2.0`, que pertenece a la arquitectura GTE de embeddings de texto. Los grafos se organizan como `onnx/{component}_{precision}.onnx` con los pesos externos en ficheros `*.onnx_data` adjuntos, y cada componente (codificador y, cuando aplica, decodificador dividido o fusionado) se puede cargar de forma independiente.

Las cinco precisiones publicadas son: `fp16` (pesos y computo float16, 613 MB), `int16` (activaciones int16 con pesos int8, A16W8, 887 MB), `yd-q4xf16` (Youni Dynamic, 5,3 bits promedio, computo float16, 224 MB), `q4f16` (pesos de 4 bits con computo float16, 450 MB) y `q4` (pesos de 4 bits con computo float32, 833 MB). Las variantes que perdian calidad o no aportaban nada se descartaron. Los grafos float32 son la referencia de la que derivan las demas precisiones y no se publican. No se detallan en la informacion disponible los datos de entrenamiento, el numero de tokens, la composicion del corpus ni el proceso de RLHF/DPO del modelo base.

## Capacidades

- Generacion de embeddings de frases para tareas de similitud semantica, busqueda y recuperacion.
- Extraccion de caracteristicas (`feature-extraction`), compatible con el pipeline `sentence-similarity`.
- Cobertura multilingue en 75 idiomas, incluidos castellano, catalan y euskera.
- Evaluado en el marco MTEB (tag `mteb` en el repositorio).
- Ejecucion en navegador mediante `onnxruntime-web`: WebGPU (a partir de 1.30) y WASM.
- Ejecucion en Python, C++, C# y transformers.js a traves de ONNX Runtime.
- No dispone de tool calling, modos de razonamiento ni capacidades de vision o audio.

## Casos de uso

- Busqueda semantica en aplicaciones web del navegador: la variante `yd-q4xf16` (224 MB) se puede cargar con `onnxruntime-web` en WebGPU y generar embeddings en cliente sin enviar los textos al servidor.
- Motor de recuperacion aumentada (RAG) en servidor: usar `fp16` o `int16` con ONNX Runtime en Python para indexar documentos y recuperar fragmentos relevantes en un pipeline de pregunta-respuesta.
- Clasificacion y deduplicacion de contenidos: comparar similitud coseno entre documentos para agrupar noticias, detectar duplicados o moderar comentarios en varios idiomas.
- Recomendacion de articulos o productos similares: calcular embeddings de catalogo y consultas con la precision `q4f16` en una RTX 4070 Ti, donde la model card reporta 133,9 ejecuciones por segundo.
- Busqueda multilingue en soporte al cliente: el modelo cubre 75 idiomas, lo que permite emparejar consultas escritas en castellano con articulos de ayuda en ingles o aleman.
- Evaluacion de similitud en entornos sin GPU: la variante `q4` corre solo con CPU y WASM, con 15,9 ejecuciones por segundo en el banco de pruebas del autor, y es adecuada para validaciones por lotes.
- Integracion en dispositivos con NPU: la variante `int16` (A16W8, 887 MB, fidelidad 0.999) esta orientada a NPU, CPU y WebNN.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No obstante, la model card incluye mediciones de fidelidad y velocidad de las exportaciones ONNX realizadas en una NVIDIA RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Fidelidad (coseno frente a float32) | Velocidad | Memoria (proceso) |
|---|---|---|---|---|---|
| `fp16` | 613 MB | GPU, CPU, WebGPU, WASM | 1.000 | 158,4 ejecuciones/s (GPU) | 851 MB |
| `int16` | 887 MB | NPU, CPU, WebNN, WASM | 0.999 | no medida en su configuracion | no disponible |
| `yd-q4xf16` | 224 MB | GPU, CPU, WebGPU, WASM | 0.998 | 147,8 ejecuciones/s (GPU) | 483 MB |
| `q4f16` | 450 MB | GPU, CPU, WebGPU, WASM | 0.959 | 133,9 ejecuciones/s (GPU) | 685 MB |
| `q4` | 833 MB | CPU, WASM | 0.941 | 15,9 ejecuciones/s (CPU) | 811 MB |

La metrica de fidelidad es la similitud coseno de las salidas frente al grafo float32 con entradas reales. Una "ejecucion" corresponde a una llamada de todos los componentes con entradas registradas. Los datos de calidad de recuperacion en MTEB del modelo base no se detallan en la informacion disponible.

## Requisitos de hardware

- Memoria en proceso medida por el autor: entre 483 MB (`yd-q4xf16`) y 851 MB (`fp16`) en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.
- GPU recomendadas: la model card mide sobre una RTX 4070 Ti (12 GB); por el tamano de los grafos, cualquier GPU CUDA con 2-8 GB libres puede ejecutar las variantes `fp16`, `yd-q4xf16` y `q4f16`. Para `int16` el destino son NPU, CPU, WebNN y WASM, no CUDA.
- Cabe con holgura en GPUs de consumo: la variante `yd-q4xf16` (224 MB de pesos, 483 MB de proceso) es la mas ligera para un portatil con GPU integrada o RTX 3060; la `fp16` (613 MB) tambien cabe sin problemas en GPUs con 4-8 GB de VRAM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebNN), `onnxruntime-web` (WebGPU y WASM, version 1.30 o posterior para WebGPU con todas las variantes), transformers.js. No se documenta soporte para vLLM, llama.cpp o TGI al tratarse de un modelo de embeddings y no de generacion.
- Latencia y throughput: 158,4 ejecuciones/s en GPU con `fp16`, 147,8 con `yd-q4xf16`, 133,9 con `q4f16` y 15,9 en CPU con `q4`, medidos en una RTX 4070 Ti con ONNX Runtime 1.29.

## Comparativa con modelos similares

| Modelo | Formato | Precisiones | Importe de pesos | Idiomas | Licencia | Descargas |
|---|---|---|---|---|---|---|
| `Younicorn/snowflake-arctic-embed-m-v2.0-ONNX` | ONNX | fp16, int16, yd-q4xf16, q4f16, q4 | 224-887 MB | 75 | apache-2.0 | 120 |
| `Snowflake/snowflake-arctic-embed-m-v2.0` | PyTorch (safetensors) | no disponible | no disponible | 75 | apache-2.0 | no disponible |
| `BAAI/bge-m3` | PyTorch / ONNX | no disponible | no disponible | mas de 100 | MIT / no disponible | no disponible |

La comparacion con otros modelos de embeddings ONNX se basa en caracteristicas generales de cada familia; el detalle de parametros, contexto y rendimiento no se encuentra en la informacion proporcionada.

## Limitaciones y advertencias

- La exportacion ONNX no cambia el comportamiento del modelo base: los sesgos y el riesgo de alucinacion son los de `Snowflake/snowflake-arctic-embed-m-v2.0`. Al ser un modelo de embeddings y no un generador, no produce texto, pero las similitudes pueden verse influidas por sesgos de los datos de entrenamiento originales.
- Los grafos float32 de referencia no se publican; las verificaciones de fidelidad se hacen contra ellos en el propio entorno del autor.
- La variante `yd-q4xf16` no carga en la WebGPU antigua de `onnxruntime-web`: es necesario `onnxruntime-web/webgpu` 1.30 o posterior. Algunos grafos `fp16` dan salidas incorrectas con la WebGPU antigua.
- No se documenta el tamano de la ventana de contexto ni el maximo de tokens por entrada; conviene consultar la model card del modelo base antes de indexar pasajes largos.
- El repositorio incluye multiples precisiones en el mismo proyecto, de modo que un programa no debe cargar a la vez el decodificador fusionado y su pareja dividida.
- No se ha validado el uso comercial en todos los idiomas ni se detallan las condiciones del modelo base: la licencia apache-2.0 se mantiene heredada de Snowflake, pero no se reproducen las notas del modelo original sobre campos de entrenamiento y evaluacion.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/snowflake-arctic-embed-m-v2.0-ONNX
- Modelo base: https://huggingface.co/Snowflake/snowflake-arctic-embed-m-v2.0

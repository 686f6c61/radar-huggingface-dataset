# Younicorn/nomic-embed-text-v2-moe-ONNX

## Resumen

`Younicorn/nomic-embed-text-v2-moe-ONNX` es una conversion a formato ONNX del modelo de embeddings de texto `nomic-ai/nomic-embed-text-v2-moe`, un transformer basado en arquitectura NomicBERT con mezcla de expertos (MoE) disenado para generar representaciones vectoriales de frases y documentos. El repositorio, publicado por el usuario Younicorn, empaqueta en un unico lugar multiples precisiones (fp16, int16, q8, q4f16, q4 y una variante propia denominada yd-q4sf16) junto con sus pesos externos, de modo que cualquier runtime de ONNX Runtime pueda cargarlas directamente desde Python, C++, C#, transformers.js o el navegador.

La relevancia de esta ficha radica en que ofrece una alternativa lista para produccion y para entornos con recursos limitados: las variantes cuantizadas reducen el peso del modelo desde 952 MB (fp16) hasta 298 MB (yd-q4sf16), manteniendo una fidelidad de 0.988 respecto al grafo float32 de referencia. El modelo soporta mas de 90 idiomas segun los metadatos de la model card y se distribuye bajo licencia Apache 2.0, lo que facilita su integracion en pipelines de busqueda semantica, RAG y sistemas de recomendacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NomicBERT con mezcla de expertos (MoE), segun tags `nomic_bert` y modelo base `nomic-embed-text-v2-moe` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), q8 (int8 dinamico), yd-q4sf16 (4.5 bits promedio, computo fp16), q4f16, q4 |
| Idiomas soportados | Mas de 90 idiomas, incluyendo en, es, fr, de, it, pt, pl, nl, tr, ja, vi, ru, id, ar, cs, ro, sv, el, uk, zh, hu, da, no, hi, fi, bg, ko, sk, th, he, ca, lt, fa, ms, sl, lv, mr, bn, sq, cy, be, ml, kn, mk, ur, fy, te, eu, sw, so, sd, uz, co, hr, gu, ce, eo, jv, la, zu, mn, si, ga, ky, tg, my, km, mg, pa, sn, ha, ht, su, gd, ny, ps, ku, am, ig, lo, mi, nn, sm, yi, st, tl, xh, yo, af, ta, tn, ug, az, ba, bs, dv, et, gl, gn, gv, hy |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano del repositorio | 6.7 GB |
| Pipeline | sentence-similarity / feature-extraction |
| Libreria | onnx |

## Arquitectura y entrenamiento

El modelo base `nomic-ai/nomic-embed-text-v2-moe` emplea una arquitectura NomicBERT con capas de mezcla de expertos, orientada a la generacion de embeddings de texto para tareas de similitud semantica y recuperacion. La model card del repositorio ONNX no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, por lo que esos datos deben consultarse en la ficha del modelo original.

La innovacion principal de esta publicacion es la ingenieria de cuantizacion: se ofrecen seis precisiones distintas construidas a partir de un grafo float32 de referencia (no publicado), con metricas de fidelidad medidas como similitud coseno frente a las salidas del grafo float32 sobre entradas reales. La variante `yd-q4sf16` (Youni Dynamic) emplea 4.5 bits en promedio con computo en float16 y alcanza una fidelidad de 0.988, mientras que `q4f16` obtiene 0.955 y `q8` baja a 0.915. Las variantes que perdian calidad o no aportaban ganancia fueron eliminadas del repositorio.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion de informacion.
- Soporte multilingue en mas de 90 idiomas, con cobertura destacada de lenguas europeas, asiaticas y de Oriente Medio.
- Ejecucion en multiples backends: Python (ONNX Runtime), C++, C#, transformers.js y navegador via onnxruntime-web.
- Soporte de WebGPU (requiere onnxruntime-web 1.30 o superior) y WASM para despliegue en cliente.
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni modos de pensamiento.

## Casos de uso

- Busqueda semantica en produccion: el modelo genera embeddings normalizados que permiten indexar y recuperar documentos por similitud coseno, con la ventaja de poder elegir la precision segun el presupuesto de memoria del servidor (desde 298 MB en yd-q4sf16 hasta 952 MB en fp16).
- Sistemas RAG (Retrieval-Augmented Generation): integrado como componente de recuperacion en pipelines de generacion aumentada, aprovechando su soporte multilingue para corpus mixtos en castellano, ingles, frances, aleman, etc.
- Clasificacion y clustering de textos: los vectores generados sirven como entrada para modelos de clasificacion o algoritmos de agrupamiento en tareas de moderacion de contenido, analisis de resenas o segmentacion de tickets.
- Despliegue en navegador: gracias a las variantes WASM y WebGPU, puede ejecutarse en aplicaciones web del lado del cliente sin enviar datos a un servidor, util para busqueda local en documentacion o notas personales.
- Deduplicacion y deteccion de near-duplicates: comparando embeddings de documentos o registros para identificar contenido repetido en bases de datos grandes, con la variante q8 (478 MB) como opcion equilibrada para CPU.
- Sistemas de recomendacion basados en contenido: representar items (articulos, productos, noticias) como vectores y calcular similitud para sugerir elementos relacionados, con latencias de hasta 55.9 runs/s en GPU segun el benchmark del autor.
- Edge computing y dispositivos con NPU: la variante int16 (A16W8) esta pensada para NPUs y WebNN, permitiendo inferencia en dispositivos sin GPU dedicada.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad y rendimiento medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Fidelidad (coseno vs fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 952 MB | GPU, CPU, WebGPU, WASM | 1.000 | 55.9 runs/s (GPU) | 1,173 MB |
| int16 | 1,055 MB | NPU, CPU, WebNN, WASM | 0.999 | no disponible | no disponible |
| q8 | 478 MB | CPU, WASM | 0.915 | 3.1 runs/s | 302 MB |
| yd-q4sf16 | 298 MB | GPU, CPU, WebGPU, WASM | 0.988 | 50.6 runs/s (GPU) | 579 MB |
| q4f16 | 545 MB | GPU, CPU, WebGPU, WASM | 0.955 | 51.1 runs/s (GPU) | 677 MB |
| q4 | 920 MB | CPU, WASM | 0.932 | 6.9 runs/s | 906 MB |

No se han publicado resultados de benchmarks estandar (MMLU, MTEB, etc.) en la informacion disponible. Las metricas anteriores corresponden a una ejecucion de todos los componentes del modelo sobre entradas grabadas.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 302 MB (q8 en CPU) y 1,173 MB (fp16 en GPU) segun la tabla del autor, medido en carga ligera.
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) es la referencia medida; cualquier GPU con CUDA y al menos 2 GB de VRAM libre deberia poder ejecutar las variantes fp16, q4f16 o yd-q4sf16.
- Cabe en GPU consumer: si, incluidas GPUs de gama media y baja; la variante yd-q4sf16 ocupa 579 MB de memoria.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, onnxruntime-web (WebGPU/WASM), Text Embeddings Inference y endpoints compatibles.
- Latencia y throughput: 55.9 runs/s en GPU con fp16, 51.1 runs/s con q4f16, 50.6 runs/s con yd-q4sf16; en CPU, 3.1 runs/s con q8 y 6.9 runs/s con q4 (medido en i7-8700K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| nomic-embed-text-v2-moe-ONNX (este) | no disponible (MoE) | no disponible | Apache 2.0 | ONNX (6 precisiones) | Conversion cuantizada, fidelidad medida |
| nomic-ai/nomic-embed-text-v2-moe | no disponible (MoE) | no disponible | Apache 2.0 | safetensors | Modelo original; referencia para la conversion |
| Otros modelos de embeddings multilingues | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no produce texto, codigo ni respuestas; solo representaciones vectoriales.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de recuperaciones erroneas si los umbrales de similitud no se calibran adecuadamente.
- La variante q8 pierde notablemente calidad (fidelidad 0.915) frente a fp16; en aplicaciones sensibles conviene preferir fp16, int16 o yd-q4sf16.
- Los graficos float32 de referencia no se publican, por lo que no es posible reproducir las metricas de fidelidad sin el modelo original.
- En navegador, la importacion `onnxruntime-web` sin el sufijo `/webgpu` usa un proveedor WebGPU antiguo donde las capas de 8 bits (yd-q4sf16) no cargan y algunos grafos fp16 producen salidas incorrectas; es necesario onnxruntime-web 1.30 o superior.
- La model card no detalla sesgos conocidos, composicion del dataset de entrenamiento ni limitaciones de contexto; deben consultarse en la ficha del modelo original.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `nomic-ai/nomic-embed-text-v2-moe`.
- El repositorio tiene solo 94 descargas y 0 likes en el momento de la consulta, lo que sugiere una validacion comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/nomic-embed-text-v2-moe-ONNX
- Modelo base: https://huggingface.co/nomic-ai/nomic-embed-text-v2-moe
- ONNX Runtime Web (referenciado en la model card): https://www.npmjs.com/package/onnxruntime-web
- Transformers.js (referenciado en la model card): https://huggingface.co/docs/transformers.js

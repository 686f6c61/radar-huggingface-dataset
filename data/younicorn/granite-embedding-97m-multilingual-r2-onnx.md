# Younicorn/granite-embedding-97m-multilingual-r2-ONNX

## Resumen

`granite-embedding-97m-multilingual-r2-ONNX` es la conversion a ONNX del modelo de embeddings multilingual de IBM `ibm-granite/granite-embedding-97m-multilingual-r2`, publicada por el usuario Younicorn. El modelo base es un encoder ModernBERT de 97 millones de parametros disenado para generar representaciones densas de texto (feature-extraction y similitud semantica) en mas de 50 idiomas, con licencia Apache 2.0. Esta variante no introduce entrenamiento nuevo: empaqueta en un unico repositorio los grafos ONNX en cinco precisiones (fp16, int16, q4f16, q4 y mxfp4) junto con sus pesos externos, de modo que cualquier runtime de ONNX Runtime pueda cargarlos directamente.

La relevancia practica de esta conversion esta en que habilita el despliegue del encoder en entornos donde el formato PyTorch original no es viable: navegador (WebGPU y WASM con onnxruntime-web 1.30 o superior), CPU sin GPU, NPU y WebNN, o pipelines de recuperacion de alta concurrencia. La model card reporta metricas de fidelidad frente al grafo float32 y datos de velocidad medidos en una RTX 4070 Ti (12 GB) con ONNX Runtime 1.29.

El modelo resuelve tareas de busqueda semantica, recuperacion aumentada (RAG), deduplicacion y clasificacion por similitud en escenarios multilingues con requisitos de memoria muy bajos: los grafos cuantizados ocupan entre 154 MB y 306 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 97 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), q4f16, q4, mxfp4 (OCP Microscaling, bloques de 32) |
| Idiomas soportados | 52 idiomas: ar, az, bg, bn, ca, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr, hu, id, is, it, ja, ka, kk, km, ko, lt, lv, mr, ms, nl, no, pl, pt, ro, ru, sk, sl, sq, sr, sv, sw, te, th, tl, tr, uk, ur, uz, vi, zh |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`), rutas `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 97 millones de parametros orientado a generacion de embeddings, no un modelo generativo. La conversion publicada por Younicorn no modifica la arquitectura: genera grafos ONNX a partir del modelo base de IBM y los exporta en varias precisiones. Los detalles del corpus de entrenamiento, el numero de tokens y si hubo fases de ajuste contrastivo o destilacion no se incluyen en la informacion disponible de esta variante; habria que consultar la model card del modelo base `ibm-granite/granite-embedding-97m-multilingual-r2`.

Tecnicamente, la aportacion de esta ficha es el conjunto de variantes cuantizadas y su fidelidad frente al grafo float32 de referencia (no publicado): fp16 logra fidelidad 1.000, int16 0.998, q4f16 0.933, mxfp4 0.913 y q4 0.908. Las variantes que perdian calidad o no aportaban mejora fueron eliminadas por el autor. La variante `mxfp4` almacena pesos en float de 4 bits en bloques de 32 con una escala compartida; ONNX Runtime 1.29 no dispone de kernel que calcule FP4 en la maquina de pruebas, por lo que su calidad se midio decodificando los pesos a float16.

## Capacidades

- Generacion de embeddings densos de texto para similitud semantica y recuperacion (pipeline `feature-extraction`).
- Soporte multilingue en 52 idiomas, incluidos arabe, chino, hindi, japones, coreano, ruso, turco y la mayoria de lenguas europeas.
- Evaluacion en MTEB (etiqueta declarada en el repositorio).
- Compatibilidad con Text Embeddings Inference (etiqueta `text-embeddings-inference`) y con endpoints compatibles.
- Ejecucion en navegador mediante onnxruntime-web 1.30 o superior con proveedor WebGPU (`onnxruntime-web/webgpu`), y tambien en WASM.
- Ejecucion en CPU, NPU y WebNN segun la precision.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio: es un encoder de embeddings.

## Casos de uso

- Busqueda semantica multilingue: indexar documentos con `fp16` o `q4f16` y recuperar por similitud coseno en cualquiera de los 52 idiomas soportados, con la ventaja de que el grafo ocupa entre 155 MB y 195 MB.
- RAG en produccion con CPU: la variante `q4` (292 MB, 129,5 queries/s en el i7-8700K) permite servir un recuperador denso sin GPU en servidores de bajo coste.
- Busqueda en el navegador: con `onnxruntime-web/webgpu` y el grafo `fp16` o `q4f16`, se puede calcular embeddings en cliente para busqueda local sobre documentos del usuario sin enviar datos a un servidor.
- Deduplicacion y agrupamiento de documentos: generar embeddings de un corpus y aplicar clustering o umbral de similitud para detectar duplicados en soporte, incidencias o catalogos multilingues.
- Clasificacion zero-shot por similitud: comparar cada texto contra descripciones de clase embebidas para enrutar tickets o moderar contenido sin entrenar un clasificador especifico.
- Filtrado previo de candidatos en motores de busqueda hibrida: usar el encoder como primera etapa de recuperacion y dejar el re-ranking a un modelo mayor, aprovechando el throughput de 2276 queries/s (q4f16) o 2927 queries/s (fp16) en GPU.
- Despliegue en NPU o WebNN: la variante `int16` (306 MB, fidelidad 0.998) esta pensada para aceleradores de bajo consumo en dispositivos locales.

## Benchmarks y rendimiento

Datos publicados en la model card para las variantes ONNX. Calidad medida como ndcg10 en recuperacion; fidelidad como similitud coseno frente al grafo float32; velocidad y memoria medidas en una RTX 4070 Ti (12 GB) con CUDA y un Intel i7-8700K, con ONNX Runtime 1.29. Los campos vacios no fueron medidos en las condiciones de esa precision.

| Precision | Tamano | Ejecuta en | Calidad (bitext-fr-en ndcg10) | Calidad (squad-en ndcg10) | Fidelidad vs fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|---|
| fp16 | 195 MB | GPU, CPU, WebGPU, WASM | 99,17 % | 77,80 % | 1,000 | 2927,5 queries/s (GPU) | 411 MB |
| int16 | 306 MB | NPU, CPU, WebNN, WASM | 99,17 % | 77,70 % | 0,998 | no disponible | no disponible |
| q4f16 | 155 MB | GPU, CPU, WebGPU, WASM | 99,03 % | 76,98 % | 0,933 | 2276,3 queries/s (GPU) | 359 MB |
| q4 | 292 MB | CPU, WASM | 98,80 % | 76,39 % | 0,908 | 129,5 queries/s | 304 MB |
| mxfp4 | 154 MB | TensorRT, CPU | 99,04 % | 77,93 % | 0,913 | no disponible | no disponible |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generativos en la informacion disponible, dado que el modelo es un encoder de embeddings.

## Requisitos de hardware

- VRAM estimada: entre 154 MB y 306 MB de pesos segun precision; la memoria del proceso medida en carga ligera es de 304 MB (q4), 359 MB (q4f16) y 411 MB (fp16), y aumenta con el tamano de batch y el pool de memoria por defecto de ONNX Runtime.
- GPU recomendadas: cualquier GPU con CUDA para los grafos fp16 y q4f16; la model card uso una RTX 4070 Ti de 12 GB como referencia. `mxfp4` esta pensado para GPUs con computo FP4 (por ejemplo, generaciones Blackwell) y no se midio su rendimiento.
- Cabe holgadamente en GPU consumer: con menos de 500 MB de memoria, corre en tarjetas de gama baja y tambien en CPU y NPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web 1.30+ para WebGPU y WASM, WebNN, TensorRT para mxfp4, y Text Embeddings Inference (etiqueta `text-embeddings-inference` en el repositorio).
- Latencia y throughput: 2927,5 queries/s en fp16 y 2276,3 queries/s en q4f16 sobre GPU; 129,5 queries/s en q4 sobre CPU (i7-8700K). No hay datos de latencia por query ni de throughput para int16 y mxfp4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| granite-embedding-97m-multilingual-r2-ONNX (esta ficha) | 97 M | no disponible | 52 | apache-2.0 | ONNX (5 precisiones) | Conversion comunitaria; incluye q4, q4f16, int16 y mxfp4 |
| ibm-granite/granite-embedding-97m-multilingual-r2 | 97 M | no disponible | 52 | apache-2.0 | safetensors | Modelo base oficial en PyTorch |
| Alternativas de embeddings multilingues (por ejemplo, familia e5 o bge-m3) | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se han encontrado en la informacion disponible modelos comparables con datos verificables de parametros, contexto y rendimiento; la comparativa se limita al modelo base del que deriva esta conversion.

## Limitaciones y advertencias

- Es un encoder de embeddings: no genera texto libre, no soporta tool calling ni razonamiento multi-paso; usarlo para tareas generativas produce resultados invalidos.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la calidad de recuperacion puede degradarse en dominios muy tecnicos o con jerga no representada; los ndcg10 de squad-en (77 %) son notablemente inferiores a los de bitext-fr-en (99 %).
- Las variantes cuantizadas pierden fidelidad frente a float32 (q4 hasta 0,908); conviene validar la precision elegida sobre el corpus propio antes de pasar a produccion.
- `mxfp4` no tiene kernel de computo FP4 en ONNX Runtime 1.29; su calidad se midio decodificando a float16 y no hay datos de velocidad ni memoria. Requiere GPUs con soporte FP4.
- En navegador, el import generico `onnxruntime-web` incluye un proveedor WebGPU antiguo que produce salidas incorrectas en algunos grafos fp16; es obligatorio usar `onnxruntime-web/webgpu` 1.30 o superior y especificar `executionProviders: ["webgpu"]`.
- El grafo float32 de referencia no esta publicado, por lo que la fidelidad 1,000 de fp16 no puede verificarse localmente contra el original sin reconstruirlo.
- La longitud de contexto del modelo no se detalla en la ficha; no asumir ventanas largas sin consultar la model card del modelo base.
- El repositorio es una conversion comunitaria (usuario Younicorn) bajo licencia Apache 2.0 del modelo base: el uso comercial esta permitido, pero conviene revisar tambien las condiciones del modelo original de IBM.
- Las mediciones de rendimiento provienen de una unica configuracion de hardware y de ONNX Runtime 1.29; el throughput real variara con el batch, el pool de memoria y el proveedor de ejecucion.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/granite-embedding-97m-multilingual-r2-ONNX
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-97m-multilingual-r2
- Ningun otro enlace (paper, blog, repositorio de codigo o demo) aparece en la informacion proporcionada.

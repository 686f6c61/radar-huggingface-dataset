# Younicorn/bge-small-en-v1.5-ONNX

## Resumen

`Younicorn/bge-small-en-v1.5-ONNX` es una coleccion de grafos ONNX cuantizados del modelo de embeddings `BAAI/bge-small-en-v1.5`, publicado por el usuario Younicorn. El modelo base es un transformer BERT pequeno orientado a similitud de frases y recuperacion de informacion, y esta version empaqueta en un unico repositorio todas las precisiones disponibles: fp32, fp16, fp8, int16 y una cuantizacion dinamica propia llamada `yd-q4sf16` (4,5 bits de media).

El valor de esta publicacion es operativo: permite cargar el mismo modelo en ONNX Runtime desde Python, C++, C#, transformers.js o el navegador (WebGPU y WASM), con pesos externos en ficheros `*.onnx_data`. El repositorio completo ocupa 0,4 GB y la precision mas ligera pesa 27 MB, lo que lo hace util para despliegues en el borde, busquedas semanticas locales y entornos sin GPU dedicada.

Es relevante ahora porque las precisiones mas agresivas mantienen una fidelidad alta frente al grafo fp32 de referencia (0,988 en `yd-q4sf16`, 0,998 en fp8) con metricas de recuperacion casi identicas, lo que permite reducir memoria y latencia sin reentrenar. El modelo esta bajo licencia MIT y orientado exclusivamente a ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, fp8 (E4M3, W8A8), int16 (A16W8), yd-q4sf16 (dinamica, 4,5 bits de media) |
| Idiomas soportados | ingles (`language: en`) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`onnx/{componente}_{precision}.onnx` y `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es `BAAI/bge-small-en-v1.5`, un encoder BERT de la familia BGE v1.5 de BAAI, disenado para generar embeddings de frases y documentos usados en tareas de similitud y recuperacion (pipeline `feature-extraction`, tags `sentence-similarity` y `mteb`). Esta publicacion no reentrena el modelo: convierte el grafo a ONNX y produce variantes cuantizadas.

Las precisiones disponibles son fp32 (133 MB), fp16 (67 MB), fp8 con pesos y activaciones E4M3 en formato W8A8 (34 MB), int16 con activaciones int16 y pesos int8 en formato A16W8 (70 MB) y `yd-q4sf16`, una cuantizacion dinamica propia de 4,5 bits de media con computo en float16 (27 MB). El autor indica que las variantes que perdian calidad o no aportaban nada fueron eliminadas, y que el grafo fp32 se publica como referencia. No se detallan en la informacion disponible los datos de entrenamiento del modelo original (numero de tokens, composicion del corpus, uso de RLHF o DPO).

## Capacidades

- Generacion de embeddings de frases y documentos para similitud semantica y recuperacion (`feature-extraction`).
- Recuperacion de informacion y ranking, evaluado con las metricas de MTEB (`retrieval bitext-fr-en` y `retrieval squad-en`, con ndcg10).
- Ejecucion multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecucion en navegador con WebGPU y WASM (requiere onnxruntime-web 1.30 o superior para WebGPU).
- Despliegue en NPU y WebNN con la variante int16.
- Compatibilidad con text-embeddings-inference y endpoints (tags `text-embeddings-inference`, `endpoints_compatible`).
- No soporta generacion de texto, tool calling, agentes ni capacidades multimodales: es un encoder de embeddings.

## Casos de uso

- Busqueda semantica local en aplicaciones de escritorio: la variante `yd-q4sf16` (27 MB) cabe en memoria y permite indexar y consultar documentos en ingles sin GPU.
- Busqueda en el navegador con WebGPU: usando `onnxruntime-web/webgpu` 1.30 o superior, el modelo se ejecuta cliente-side para recomendaciones o busqueda dentro de una web sin enviar datos al servidor.
- RAG sobre documentacion tecnica en ingles: el grafo fp16 (67 MB, 3465,4 queries/s en GPU) sirve como codificador de consultas y fragmentos en un pipeline de recuperacion.
- Deduplicacion y agrupacion de textos: similitud entre frases para detectar duplicados en catalogos o tickets.
- Clasificacion zero-shot por prototipos: comparar embeddings de un texto contra frases de referencia por clase.
- Despliegue en CPU o NPU en entornos sin GPU: las variantes int16 y `yd-q4sf16` estan pensadas para CPU, NPU, WebNN y WASM.
- Servicio de embeddings compatible con text-embeddings-inference: integrable en endpoints HTTP para alimentar un indice vectorial.

## Benchmarks y rendimiento

Metricas publicadas por el autor para cada precision (ndcg10 en dos tareas de recuperacion de MTEB, fidelidad coseno frente al grafo fp32, velocidad en GPU y memoria del proceso):

| Precision | Tamano | Calidad (ndcg10) | Fidelidad a fp32 | Velocidad (GPU) | Memoria |
|---|---|---|---|---|---|
| fp32 | 133 MB | bitext-fr-en 72,29 % · squad-en 82,04 % | referencia | 2671,2 queries/s | 385 MB |
| fp16 | 67 MB | bitext-fr-en 72,31 % · squad-en 82,02 % | 1,000 | 3465,4 queries/s | 279 MB |
| fp8 | 34 MB | bitext-fr-en 71,99 % · squad-en 81,64 % | 0,998 | 4357,8 queries/s | 250 MB |
| int16 | 70 MB | bitext-fr-en 72,21 % · squad-en 81,82 % | 1,000 | no disponible | no disponible |
| yd-q4sf16 | 27 MB | bitext-fr-en 70,80 % · squad-en 82,11 % | 0,988 | 2035,4 queries/s | 235 MB |

Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29. La velocidad y memoria de fp8 corresponden a su ganancia frente a fp16 en TensorRT. No se han publicado resultados en la informacion disponible para benchmarks generales tipo MMLU o HumanEval, que no aplican a un modelo de embeddings.

## Requisitos de hardware

- VRAM estimada: las variantes van de 235 MB (yd-q4sf16) a 385 MB (fp32) de memoria de proceso en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime consume mas.
- GPU recomendadas: el autor midio en una RTX 4070 Ti (12 GB). Cualquier GPU NVIDIA con CUDA es suficiente dado el tamano; fp8 requiere TensorRT o CUDA.
- Cabe en GPU de consumo: si, con amplio margen, en cualquier GPU con pocos cientos de MB libres.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), onnxruntime-web (WebGPU/WASM, 1.30+), TensorRT, NPU y WebNN (int16), text-embeddings-inference.
- Latencia y throughput: hasta 4357,8 queries/s en fp8 y 3465,4 queries/s en fp16 en la RTX 4070 Ti segun el autor; no hay cifras publicadas para CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Younicorn/bge-small-en-v1.5-ONNX | no disponible | no disponible | ONNX (varias precisiones) | MIT | 27-133 MB segun precision; enfocado en despliegue ONNX |
| BAAI/bge-small-en-v1.5 (modelo base) | no disponible | no disponible | PyTorch/safetensors | MIT | Original en float; sin variantes ONNX empaquetadas |
| Otras variantes ONNX de BGE small | no disponible | no disponible | ONNX | MIT | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Solo ingles: no esta entrenado ni evaluado para espanol ni otros idiomas, aunque aparezca una tarea `bitext-fr-en` en sus metricas.
- Es un modelo de embeddings, no genera texto: no sirve para chat, agentes ni tool calling.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la similitud semantica puede devolver recuperaciones irrelevantes en dominios muy especializados.
- `yd-q4sf16` pierde algo de fidelidad (0,988) y de ndcg10 en bitext-fr-en (70,80 % frente a 72,29 % en fp32); conviene validar en el caso de uso concreto.
- En navegador, la importacion plana de `onnxruntime-web` usa un proveedor WebGPU antiguo: con el, `yd-q4sf16` no carga y algunos grafos fp16 dan salidas incorrectas. Hay que importar `onnxruntime-web/webgpu` 1.30+.
- Licencia MIT: permite uso comercial, pero conviene conservar el aviso de copyright y verificar la licencia del modelo base `BAAI/bge-small-en-v1.5`.
- El autor no detalla datos de contexto maximo ni de entrenamiento; si el pipeline depende de longitudes concretas hay que verificar en el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/bge-small-en-v1.5-ONNX
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5

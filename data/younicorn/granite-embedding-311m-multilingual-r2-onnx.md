# Younicorn/granite-embedding-311m-multilingual-r2-ONNX

## Resumen

Repositorio de grafos ONNX del modelo de embeddings `ibm-granite/granite-embedding-311m-multilingual-r2` de IBM, publicado por el usuario Younicorn. El modelo base es un encoder de arquitectura ModernBERT con 311 millones de parametros, orientado a generacion de embeddings de texto para tareas de recuperacion (retrieval) y similitud semantica en multiples idiomas. Esta variante ONNX empaqueta el modelo en nueve precisiones distintas (fp16, fp8, int16, int8, mxfp4, q4, q4f16, q8 y yd-q4sf16) dentro de un unico repositorio, con pesos externos en archivos `*.onnx_data`.

La relevancia de esta publicacion radica en la portabilidad: al estar en formato ONNX, los grafos pueden cargarse directamente desde cualquier runtime compatible (Python, C++, C#, transformers.js, WebGPU, WASM, TensorRT, NPU), sin depender de PyTorch. El autor incluye mediciones de fidelidad (similitud coseno frente al grafo float32 de referencia), velocidad y memoria en una RTX 4070 Ti de 12 GB y un Intel i7-8700K, lo que permite elegir la precision adecuada segun el hardware objetivo. El repositorio ocupa 5.4 GB e incluye todas las variantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder) |
| Parametros totales | 311 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8 estatico), mxfp4 (bloques de 32), q4, q4f16, q8 (int8 dinamico), yd-q4sf16 (Youni Dynamic, 4.5 bits de media) |
| Idiomas soportados | multilingue (lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es `granite-embedding-311m-multilingual-r2`, un encoder basado en ModernBERT con 311 millones de parametros, disenado para producir representaciones vectoriales de texto. Esta variante no reentrena el modelo: exporta los grafos a ONNX y genera versiones cuantizadas en distintas precisiones. Los grafos float32 de referencia se usan para construir el resto pero no se publican.

El autor indica que las variantes que perdian calidad o no aportaban ganancias fueron eliminadas. La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = identico). No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo tecnicas de alineacion como RLHF o DPO, ya que la model card se centra exclusivamente en el proceso de exportacion y cuantizacion.

## Capacidades

- Generacion de embeddings de texto para recuperacion (retrieval) y similitud semantica.
- Soporte multilingue segun el modelo base (idiomas concretos no disponibles).
- Ejecucion en multiples backends via ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, TensorRT y NPU.
- Precisiones optimizadas para distintos entornos: GPU (fp16, fp8, q4f16, yd-q4sf16), CPU (int8, q8, q4, mxfp4) y NPU/WebNN (int16, int8).
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Busqueda semantica en aplicaciones web: el grafo `fp16` (624 MB) o `q4f16` (465 MB) se ejecuta en WebGPU o WASM dentro del navegador via transformers.js, permitiendo busqueda local sin servidor.
- Recuperacion aumentada (RAG) en produccion: la variante `fp8` alcanza 1917.1 queries/s en GPU con CUDA/TensorRT, adecuada para indexar y consultar grandes corpus documentales.
- Sistemas de recomendacion por similitud: la variante `int8` (917 MB) corre en CPU a 43.2 queries/s con ndcg10 de 99.88 % en bitext-fr-en, suficiente para filtrado de candidatos en entornos sin GPU.
- Despliegue en dispositivos edge o NPU: `int16` e `int8` estan pensados para NPU, CPU, WebNN y WASM, con fidelidad practicamente identica al float32 (ndcg10 99.88 % en bitext-fr-en).
- Clasificacion y deduplicacion de documentos multilingues: el modelo base es multilingue y los embeddings permiten agrupar textos por similitud semantica.
- Pipelines de bajo consumo de memoria: `yd-q4sf16` ocupa 195 MB y consume 405 MB de memoria en GPU, con 1129.8 queries/s, adecuado para entornos con VRAM limitada.

## Benchmarks y rendimiento

Datos de fidelidad y rendimiento publicados por el autor (ONNX Runtime 1.29, RTX 4070 Ti 12 GB e Intel i7-8700K):

| Precision | Tamano | Calidad (ndcg10 bitext-fr-en) | Calidad (ndcg10 squad-en) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 624 MB | 99.88 % | 82.07 % | 1157.2 queries/s (GPU) | 853 MB |
| fp8 | 313 MB | 99.75 % | 81.55 % | 1917.1 queries/s | 720 MB |
| int16 | 917 MB | 99.88 % | 82.10 % | no disponible | no disponible |
| int8 | 917 MB | 99.88 % | 80.75 % | 43.2 queries/s | 925 MB |
| mxfp4 | 462 MB | 99.75 % | 81.85 % | no disponible | no disponible |
| q4 | 865 MB | 99.88 % | 82.23 % | 39.8 queries/s | 864 MB |
| q4f16 | 465 MB | 99.63 % | 82.33 % | 1206.9 queries/s (GPU) | 659 MB |
| q8 | 312 MB | 99.75 % | 80.72 % | 50.3 queries/s | 348 MB |
| yd-q4sf16 | 195 MB | 99.75 % | 81.78 % | 1129.8 queries/s (GPU) | 405 MB |

Nota del autor: la velocidad y memoria de `fp8` corresponden a su ganancia sobre `fp16` en TensorRT aplicada a la fila de `fp16`. Las celdas vacias no se midieron en las condiciones de esa precision.

## Requisitos de hardware

- VRAM estimada: entre 348 MB (`q8`) y 925 MB (`int8`) de memoria de proceso en carga ligera; el grafo `fp16` requiere 853 MB.
- GPU recomendadas: el autor midio en una NVIDIA RTX 4070 Ti (12 GB) con CUDA; `fp8` requiere TensorRT o CUDA.
- Cabe en GPU consumer: si, practicamente cualquier GPU con 1 GB o mas de VRAM puede ejecutar las variantes cuantizadas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebGPU, WASM, WebNN), TensorRT y NPU.
- Latencia y throughput: 1917.1 queries/s con `fp8` en GPU, 1206.9 queries/s con `q4f16`, 1157.2 queries/s con `fp16`, 1129.8 queries/s con `yd-q4sf16`; en CPU, 50.3 queries/s con `q8` y 39.8 queries/s con `q4`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Younicorn/granite-embedding-311m-multilingual-r2-ONNX | 311 M | no disponible | Apache 2.0 | ONNX (9 precisiones) | Exportacion cuantizada del modelo de IBM |
| ibm-granite/granite-embedding-311m-multilingual-r2 | 311 M | no disponible | Apache 2.0 | safetensors (PyTorch) | Modelo base original |
| Otros modelos de embeddings multilingues | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no produce texto, no soporta tool calling ni razonamiento.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion (no aplica a un encoder) ni limitaciones de contexto o idioma concretas.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base de IBM; conviene verificar los terminos del modelo original.
- Los grafos float32 de referencia no se publican; las metricas de fidelidad son relativas a ese grafo no disponible.
- Repositorio con 35 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad.
- El repositorio ocupa 5.4 GB al incluir las nueve precisiones; en produccion conviene descargar solo la variante necesaria.
- Las mediciones de velocidad y memoria se hicieron en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas recursos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/granite-embedding-311m-multilingual-r2-ONNX
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-311m-multilingual-r2

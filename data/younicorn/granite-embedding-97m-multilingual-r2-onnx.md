# Younicorn/granite-embedding-97m-multilingual-r2-ONNX

## Resumen

Este repositorio contiene graficos ONNX del modelo de embeddings `ibm-granite/granite-embedding-97m-multilingual-r2`, publicado por el usuario Younicorn. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion y cuantizacion del modelo original de IBM, empaquetada en un unico repositorio que incluye ocho precisiones distintas de los grafos ONNX. El objetivo es facilitar el despliegue en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js), evitando la dependencia de frameworks como PyTorch.

El modelo base es un encoder basado en la arquitectura ModernBERT, con 97 millones de parametros, disenado para generar representaciones vectoriales (embeddings) de texto multilingue. Su funcion principal es la recuperacion semantica: convertir frases y documentos en vectores densos que permiten busqueda por similitud, clustering y clasificacion. Los graficos ONNX aqui publicados conservan esa funcionalidad pero anaden opciones de cuantizacion que reducen el peso desde los 195 MB del grafo fp16 hasta los 100 MB de la variante propietaria `yd-q4mf16`.

La relevancia de este repositorio radica en la combinacion de un modelo de embeddings compacto con un formato de despliegue agnostico y multiples precisiones optimizadas para hardware diverso (GPU, CPU, NPU, WebGPU). El repositorio ocupa 1,5 GB y fue creado el 12 de diciembre de 2026, sin descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 97 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), mxfp4, q4, q4f16, q8f16, yd-q4mf16 (4,85 bits de media) |
| Idiomas soportados | multilingue (segun el modelo base; lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es un encoder transformer de la familia ModernBERT, una arquitectura que incorpora mejoras sobre el transformer clasico como attention con sesgo rotatorio (RoPE), capas de normalizacion pre-attention y un diseno optimizado para secuencias largas. Con 97 millones de parametros, esta orientado a la generacion de embeddings, no a la generacion de texto. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card del repositorio solo describe la conversion a ONNX y no los detalles del entrenamiento original de IBM.

La innovacion tecnica de este repositorio es la publicacion de ocho grafos ONNX con precisiones distintas, cada uno con pesos externos, y la inclusion de una variante propia denominada `yd-q4mf16` (Youni Dynamic) que combina 4,85 bits de media con computo en float16. Los autores indican que las variantes que perdian calidad fueron eliminadas y no se listan. Los grafos float32 de referencia no se publican. Las mediciones de calidad, velocidad y VRAM se realizaron en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo las precisiones exclusivas de CPU.

## Capacidades

- Generacion de embeddings de texto para recuperacion semantica y busqueda por similitud.
- Recuperacion bilingue y multilingue: la model card reporta resultados en `bitext-fr-en` (ndcg10 99,17 % en fp16) y `squad-en` (ndcg10 77,80 % en fp16).
- Ejecucion en multiples backends: Python, C++, C#, transformers.js, WebGPU, wasm, NPU y TensorRT.
- Cuantizacion selectiva: ocho precisiones con distintos compromisos de tamano, velocidad y calidad.
- No soporta generacion de texto, tool calling, agentes ni vision: es exclusivamente un modelo de embeddings.

## Casos de uso

- Busqueda semantica en produccion: el grafo `q8f16` (169 MB, 6112 items/s en RTX 4070 Ti) permite indexar y consultar grandes volumenes de documentos con una perdida de calidad minima (ndcg10 77,71 % en squad-en frente a 77,80 % en fp16).
- Recuperacion bilingue frances-ingles: el grafo `fp16` alcanza ndcg10 99,17 % en `bitext-fr-en`, adecuado para sistemas de traduccion asistida o recuperacion cross-lingue.
- Despliegue en navegador: la variante `q4f16` (155 MB) corre en WebGPU y permite busqueda semantica client-side sin backend.
- Clasificacion y clustering de textos: los embeddings generados pueden alimentar pipelines de agrupamiento o clasificacion con modelos ligeros aguas abajo.
- Sistemas RAG en entornos con recursos limitados: la variante `yd-q4mf16` (100 MB, 6980,6 items/s) ofrece el mejor throughput medido y cabe en CPU, GPU y wasm.
- Despliegue en NPU: el grafo `int16` (306 MB) esta pensado para aceleradores neuronales con soporte de activaciones int16.
- Integracion en aplicaciones .NET o C++: al ser ONNX puro, se carga directamente en ONNX Runtime sin dependencias de Python.

## Benchmarks y rendimiento

Los unicos datos publicados son los de la model card, medidos en una RTX 4070 Ti (12 GB) con ONNX Runtime 1.29. La calidad se expresa como ndcg10 (mayor es mejor) y la fidelidad como similitud coseno respecto al grafo float32.

| Precision | Tamano | Calidad (bitext-fr-en) | Calidad (squad-en) | Velocidad (items/s) | VRAM |
|---|---|---|---|---|---|
| fp16 | 195 MB | 99,17 % | 77,80 % | 5528,1 | 857 MB |
| fp8 | 98 MB | 99,05 % | 77,67 % | no disponible | no disponible |
| int16 | 306 MB | 99,17 % | 77,70 % | no disponible | no disponible |
| mxfp4 | 154 MB | 99,04 % | 77,93 % | no disponible | no disponible |
| q4 | 292 MB | 98,80 % | 76,39 % | no disponible | no disponible |
| q4f16 | 155 MB | 99,03 % | 76,98 % | 7306,1 | 795 MB |
| q8f16 | 169 MB | 99,17 % | 77,71 % | 6112,1 | 809 MB |
| yd-q4mf16 | 100 MB | 99,34 % | 76,90 % | 6980,6 | 745 MB |

No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un modelo de embeddings y no de generacion.

## Requisitos de hardware

- VRAM estimada: entre 745 MB (`yd-q4mf16`) y 857 MB (`fp16`) en las variantes medidas en GPU.
- GPU recomendadas: cualquier GPU con soporte CUDA; las mediciones se hicieron en una RTX 4070 Ti (12 GB). Las variantes fp8 y mxfp4 requieren hardware con soporte FP8 o FP4 (TensorRT).
- Cabe en GPU de consumo: si, todas las variantes medidas caben en GPUs consumer con al menos 1 GB de VRAM libre.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, wasm), WebGPU, TensorRT, ejecucion en NPU para `int16`.
- Latencia y throughput: 5528,1 items/s (fp16), 7306,1 items/s (q4f16), 6112,1 items/s (q8f16) y 6980,6 items/s (yd-q4mf16) en RTX 4070 Ti. No hay datos de latencia por item ni de throughput en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| granite-embedding-97m-multilingual-r2-ONNX (este) | 97 M | no disponible | Apache 2.0 | ONNX (8 precisiones) | Conversion cuantizada del modelo de IBM |
| ibm-granite/granite-embedding-97m-multilingual-r2 | 97 M | no disponible | Apache 2.0 | safetensors (PyTorch) | Modelo base original |
| Otros modelos de embeddings multilingues | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria (por ejemplo, modelos de embeddings de 100 M de parametros de otros proveedores) en terminos de rendimiento o contexto.

## Limitaciones y advertencias

- Es un modelo de embeddings, no de generacion: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- La model card no especifica la longitud maxima de contexto del modelo base; no disponible.
- No se detalla la lista concreta de idiomas soportados, solo que es multilingue.
- Los grafos float32 de referencia no se publican, por lo que no es posible verificar la fidelidad de las cuantizaciones de forma independiente.
- Las variantes fp8, int16 y mxfp4 no tienen mediciones de velocidad ni VRAM publicadas.
- El repositorio no registra descargas ni likes, y el autor (Younicorn) no es el desarrollador original del modelo; la calidad del empaquetado no esta avalada por IBM.
- Riesgo de sesgos y alucinaciones: no aplica directamente al ser un encoder, pero los embeddings pueden heredar sesgos del corpus de entrenamiento original, no documentado en esta model card.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base de IBM por si hubiera condiciones adicionales no reflejadas aqui.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/granite-embedding-97m-multilingual-r2-ONNX
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-97m-multilingual-r2

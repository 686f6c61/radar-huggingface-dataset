# Younicorn/embeddinggemma-2-ONNX

## Resumen

Younicorn/embeddinggemma-2-ONNX es una conversion a formato ONNX del modelo de embeddings google/embeddinggemma-2, publicada por el usuario Younicorn. El repositorio no contiene un modelo nuevo entrenado desde cero, sino los grafos ONNX del modelo base de Google en multiples precisiones numericas (fp16, fp8, int16, mxfp4, q4f16, q8 y q8f16), acompanados de los pesos externos en ficheros `*.onnx_data`. El objetivo es permitir la carga directa del modelo de embeddings en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js), sin depender del ecosistema de PyTorch.

La relevancia de esta publicacion radica en la portabilidad y en la variedad de precisiones ofrecidas en un unico repositorio: desde fp16 para GPU y WebGPU hasta q8 para CPU, pasando por mxfp4 para GPUs con soporte FP4 y int16 para NPU. El modelo base, embeddinggemma-2 de Google, es un modelo de embeddings derivado de la familia Gemma, orientado a tareas de recuperacion de informacion, similitud semantica y clasificacion zero-shot.

El repositorio ocupa 6,3 GB e incluye los grafos en todas las precisiones publicadas. No se proporcionan datos sobre el tamano de parametros del modelo base ni sobre su longitud de contexto en la informacion disponible. La licencia es Apache 2.0, heredada del modelo original de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings derivado de la familia Gemma; detalles del modelo base no proporcionados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), mxfp4 (bloques de 32), q4f16, q8 (int8 dinamico), q8f16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base google/embeddinggemma-2 ni su proceso de entrenamiento. Se trata de un modelo de embeddings, es decir, un encoder que transforma texto en vectores densos utilizables para recuperacion, similitud semantica y clasificacion. Por la nomenclatura y la familia a la que pertenece, cabe esperar una arquitectura transformer, pero no se confirman en la documentacion proporcionada ni el numero de capas, ni la dimension de los embeddings, ni el volumen de tokens de entrenamiento, ni si se aplicaron tecnicas de RLHF, DPO o entrenamiento contrastivo especifico.

La aportacion tecnica de este repositorio es la conversion y cuantizacion del modelo a ONNX en siete precisiones distintas, con validacion de calidad medida como fidelidad al grafo float32 (similitud coseno de las salidas) y mediante metricas de tarea sobre datasets concretos (ndcg10 en retrieval bitext-fr-en y squad-en, top1 en zero-shot cifar10 y stl10). Los grafos float32 de referencia no se publican. Las variantes que perdian calidad fueron descartadas y no aparecen listadas.

## Capacidades

- Generacion de embeddings de texto para recuperacion de informacion (retrieval), con resultados medidos en bitext-fr-en y squad-en.
- Similitud semantica entre textos y busqueda por vecino mas cercano.
- Clasificacion zero-shot de imagenes, segun las metricas reportadas sobre cifar10 y stl10 (top1 hasta 98,20 % en stl10 con fp16).
- Ejecucion en multiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, wasm, TensorRT y NPU.
- Soporte de precisiones adaptadas a hardware diverso: GPU, WebGPU, CPU, NPU, GPUs con FP4 y compiladores.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision general o audio en la informacion disponible.

## Casos de uso

- Busqueda semantica en produccion sobre CPU: la variante q8 (734 MB) permite desplegar un motor de embeddings en servidores sin GPU, con una perdida de calidad minima respecto a fp16 (ndcg10 de 99,71 % frente a 99,83 % en bitext-fr-en).
- Recuperacion aumentada (RAG) en aplicaciones web del lado del cliente: la variante q4f16 (629 MB) o q8f16 (920 MB) se ejecuta en WebGPU y wasm mediante transformers.js, lo que permite indexar y consultar documentos sin enviar datos a un servidor.
- Clasificacion zero-shot de imagenes en pipelines de vision: los grafos ONNX permiten usar el mismo modelo para etiquetar imagenes sin entrenamiento especifico, con top1 de 94,40 % en cifar10 y 98,20 % en stl10 en fp16.
- Deduplicacion y agrupamiento de documentos: los embeddings generados permiten calcular similitud coseno entre textos para detectar duplicados o agrupar contenido tematicamente en lotes de gran volumen.
- Despliegue en infraestructura con NPU: la variante int16 (1.187 MB, activaciones int16 y pesos int8) esta pensada para aceleradores neuronales, util en entornos de borde con requisitos de eficiencia energetica.
- Servicio de embeddings de alta concurrencia en GPU: la variante q8f16 alcanza 2.571,7 items/s en una RTX 4070 Ti con 2.582 MB de VRAM, adecuada para indexar grandes corpus en pipelines batch.
- Sistemas de recomendacion basados en contenido: los vectores del modelo permiten calcular afinidad entre items y perfiles de usuario sin depender de metadatos estructurados.

## Benchmarks y rendimiento

Resultados reportados por el autor, medidos en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo las precisiones exclusivas de CPU. La calidad se expresa con la metrica propia de cada tarea (ndcg10 en retrieval, top1 en clasificacion zero-shot).

| Precision | Tamano | Calidad (bitext-fr-en ndcg10) | Calidad (squad-en ndcg10) | cifar10 top1 | stl10 top1 | Velocidad (items/s) | VRAM |
|---|---|---|---|---|---|---|---|
| fp16 | 1.465 MB | 99,83 % | 85,87 % | 94,40 % | 98,20 % | 2.405,0 | 2.795 MB |
| fp8 | 736 MB | 99,88 % | 85,97 % | 93,40 % | 98,20 % | no medido | no medido |
| int16 | 1.187 MB | 99,83 % | 86,14 % | 94,40 % | 98,20 % | no medido | no medido |
| mxfp4 | 610 MB | 99,88 % | 84,85 % | 93,20 % | 97,80 % | no medido | no medido |
| q4f16 | 629 MB | 99,88 % | 85,45 % | 94,00 % | 98,20 % | 2.485,2 | 2.513 MB |
| q8 | 734 MB | 99,71 % | 83,83 % | 93,20 % | 96,40 % | no medido (CPU) | no medido |
| q8f16 | 920 MB | 99,83 % | 86,20 % | 94,40 % | 98,20 % | 2.571,7 | 2.582 MB |

No se han publicado resultados de benchmarks del modelo base google/embeddinggemma-2 en la informacion disponible, por lo que no es posible comparar directamente con otros modelos de embeddings.

## Requisitos de hardware

- VRAM estimada: entre 2.513 MB (q4f16) y 2.795 MB (fp16) en GPU, segun las mediciones del autor en una RTX 4070 Ti.
- GPU recomendadas: cualquier GPU con al menos 3 GB de VRAM para las variantes fp16, q4f16 y q8f16; las variantes fp8 y mxfp4 requieren hardware con soporte FP8 o FP4 (TensorRT, GPUs de nueva generacion).
- Cabe en GPU de consumo: si, en tarjetas como la RTX 4070 Ti empleada en las mediciones y en modelos con VRAM similar o superior.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, wasm, TensorRT y NPU.
- Latencia y throughput: 2.405,0 items/s (fp16), 2.485,2 items/s (q4f16) y 2.571,7 items/s (q8f16) en RTX 4070 Ti; el resto de precisiones no tienen mediciones publicadas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento del modelo base google/embeddinggemma-2 ni de otros modelos de embeddings que permitan una comparacion rigurosa de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- No se documentan los sesgos del modelo base ni del proceso de cuantizacion; deben evaluarse antes de un uso en produccion.
- Riesgo de alucinacion no aplicable en sentido estricto al ser un modelo de embeddings, pero si existe riesgo de recuperaciones erroneas o similitudes espurias en dominios alejados de los datos de entrenamiento.
- La variante q8 presenta la mayor perdida de calidad relativa (ndcg10 de 83,83 % en squad-en frente a 86,20 % en q8f16), por lo que conviene validar su idoneidad en la tarea concreta.
- No se especifican los idiomas soportados; las metricas de retrieval se limitan a pares frances-ingles (bitext-fr-en) e ingles (squad-en).
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar las condiciones originales de google/embeddinggemma-2.
- Los grafos float32 de referencia no se publican, lo que dificulta reproducir la validacion de fidelidad reportada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad sobre su correcto funcionamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/embeddinggemma-2-ONNX
- Modelo base: https://huggingface.co/google/embeddinggemma-2

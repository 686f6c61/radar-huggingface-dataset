# Younicorn/embeddinggemma-2-ONNX

## Resumen

Repositorio de grafos ONNX cuantizados del modelo de embeddings `google/embeddinggemma-2`, publicado por el usuario Younicorn. El objetivo es ofrecer el modelo base en multiples precisiones (fp16, int16, mxfp4, q4f16, q8 y q8f16) dentro de un unico repositorio, de modo que cualquier programa basado en ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlos directamente sin necesidad de convertir los pesos.

El modelo base, EmbeddingGemma 2 de Google, es un modelo de representaciones vectoriales (embeddings) orientado a tareas de recuperacion, similitud semantica y clasificacion zero-shot. Este repositorio no publica pesos en formato original ni el grafo float32 de referencia, sino exclusivamente las variantes ONNX cuantizadas con sus pesos externos (`*.onnx_data`).

Es relevante para desarrolladores que necesitan desplegar embeddings en entornos con recursos limitados (CPU, WebGPU, WASM, NPU) y que quieren elegir la precision segun el compromiso calidad/memoria/velocidad, con datos de fidelidad medidos frente al grafo float32 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/embeddinggemma-2; grafos ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), mxfp4, q4f16, q8 (int8 dinamico), q8f16 |
| Idiomas soportados | no disponibles (el modelo base se evalua en retrieval bitext-fr-en y squad-en) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `google/embeddinggemma-2` (tipo de transformer, numero de capas, dimensiones ocultas, datos de entrenamiento o uso de RLHF/DPO). Lo que si se especifica es que los grafos ONNX se construyen a partir de un grafo float32 de referencia que no se publica, y que las variantes cuantizadas se midieron frente a ese grafo en terminos de similitud coseno de las salidas sobre entradas reales (1 = identico).

Las precisiones publicadas y su definicion tecnica son: `fp16` (pesos y computo en float16), `int16` (activaciones int16, pesos int8, esquema A16W8), `mxfp4` (pesos MXFP4, floats de 4 bits en bloques de 32), `q4f16` (pesos de 4 bits, computo float16), `q8` (int8 dinamico en pesos y activaciones) y `q8f16` (pesos de 8 bits, computo float16). Las variantes que perdian calidad o no aportaban ganancia fueron eliminadas y no aparecen listadas.

## Capacidades

- Generacion de embeddings de texto para recuperacion (retrieval) y similitud semantica.
- Evaluado en tareas de retrieval bilingue frances-ingles (`bitext-fr-en`) y en `squad-en`.
- Evaluado en clasificacion zero-shot sobre imagenes (CIFAR-10 y STL-10), lo que indica uso como encoder multimodal en el modelo base.
- Ejecucion multiplataforma via ONNX Runtime: GPU con CUDA, CPU, WebGPU, WASM, NPU y WebNN segun la precision.
- No se documenta soporte de tool calling, agentes ni generacion de texto en la informacion disponible.
- No se documenta modo de razonamiento ni etiquetas think en la informacion disponible.

## Casos de uso

- Busqueda semantica y RAG en produccion: los grafos ONNX permiten integrar el modelo de embeddings en pipelines de recuperacion documental usando ONNX Runtime directamente, sin dependencias de PyTorch, eligiendo `q8` para CPU o `q4f16`/`fp16` para GPU.
- Despliegue en navegador: las variantes `fp16`, `q4f16`, `q8` y `q8f16` estan marcadas como compatibles con WebGPU y WASM, lo que permite generar embeddings en cliente para busqueda local o clasificacion sin servidor.
- Clasificacion zero-shot de imagenes: segun las metricas publicadas, el modelo alcanza top1 94,40 % en CIFAR-10 y 98,20 % en STL-10 con `fp16`, `int16`, `q4f16` y `q8f16`, por lo que sirve para clasificacion sin reentrenamiento.
- Recuperacion bilingue frances-ingles: las metricas de ndcg10 en `bitext-fr-en` se mantienen por encima del 99,7 % en todas las precisiones publicadas, adecuado para sistemas de busqueda multilingue.
- Entornos con NPU o WebNN: la variante `int16` esta marcada para NPU, CPU, WebNN y WASM, pensada para dispositivos con aceleracion de bajo consumo.
- Inferencia de alto rendimiento en GPU: `fp16` alcanza 1720,9 queries/s en una RTX 4070 Ti con ONNX Runtime 1.29, util para servicios de embeddings con alta concurrencia.
- Despliegue en contenedores ligeros: `q4f16` (629 MB) y `mxfp4` (610 MB) reducen el tamano del artefacto a menos de la mitad que `fp16` (1465 MB), adecuado para imagenes de contenedor pequenas.

## Benchmarks y rendimiento

Metricas publicadas por el autor, medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad es la similitud coseno frente al grafo float32 (1 = identico).

| Precision | Tamano | Retrieval bitext-fr-en (ndcg10) | Retrieval squad-en (ndcg10) | Zero-shot CIFAR-10 (top1) | Zero-shot STL-10 (top1) | Velocidad | Memoria |
|---|---|---|---|---|---|---|---|
| fp16 | 1.465 MB | 99,83 % | 85,87 % | 94,40 % | 98,20 % | 1720,9 queries/s (GPU) | 2.611 MB |
| int16 | 1.187 MB | 99,83 % | 86,14 % | 94,40 % | 98,20 % | no disponible | no disponible |
| mxfp4 | 610 MB | 99,88 % | 84,85 % | 93,20 % | 97,80 % | no disponible | no disponible |
| q4f16 | 629 MB | 99,88 % | 85,45 % | 94,00 % | 98,20 % | 1031,6 queries/s (GPU) | 1.713 MB |
| q8 | 734 MB | 99,71 % | 83,83 % | 93,20 % | 96,40 % | 27,1 queries/s | 1.403 MB |
| q8f16 | 920 MB | 99,83 % | 86,20 % | 94,40 % | 98,20 % | 1384,6 queries/s (GPU) | 2.061 MB |

Nota: la memoria indicada corresponde a la carga ligera del proceso; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas. Las celdas vacias de velocidad o memoria no se midieron en las condiciones propias de esa precision.

## Requisitos de hardware

- VRAM estimada: entre 610 MB (`mxfp4`) y 1.465 MB (`fp16`) de pesos; el proceso completo ocupa entre 1.403 MB (`q8`) y 2.611 MB (`fp16`) en carga ligera.
- GPU recomendadas: el autor midio con una RTX 4070 Ti (12 GB); no se publican mediciones en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, con margen amplio en tarjetas de 4-8 GB o superiores para las variantes cuantizadas.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, WASM, WebNN, TensorRT (`mxfp4`) y NPU (`int16`).
- Latencia y throughput: 1720,9 queries/s (`fp16`), 1384,6 queries/s (`q8f16`) y 1031,6 queries/s (`q4f16`) en GPU; 27,1 queries/s en `q8` sobre CPU.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia interna, la comparativa entre las propias precisiones del repositorio es la siguiente:

| Variante | Tamano | Calidad relativa | Uso recomendado |
|---|---|---|---|
| fp16 | 1.465 MB | Referencia de maxima fidelidad en GPU | GPU con VRAM holgada |
| q8f16 | 920 MB | Practicamente identica a fp16 | GPU con menos VRAM |
| q4f16 | 629 MB | Perdida minima (squad-en 85,45 % vs 85,87 %) | GPU/WebGPU con restricciones |
| mxfp4 | 610 MB | Perdida ligera en zero-shot (CIFAR-10 93,20 %) | TensorRT y CPU |
| int16 | 1.187 MB | Equivalente a fp16 en las metricas medidas | NPU y WebNN |
| q8 | 734 MB | Mayor perdida (squad-en 83,83 %, STL-10 96,40 %) | CPU y WASM |

## Limitaciones y advertencias

- El repositorio no publica el grafo float32 de referencia, por lo que no es posible reproducir las mediciones de fidelidad desde este repositorio.
- No se documentan sesgos conocidos del modelo base en la informacion disponible.
- No se documenta la longitud de contexto del modelo base, dato critico para planificar pipelines de retrieval sobre documentos largos.
- Los idiomas soportados no estan declarados; las evaluaciones publicadas se limitan a frances-ingles y a `squad-en`.
- La licencia apache-2.0 se hereda de `google/embeddinggemma-2`; conviene verificar las condiciones del modelo base antes de uso comercial.
- Las metricas de velocidad y memoria se midieron en un unico hardware (RTX 4070 Ti e i7-8700K) y con ONNX Runtime 1.29; no son extrapolables a otras configuraciones.
- El repositorio tiene 34 descargas y 0 likes, por lo que no cuenta con validacion de la comunidad.
- No se documenta soporte de tool calling, agentes ni generacion de texto: es un modelo de embeddings, no un modelo generativo conversacional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/embeddinggemma-2-ONNX
- Modelo base: https://huggingface.co/google/embeddinggemma-2

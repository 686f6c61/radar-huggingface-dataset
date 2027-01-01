# Younicorn/gte-modernbert-base-ONNX

## Resumen

gte-modernbert-base-ONNX es una distribucion en formato ONNX del modelo de embeddings de frases Alibaba-NLP/gte-modernbert-base, publicada por el usuario Younicorn. Su proposito es ofrecer el mismo modelo de extraccion de caracteristicas en varias precisiones cuantizadas (fp16, fp8, q8f16, yd-q8mf16 e int16) dentro de un unico repositorio, de modo que cualquier programa con ONNX Runtime pueda cargarlo directamente en Python, C++, C#, navegador (WebGPU/WASM) o entornos con NPU.

El modelo base es ModernBERT, un encoder basado en transformer con atencion optimizada para secuencias largas, orientado a tareas de recuperacion de informacion y similitud semantica (evaluado en MTEB). Esta redistribucion no altera la arquitectura ni la licencia (Apache 2.0), sino que anade grafos ONNX con cuantizacion y pesos externos, reduciendo el tamano por grafo desde 299 MB en fp16 hasta 150 MB en fp8.

Es relevante porque facilita el despliegue de un modelo de embeddings de referencia (usado en RAG y busqueda semantica) en infraestructura heterogenea, con cuantizaciones que conservan una fidelidad coseno de 0.990-1.000 frente al grafo float32 de referencia y velocidades de 1.200 a 2.035 consultas por segundo en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder ModernBERT (modelo base Alibaba-NLP/gte-modernbert-base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), q8f16 (8-bit pesos, compute fp16), yd-q8mf16 (Youni Dynamic, 8.4 bits de media), int16 (A16W8) |
| Idiomas soportados | ingles (tag `language: en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos `*.onnx_data`; ficheros `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

El modelo base, Alibaba-NLP/gte-modernbert-base, es un encoder ModernBERT especializado en embeddings de frases y recuperacion de informacion. ModernBERT sustituye parte de la atencion completa por atencion local con rotatory position embeddings, lo que permite procesar secuencias mas largas con menor coste computacional que un BERT clasico. La tarea declarada es `sentence-similarity` y `feature-extraction`, con evaluacion en MTEB.

Esta publicacion concreta no incluye entrenamiento nuevo: es una conversion del modelo base a grafos ONNX en cinco precisiones. Las variantes que perdian calidad o no aportaban mejoria fueron eliminadas por el autor; los grafos float32 de referencia no se publican. Las mediciones de fidelidad, velocidad y memoria se realizaron en una NVIDIA RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29 (GPU con CUDA, CPU para las precisiones destinadas a CPU).

## Capacidades

- Generacion de embeddings de frases y documentos para similitud semantica y recuperacion (retrieval).
- Extraccion de caracteristicas (`feature-extraction`) para pipelines de RAG, busqueda y clasificacion por similitud.
- Evaluado en MTEB en tareas de retrieval: bitext-fr-en y squad-en con ndcg10 reportado por precision.
- Ejecucion multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y WASM.
- En navegador, WebGPU requiere onnxruntime-web 1.30 o superior; la importacion `onnxruntime-web` clasica mantiene un proveedor WebGPU antiguo que no carga las capas de 8 bits.
- Soporte para despliegue en text-embeddings-inference y endpoints compatibles (tags `text-embeddings-inference` y `endpoints_compatible`).
- No se declaran capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes: es un modelo de embeddings.

## Casos de uso

- Busqueda semantica en produccion: indexar documentos con los grafos `q8f16` o `yd-q8mf16` (166-195 MB) y servir consultas con 1.500-1.537 queries/s en GPU, manteniendo ndcg10 de 88,95-89,00 % en squad-en.
- RAG sobre documentacion interna: generar embeddings de chunks y consultas en un servicio ONNX Runtime embebido en la aplicacion, sin dependencias de PyTorch.
- Inferencia en navegador: usar los grafos `fp16`/`q8f16` con onnxruntime-web 1.30+ (WebGPU o WASM) para busqueda semantica cliente-side sin enviar datos al servidor.
- Despliegue en edge o NPU: la variante `int16` (A16W8) esta pensada para NPU, CPU, WebNN y WASM, con ndcg10 de 88,81 % en squad-en y 94,37 % en bitext-fr-en.
- Deduplicacion y agrupamiento de textos: comparar embeddings coseno para detectar documentos o tickets duplicados en lotes, aprovechando la fidelidad de 1.000 frente a float32 en fp16 y q8f16.
- Servicio de similitud de frases compatible con text-embeddings-inference: desplegar el grafo `fp16` en un endpoint estandar de embeddings para pipelines existentes.
- Clasificacion zero-shot por prototipos: calcular embeddings de etiquetas y textos y asignar la clase mas cercana, con coste de memoria de 385-541 MB por proceso.

## Benchmarks y rendimiento

Datos publicados por el autor (RTX 4070 Ti 12 GB, i7-8700K, ONNX Runtime 1.29). La fidelidad es la similitud coseno frente al grafo float32 (1 = identico).

| Precision | Tamano | Calidad (ndcg10) | Fidelidad | Velocidad (GPU) | Memoria |
|---|---|---|---|---|---|
| fp16 | 299 MB | bitext-fr-en 94,67 % · squad-en 89,12 % | 1,000 | 1211,2 queries/s | 541 MB |
| yd-q8mf16 | 166 MB | bitext-fr-en 94,68 % · squad-en 89,00 % | 1,000 | 1536,8 queries/s | 385 MB |
| q8f16 | 195 MB | bitext-fr-en 94,67 % · squad-en 88,95 % | 1,000 | 1477,2 queries/s | 407 MB |
| fp8 | 150 MB | bitext-fr-en 93,65 % · squad-en 88,99 % | 0,990 | 2035,9 queries/s | 403 MB |
| int16 | 267 MB | bitext-fr-en 94,37 % · squad-en 88,81 % | 0,994 | no disponible | no disponible |

Notas del autor: la velocidad y memoria de `fp8` son su ganancia sobre `fp16` en TensorRT aplicada a la fila de `fp16`. La memoria corresponde a carga ligera del proceso; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas. No se publican resultados de MMLU, HumanEval ni GSM8K por tratarse de un modelo de embeddings.

## Requisitos de hardware

- VRAM/memoria de proceso: 385 MB (`yd-q8mf16`), 403 MB (`fp8`), 407 MB (`q8f16`), 541 MB (`fp16`); `int16` no medido.
- GPU de referencia medida: NVIDIA RTX 4070 Ti 12 GB con CUDA; `fp8` requiere TensorRT o CUDA.
- Cabe en cualquier GPU consumer moderna: el grafo mas grande (299 MB en fp16) deja amplio margen en tarjetas de 8-12 GB.
- Aceleradores: `int16` orientado a NPU, CPU, WebNN y WASM; el resto a GPU, CPU, WebGPU y WASM segun la tabla del autor.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), onnxruntime-web 1.30+ para WebGPU/WASM, TensorRT para `fp8`, text-embeddings-inference.
- Throughput medido en GPU: entre 1.211 y 2.036 queries/s segun precision; no se reportan latencias individuales ni rendimiento en CPU.

## Comparativa con modelos similares

| Modelo | Formato | Tamano por grafo | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gte-modernbert-base-ONNX | ONNX cuantizado | 150-299 MB | Hasta fp8 (W8A8) | Apache 2.0 | Hugging Face (112 descargas) |
| Alibaba-NLP/gte-modernbert-base | Pesos originales (no ONNX) | no disponible | float32/float16 | Apache 2.0 | Hugging Face, repo oficial del base model |
| Otras variantes ONNX del base model | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos de otros modelos comparables (por ejemplo, encoders de embeddings de tamano similar) en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo base esta etiquetado solo para ingles (`language: en`); los resultados en bitext-fr-en reflejan la tarea de retrieval, no soporte multilingue garantizado.
- Longitud de contexto: no se indica en la informacion disponible; conviene verificar la del modelo base antes de indexar documentos largos.
- Calidad `fp8`: pierde aproximadamente 1,02 puntos de ndcg10 en bitext-fr-en (93,65 % frente a 94,67 %) y su fidelidad coseno baja a 0,990; solo es recomendable si la velocidad (2.035,9 queries/s) es critica.
- Navegador: con la importacion `onnxruntime-web` clasica las capas de 8 bits no cargan y algunos grafos `fp16` dan salidas incorrectas; es obligatorio onnxruntime-web 1.30+ con `onnxruntime-web/webgpu`.
- Grafos float32 no publicados: la referencia de maximal precision solo existe via `fp16`.
- Mediciones limitadas: un unico hardware (RTX 4070 Ti + i7-8700K) y carga ligera; no extrapolar a lotes grandes sin probar el pool de memoria de ONNX Runtime.
- Como todo embedding, no genera texto ni razona: errores de recuperacion pueden pasar inadvertidos sin una capa de validacion.
- Uso comercial permitido por Apache 2.0, sin restricciones adicionales declaradas por el autor de la redistribucion.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/gte-modernbert-base-ONNX
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-modernbert-base
- ONNX Runtime Web (requerido 1.30+ para WebGPU): no disponible en la informacion proporcionada

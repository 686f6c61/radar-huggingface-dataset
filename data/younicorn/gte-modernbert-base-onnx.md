# Younicorn/gte-modernbert-base-ONNX

## Resumen

Younicorn/gte-modernbert-base-ONNX es una coleccion de grafos ONNX cuantizados del modelo de embeddings Alibaba-NLP/gte-modernbert-base, un encoder basado en la arquitectura ModernBERT disenado para generacion de representaciones vectoriales de texto (feature-extraction y sentence-similarity). El autor, Younicorn, publica en un unico repositorio todas las precisiones disponibles en formato `onnx/{componente}_{precision}.onnx`, con pesos externos en ficheros `*.onnx_data`, de modo que cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente.

El modelo resuelve el problema de desplegar un encoder de embeddings de alta calidad en entornos con restricciones de memoria o de plataforma: ofrece variantes de 150 MB a 299 MB que cubren GPU, CPU, WebGPU, WASM, NPU, WebNN y TensorRT. Es relevante ahora porque ModernBERT es una de las arquitecturas de encoder mas eficientes de la familia BERT (atencion con ventana deslizante y RoPE), y estas conversiones permiten usarla tanto en servidores como en navegador sin reentrenar.

El repositorio ocupa 1,1 GB e incluye las precisiones `fp16`, `yd-q8mf16`, `q8f16`, `fp8` e `int16`; los grafos en float32 son la referencia de la que se derivan y no se publican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atencion de ventana deslizante y RoPE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, yd-q8mf16 (8,4 bits de media, computo fp16), q8f16 (pesos 8 bits, computo fp16), fp8 (E4M3, W8A8), int16 (activaciones int16, pesos int8, A16W8) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano del repo | 1,1 GB |
| Pipeline | sentence-similarity / feature-extraction |
| Libreria | onnx |

## Arquitectura y entrenamiento

El modelo base, Alibaba-NLP/gte-modernbert-base, es un encoder ModernBERT orientado a generacion de embeddings y recuperacion de informacion. ModernBERT sustituye la atencion completa de BERT por atencion con ventana deslizante y atencion global intercalada, y emplea RoPE en lugar de embeddings posicionales absolutos, lo que reduce el coste cuadratico en secuencias largas. El modelo se evalua en tareas MTEB y se orienta a similitud de frases y recuperacion.

Este repositorio no entrena ningun modelo: convierte el modelo base a ONNX en varias precisiones. La cuantizacion `yd-q8mf16` ("Youni Dynamic") promedia 8,4 bits con computo en float16; `q8f16` usa pesos de 8 bits con computo float16; `fp8` usa pesos y activaciones FP8 E4M3 (W8A8); `int16` usa activaciones int16 con pesos int8 (A16W8). Las variantes que perdian calidad o no aportaban ganancia fueron eliminadas y no se listan. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de embeddings de texto para similitud de frases y recuperacion de informacion (retrieval).
- Feature extraction: representaciones vectoriales por secuencia utilizables en pipelines de busqueda semantica y RAG.
- Ejecucion en multiples backends de ONNX Runtime: GPU CUDA, CPU, WebGPU, WASM, NPU, WebNN y TensorRT.
- Ejecucion en navegador mediante onnxruntime-web 1.30 o superior (WebGPU y WASM).
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- Soporte multilingue: no; el modelo esta etiquetado solo para ingles (`en`).
- Tool calling, agentes, razonamiento multi-paso, vision, audio y modo thinking: no disponibles (es un encoder de embeddings, no un modelo generativo).

## Casos de uso

- Busqueda semantica en produccion: el modelo genera embeddings de documentos y consultas para un indice vectorial; las variantes `q8f16` (195 MB) o `yd-q8mf16` (166 MB) reducen memoria y mantienen ndcg10 de 94,68 % y 94,00 % respectivamente en retrieval bitext-fr-en y squad-en.
- RAG (retrieval-augmented generation): como encoder de recuperacion en pipelines que alimentan a un LLM; la precision `fp16` (299 MB) ofrece la mejor fidelidad (ndcg10 94,67 % en bitext-fr-en, 89,12 % en squad-en) con 1211,2 queries/s en GPU.
- Deduplicacion y clustering de textos: similitud coseno entre embeddings para agrupar documentos o detectar duplicados en corpus en ingles.
- Busqueda en navegador sin servidor: las variantes `fp16`, `yd-q8mf16` y `q8f16` corren en WebGPU y WASM con onnxruntime-web 1.30+, permitiendo similitud semantica en cliente.
- Despliegue en CPU o dispositivos edge: `int16` (267 MB) esta pensado para NPU, CPU, WebNN y WASM, y `yd-q8mf16` reduce la huella a 385 MB de memoria en carga ligera.
- Clasificacion y reranking de candidatos: usar los embeddings como entrada de un clasificador o reranker en pipelines de busqueda; el modelo base esta evaluado en MTEB.
- Inferencia de alto rendimiento con TensorRT: `fp8` alcanza 2035,9 queries/s (ganancia sobre `fp16` en TensorRT) con 403 MB de memoria, adecuado para servicios de recuperacion a gran escala.

## Benchmarks y rendimiento

Datos de calidad y rendimiento publicados por el autor (medidos en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29; la fidelidad es la similitud coseno frente al grafo float32):

| Precision | Tamano | Calidad (ndcg10 bitext-fr-en / squad-en) | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 299 MB | 94,67 % / 89,12 % | 1211,2 queries/s (GPU) | 541 MB |
| yd-q8mf16 | 166 MB | 94,68 % / 89,00 % | 1536,8 queries/s (GPU) | 385 MB |
| q8f16 | 195 MB | 94,67 % / 88,95 % | 1477,2 queries/s (GPU) | 407 MB |
| fp8 | 150 MB | 93,65 % / 88,99 % | 2035,9 queries/s | 403 MB |
| int16 | 267 MB | 94,37 % / 88,81 % | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; el modelo es un encoder de embeddings y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 385 MB y 541 MB de memoria de proceso en carga ligera segun la precision (`yd-q8mf16` 385 MB, `fp8` 403 MB, `q8f16` 407 MB, `fp16` 541 MB); lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.
- GPU recomendadas: el autor midio con una NVIDIA RTX 4070 Ti (12 GB); `fp8` requiere TensorRT o CUDA; `fp16`, `yd-q8mf16` y `q8f16` funcionan en GPU, CPU, WebGPU y WASM; `int16` en NPU, CPU, WebNN y WASM.
- Cabe en GPU de consumo: si, practicamente cualquier GPU con al menos 1 GB de VRAM libre; el modelo es muy pequeno (150-299 MB por grafo).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), onnxruntime-web 1.30+ para WebGPU y WASM, TensorRT para `fp8`, text-embeddings-inference y endpoints compatibles.
- Latencia y throughput estimados: 1211,2 queries/s con `fp16` en GPU, 1477,2 con `q8f16`, 1536,8 con `yd-q8mf16` y 2035,9 con `fp8` en TensorRT (ganancia sobre `fp16`); no hay datos de latencia en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/gte-modernbert-base-ONNX | no disponible | no disponible | ndcg10 94,67 % (bitext-fr-en) en fp16 | apache-2.0 | ONNX en HF |
| Alibaba-NLP/gte-modernbert-base | no disponible | no disponible | modelo base de referencia | apache-2.0 | HF (safetensors) |
| Otros encoders de embeddings en ONNX | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas de la misma categoria (mismo tamano o misma tarea).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; el modelo base esta entrenado principalmente en ingles y puede heredar sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes erroneas en dominios fuera de distribucion.
- Limitaciones de contexto o idioma: el modelo esta etiquetado solo para ingles (`en`); la longitud de contexto no esta disponible en la informacion proporcionada.
- Restricciones de licencia: apache-2.0, permisiva para uso comercial, heredada del modelo base.
- Caveats para produccion: los grafos float32 de referencia no se publican; `fp8` solo funciona en TensorRT o CUDA; en navegador, el import `onnxruntime-web` antiguo no carga las capas de 8 bits (`yd-q8mf16`, `q8f16`) y algunos grafos `fp16` dan salidas incorrectas, por lo que es obligatorio usar `onnxruntime-web/webgpu` 1.30 o superior; las variantes que perdian calidad o no aportaban ganancia fueron eliminadas.
- El repositorio tiene 95 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy limitado y poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/gte-modernbert-base-ONNX
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-modernbert-base

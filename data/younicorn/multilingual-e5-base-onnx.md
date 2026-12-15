# Younicorn/multilingual-e5-base-ONNX

## Resumen

Younicorn/multilingual-e5-base-ONNX es una conversion a formato ONNX del modelo de embeddings intfloat/multilingual-e5-base, publicada por el usuario Younicorn. El modelo base es un encoder de la familia XLM-RoBERTa disenado para generar representaciones vectoriales de texto multilingue, orientado a tareas de recuperacion de informacion, similitud semantica y busqueda vectorial (RAG). Esta version empaqueta en un unico repositorio los grafos ONNX en cuatro precisiones distintas (fp16, int16, q4f16 y yd-q4sf16), con pesos externos en archivos `*.onnx_data`.

La relevancia de esta publicacion radica en la portabilidad: al estar en ONNX, los grafos se pueden cargar directamente con ONNX Runtime desde Python, C++, C#, WebGPU, WASM o transformers.js, lo que permite desplegar el modelo en entornos de navegador, edge o servidor sin depender del ecosistema PyTorch. El autor reporta mediciones de fidelidad (similitud coseno frente al grafo float32) y de rendimiento sobre una NVIDIA RTX 4070 Ti y un Intel i7-8700K.

El repositorio ocupa 2.3 GB y se distribuye bajo licencia MIT, heredada del modelo original. No se trata de un modelo generativo, sino de un encoder de embeddings: su salida es un vector de representacion, no texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa, modelo base intfloat/multilingual-e5-base) |
| Parametros totales | no disponible (el modelo base e5-base tiene aproximadamente 278 M, dato no indicado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (float16), int16 (activaciones int16, pesos int8, A16W8), q4f16 (pesos 4 bits, computo float16), yd-q4sf16 (Youni Dynamic, 4.5 bits de media, computo float16) |
| Idiomas soportados | no disponible (el modelo base e5 es multilingue, pero la model card no lista idiomas) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia XLM-RoBERTa, tomado de intfloat/multilingual-e5-base. La publicacion de Younicorn no entrena el modelo: lo convierte a ONNX y genera variantes cuantizadas. Los grafos se organizan como `onnx/{component}_{precision}.onnx`, con los pesos externos en archivos `*.onnx_data` adyacentes. Los grafos float32 se usan como referencia para construir el resto y no se publican.

Las precisiones documentadas son: `fp16` (pesos y computo float16, 555 MB), `int16` (activaciones int16 y pesos int8, A16W8, 856 MB), `q4f16` (pesos de 4 bits con computo float16, 433 MB) y `yd-q4sf16` (Youni Dynamic, 4.5 bits de media con computo float16, 174 MB). El autor indica que las variantes que perdian calidad o no aportaban nada fueron eliminadas y no se listan. No se detalla el proceso de cuantizacion ni el dataset de calibracion.

## Capacidades

- Generacion de embeddings de texto para recuperacion de informacion y similitud semantica (no es un modelo generativo).
- Recuperacion multilingue y bitexto, segun las metricas reportadas sobre los conjuntos bitext-fr-en y squad-en.
- Ejecucion en multiples backends via ONNX Runtime: Python, C++, C#, WebGPU, WASM, WebNN, transformers.js.
- Soporte de precisiones para GPU, CPU, NPU y navegador segun la variante.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento, al no ser un modelo generativo.

## Casos de uso

- Busqueda semantica en produccion: el modelo genera embeddings de consultas y documentos para un indice vectorial; la variante `fp16` o `q4f16` permite servir consultas a miles por segundo en GPU (2715,2 y 2580,3 queries/s respectivamente en RTX 4070 Ti).
- RAG (retrieval-augmented generation) en pipelines de LLM: se usa como retriever para recuperar fragmentos relevantes antes de pasarlos a un modelo generativo, aprovechando su naturaleza multilingue.
- Despliegue en navegador con transformers.js o WebGPU: la variante `yd-q4sf16` (174 MB, 389 MB de memoria) permite ejecutar el encoder en cliente sin servidor.
- Ejecucion en edge o NPU: la variante `int16` (A16W8) esta pensada para NPU, CPU, WebNN y WASM, adecuada para dispositivos sin GPU dedicada.
- Clasificacion y agrupacion de documentos por similitud coseno: los embeddings permiten clustering y deduplicacion de textos multilingues.
- Integracion en servicios C++ o C#: al ser ONNX, se carga directamente con ONNX Runtime sin dependencias de PyTorch, util en aplicaciones de escritorio o backends no Python.

## Benchmarks y rendimiento

El autor reporta fidelidad (similitud coseno frente al grafo float32) y metricas de recuperacion (ndcg10) sobre bitext-fr-en y squad-en, ademas de velocidad y memoria en una RTX 4070 Ti (12 GB) con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Calidad (ndcg10) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 555 MB | GPU, CPU, WebGPU, WASM | bitext-fr-en 99,29 % · squad-en 89,29 % | 2715,2 queries/s (GPU) | 745 MB |
| int16 | 856 MB | NPU, CPU, WebNN, WASM | bitext-fr-en 99,15 % · squad-en 89,33 % | no disponible | no disponible |
| q4f16 | 433 MB | GPU, CPU, WebGPU, WASM | bitext-fr-en 99,17 % · squad-en 88,15 % | 2580,3 queries/s (GPU) | 486 MB |
| yd-q4sf16 | 174 MB | GPU, CPU, WASM | bitext-fr-en 99,01 % · squad-en 89,95 % | 2702,2 queries/s (GPU) | 389 MB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible, al no ser un modelo generativo.

## Requisitos de hardware

- VRAM/memoria estimada: entre 389 MB (yd-q4sf16) y 745 MB (fp16) en carga ligera, segun mediciones del autor; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.
- GPU recomendadas: el autor midio sobre una NVIDIA RTX 4070 Ti (12 GB) con CUDA; cualquier GPU con soporte CUDA o WebGPU deberia poder ejecutar las variantes fp16, q4f16 y yd-q4sf16.
- Cabe en GPU de consumo: si, con margen amplio; los requisitos de memoria son inferiores a 1 GB.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebGPU, WASM, WebNN), transformers.js.
- Latencia y throughput: 2715,2 queries/s (fp16), 2580,3 queries/s (q4f16) y 2702,2 queries/s (yd-q4sf16) en GPU; no se reportan datos de CPU ni de latencia individual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Younicorn/multilingual-e5-base-ONNX | no disponible (base ~278 M) | no disponible | MIT | ONNX | Cuatro precisiones, enfocado a portabilidad |
| intfloat/multilingual-e5-base | ~278 M (no indicado en la ficha) | no disponible | MIT | PyTorch/safetensors | Modelo original del que deriva |
| Otros modelos de embeddings multilingues | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con otros modelos de embeddings en la informacion proporcionada.

## Limitaciones y advertencias

- Es un encoder de embeddings, no un modelo generativo: no produce texto, razonamiento ni codigo.
- La model card no lista los idiomas soportados ni la longitud de contexto; estos datos deben consultarse en la ficha del modelo base intfloat/multilingual-e5-base.
- Las metricas de calidad reportadas son de fidelidad frente al grafo float32 y de recuperacion en dos conjuntos concretos (bitext-fr-en y squad-en), no una evaluacion exhaustiva multilingue.
- Las mediciones de velocidad y memoria corresponden a un hardware concreto (RTX 4070 Ti, i7-8700K) y a carga ligera; no son extrapolables a otros entornos.
- Los grafos float32 de referencia no se publican, lo que dificulta reproducir la comparacion de fidelidad.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base intfloat/multilingual-e5-base.
- El repositorio tiene pocas descargas (34) y ningun like, lo que indica una adopcion muy limitada y ausencia de validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/multilingual-e5-base-ONNX
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-base

# Younicorn/pplx-embed-v2-late-0.6b-ONNX

## Resumen

`Younicorn/pplx-embed-v2-late-0.6b-ONNX` es una coleccion de grafos ONNX cuantizados del modelo de embeddings `perplexity-ai/pplx-embed-v2-late-0.6b`, desarrollado originalmente por Perplexity AI y republicado en formato ONNX por el usuario Younicorn. El modelo base es un encoder de 0,6 mil millones de parametros orientado a la extraccion de caracteristicas y a la similitud semantica de frases, con soporte multilingue y evaluado en tareas MTEB.

El repo agrupa en un unico espacio todas las precisiones disponibles (`fp16`, `int16`, `int8`, `q8`, `yd-q4sf16`, `q4f16`, `q4` y `mxfp4`), con pesos externos en ficheros `*.onnx_data`. Esto permite cargar los grafos directamente desde cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) y ejecutar en GPU, CPU, NPU, WebGPU o WASM sin depender de una libreria de alto nivel.

Su relevancia practica es la portabilidad: las variantes de 4 y 8 bits reducen el tamano del modelo hasta 496 MB (`q8`) o 565 MB (`yd-q4sf16`), manteniendo una fidelidad de 0,995-1,000 respecto al grafo float32 en similitud coseno, lo que facilita desplegar busqueda semantica y reranking en entornos sin GPU dedicada o directamente en el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (familia Qwen3.5, segun tags) para embeddings |
| Parametros totales | 0,6 mil millones (indicado en el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 (W8A8), q8 (int8 dinamico), yd-q4sf16 (4,5 bits medios, computo fp16), q4f16, q4, mxfp4 (4 bits en bloques de 32) |
| Idiomas soportados | multilingue (idiomas concretos no disponibles) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `perplexity-ai/pplx-embed-v2-late-0.6b` es un encoder de la familia Qwen3.5 con 0,6 mil millones de parametros, entrenado para producir representaciones vectoriales (embeddings) de frases y pasajes, orientado a tareas de similitud semantica y recuperacion de informacion dentro de MTEB. Los detalles concretos de arquitectura interna (numero de capas, dimensiones, atencion) y del procedimiento de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

El repositorio ONNX no reentrena ni modifica el modelo: convierte los grafos a distintas precisiones. Las innovaciones tecnicas destacables son del proceso de cuantizacion: la variante `yd-q4sf16` ("Youni Dynamic") usa 4,5 bits de media con computo en float16, y `mxfp4` emplea el formato OCP Microscaling de floats de 4 bits en bloques de 32 con una escala compartida. Las variantes que perdian calidad o no aportaban mejoria fueron eliminadas y no se publican.

## Capacidades

- Extraccion de caracteristicas y generacion de embeddings de texto (pipeline `feature-extraction`).
- Similitud semantica de frases y reranking, con evaluacion en tareas MTEB (reranking de bitext-fr-en y squad-en).
- Soporte multilingue (el modelo base declara `language: ["multilingual"]`).
- Ejecucion en multipliples backends mediante ONNX Runtime: GPU CUDA, CPU, NPU, TensorRT, WebNN, WebGPU y WASM.
- Compatibilidad con transformers.js y con el proveedor WebGPU de onnxruntime-web 1.30 o posterior para despliegue en navegador.
- No es un modelo de generacion de texto: no tiene capacidades de chat, tool calling ni razonamiento generativo.

## Casos de uso

- Busqueda semantica sobre corpus documentales: el modelo genera embeddings de consultas y documentos para recuperacion por similitud vectorial, adecuado porque expone todas las precisiones en un mismo repo y permite elegir el equilibrio tamano/calidad segun el hardware.
- Reranking de resultados: la model card reporta metricas NDCG@10 en conjuntos de reranking (bitext-fr-en y squad-en), por lo que el modelo sirve para reordenar candidatos extraidos por un buscador lexico.
- Despliegue en navegador: con la variante `q4f16` o `yd-q4sf16` y onnxruntime-web mediante WebGPU o WASM, la similitud semantica puede ejecutarse del lado del cliente sin servidor.
- Sistemas de recomendacion de contenido: los embeddings de titulos y descripciones permiten calcular afinidad semantica entre articulos, catalogos o noticias, con variantes de 496-645 MB aptas para CPU.
- Agrupacion y deduplicacion de textos: el encoder convierte documentos en vectores que se pueden clusterizar (por ejemplo, con k-means) para detectar duplicados o agrupar temas por similitud.
- Inferencia en dispositivos sin GPU: las variantes `q8` (496 MB, 5,1 runs/s en CPU segun la card) y `q4` (1.146 MB) estan pensadas para ejecucion en CPU y WASM, lo que permite montar servicios de embeddings en entornos modestos.
- Integracion en pipelines C++ o C#: al ser grafos ONNX con pesos externos, pueden cargarse desde aplicaciones nativas sin necesidad de un stack Python.

## Benchmarks y rendimiento

Los unicos datos de calidad proporcionados son las metricas de reranking del grafo, medidas en un NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Calidad: reranking bitext-fr-en (NDCG@10) | Calidad: reranking squad-en (NDCG@10) | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| `fp16` | 989 MB | 99,38 % | 96,65 % | 1,000 | 38,6 runs/s (GPU) | 1.325 MB |
| `int16` | 1.260 MB | 99,82 % | 96,85 % | 1,000 | no disponible | no disponible |
| `int8` | 1.260 MB | no disponible | no disponible | 0,997 | 6,0 runs/s (CPU) | 1.282 MB |
| `q8` | 496 MB | 99,45 % | 96,78 % | 0,999 | 5,1 runs/s | 294 MB |
| `yd-q4sf16` | 565 MB | 99,45 % | 96,61 % | 1,000 | 38,2 runs/s (GPU) | 867 MB |
| `q4f16` | 645 MB | 99,82 % | 96,65 % | 0,997 | 36,9 runs/s (GPU) | 935 MB |
| `q4` | 1.146 MB | 99,82 % | 96,98 % | 0,995 | 5,0 runs/s | 1.151 MB |
| `mxfp4` | 638 MB | 99,63 % | 96,66 % | 0,996 | no disponible | no disponible |

No se han publicado resultados de benchmarks MTEB completos ni comparativas con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 867 MB y 1.325 MB de memoria de proceso en carga ligera segun la precision (valores medidos por el autor en la tabla anterior); lotes mayores o el pool de memoria por defecto de ONNX Runtime requieren mas.
- GPU recomendadas: el autor midio en una NVIDIA RTX 4070 Ti (12 GB) con CUDA; para `mxfp4` se necesitan GPUs capaces de computar FP4; `int8` esta orientado a NPU y TensorRT.
- Cabe en GPU de consumo: si, todas las variantes medidas caben holgadamente en 12 GB de VRAM; no hay datos para GPUs de gama inferior.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js) con proveedores CUDA, CPU, TensorRT, WebNN, WebGPU (onnxruntime-web 1.30 o posterior) y WASM; no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: 38,6 runs/s (`fp16`), 38,2 runs/s (`yd-q4sf16`), 36,9 runs/s (`q4f16`) en GPU; 6,0 (`int8`), 5,1 (`q8`) y 5,0 runs/s (`q4`) en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/pplx-embed-v2-late-0.6b-ONNX | 0,6 B | no disponible | NDCG@10 96,6-97,0 % en squad-en (segun precision) | MIT | ONNX cuantizado |
| perplexity-ai/pplx-embed-v2-late-0.6b | 0,6 B | no disponible | no disponible | MIT | pesos originales (no detallados) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un encoder de embeddings: no genera texto ni soporta chat, tool calling ni razonamiento generativo.
- La fidelidad a float32 nunca es exacta en las variantes cuantizadas (0,995 en `q4`, 0,997 en `int8` y `q4f16`, 0,996 en `mxfp4`); puede introducirse una degradacion pequena de calidad.
- `mxfp4` no dispone de kernel de computo de 4-bit floats en ONNX Runtime 1.29 en la maquina de pruebas: su calidad se midio decodificando los pesos a float16 y no hay datos de velocidad ni memoria; solo es util en GPUs que computen FP4.
- En navegador, la importacion generica de `onnxruntime-web` mantiene el proveedor WebGPU antiguo, con el que las capas de 8 bits (`yd-q4sf16`) no cargan y algunos grafos `fp16` dan salidas incorrectas; se requiere la importacion `onnxruntime-web/webgpu` 1.30 o posterior.
- La longitud de contexto del modelo no esta disponible, por lo que no se puede garantizar el procesamiento de textos largos sin verificar experimentalmente.
- Los idiomas concretos soportados no estan detallados; solo la etiqueta generica "multilingual".
- La medicion de memoria es en carga ligera; lotes mayores o el pool por defecto de ONNX Runtime incrementan el consumo.
- La licencia MIT del repositorio se hereda del modelo base; no se indican restricciones adicionales para uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/pplx-embed-v2-late-0.6b-ONNX
- Modelo base: https://huggingface.co/perplexity-ai/pplx-embed-v2-late-0.6b

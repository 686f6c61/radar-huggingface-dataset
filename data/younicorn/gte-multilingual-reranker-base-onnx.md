# Younicorn/gte-multilingual-reranker-base-ONNX

## Resumen

`Younicorn/gte-multilingual-reranker-base-ONNX` es una conversion a ONNX del modelo de reranking multilingue `Alibaba-NLP/gte-multilingual-reranker-base`, publicada por el usuario Younicorn. Se trata de un reranker basado en la arquitectura GTE (General Text Embeddings) de Alibaba-NLP, disenado para reordenar un conjunto de documentos candidatos segun su relevancia respecto a una consulta, una pieza clave en pipelines RAG (Retrieval-Augmented Generation) y busqueda semantica.

La aportacion principal de este repositorio es que empaqueta el modelo en multiples precisiones ONNX (fp16, int16, int8, q4, q4f16, q8 y una variante propietaria `yd-q4sf16`) en un unico espacio, de modo que cualquier runtime de ONNX (Python, C++, C#, transformers.js, WebGPU, WASM) puede cargarlas directamente sin depender de PyTorch. El repositorio ocupa 6,1 GB porque incluye todas las precisiones y sus pesos externos.

Es relevante para desarrolladores que necesitan desplegar reranking multilingue en entornos ligeros (CPU, WebGPU, navegador) con requisitos de memoria reducidos, ya que la variante `yd-q4sf16` ocupa solo 209 MB con una fidelidad de 0,999 respecto al grafo float32 de referencia, y la `q4f16` alcanza 151,6 ejecuciones por segundo en una RTX 4070 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (GTE, base model de Alibaba-NLP) |
| Parametros totales | no disponible (el modelo base es "base", sin cifra explicita en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 (W8A8 estatico), q4 (pesos 4-bit, computo fp32), q4f16 (pesos 4-bit, computo fp16), q8 (int8 dinamico), yd-q4sf16 (Youni Dynamic, 4,5 bits de media, computo fp16) |
| Idiomas soportados | no disponibles (el modelo base es multilingue por nombre, pero no se detalla la lista) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un reranker basado en la arquitectura GTE de Alibaba-NLP, un encoder transformer disenado para producir puntuaciones de relevancia entre consulta y documento. Al ser una conversion del modelo base `Alibaba-NLP/gte-multilingual-reranker-base`, la arquitectura y el entrenamiento corresponden a ese modelo original; la model card de esta conversion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La innovacion tecnica de este repositorio no reside en el entrenamiento sino en la conversion y cuantizacion: se publican grafos ONNX en siete precisiones distintas, con pesos externos separados, y se documenta la fidelidad de cada una respecto al grafo float32 de referencia (medida como similitud coseno de las salidas sobre entradas reales). Las variantes que perdian calidad o no aportaban nada fueron eliminadas. La variante `yd-q4sf16` (Youni Dynamic) es una cuantizacion propietaria de 4,5 bits de media con computo en float16.

## Capacidades

- Reranking multilingue de documentos candidatos frente a una consulta.
- Puntuacion de relevancia consulta-documento para pipelines de recuperacion.
- Ejecucion en multiples runtimes ONNX: Python, C++, C#, transformers.js, WebGPU y WASM.
- Compatibilidad con aceleracion en GPU (CUDA), CPU, NPU, TensorRT y WebNN segun la precision.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision ni audio; es un modelo de reranking, no un modelo generativo.
- No se documenta un modo de razonamiento ni etiquetas think.

## Casos de uso

- **RAG en produccion con requisitos de memoria ajustados**: usar la variante `yd-q4sf16` (209 MB, fidelidad 0,999) para reordenar los top-k documentos recuperados por un retriever vectorial antes de pasarlos al LLM generador, reduciendo el ruido en el contexto.
- **Busqueda semantica en navegador**: desplegar la variante `q4f16` o `fp16` via transformers.js o WebGPU para reranking en cliente sin backend, aprovechando que `fp16` corre a 180,6 ejecuciones por segundo en GPU.
- **Reranking en CPU sin GPU**: emplear `q8` (340 MB, 3,8 ejecuciones por segundo) o `q4` (865 MB, 2,8 ejecuciones por segundo) en servidores sin acelerador, con fidelidades de 0,996 y 0,969 respectivamente.
- **Integracion en pipelines C++ o C#**: cargar los grafos ONNX directamente desde aplicaciones nativas sin dependencia de PyTorch, usando la variante `int8` o `int16` para entornos con NPU o TensorRT.
- **Sistemas de atencion al cliente con base documental multilingue**: reordenar respuestas candidatas extraidas de una base de conocimiento antes de mostrarlas o pasarlas a un generador, aprovechando el caracter multilingue del modelo base.
- **Evaluacion offline de recuperacion**: usar la variante `fp16` en GPU (180,6 ejecuciones por segundo) para reordenar grandes conjuntos de candidatos en tareas de evaluacion de sistemas de recuperacion.
- **Despliegue en dispositivos edge con WASM**: la variante `q8` o `q4` con WASM permite reranking local en entornos con memoria limitada (422 MB y 921 MB de memoria de proceso respectivamente).

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Si publica metricas de fidelidad y velocidad de las precisiones ONNX respecto al grafo float32 de referencia, medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 629 MB | GPU, CPU, WebGPU, WASM | 1,000 | 180,6 runs/s (GPU) | 927 MB |
| int16 | 917 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| int8 | 917 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,953 | 3,2 runs/s | 1.004 MB |
| q4 | 865 MB | CPU, WASM | 0,969 | 2,8 runs/s | 921 MB |
| q4f16 | 466 MB | GPU, CPU, WebGPU, WASM | 0,995 | 151,6 runs/s (GPU) | 767 MB |
| q8 | 340 MB | CPU, WASM | 0,996 | 3,8 runs/s | 422 MB |
| yd-q4sf16 | 209 MB | GPU, CPU, WASM | 0,999 | 153,6 runs/s (GPU) | 527 MB |

Nota: una ejecucion equivale a una llamada de todos los componentes sobre entradas grabadas. La memoria indicada es la del proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.

## Requisitos de hardware

- **VRAM estimada**: no se publica VRAM exacta; se documenta memoria de proceso en carga ligera entre 422 MB (q8) y 1.004 MB (int8).
- **GPU recomendadas**: la model card reporta mediciones en una NVIDIA RTX 4070 Ti (12 GB); no se listan otras GPU recomendadas.
- **Cabe en GPU consumer**: si, la RTX 4070 Ti (12 GB) se uso para las mediciones; las variantes GPU (fp16, q4f16, yd-q4sf16) usan menos de 1 GB de memoria de proceso, por lo que caben en GPU consumer de gama media.
- **Opciones de despliegue**: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, WASM, WebNN, TensorRT y NPU segun la precision.
- **Latencia y throughput**: en GPU, 180,6 runs/s (fp16), 151,6 runs/s (q4f16) y 153,6 runs/s (yd-q4sf16); en CPU, 2,8 runs/s (q4), 3,2 runs/s (int8) y 3,8 runs/s (q8).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. Como referencia, el modelo base `Alibaba-NLP/gte-multilingual-reranker-base` es la alternativa natural en formato PyTorch/safetensors, mientras que esta conversion ofrece formatos ONNX cuantizados para despliegue ligero. No se dispone de datos para comparar con otros rerankers (por ejemplo, de la familia BGE o Cohere) en parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Es un modelo de reranking, no un modelo generativo: no produce texto ni soporta tool calling ni agentes.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos en la informacion proporcionada.
- No se detalla la longitud de contexto ni la lista de idiomas soportados; el modelo base es multilingue por nombre, pero no se confirma la cobertura.
- La fidelidad de las cuantizaciones no es 1,000 en todos los casos: `int8` baja a 0,953 y `q4` a 0,969 respecto a float32, lo que puede afectar al orden de relevancia en casos limite.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar los terminos del modelo base `Alibaba-NLP/gte-multilingual-reranker-base`.
- El repositorio ocupa 6,1 GB por incluir todas las precisiones; en produccion conviene descargar solo la variante necesaria.
- La variante `yd-q4sf16` es una cuantizacion propietaria de Younicorn; su compatibilidad con runtimes distintos de ONNX Runtime no esta documentada.
- El modelo tiene 35 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/gte-multilingual-reranker-base-ONNX
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-multilingual-reranker-base

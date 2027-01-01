# Younicorn/answerai-colbert-small-v1-ONNX

## Resumen

`Younicorn/answerai-colbert-small-v1-ONNX` es una conversion a ONNX del modelo de recuperacion `answerdotai/answerai-colbert-small-v1`, un reranker y retriever multi-vector basado en la arquitectura ColBERT. El modelo original lo desarrolla Answer.AI sobre un encoder BERT pequeno, y esta version lo empaqueta en grafos ONNX en multiples precisiones (fp16, fp8, int16, q8, q4f16 y mxfp4) dentro de un unico repositorio, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js, WebGPU o WASM) puede cargarlos directamente.

El problema que resuelve es el de la recuperacion y el reordenamiento de pasajes (passage retrieval y text ranking) con latencia baja y huella de memoria reducida, algo critico en pipelines de RAG y en despliegues en el navegador o en el edge. Al ofrecer todas las precisiones en un solo repositorio, permite elegir el compromiso entre calidad, velocidad y memoria sin cambiar de modelo ni de API.

Su relevancia actual radica en que la cuantizacion a 4 y 8 bits mantiene una fidelidad muy alta respecto al grafo float32 de referencia (coseno entre 0,991 y 1,000 segun la precision), con tamanos que van de los 68 MB de `fp8` y `q8` a los 140 MB de `int16`. El repositorio ocupa 0,7 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) con representaciones multi-vector estilo ColBERT |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q8 (int8 dinamico), q4f16 (pesos 4 bits, computo fp16), mxfp4 (MXFP4, bloques de 32) |
| Idiomas soportados | ingles (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (grafo `.onnx` con pesos externos `.onnx_data`) |

Precisiones disponibles y sus caracteristicas segun la model card:

| Precision | Tamano | Ejecuta en | Calidad (reranking squad-en, nDCG@10, %) | Fidelidad vs float32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| `fp16` | 134 MB | GPU, CPU, WebGPU, WASM | 96,04 | 1,000 | 29,2 queries/s (GPU) | 371 MB |
| `fp8` | 68 MB | TensorRT, CUDA | 96,02 | 0,999 | 35,9 queries/s | 301 MB |
| `int16` | 140 MB | NPU, CPU, WebNN, WASM | 96,07 | 1,000 | no disponible | no disponible |
| `q8` | 68 MB | CPU, WASM | 96,11 | 0,991 | 0,92 queries/s | 94 MB |
| `q4f16` | 73 MB | GPU, CPU, WebGPU, WASM | 95,70 | 0,994 | 27,4 queries/s (GPU) | 309 MB |
| `mxfp4` | 71 MB | TensorRT, CPU | 95,66 | 0,992 | no disponible | no disponible |

## Arquitectura y entrenamiento

La arquitectura subyacente es un encoder BERT de la familia `answerai-colbert-small-v1`, entrenado para producir representaciones multi-vector (una por token) con la interaccion tardia caracteristica de ColBERT: la relevancia entre consulta y documento se calcula como el maximo de los productos escalares entre los vectores de la consulta y los del pasaje. Este esquema permite indexar y reordenar pasajes con mejor calidad que un bi-encoder clasico a costa de mayor tamano de indice.

Esta version concreta no entrena nada nuevo: es una exportacion a ONNX del modelo base en todas sus precisiones, con pesos externos adyacentes. No se detallan en la informacion disponibles los datos de entrenamiento del modelo original (tokens, composicion del dataset, uso de RLHF/DPO o tecnicas de destilacion), por lo que esos datos deben consultarse en la model card de `answerdotai/answerai-colbert-small-v1`.

La innovacion tecnica de este repositorio es la cobertura completa de precisiones en un unico lugar, con fidelidad medida frente al grafo float32 de referencia y eliminacion de las variantes que perdian calidad o no aportaban ganancia. Incluye soporte explicito para WebGPU (ONNX Runtime 1.30 o superior) y WASM, y almacenamiento MXFP4 en bloques de 32 con una escala compartida (OCP Microscaling).

## Capacidades

- Recuperacion de pasajes y reordenamiento de textos (text ranking) con puntuaciones multi-vector.
- Generacion de representaciones de consulta y de documento susceptibles de indexado y busqueda semantica.
- Integracion con RAGatouille para pipelines de retrieval-augmented generation.
- Ejecucion en navegador mediante onnxruntime-web, tanto con WebGPU como con WASM.
- Ejecucion en CPU, GPU CUDA, TensorRT, NPU y WebNN segun la precision elegida.
- Compatibilidad con Text Embeddings Inference y endpoints compatibles (tags `text-embeddings-inference` y `endpoints_compatible`).
- Soporte multilingue: solo ingles.
- No dispone de generacion de texto, tool calling, capacidades de agente ni vision.

## Casos de uso

- Reordenamiento de resultados en un buscador corporativo: se recupera un conjunto candidato con un indice vectorial barato (BM25 o un bi-encoder) y este modelo reordena con puntuacion multi-vector; la precision de nDCG@10 cercana al 96 % en squad-en y los 29 queries/s en GPU lo hacen viable para consultas interactivas.
- Pipelines RAG en produccion: integrado con RAGatouille, se usa para seleccionar los pasajes mas relevantes que se inyectaran en el contexto de un LLM, reduciendo el numero de pasajes necesarios y el coste de tokens.
- Busqueda en el navegador con WebGPU o WASM: el grafo `fp16` o `q4f16` puede cargarse con onnxruntime-web 1.30 o superior y ejecutarse en el cliente, lo que permite busqueda semantica offline o con baja latencia sin enviar documentos a un servidor.
- Despliegue en CPU de bajo coste: la variante `q8` ocupa 68 MB en disco y 94 MB de memoria en ejecucion, con una fidelidad de 0,991, adecuada para servicios en contenedores sin GPU o con presupuesto de memoria muy ajustado.
- Servicio de alta concurrencia en GPU: la variante `fp8` en TensorRT alcanza 35,9 queries/s con 301 MB de memoria, lo que permite atender cargas de reordenamiento con tasas de peticiones elevadas en una sola GPU.
- Indexacion de corpus para busqueda semantica: las representaciones multi-vector del modelo pueden almacenarse para construir un indice ColBERT y consultarse despues con el mismo modelo en la precision de reordenamiento.
- Evaluacion y experimentacion en entornos sin GPU: las variantes para CPU y WASM permiten reproducir el reordenamiento en portatiles o entornos de CI sin hardware especializado.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de calidad y fidelidad de cada precision en la tarea de reranking sobre squad-en:

| Precision | nDCG@10 (%) | Fidelidad (coseno vs float32) | Velocidad | Memoria |
|---|---|---|---|---|
| `fp16` | 96,04 | 1,000 | 29,2 queries/s (GPU) | 371 MB |
| `fp8` | 96,02 | 0,999 | 35,9 queries/s | 301 MB |
| `int16` | 96,07 | 1,000 | no disponible | no disponible |
| `q8` | 96,11 | 0,991 | 0,92 queries/s | 94 MB |
| `q4f16` | 95,70 | 0,994 | 27,4 queries/s (GPU) | 309 MB |
| `mxfp4` | 95,66 | 0,992 | no disponible | no disponible |

Las medidas de velocidad y memoria se realizaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La velocidad y la memoria de `fp8` son la ganancia frente a `fp16` en TensorRT aplicada a la fila de `fp16`. La calidad de `mxfp4` se midio con los mismos pesos decodificados a float16, ya que ONNX Runtime 1.29 no tiene kernel para computar FP4 en la maquina de pruebas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria en ejecucion segun precision: 371 MB (`fp16`), 301 MB (`fp8`), 94 MB (`q8`), 309 MB (`q4f16`); para `int16` y `mxfp4` no se han publicado cifras.
- Tamanos en disco por variante: 134 MB (`fp16`), 68 MB (`fp8`), 140 MB (`int16`), 68 MB (`q8`), 73 MB (`q4f16`), 71 MB (`mxfp4`).
- GPU recomendadas: los datos de velocidad se midieron en una RTX 4070 Ti (12 GB); `fp8` requiere TensorRT o CUDA, y `mxfp4` esta pensado para GPUs que computen FP4. No se han publicado medidas en A100, H100 u otras GPUs.
- En GPU de consumo: cabe ampliamente en cualquier GPU consumer actual, ya que las variantes mas grandes ocupan 140 MB en disco y 371 MB en memoria.
- En CPU: `q8` funciona en CPU y WASM con 94 MB de memoria; `fp16` e `int16` tambien soportan ejecucion en CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, onnxruntime-web (WebGPU y WASM) y Text Embeddings Inference.
- Latencia y throughput: 29,2 queries/s (`fp16`, GPU), 35,9 queries/s (`fp8`, TensorRT), 27,4 queries/s (`q4f16`, GPU) y 0,92 queries/s (`q8`, CPU). No se detalla la latencia por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (nDCG@10 squad-en) | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/answerai-colbert-small-v1-ONNX | no disponible | no disponible | 95,66 - 96,11 | apache-2.0 | ONNX |
| answerdotai/answerai-colbert-small-v1 | no disponible | no disponible | no disponible en la informacion | apache-2.0 | pesos originales (PyTorch) |

La unica alternativa comparable que aparece en la informacion es el modelo base `answerdotai/answerai-colbert-small-v1`, del que este repositorio es una conversion ONNX cuantizada. No se dispone en la informacion de datos sobre otros modelos de la misma categoria (como rerankers basados en cross-encoder o otros ColBERT) para establecer una comparativa de rendimiento numerica.

## Limitaciones y advertencias

- Solo soporta ingles: los tags y la model card declaran `language: ["en"]`, por lo que su uso en otros idiomas no esta respaldado.
- El modelo esta orientado a recuperacion y reordenamiento; no genera texto ni admite conversacion, tool calling ni razonamiento multi-paso.
- La calidad de `mxfp4` se midio decodificando los pesos a float16, por lo que no refleja una ejecucion FP4 real y no se dispone de datos de velocidad ni de memoria.
- `q8` cae a 0,92 queries/s en CPU, adecuado para pruebas o cargas bajas, pero no para servicios de alta concurrencia sin GPU.
- La fidelidad de `q8` (0,991) y `q4f16` (0,994) es ligeramente inferior a la de `fp16`, con perdida medible de calidad (96,11 y 95,70 frente a 96,04 en nDCG@10).
- En WebGPU debe importarse `onnxruntime-web/webgpu` (1.30 o superior) y crear la sesion con `executionProviders: ["webgpu"]`; con la importacion simple de `onnxruntime-web` algunos grafos `fp16` producen salidas incorrectas.
- La memoria indicada corresponde a una carga ligera; lotes mas grandes o el pool de memoria por defecto de ONNX Runtime consumen mas memoria.
- El modelo base es un reranker, por lo que tiende a producir puntuaciones de relevancia y no resumenes ni respuestas; el riesgo de alucinacion se limita al ruido en la recuperacion de pasajes.
- No se dispone de datos sobre sesgos, contexto maximo efectivo ni resultados en otras tareas distintas de squad-en.

## Enlaces

- Repositorio ONNX en Hugging Face: https://huggingface.co/Younicorn/answerai-colbert-small-v1-ONNX
- Modelo base: https://huggingface.co/answerdotai/answerai-colbert-small-v1

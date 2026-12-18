# Younicorn/answerai-colbert-small-v1-ONNX

## Resumen

`Younicorn/answerai-colbert-small-v1-ONNX` es una conversión a formato ONNX del modelo de recuperación y reranking `answerdotai/answerai-colbert-small-v1`, publicado por el usuario Younicorn. El modelo original es un ColBERT de tipo multi-vector basado en una arquitectura BERT pequeña, orientado a passage retrieval y text ranking, y se distribuye aquí en múltiples precisiones numéricas dentro de un único repositorio (fp16, fp8, int16, q8, q4f16 y mxfp4), con los pesos externos en ficheros `*.onnx_data` adyacentes.

La relevancia de esta versión reside en que permite ejecutar el modelo con cualquier runtime compatible con ONNX (Python, C++, C#, transformers.js, onnxruntime-web) sin depender de PyTorch, lo que facilita el despliegue en entornos de producción ligeros, en el navegador (WebGPU y WASM con onnxruntime-web 1.30 o superior) y en aceleradores como NPU o TensorRT. El repositorio ocupa 0,7 GB e incluye todas las precisiones en un solo lugar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (ColBERT, representaciones multi-vector) |
| Parametros totales | no disponible (modelo base "small"; repo de 0,7 GB con todas las precisiones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q8 (int8 dinámico), q4f16 (pesos 4 bits, cómputo fp16), mxfp4 (MXFP4, bloques de 32) |
| Idiomas soportados | inglés (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (grafos `onnx/{component}_{precision}.onnx` con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es un ColBERT de tipo multi-vector construido sobre una arquitectura BERT pequeña, pensado para passage retrieval y text ranking. En lugar de producir un único vector por documento, ColBERT genera representaciones multi-vector que se puntúan mediante MaxSim, lo que mejora la calidad de recuperación frente a modelos bi-encoder densos de tamaño comparable. La versión publicada en este repositorio no aporta detalles adicionales sobre el entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF o DPO); esa información correspondería a la model card de `answerdotai/answerai-colbert-small-v1`, no disponible en la información proporcionada.

La innovación técnica de esta publicación es la conversión a ONNX con múltiples precisiones y su validación empírica: el autor midió la fidelidad (similitud coseno frente al grafo float32 de referencia), el tamaño, la velocidad y el consumo de memoria de cada precisión en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas. Los grafos float32 de referencia no se publican.

## Capacidades

- Recuperación de pasajes (passage retrieval) y reranking de documentos mediante representaciones multi-vector ColBERT.
- Puntuación de relevancia consulta-documento con MaxSim sobre múltiples vectores por texto.
- Integración con RAGatouille y con pipelines de RAG (Retrieval-Augmented Generation).
- Ejecución en múltiples runtimes ONNX: Python, C++, C#, transformers.js y onnxruntime-web.
- Ejecución en navegador mediante WebGPU (onnxruntime-web 1.30 o superior, importando `onnxruntime-web/webgpu`) y WASM.
- Ejecución en CPU, GPU (CUDA, TensorRT), NPU, WebNN y WASM según la precisión elegida.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- Soporte multilingüe: no, el modelo está etiquetado únicamente para inglés.
- Tool calling, agentes, visión, audio o modo thinking: no disponibles; es un modelo de ranking, no generativo.

## Casos de uso

- Reranking en pipelines RAG: el modelo puntúa los pasajes recuperados por un retriever inicial y reordena los candidatos antes de pasarlos al LLM generador, mejorando la precisión de la respuesta final gracias a las representaciones multi-vector ColBERT.
- Búsqueda semántica en navegador: con la precisión `q8` (68 MB) o `fp16` (134 MB) y onnxruntime-web 1.30+, se puede ejecutar el reranking íntegramente en el cliente vía WASM o WebGPU, sin enviar consultas ni documentos a un servidor.
- Búsqueda documental en servidores sin GPU: la precisión `q8` funciona en CPU y WASM con 94 MB de memoria, lo que permite desplegar reranking en máquinas modestas o contenedores ligeros.
- Atención al cliente con base de conocimiento: el modelo ordena los artículos o fragmentos de documentación más relevantes para cada consulta antes de que un modelo generativo redacte la respuesta, reduciendo alucinaciones al fundamentar la respuesta en pasajes bien rankeados.
- Búsqueda interna empresarial (enterprise search): integrado con RAGatouille, permite indexar y recuperar pasajes de corpus internos con calidad superior a un bi-encoder denso del mismo tamaño.
- Despliegue en TensorRT con `fp8`: en entornos con GPU NVIDIA y TensorRT, la variante `fp8` (68 MB, 35,9 queries/s según la medición del autor) ofrece el mayor rendimiento con una fidelidad de 96,02 % en ndcg10 sobre squad-en.
- Evaluación de relevancia en pipelines de datos: uso como componente de scoring para filtrar o priorizar grandes volúmenes de documentos antes de procesos de anotación o entrenamiento.

## Benchmarks y rendimiento

El autor publica métricas de calidad (reranking squad-en, ndcg10 en %) y de rendimiento medidas en una RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Calidad (ndcg10, %) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 134 MB | GPU, CPU, WebGPU, WASM | 96,04 | 29,2 queries/s (GPU) | 371 MB |
| fp8 | 68 MB | TensorRT, CUDA | 96,02 | 35,9 queries/s | 301 MB |
| int16 | 140 MB | NPU, CPU, WebNN, WASM | 96,07 | no disponible | no disponible |
| q8 | 68 MB | CPU, WASM | 96,11 | 0,92 queries/s | 94 MB |
| q4f16 | 73 MB | GPU, CPU, WebGPU, WASM | 95,70 | 27,4 queries/s (GPU) | 309 MB |
| mxfp4 | 71 MB | TensorRT, CPU | 95,66 | no disponible | no disponible |

Notas del autor: la fidelidad es la similitud coseno frente al grafo float32 de referencia; la memoria es la del proceso en carga ligera; la velocidad y memoria de `fp8` son su ganancia sobre `fp16` en TensorRT aplicada a la fila `fp16`; `mxfp4` se midió decodificando los pesos a float16 porque ONNX Runtime 1.29 no dispone de kernel para cómputo FP4 en la máquina de pruebas. No se han publicado resultados de benchmarks del modelo base frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 94 MB (q8 en CPU) y 371 MB (fp16 en GPU) según la precisión y el modo de ejecución medidos por el autor; el repositorio completo ocupa 0,7 GB en disco.
- GPU recomendadas: el autor validó en una NVIDIA RTX 4070 Ti (12 GB) con CUDA; `fp8` requiere TensorRT o CUDA; `mxfp4` está pensado para GPUs con cómputo FP4.
- Cabe en GPU de consumo: sí, con márgenes amplios (menos de 400 MB de memoria en las precisiones medidas), por lo que funciona en cualquier GPU consumer reciente con CUDA o en WebGPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, onnxruntime-web (WebGPU y WASM, versión 1.30 o superior), TensorRT, NPU, WebNN y text-embeddings-inference.
- Latencia y throughput: 29,2 queries/s con `fp16` en GPU, 35,9 queries/s con `fp8` en TensorRT, 27,4 queries/s con `q4f16` en GPU y 0,92 queries/s con `q8` en CPU (mediciones del autor).

## Comparativa con modelos similares

No se dispone de datos comparativos frente a otros modelos en la información proporcionada. Como referencia de categoría, el modelo base `answerdotai/answerai-colbert-small-v1` es un ColBERT pequeño de recuperación y reranking; las alternativas habituales de la misma familia serían otros modelos ColBERT o bi-encoders pequeños, pero no hay resultados de benchmarks comparativos publicados en la información disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Younicorn/answerai-colbert-small-v1-ONNX | no disponible (base small) | no disponible | apache-2.0 | ONNX, múltiples precisiones |
| answerdotai/answerai-colbert-small-v1 | no disponible | no disponible | apache-2.0 | pesos originales (formato no indicado) |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: el modelo está entrenado y etiquetado únicamente para inglés; su rendimiento en castellano u otros idiomas no está garantizado.
- No es un modelo generativo: no produce texto, solo puntuaciones de relevancia; no soporta tool calling, agentes ni razonamiento multi-paso.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el ranking puede priorizar pasajes incorrectos si la consulta está fuera de dominio; conviene combinarlo con un retriever inicial y validación posterior.
- Restricciones de licencia: apache-2.0, permisiva para uso comercial, con las obligaciones habituales de atribución y aviso de licencia.
- `mxfp4`: sin kernel de cómputo FP4 en ONNX Runtime 1.29 en la máquina de pruebas; la calidad se midió decodificando a float16 y no hay datos de velocidad ni memoria.
- WebGPU: la precisión `fp16` puede dar salidas incorrectas con el proveedor WebGPU antiguo del import `onnxruntime-web`; es necesario importar `onnxruntime-web/webgpu` (1.30 o superior).
- Memoria: las cifras publicadas corresponden a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la fidelidad frente a la referencia desde el repositorio.
- Longitud de contexto no disponible: no se puede planificar el tamaño máximo de pasaje sin consultar la model card del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/answerai-colbert-small-v1-ONNX
- Modelo base: https://huggingface.co/answerdotai/answerai-colbert-small-v1
- RAGatouille (mencionado en las etiquetas del modelo): no disponible en la información proporcionada
- ONNX Runtime: no disponible en la información proporcionada
- onnxruntime-web: no disponible en la información proporcionada

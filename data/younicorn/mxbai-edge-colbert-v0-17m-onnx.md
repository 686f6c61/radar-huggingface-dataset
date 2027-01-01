# Younicorn/mxbai-edge-colbert-v0-17m-ONNX

## Resumen

`Younicorn/mxbai-edge-colbert-v0-17m-ONNX` es la conversión a formato ONNX del modelo de recuperación de información `mixedbread-ai/mxbai-edge-colbert-v0-17m`, un ColBERT de múltiples vectores basado en arquitectura ModernBERT y con 17 millones de parámetros, desarrollado originalmente por Mixedbread AI. El modelo resuelve la tarea de *late interaction retrieval* (similaridad entre consultas y documentos mediante multi-vector embeddings), lo que lo hace adecuado para sistemas de búsqueda semántica y reranking de baja latencia.

El aporte de la variante `Younicorn` reside en empaquetar todas las precisiones de cuantización en un único repositorio ONNX (`onnx/{component}_{precision}.onnx`), cubriendo fp32, fp16, fp8, int16, int8, q4 y mxfp4. Esto permite desplegar el modelo tanto en GPU (CUDA, TensorRT, WebGPU) como en CPU, NPU y WASM sin requerir conversiones adicionales, algo relevante para pipelines en producción y aplicaciones en el navegador.

El modelo base fue publicado por Mixedbread AI con licencia Apache 2.0, lo que facilita el uso comercial. Por sus dimensiones reducidas (68 MB en fp32 activando un único componente, 17-34 MB en precisiones cuantizadas) y su rendimiento en reranking (~158-254 llama­das/segundo en una RTX 4070 Ti), es una alternativa viable para embeddings en motores de búsqueda a gran escala y entornos con memoria limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT + ColBERT (multi-vector, late interaction) |
| Parametros totales | ~17 M (según nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8 estático), q4 (pesos de 4 bits), mxfp4 (4-bit floats en bloques de 32) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafo `.onnx` con pesos externos `.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `mxbai-edge-colbert-v0-17m` combina el encoder ModernBERT con el esquema de ColBERT: cada token produce un embedding y el score entre consulta y documento se calcula mediante MaxSim (late interaction) entre los multi-vectores de ambas entradas. El resultado es una firma de embedding mucho más rica que la de un único vector, a cambio de un mayor coste de almacenamiento por documento. Con 17 millones de parámetros, el modelo está claramente orientado a despliegues de baja latencia y entornos con recursos restringidos.

Esta variante `Younicorn` no ha sido reentrenada: es una conversión directa del checkpoint original a ONNX en múltiples precisiones. La model card documenta la fidelidad frente al grafo fp32 de referencia mediante la similitud coseno de salidas sobre entradas reales: fp16 (1.000), fp8 (1.000), int16 (1.000), q4 (0.997), int8 (0.995) y mxfp4 (0.996). También recomienda `onnxruntime-web` 1.30 o superior para WebGPU, advirtiendo de problemas con algunos grafos fp16 en versiones anteriores.

## Capacidades

- Generación de embeddings multi-vector en estilo ColBERT, orientada a similaridad entre consultas y documentos.
- Reranking de resultados de búsqueda (los resultados reportados en la model card son sobre `reranking squad-en`).
- Extracción de características (`feature-extraction`) y *sentence similarity* como pipeline declarado.
- Ejecución en múltiples backends: ONNX Runtime (Python, C++, C#), `onnxruntime-web` (WebGPU y WASM), TensorRT, CUDA, NPU y WebNN.
- Compatible con `text-embeddings-inference` y `endpoints_compatible`.
- Compatible con la librería PyLate para el flujo de trabajo con modelos ColBERT.
- Soporte multilingüe: no; el repositorio declara únicamente inglés.

## Casos de uso

- Búsqueda semántica corporativa: integrar el modelo en un motor documental para indexar chunks y recuperar pasajes por late interaction; su reducido tamaño permite mantener el índice en RAM y responder en milisegundos.
- Reranking de resultados web: usar el modelo como segunda etapa tras un retriever BM25 o bi-encoder; la model card reporta nDCG@10 de 94,04 % en `squad-en` con el grafo fp32.
- Despliegue en el navegador: con `onnxruntime-web` 1.30+ y el provider WebGPU, ejecutar búsqueda semántica en clientes sin servidor, útil para aplicaciones que exigen privacidad local.
- Sistemas RAG con latencia estricta: emplear `int8` (18 MB y 164 llamadas/s en CPU del i7-8700K) para servir reranking en nodos CPU y dejar las GPU libres para el generador.
- Retrieval sobre corpus moderados en edge devices: con q4 (54 MB) o mxfp4 (28 MB) funciona en dispositivos con poca memoria o NPU, sin necesidad de GPU dedicada.
- Clasificación y deduplicación de documentos: la similaridad ColBERT permite agrupar documentos cercanos en pipelines de limpieza de datos.
- Servicios de preguntas y respuestas extractivas: combinar el reranking con un modelo generador para seleccionar el pasaje relevante antes de responder.

## Benchmarks y rendimiento

La model card únicamente publica una métrica de calidad sobre `reranking squad-en` y datos de velocidad/memoria medidos en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29.

| Precision | Tamano | Plataformas | Calidad (nDCG@10, squad-en) | Fidelidad vs fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp32 | 68 MB | GPU, CPU, WebGPU, WASM | 94.04 % | referencia | 158.0 runs/s (GPU) | 263 MB |
| fp16 | 34 MB | GPU, CPU, WebGPU, WASM | 94.04 % | 1.000 | 158.5 runs/s (GPU) | 235 MB |
| fp8 | 17 MB | TensorRT, CUDA | 93.84 % | 1.000 | 254.2 runs/s | 181 MB |
| int16 | 56 MB | NPU, CPU, WebNN, WASM | 93.05 % | 1.000 | no disponible | no disponible |
| int8 | 18 MB | NPU, TensorRT, CPU, WebNN, WASM | no disponible | 0.995 | 164.0 runs/s (CPU) | 38 MB |
| q4 | 54 MB | CPU, WASM | 93.95 % | 0.997 | 198.2 runs/s | 62 MB |
| mxfp4 | 28 MB | TensorRT, CPU | 94.00 % | 0.996 | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, BEIR, MS MARCO, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 263 MB con fp32 (grafo de un componente, carga ligera); 235 MB con fp16; 181 MB con fp8; 38-62 MB con int8/q4 en CPU.
- GPU recomendadas: NVIDIA RTX 4070 Ti (medido directamente), H100/A100 por capacidad sobrada; cualquier GPU con soporte CUDA o TensorRT para precisiones fp8/int8.
- Consumer GPU: sí, cabe holgadamente en cualquier GPU moderna con al menos ~1 GB de VRAM libre; también en iGPU mediante WebGPU/WASM.
- CPU: funciona con int16, int8, q4 y mxfp4; el i7-8700K logró 164 llamadas/s con int8 y 198,2 con q4.
- Despliegue: ONNX Runtime (Python/C++/C#), TensorRT, `onnxruntime-web` (WebGPU/WASM, versión 1.30+), `text-embeddings-inference` y cualquier runtime compatible con ONNX. Ollama y llama.cpp no aplican a este formato.
- Latencia y throughput: 158 runs/s fp32/fp16 en GPU, 164 runs/s int8 en CPU, 198,2 runs/s q4 en CPU, 254,2 runs/s fp8 en TensorRT (según model card).

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Younicorn/mxbai-edge-colbert-v0-17m-ONNX | ~17 M | ModernBERT + ColBERT | no disponible | Apache 2.0 | ONNX (multi-precision) | Variante cuantizada del base; solo inglés |
| mixedbread-ai/mxbai-edge-colbert-v0-17m | ~17 M | ModernBERT + ColBERT | no disponible | Apache 2.0 | safetensors (formato PyTorch) | Modelo base original; requiere conversión para ONNX |
| Retriever bi-encoder típico de ~17-22 M (p. ej. MiniLM) | ~22 M | Transformer encoder | 512 tokens (típico) | variable | safetensors/ONNX | Comparativa orientativa; no verificado en la información disponible |

No hay datos comparativos de benchmarks disponibles en la información proporcionada para comparar frente a alternativas concretas con cifras verificables.

## Limitaciones y advertencias

- Solo soporta inglés (`language: ["en"]`); su uso en otros idiomas degrada la calidad de forma no medida.
- No hay resultados publicados en benchmarks estándar (BEIR, MS MARCO, MTEB); la única métrica de calidad reportada es nDCG@10 sobre `squad-en`.
- Al ser un modelo cuantizado, fp8, int8, q4 y mxfp4 implican pérdidas de fidelidad (hasta 0,995 en int8 respecto al fp32 de referencia).
- `mxfp4` no dispone de kernel en ONNX Runtime 1.29; la calidad se midió decodificando los pesos a float16, y no se reportan velocidad ni memoria. Requiere GPUs con cómputo FP4.
- En el navegador, `onnxruntime-web` debe importarse como `onnxruntime-web/webgpu` (1.30 o superior); con el import clásico algunos grafos fp16 producen salidas incorrectas.
- El tamaño de memoria reportado corresponde a carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementa el consumo.
- Licencia Apache 2.0: permite uso comercial siempre que se mantenga el aviso de licencia; conviene revisar también las condiciones del modelo base original.
- El repositorio no documenta sesgos de datos de entrenamiento ni longitud de contexto más allá de lo heredado del modelo base; conviene validar en el dominio objetivo antes de producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/mxbai-edge-colbert-v0-17m-ONNX
- Modelo base original: https://huggingface.co/mixedbread-ai/mxbai-edge-colbert-v0-17m
- ONNX Runtime (runtime general): no disponible en la información proporcionada.
- Paper de ModernBERT: no disponible en la información proporcionada.
- Paper de ColBERT: no disponible en la información proporcionada.
- Demo: no disponible en la información proporcionada.

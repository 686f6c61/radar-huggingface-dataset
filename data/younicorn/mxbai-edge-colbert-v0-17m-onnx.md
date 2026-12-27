# Younicorn/mxbai-edge-colbert-v0-17m-ONNX

## Resumen

Younicorn/mxbai-edge-colbert-v0-17m-ONNX es un repositorio de grafos ONNX cuantizados del modelo base mixedbread-ai/mxbai-edge-colbert-v0-17m, publicado por el usuario Younicorn. El modelo base es un codificador ColBERT de arquitectura ModernBERT, orientado a recuperación de información mediante representaciones multi-vector, y este repositorio empaqueta todas las precisiones (fp32, fp16, fp8, int16, int8, q4, mxfp4) en un único espacio de nombres `onnx/{component}_{precision}.onnx` con sus pesos externos en ficheros `*.onnx_data`.

El objetivo es permitir la carga directa desde cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js, WebGPU y WASM en navegador, o TensorRT y NPU en servidor). Es relevante porque concentra en un solo repositorio variantes que cubren desde calidad máxima de referencia hasta cuantizaciones de 4 bits para inferencia en CPU o GPU con poca memoria, con métricas de fidelidad y rendimiento publicadas por el autor.

El modelo base tiene aproximadamente 17 millones de parámetros (según su identificador) y está licenciado bajo Apache 2.0. El idioma declarado es inglés (`en`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), cabecera ColBERT multi-vector |
| Parametros totales | ~17M (según identificador del modelo base; cifra exacta no disponible) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | fp32, fp16, fp8 (E4M3, W8A8), int16 (A16W8), int8 (W8A8 estático), q4 (pesos 4 bits con cómputo fp32), mxfp4 (OCP Microscaling, bloques de 32) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Tamaños de fichero por precisión (según el autor): fp32 68 MB, fp16 34 MB, fp8 17 MB, int16 56 MB, int8 56 MB, q4 54 MB, mxfp4 28 MB. Tamaño total del repositorio: 0,5 GB.

## Arquitectura y entrenamiento

El repositorio contiene únicamente los grafos ONNX derivados del modelo base mixedbread-ai/mxbai-edge-colbert-v0-17m. La arquitectura subyacente es ModernBERT, un transformer encoder con mejoras sobre BERT clásico (no se detallan innovaciones concretas en la información disponible). La tarea es feature-extraction con esquema ColBERT: el encoder produce múltiples vectores por pasaje/consulta, lo que permite puntuar mediante MaxSim.

El repositorio no incluye información sobre datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO). El autor ha publicado el grafo fp32 como referencia y ha eliminado variantes que perdían calidad o no aportaban ganancia.

## Capacidades

- Generación de representaciones multi-vector tipo ColBERT para búsqueda y reranking.
- Similitud semántica entre frases y pasajes (`sentence-similarity`).
- Integración con PyLate (librería de entrenamiento e inferencia ColBERT).
- Compatible con Text Embeddings Inference (TEI) y endpoints de Hugging Face.
- Ejecución en navegador vía onnxruntime-web 1.30+ con providers WebGPU y WASM.
- Ejecución en servidor con TensorRT, CUDA, CPU y NPU según la precisión elegida.
- No soporta generación de texto, tool calling, agentes ni visión (es un encoder de embeddings).
- Capacidades multilingües: no disponibles; solo inglés.

## Casos de uso

- Búsqueda documental densa en inglés: usar el grafo fp16 o fp8 para indexar y consultar pasajes multi-vector con MaxSim, obteniendo ndcg10 cercano a 94 % en SQuAD-en según el autor.
- Reranking de resultados de un retriever ligero (BM25, dense bi-encoder): el modelo reordena el top-k con puntuación ColBERT, reduciendo falsos positivos en pipelines RAG.
- Búsqueda semántica en el navegador: desplegar el grafo WASM o WebGPU con onnxruntime-web 1.30 en una web de documentación para consultas locales sin servidor.
- Despliegue en dispositivos con NPU: usar int16 (A16W8) o int8 (W8A8) para inferencia en portátiles o edge devices con memoria limitada.
- Servicio de alto rendimiento con TensorRT: usar fp8 (17 MB, 254,2 runs/s en RTX 4070 Ti) para servir consultas concurrentes.
- Recuperación dentro de pipelines con restricciones de licencia comerciales: la licencia Apache 2.0 permite uso comercial del modelo y de los grafos derivados.
- Evaluación offline de calidad: usar fp32 como referencia para validar la fidelidad de las cuantizaciones (p. ej., int8 con fidelidad 0.995 frente a fp32).

## Benchmarks y rendimiento

Métricas medidas por el autor en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29:

| Precisión | Tamaño | Calidad | Velocidad | Memoria |
|---|---|---|---|---|
| fp32 | 68 MB | reranking squad-en: ndcg10 94,04 % | 158,0 runs/s (GPU) | 263 MB |
| fp16 | 34 MB | reranking squad-en: ndcg10 94,04 % | 158,5 runs/s (GPU) | 235 MB |
| fp8 | 17 MB | reranking squad-en: ndcg10 93,84 % | 254,2 runs/s (estimado) | 181 MB |
| int16 | 56 MB | reranking squad-en: ndcg10 93,05 % | no medido | no medido |
| int8 | 56 MB | fidelidad a float32: 0,995 | 171,1 runs/s (CPU) | 68 MB |
| q4 | 54 MB | reranking squad-en: ndcg10 93,95 % | 198,2 runs/s | 62 MB |
| mxfp4 | 28 MB | reranking squad-en: ndcg10 94,00 % | no medido | no medido |

Notas del autor: la velocidad y memoria de fp8 son su ganancia sobre fp16 en TensorRT aplicada a la fila fp16; mxfp4 se midió decodificando los pesos a float16 porque ONNX Runtime 1.29 no dispone de kernel FP4 en la máquina de pruebas. Un "run" es una llamada de todos los componentes sobre entradas grabadas.

## Requisitos de hardware

- VRAM mínima: los grafos oscilan entre 17 MB (fp8) y 68 MB (fp32) de pesos; el proceso ocupa entre 62 MB (q4) y 263 MB (fp32) en inferencia ligera.
- GPU recomendadas: cualquier GPU CUDA para fp16/fp32/fp8; TensorRT para int8, fp8 y mxfp4; RTX 4070 Ti como referencia medida (158–254 runs/s); H100/A100 no medidas.
- Cabe en cualquier GPU de consumo: incluso en tarjetas con menos de 2 GB de VRAM; también ejecuta en CPU (int8 a 171 runs/s en i7-8700K) y en NPU con int16/int8.
- Despliegue: ONNX Runtime (Python, C++, C#, WebGPU, WASM, TensorRT, WebNN, NPU), transformers.js, Text Embeddings Inference (TEI).
- Navegador: requiere onnxruntime-web 1.30 o superior para WebGPU; con el import `onnxruntime-web` antiguo algunos grafos fp16 dan salidas incorrectas.
- Latencia: no medida de forma individual; el throughput agregado es de 158–254 runs/s en GPU y 171–198 runs/s en CPU según precisión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| mxbai-edge-colbert-v0-17m (base) | ~17M | no disponible | Apache 2.0 | Pesos en safetensors para PyLate |
| Este repo (ONNX cuantizado) | ~17M | no disponible | Apache 2.0 | Múltiples precisiones ONNX (fp32 a mxfp4) |
| Alternativas ColBERT de la misma familia | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de comparativa con modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Solo inglés: no se declaran otros idiomas; el uso en castellano daría calidad degradada.
- Es un encoder de embeddings, no un generador de texto: no sirve para chat, razonamiento, código generativo ni tool calling.
- Longitud de contexto no declarada en la información; verificar límite real del modelo base antes de indexar documentos largos.
- Riesgo de sesgo y alucinación inherente a modelos de recuperación: puede devolver pasajes irrelevantes como relevantes si el índice o los umbrales son inadecuados.
- mxfp4 sin kernel nativo en ONNX Runtime 1.29: la calidad es del fichero, pero no hay garantías de rendimiento hasta disponer de hardware/software que compute FP4.
- Con onnxruntime-web en su import clásico, algunos grafos fp16 producen salidas erróneas; usar `onnxruntime-web/webgpu` 1.30+.
- Los grafos son derivados de un modelo con licencia Apache 2.0; no se indican restricciones adicionales, pero el uso comercial debe respetar dicha licencia y atribución.
- Repositorio creado y actualizado recientemente por un usuario individual con 105 descargas: madurez y mantenimiento no están garantizados frente a repositorios oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/mxbai-edge-colbert-v0-17m-ONNX
- Modelo base: https://huggingface.co/mixedbread-ai/mxbai-edge-colbert-v0-17m
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada. Los resultados de búsqueda web devueltos tratan sobre billeteras de Microsoft Edge y no son relevantes para el modelo.

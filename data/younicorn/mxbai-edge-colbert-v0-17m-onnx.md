# Younicorn/mxbai-edge-colbert-v0-17m-ONNX

## Resumen

`Younicorn/mxbai-edge-colbert-v0-17m-ONNX` es la conversión a ONNX del modelo de recuperación multi-vector `mixedbread-ai/mxbai-edge-colbert-v0-17m`, publicado por el usuario Younicorn. El modelo base es un ColBERT de 17 millones de parámetros construido sobre la arquitectura ModernBERT, orientado a búsqueda y reranking de pasajes en inglés mediante representaciones multi-vector (un embedding por token, en lugar de un único vector por documento).

La relevancia de esta ficha radica en que empaqueta todas las precisiones en un único repositorio (`onnx/{componente}_{precision}.onnx`), cubriendo desde `fp32` hasta `q4` y `mxfp4`, con pesos externos en archivos `*.onnx_data`. Esto permite ejecutar el modelo con cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js) y desplegarlo en GPU, CPU, NPU, WebGPU o WASM sin recompilar.

El modelo está pensado para escenarios de baja latencia y recursos limitados, como reranking en pipelines de búsqueda o RAG, y su licencia Apache 2.0 facilita su integración en productos comerciales. El repositorio ocupa 0,4 GB e incluye el grafo `fp32` de referencia junto con las variantes cuantizadas que conservan calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), cabeza ColBERT multi-vector |
| Parametros totales | 17 millones (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8), q4 (pesos 4 bits, cómputo fp32), mxfp4 (MXFP4, bloques de 32) |
| Idiomas soportados | inglés (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es un ColBERT construido sobre ModernBERT, un encoder transformer con atención de contexto largo y optimizaciones para eficiencia. La cabeza ColBERT produce representaciones multi-vector: cada token del documento y de la consulta genera su propio embedding, y la puntuación de relevancia se calcula mediante MaxSim (máximo producto escalar por token de consulta). Esto mejora el recall frente a embeddings de un solo vector a costa de mayor almacenamiento y cómputo en la fase de scoring.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF, DPO u otras técnicas de ajuste. La model card del repositorio ONNX no documenta el proceso de entrenamiento, y la información disponible se limita a las métricas de fidelidad y calidad de cada precisión. La innovación técnica de este repositorio concreto es la conversión a ONNX de todas las precisiones con verificación de fidelidad (similitud coseno frente al grafo `fp32` en entradas reales) y la eliminación de variantes que perdían calidad o no aportaban ganancia.

## Capacidades

- Extracción de características y generación de embeddings multi-vector (ColBERT) para similitud de frases y recuperación de pasajes.
- Reranking de documentos o pasajes en pipelines de búsqueda y RAG.
- Ejecución en múltiples backends: GPU (CUDA, TensorRT), CPU, NPU, WebGPU y WASM.
- Compatibilidad con PyLate, text-embeddings-inference y endpoints compatibles.
- Ejecución en navegador mediante `onnxruntime-web` 1.30 o superior (WebGPU y WASM).
- Soporte de precisión mixta y cuantización agresiva (q4, mxfp4) para entornos con memoria limitada.
- No dispone de generación de texto, tool calling, agentes ni capacidades multimodales: es un modelo exclusivamente de embeddings.

## Casos de uso

- Reranking en pipelines de búsqueda web: el modelo puntúa los candidatos recuperados por un primer estadio (BM25 o búsqueda densa) usando MaxSim multi-vector, con la variante `fp16` o `fp8` en GPU para latencias de decenas de milisegundos por consulta.
- RAG en producción con recursos limitados: la variante `int8` o `q4` ocupa entre 54 y 56 MB y puede ejecutarse en CPU, lo que permite desplegar reranking en servidores sin GPU manteniendo una calidad ndcg10 superior al 92 %.
- Búsqueda en el navegador: con `onnxruntime-web` 1.30 y WebGPU o WASM, el modelo `fp16` (34 MB) o `q4` (54 MB) puede ejecutarse del lado del cliente para búsqueda semántica sin enviar datos a un servidor.
- Búsqueda semántica en dispositivos edge o NPU: las variantes `int16` e `int8` están orientadas a NPU, WebNN y WASM, adecuadas para asistentes locales o aplicaciones de escritorio.
- Clasificación y deduplicación de documentos: la similitud multi-vector permite comparar pasajes con mayor granularidad que un embedding único, útil para detectar duplicados o agrupar contenido relacionado.
- Evaluación de relevancia en motores de búsqueda internos: integrado vía text-embeddings-inference o PyLate, el modelo sirve como reranker para medir y mejorar la calidad de resultados en corpus en inglés.
- Servicio de embeddings en TensorRT: la variante `fp8` alcanza 66,5 consultas por segundo en una RTX 4070 Ti según la model card, adecuada para servicios de alto throughput en inglés.

## Benchmarks y rendimiento

La model card proporciona métricas de calidad (reranking squad-en, ndcg10, %) y de rendimiento medidas en una NVIDIA RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Calidad (ndcg10, %) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 68 MB | GPU, CPU, WebGPU, WASM | 94.04 | 34.2 queries/s (GPU) | 263 MB |
| fp16 | 34 MB | GPU, CPU, WebGPU, WASM | 94.04 | 41.5 queries/s (GPU) | 235 MB |
| fp8 | 17 MB | TensorRT, CUDA | 93.84 | 66.5 queries/s | 181 MB |
| int16 | 56 MB | NPU, CPU, WebNN, WASM | 93.05 | no disponible | no disponible |
| int8 | 56 MB | NPU, TensorRT, CPU, WebNN, WASM | 92.69 | 1.1 queries/s (CPU) | 67 MB |
| q4 | 54 MB | CPU, WASM | 93.95 | 1.3 queries/s | 62 MB |
| mxfp4 | 28 MB | TensorRT, CPU | 94.00 | no disponible | no disponible |

Notas de la model card: la velocidad y memoria de `fp8` se derivan de su ganancia sobre `fp16` en TensorRT; la calidad de `mxfp4` se midió decodificando los pesos a float16 porque ONNX Runtime 1.29 no tiene kernel para FP4 en la máquina de prueba; las celdas vacías no se midieron en las condiciones de esa precisión.

## Requisitos de hardware

- VRAM estimada: entre 62 MB y 263 MB según la precisión y el tamaño de lote; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: NVIDIA RTX 4070 Ti (medida de referencia), cualquier GPU con CUDA para `fp32`/`fp16`, TensorRT para `fp8`/`mxfp4`, y GPUs con cómputo FP4 para aprovechar `mxfp4`.
- GPU consumer: sí, cabe en cualquier GPU moderna; incluso en iGPU mediante WebGPU o WASM.
- CPU: viable con `int8` (1,1 queries/s) y `q4` (1,3 queries/s) en un i7-8700K; `fp32`/`fp16` son más lentos en CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, onnxruntime-web (WebGPU/WASM), TensorRT, text-embeddings-inference y PyLate.
- Latencia y throughput: 34,2 queries/s con `fp32` en GPU, 41,5 con `fp16`, 66,5 con `fp8` en TensorRT; en CPU, 1,1-1,3 queries/s con `int8`/`q4`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (ndcg10 squad-en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mxbai-edge-colbert-v0-17m-ONNX (este) | 17 M | no disponible | 92,69-94,04 según precisión | apache-2.0 | ONNX multi-precisión |
| mixedbread-ai/mxbai-edge-colbert-v0-17m | 17 M | no disponible | no disponible en esta ficha | apache-2.0 | pesos originales (PyTorch) |
| ColBERTv2 (referencia) | ~110 M | no disponible | no disponible en esta ficha | MIT (según versión) | PyTorch |
| BGE-reranker-base | ~278 M | 512 tokens | no disponible en esta ficha | MIT | PyTorch/ONNX |

La comparativa se limita a datos conocidos del ecosistema; no se han publicado en la información disponible resultados de benchmarks de los modelos alternativos que permitan una comparación numérica directa.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha validado su rendimiento en otros idiomas.
- Es un modelo de embeddings, no de generación: no puede responder preguntas ni mantener conversaciones.
- La longitud máxima de contexto no está documentada en la información disponible; conviene verificarla en la model card del modelo base antes de usarlo con pasajes largos.
- La cuantización `int8` reduce la calidad en aproximadamente 1,35 puntos de ndcg10 frente a `fp32`; `q4` y `mxfp4` conservan mejor la calidad pero tienen soporte de kernels más limitado.
- `mxfp4` requiere GPUs con cómputo FP4 para aprovechar su velocidad; en ONNX Runtime 1.29 no hay kernel FP4 en la máquina de prueba.
- En navegador, la versión de `onnxruntime-web` debe ser 1.30 o superior para WebGPU; la importación simple de `onnxruntime-web` usa un proveedor WebGPU antiguo que produce salidas incorrectas en algunos grafos `fp16`.
- El modelo puede heredar sesgos del corpus de entrenamiento del modelo base; no se documentan análisis de sesgo en la información disponible.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí riesgo de falsos positivos en la puntuación de relevancia si el corpus difiere del dominio de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los términos del modelo base y de las dependencias de ONNX Runtime.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/mxbai-edge-colbert-v0-17m-ONNX
- Modelo base: https://huggingface.co/mixedbread-ai/mxbai-edge-colbert-v0-17m
- ONNX Runtime: https://onnxruntime.ai/
- onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
- PyLate: https://github.com/lightonai/pylate
- text-embeddings-inference: https://github.com/huggingface/text-embeddings-inference

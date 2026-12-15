# Younicorn/answerai-colbert-small-v1-ONNX

## Resumen

`Younicorn/answerai-colbert-small-v1-ONNX` es una exportación a ONNX del modelo de recuperación y reranking `answerdotai/answerai-colbert-small-v1`, publicado por el usuario Younicorn. Se trata de un modelo basado en BERT (arquitectura ColBERT de interacción tardía) distribuido en varias precisiones cuantizadas para su uso en ONNX Runtime desde Python, C++, C#, WebGPU, WASM, TensorRT o WebNN. El repositorio empaqueta todos los grafos en un único espacio (`onnx/{component}_{precision}.onnx` con pesos externos `*.onnx_data`), de modo que cualquier programa compatible con ONNX Runtime puede cargarlos directamente.

El modelo resuelve la tarea de reranking y búsqueda semántica de pasajes: dado un conjunto de candidatos, puntúa su relevancia frente a una consulta. Su relevancia práctica radica en que ofrece versiones desde `fp16` hasta `q8` en un mismo repositorio, con métricas de fidelidad frente al grafo float32 de referencia, lo que facilita desplegar búsqueda semántica en entornos con recursos limitados (CPU, NPU, WebGPU, WASM) sin reentrenar ni reconvertir el modelo.

La ficha se basa únicamente en la información disponible en la model card y en los metadatos del repositorio de Hugging Face; el autor no publica detalles sobre el entrenamiento del modelo base, el número de parámetros ni el contexto máximo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (modelo ColBERT de interacción tardía, según el modelo base `answerai-colbert-small-v1`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), mxfp4 (4-bit float, bloques de 32), q4f16 (pesos 4-bit, cómputo fp16), q8 (int8 dinámico) |
| Idiomas soportados | no disponible (la model card no los declara) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano del repositorio | 0,7 GB |
| Libreria | onnx |
| Modelo base | `answerdotai/answerai-colbert-small-v1` |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado desde cero, sino una conversión del modelo base `answerdotai/answerai-colbert-small-v1` a grafos ONNX en múltiples precisiones. La arquitectura subyacente es BERT con el esquema ColBERT de interacción tardía, orientado a reranking y recuperación de pasajes. La model card no proporciona información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; esos datos corresponden al modelo base y no se detallan aquí.

La innovación técnica de esta publicación es la exportación unificada: cada componente y precisión se distribuye como un grafo ONNX independiente con sus pesos externos, y el autor midió la fidelidad de cada variante como similitud coseno de sus salidas frente al grafo float32 de referencia sobre entradas reales. Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas y no se listan. El grafo float32 de referencia no se publica.

## Capacidades

- Reranking de pasajes y documentos: puntuación de relevancia consulta-pasaje, evaluada en la model card con `reranking squad-en, ndcg10` (valores entre 95,66 % y 96,11 % según precisión).
- Búsqueda semántica y recuperación de información en pipelines de RAG.
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, TensorRT, WebNN y NPU.
- Selección de precisión según el entorno: `fp16` para GPU/CPU/WebGPU/WASM, `fp8` para TensorRT/CUDA, `int16` para NPU/CPU/WebNN/WASM, `mxfp4` para TensorRT/CPU, `q4f16` para GPU/CPU/WebGPU/WASM y `q8` para CPU/WASM.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento; el modelo es un codificador para reranking, no un modelo generativo.

## Casos de uso

- Reranking en pipelines de RAG: tras una primera recuperación con un índice vectorial o BM25, el modelo reordena los candidatos por relevancia real consulta-pasaje antes de pasarlos al LLM generador, mejorando la precisión de las respuestas.
- Búsqueda semántica en navegador o edge: la variante `q4f16` o `fp16` puede ejecutarse con ONNX Runtime Web en WebGPU/WASM, permitiendo búsqueda local en aplicaciones web sin backend dedicado.
- Servicio de reranking en CPU de bajo coste: la variante `q8` ocupa 68 MB y 94 MB de memoria en carga ligera, con 0,92 queries/s en un Intel i7-8700K, adecuada para cargas moderadas en servidores sin GPU.
- Despliegue en TensorRT con aceleración FP8: la variante `fp8` alcanza 35,9 queries/s en una RTX 4070 Ti (12 GB) con 301 MB de memoria, útil para servicios de búsqueda de alta concurrencia.
- Inferencia en NPU o dispositivos embebidos: la variante `int16` (A16W8) está pensada para NPU, CPU, WebNN y WASM, cubriendo escenarios de hardware especializado.
- Evaluación y prototipado multiplataforma: al incluir todas las precisiones en un solo repositorio, permite comparar calidad y rendimiento entre precisiones en el mismo entorno sin reconvertir el modelo.
- Integración en aplicaciones .NET o C++: los grafos ONNX con pesos externos se cargan directamente desde C# o C++ con ONNX Runtime, sin dependencias de Python.

## Benchmarks y rendimiento

Datos de la model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La calidad es la puntuación `reranking squad-en, ndcg10` en porcentaje; la fidelidad es la similitud coseno frente al grafo float32.

| Precisión | Tamaño | Ejecuta en | Calidad (ndcg10, %) | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 134 MB | GPU, CPU, WebGPU, WASM | 96,04 | 29,2 queries/s (GPU) | 371 MB |
| `fp8` | 68 MB | TensorRT, CUDA | 96,02 | 35,9 queries/s | 301 MB |
| `int16` | 140 MB | NPU, CPU, WebNN, WASM | 96,07 | no disponible | no disponible |
| `mxfp4` | 71 MB | TensorRT, CPU | 95,66 | no disponible | no disponible |
| `q4f16` | 73 MB | GPU, CPU, WebGPU, WASM | 95,70 | 27,4 queries/s (GPU) | 309 MB |
| `q8` | 68 MB | CPU, WASM | 96,11 | 0,92 queries/s | 94 MB |

Notas de la model card: la velocidad y memoria de `fp8` son su ganancia sobre `fp16` en TensorRT aplicada a la fila `fp16`. Las celdas vacías no se midieron en las condiciones propias de esa precisión. La memoria corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.

## Requisitos de hardware

- VRAM estimada: entre 94 MB (`q8`, CPU/WASM) y 371 MB (`fp16`, GPU) en carga ligera; la model card no publica cifras de VRAM para lotes grandes.
- GPU recomendadas: el autor midió con una NVIDIA RTX 4070 Ti (12 GB); `fp8` requiere TensorRT o CUDA; `fp16` y `q4f16` funcionan en GPU, WebGPU y WASM.
- GPU de consumo: sí, cabe ampliamente en cualquier GPU de consumo moderna; el modelo completo en `fp16` ocupa 134 MB y 371 MB de memoria en carga ligera.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT, CUDA, WebGPU, WASM, WebNN y NPU.
- Latencia y throughput: 29,2 queries/s (`fp16` en GPU), 35,9 queries/s (`fp8` en TensorRT), 27,4 queries/s (`q4f16` en GPU) y 0,92 queries/s (`q8` en CPU i7-8700K).

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la información proporcionada. Como referencia estructural, el modelo base `answerdotai/answerai-colbert-small-v1` es la alternativa directa en formato PyTorch/safetensors; esta publicación aporta las variantes ONNX cuantizadas, pero no se han publicado comparativas de rendimiento frente a otros rerankers (por ejemplo, modelos cross-encoder de la familia BERT) en la model card.

## Limitaciones y advertencias

- Es un modelo de reranking/recuperación, no un modelo generativo: no produce texto, no soporta tool calling ni agentes.
- La model card no declara los idiomas soportados; la evaluación de calidad se limita a `squad-en`, por lo que el rendimiento en castellano u otros idiomas no está verificado.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un codificador de puntuación, el riesgo principal es el ranking incorrecto de pasajes, no la generación de contenido falso.
- No se publica la longitud máxima de contexto del modelo base; debe consultarse en la model card de `answerdotai/answerai-colbert-small-v1`.
- Las cifras de velocidad y memoria corresponden a carga ligera y a un hardware concreto (RTX 4070 Ti, i7-8700K); en producción con lotes grandes o pools de memoria por defecto de ONNX Runtime el consumo será mayor.
- El grafo float32 de referencia no se publica, por lo que no es posible reproducir la medición de fidelidad desde este repositorio.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `answerdotai/answerai-colbert-small-v1`, que comparte licencia según la model card.
- El repositorio tiene 31 descargas y 0 likes en el momento de la consulta; es una conversión de terceros, no una publicación oficial de Answer.AI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/answerai-colbert-small-v1-ONNX
- Modelo base: https://huggingface.co/answerdotai/answerai-colbert-small-v1

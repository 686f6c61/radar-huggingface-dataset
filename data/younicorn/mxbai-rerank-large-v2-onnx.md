# Younicorn/mxbai-rerank-large-v2-ONNX

## Resumen

`Younicorn/mxbai-rerank-large-v2-ONNX` es un repositorio de grafos ONNX del modelo de reordenamiento (reranker) `mixedbread-ai/mxbai-rerank-large-v2`, publicado por el usuario Younicorn. No es un modelo nuevo: es una conversión a formato ONNX en varias precisiones (fp16, q4 y q4f16) del reranker original de Mixedbread AI, pensada para ejecutarse con ONNX Runtime en Python, C++, C#, transformers.js o WebGPU sin depender de PyTorch.

El modelo base es un transformer de la familia Qwen2 (según las etiquetas del repositorio) especializado en reranking de pasajes para búsqueda y RAG: dada una consulta y un conjunto de documentos candidatos, asigna una puntuación de relevancia a cada par. El repositorio incluye todas las precisiones en un único lugar, con pesos externos (`*.onnx_data`), lo que facilita el despliegue en entornos con restricciones de memoria o sin GPU dedicada.

Es relevante ahora porque los rerankers son una pieza clave en pipelines de recuperación aumentada (RAG) y búsqueda semántica, y disponer de variantes ONNX cuantizadas permite integrarlos en aplicaciones de producción con hardware modesto (incluso CPU o navegador) manteniendo una fidelidad alta respecto al grafo float32 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2, según etiquetas del repo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q4 (4 bits, cómputo fp32), q4f16 (4 bits, cómputo fp16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano del repo | 7.8 GB |
| Libreria | onnx |
| Modelo base | mixedbread-ai/mxbai-rerank-large-v2 |

## Arquitectura y entrenamiento

El repositorio no documenta el entrenamiento del modelo base; se limita a la conversión a ONNX. Según las etiquetas, el modelo subyacente pertenece a la arquitectura Qwen2, un transformer decoder-only adaptado aquí como reranker (cabeza de puntuación de relevancia sobre pares consulta-documento). No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

La innovación técnica del repositorio es la conversión multi-precisión a ONNX Runtime: se publican grafos `fp16` (pesos y cómputo float16), `q4` (pesos de 4 bits con cómputo float32, orientado a CPU y WASM) y `q4f16` (pesos de 4 bits con cómputo float16, orientado a GPU y WebGPU). Los grafos float32 de referencia no se publican. Según la model card, las variantes que perdían calidad o no aportaban ganancia fueron eliminadas.

## Capacidades

- Reranking de pares consulta-documento: asigna una puntuación de relevancia a cada candidato.
- Ejecución en ONNX Runtime desde Python, C++, C#, transformers.js y WebGPU.
- Variantes para CPU/WASM (`q4`) y para GPU/WebGPU (`fp16`, `q4f16`).
- Uso como segunda etapa en pipelines de búsqueda y RAG (recuperación + reordenamiento).
- Capacidades multilingües: no disponibles en la información proporcionada (la model card menciona evaluación en `bitext-fr-en` y `squad-en`, pero no declara lista de idiomas).
- Tool calling, agentes, visión o audio: no disponibles.

## Casos de uso

- RAG en producción: reordenar los top-k documentos recuperados por un retriever vectorial antes de pasarlos al LLM generador, usando la variante `q4f16` en GPU para reducir latencia y memoria.
- Búsqueda empresarial en CPU: desplegar la variante `q4` (1,6 GB, ejecutable en CPU/WASM) en servidores sin GPU para reordenar resultados de búsqueda interna.
- Aplicaciones en navegador: integrar `q4f16` vía transformers.js/WebGPU para reranking local sin enviar datos al servidor.
- Evaluación de calidad de recuperación: usar el modelo como referencia para medir nDCG@10 en conjuntos propios (la model card reporta nDCG@10 del 100 % en `bitext-fr-en` y ~97 % en `squad-en`).
- Filtrado de candidatos en pipelines de QA: puntuar pasajes de un corpus antes de extraer respuestas, aprovechando que el reranker es más barato que un LLM generador.
- Servicios multi-lenguaje: al publicarse como ONNX, puede consumirse desde servicios C# o C++ sin stack de Python, útil en backends empresariales.
- Prototipado rápido con ONNX Runtime: cargar directamente los grafos con pesos externos para experimentar con distintas precisiones sin reentrenar.

## Benchmarks y rendimiento

Datos de la model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Calidad (nDCG@10) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 3.090 MB | GPU | bitext-fr-en 100,00 % · squad-en 96,90 % | 3,3 queries/s | 3.467 MB |
| q4 | 1.632 MB | CPU, WASM | bitext-fr-en 100,00 % · squad-en 96,88 % | 0,014 queries/s | 1.597 MB |
| q4f16 | 1.206 MB | GPU, WebGPU | bitext-fr-en 100,00 % · squad-en 97,32 % | 3,0 queries/s | 1.569 MB |

La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 (1 = idéntico). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible, ya que el modelo es un reranker y no un LLM generativo.

## Requisitos de hardware

- VRAM/RAM estimada: `fp16` ~3,5 GB en GPU; `q4f16` ~1,6 GB en GPU; `q4` ~1,6 GB en CPU/RAM.
- GPU recomendadas: RTX 4070 Ti (medida de referencia), cualquier GPU con CUDA y ≥4 GB para `fp16`; `q4f16` cabe en GPUs consumer de 4 GB o más.
- Cabe en consumer GPU: sí, en RTX 3060/4060/4070 y similares con las variantes cuantizadas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU en navegador.
- Latencia y throughput: ~3,3 queries/s en GPU con `fp16`; ~3,0 queries/s con `q4f16`; ~0,014 queries/s en CPU con `q4` (mediciones de la model card).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Younicorn/mxbai-rerank-large-v2-ONNX | no disponible | no disponible | apache-2.0 | ONNX (fp16, q4, q4f16) | Conversión ONNX del reranker de Mixedbread |
| mixedbread-ai/mxbai-rerank-large-v2 | no disponible | no disponible | apache-2.0 | safetensors (modelo base) | Modelo original en PyTorch |
| Otros rerankers (p. ej. bge-reranker, Cohere Rerank) | no disponible | no disponible | no disponible | no disponible | No hay datos en la información proporcionada |

No se dispone de datos suficientes para una comparativa detallada con alternativas concretas.

## Limitaciones y advertencias

- Modelo especializado en reranking: no es un LLM generativo, no produce texto libre.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos en la información disponible.
- La lista de idiomas soportados no está declarada; la evaluación se limita a `bitext-fr-en` y `squad-en`.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base `mixedbread-ai/mxbai-rerank-large-v2`.
- Los grafos float32 de referencia no se publican; la fidelidad se mide frente a ellos pero no son accesibles.
- El rendimiento en CPU con `q4` es muy bajo (0,014 queries/s), poco adecuado para cargas interactivas.
- El repositorio tiene 31 descargas y 0 likes: es una conversión de terceros, no oficial de Mixedbread AI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/mxbai-rerank-large-v2-ONNX
- Modelo base: https://huggingface.co/mixedbread-ai/mxbai-rerank-large-v2

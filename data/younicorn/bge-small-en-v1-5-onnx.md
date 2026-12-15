# Younicorn/bge-small-en-v1.5-ONNX

## Resumen

Younicorn/bge-small-en-v1.5-ONNX es una conversión a formato ONNX del modelo de embeddings BAAI/bge-small-en-v1.5, publicado por el usuario Younicorn. El modelo original es un encoder tipo BERT de la familia BGE (BAAI General Embedding) orientado a recuperación de información y búsqueda semántica, y esta versión empaqueta en un único repositorio gráficos ONNX en cinco precisiones distintas (fp32, fp16, fp8, int16 y una cuantización dinámica propia denominada yd-q4sf16).

El interés de esta publicación radica en que permite desplegar el modelo de embeddings en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, WASM, TensorRT), sin depender de PyTorch, y con opciones de cuantización que reducen el tamaño hasta 27 MB con pérdidas de calidad mínimas medidas en tareas de retrieval. El repositorio ocupa 0,4 GB e incluye pesos externos (`*.onnx_data`) junto a cada grafo.

La relevancia actual es práctica: los modelos de embeddings pequeños como bge-small-en-v1.5 se usan habitualmente en pipelines de RAG, búsqueda semántica y clasificación, y disponer de variantes ONNX cuantizadas facilita su ejecución en CPU, GPU de consumo y entornos web o edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer) del modelo base BAAI/bge-small-en-v1.5; exportado a ONNX |
| Parametros totales | no disponible (el modelo base bge-small-en-v1.5 tiene ~33 M, dato no explicitado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, fp8 (E4M3, W8A8), int16 (A16W8), yd-q4sf16 (Youni Dynamic, ~4,5 bits de media con cómputo fp16) |
| Idiomas soportados | no disponible (el modelo base es en inglés, según su nombre, pero la model card no lo declara) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

Esta publicación no entrena un modelo nuevo: es una exportación y cuantización de BAAI/bge-small-en-v1.5 a ONNX. El modelo base es un encoder transformer tipo BERT de la familia BGE, diseñado para generar embeddings de texto para recuperación y búsqueda semántica. La model card no detalla datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO), por lo que esos datos deben consultarse en la ficha del modelo original.

La innovación técnica de esta versión es el conjunto de precisiones ofrecidas y su caracterización empírica. Se publican cinco variantes: `fp16` (67 MB), `fp32` (133 MB), `fp8` (34 MB, FP8 E4M3 con activaciones y pesos en 8 bits), `int16` (70 MB, activaciones int16 y pesos int8) y `yd-q4sf16` (27 MB, cuantización dinámica propia de Younicorn con 4,5 bits de media y cómputo en float16). Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas y no se listan. El grafo fp32 se publica como referencia de la que se derivan los demás.

## Capacidades

- Generación de embeddings de texto para recuperación de información y búsqueda semántica (tarea principal del modelo base).
- Ejecución mediante ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, WASM y TensorRT, según la precisión.
- Cuantización selectiva por precisión: fp16 y fp32 para máxima fidelidad, fp8 para TensorRT/CUDA, int16 para NPU/CPU/WebNN/WASM y yd-q4sf16 para el menor tamaño.
- No es un modelo generativo: no produce texto, no hace razonamiento conversacional ni tool calling.
- No dispone de capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Búsqueda semántica en aplicaciones web: el modelo genera embeddings de consultas y documentos; la variante fp16 o yd-q4sf16 permite ejecutarlo en el navegador vía transformers.js o WASM sin backend dedicado.
- Pipelines de RAG (retrieval-augmented generation): se usa como recuperador para indexar y consultar fragmentos de documentos antes de pasarlos a un LLM generativo; su tamaño reducido (27-67 MB) facilita el despliegue junto al generador.
- Clasificación y deduplicación de textos: los embeddings sirven para agrupar documentos similares o detectar duplicados en grandes corpus, ejecutando la variante int16 en CPU.
- Servicio de embeddings en producción con TensorRT: la variante fp8 (34 MB, 4357,8 queries/s en RTX 4070 Ti según la model card) es adecuada para alto throughput en GPU NVIDIA.
- Despliegue en dispositivos edge o NPU: la variante int16 (70 MB) está pensada para NPU, CPU, WebNN y WASM, donde no hay GPU disponible.
- Prototipado y validación de calidad: la variante fp32 (133 MB) sirve como referencia para comparar la fidelidad (cosine similarity) de las cuantizaciones antes de elegir una para producción.

## Benchmarks y rendimiento

La model card proporciona métricas de retrieval (ndcg10) y rendimiento medido en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Retrieval bitext-fr-en (ndcg10) | Retrieval squad-en (ndcg10) | Velocidad (GPU) | Memoria |
|---|---|---|---|---|---|
| fp16 | 67 MB | 72,31 % | 82,02 % | 3465,4 queries/s | 279 MB |
| fp32 | 133 MB | 72,29 % | 82,04 % | 2671,2 queries/s | 385 MB |
| fp8 | 34 MB | 71,99 % | 81,64 % | 4357,8 queries/s | 250 MB |
| int16 | 70 MB | 72,21 % | 81,82 % | no medido | no medido |
| yd-q4sf16 | 27 MB | 70,80 % | 82,11 % | 2035,4 queries/s | 235 MB |

La fidelidad se define como la similitud coseno de las salidas respecto al grafo fp32 sobre entradas reales (1 = idéntico). La velocidad y memoria de fp8 corresponden a su ganancia sobre fp16 en TensorRT aplicada a la fila de fp16. Los huecos en la tabla indican que esa precisión no se midió en sus propias condiciones.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 235 MB (yd-q4sf16) y 385 MB (fp32) de memoria de proceso en carga ligera, según las mediciones de la model card; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA para fp16/fp32/fp8/yd-q4sf16; fp8 requiere TensorRT o CUDA. La medición de referencia se hizo en una RTX 4070 Ti (12 GB).
- Cabe en GPU de consumo: sí, con amplio margen; incluso la variante fp32 (385 MB) cabe en cualquier GPU con más de 1 GB de VRAM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, WebGPU, WASM, WebNN, TensorRT y NPU para int16.
- Latencia y throughput: 2671,2 queries/s (fp32), 3465,4 queries/s (fp16), 4357,8 queries/s (fp8 en TensorRT) y 2035,4 queries/s (yd-q4sf16) en RTX 4070 Ti; int16 sin medición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Younicorn/bge-small-en-v1.5-ONNX | no disponible (~33 M en el base) | no disponible | ONNX (5 precisiones) | MIT | Conversión cuantizada con métricas de fidelidad y velocidad |
| BAAI/bge-small-en-v1.5 | ~33 M | no disponible | PyTorch/safetensors | MIT | Modelo original; requiere PyTorch o conversión propia |
| bge-base-en-v1.5 | no disponible | no disponible | PyTorch/safetensors | MIT | Variante mayor de la familia BGE, mayor coste de inferencia |
| bge-m3 | no disponible | no disponible | PyTorch/safetensors | MIT | Modelo multilingüe de la familia BGE, mucho mayor |

La comparativa se limita a miembros de la familia BGE porque la información proporcionada no incluye otros modelos comparables con datos verificables.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no responde preguntas ni produce texto; solo devuelve vectores.
- El modelo base es en inglés (`en` en el nombre); no hay declaración de idiomas soportados en la model card, por lo que el rendimiento en castellano no está garantizado.
- La cuantización yd-q4sf16 reduce la calidad en bitext-fr-en (70,80 % frente a 72,29 % de fp32) aunque mejora ligeramente en squad-en (82,11 %); conviene validar en el dominio concreto antes de adoptarla.
- Las métricas de velocidad y memoria se midieron en un hardware concreto (RTX 4070 Ti, i7-8700K, ONNX Runtime 1.29) y con carga ligera; no son extrapolables sin validación.
- La variante fp8 depende de TensorRT o CUDA y no es portable a CPU, WASM o WebGPU.
- Licencia MIT, sin restricciones conocidas para uso comercial, heredada del modelo base.
- Repositorio con 41 descargas y 0 likes: es una publicación reciente y poco validada por la comunidad; conviene verificar la integridad de los grafos antes de usarla en producción.
- No se han publicado datos de sesgos ni de alucinación específicos para esta conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/bge-small-en-v1.5-ONNX
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5

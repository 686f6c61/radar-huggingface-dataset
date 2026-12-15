# Younicorn/ettin-reranker-1b-v1-ONNX

## Resumen

Younicorn/ettin-reranker-1b-v1-ONNX es una conversión a formato ONNX del modelo cross-encoder/ettin-reranker-1b-v1, un cross-encoder de 1.000 millones de parámetros basado en la arquitectura ModernBERT y diseñado para tareas de reranking (reordenación de resultados de búsqueda o recuperación). Lo publica el usuario Younicorn y su aportación principal es empaquetar en un único repositorio el grafo ONNX en seis precisiones distintas (fp16, fp8, int16, mxfp4, q4 y q4f16), de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlo directamente sin necesidad de conversión previa.

El modelo resuelve el problema de desplegar un reranker de calidad en entornos heterogéneos: desde GPU con CUDA o TensorRT hasta CPU, WebGPU, WASM o NPU. La fidelidad de cada precisión frente al grafo fp32 de referencia se mantiene por encima del 97 % en NDCG@10 sobre el conjunto SQuAD en inglés, incluso en las variantes de 4 bits. Es relevante ahora porque los pipelines RAG y de búsqueda necesitan rerankers ligeros que puedan ejecutarse en producción con latencia baja y requisitos de memoria modestos.

El repositorio ocupa 7,8 GB e incluye los pesos externos (`*.onnx_data`) junto a cada grafo. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (cross-encoder) |
| Parametros totales | 1.000 millones (según el nombre del modelo base; no se detalla en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), mxfp4 (4-bit float, bloques de 32), q4 (4-bit pesos, cómputo fp32), q4f16 (4-bit pesos, cómputo fp16) |
| Idiomas soportados | no disponibles (la evaluación de calidad se hizo sobre SQuAD en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafo + pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es `cross-encoder/ettin-reranker-1b-v1`, un cross-encoder basado en ModernBERT de 1.000 millones de parámetros. Un cross-encoder procesa conjuntamente la consulta y el documento candidato para producir una puntuación de relevancia, a diferencia de los bi-encoders que generan embeddings independientes. ModernBERT incorpora mejoras sobre BERT clásico como atención con rotación posicional (RoPE), alternancia de capas de atención local y global, y mayor eficiencia de entrenamiento.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card del repositorio ONNX no detalla el proceso de entrenamiento del modelo base; únicamente documenta el proceso de conversión a ONNX y las mediciones de fidelidad y rendimiento de cada precisión. La conversión se realizó con ONNX Runtime 1.29 y las mediciones se tomaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K.

## Capacidades

- Reranking de resultados de búsqueda o recuperación: puntúa pares consulta-documento para reordenar candidatos.
- Evaluación de relevancia en pipelines RAG: selecciona los fragmentos más pertinentes antes de pasarlos a un modelo generativo.
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, NPU.
- Seis precisiones disponibles en un mismo repositorio para adaptarse a distintos presupuestos de memoria y hardware.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio; es un modelo de puntuación, no generativo.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperación inicial (por ejemplo, con un bi-encoder o búsqueda léxica), el cross-encoder puntúa cada par consulta-fragmento y reordena los resultados para que el modelo generativo reciba los fragmentos más relevantes. La variante q4f16 (711 MB) permite ejecutarlo en GPU consumer con latencia de 3,3 consultas por segundo.
- Búsqueda empresarial y motores de búsqueda internos: integrado como etapa de reranking sobre los resultados de un motor BM25 o vectorial, mejora la precisión de los primeros puestos (NDCG@10 del 97,36 % en SQuAD con q4f16).
- Despliegue en CPU sin GPU: la variante q4 (862 MB, 854 MB de memoria) está pensada para CPU y WASM, adecuada para entornos sin acelerador donde el throughput (0,021 consultas/s) es aceptable en cargas por lotes o de baja concurrencia.
- Ejecución en navegador con transformers.js: las variantes fp16, q4f16, int16 y q4 son compatibles con WebGPU y WASM, lo que permite reranking local en aplicaciones web sin servidor.
- Despliegue en NPU o WebNN: la variante int16 (1.306 MB) está orientada a NPU, CPU, WebNN y WASM, útil en dispositivos con aceleradores neuronales dedicados.
- Inferencia con TensorRT: las variantes fp8 (1.034 MB) y mxfp4 (682 MB) están orientadas a TensorRT y CUDA, para maximizar el rendimiento en GPUs NVIDIA en producción.
- Filtrado de candidatos en sistemas de recomendación o deduplicación semántica: el cross-encoder puntúa pares y permite ordenar o descartar elementos según su relevancia respecto a una consulta.

## Benchmarks y rendimiento

La model card proporciona métricas de calidad (NDCG@10 sobre reranking SQuAD en inglés, en porcentaje) y de velocidad/memoria medidas en una RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29. La fidelidad es la similitud coseno de las salidas frente al grafo fp32 de referencia.

| Precisión | Tamaño | Calidad (NDCG@10, %) | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 2.064 MB | 97,59 | 3,4 consultas/s (GPU) | 2.383 MB |
| fp8 | 1.034 MB | 97,39 | no medida | no medida |
| int16 | 1.306 MB | 97,16 | no medida | no medida |
| mxfp4 | 682 MB | 97,57 | no medida | no medida |
| q4 | 862 MB | 97,33 | 0,021 consultas/s (CPU) | 854 MB |
| q4f16 | 711 MB | 97,36 | 3,3 consultas/s (GPU) | 1.033 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo es un reranker y no un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 682 MB (mxfp4) y 2.064 MB (fp16) de pesos; el consumo de proceso medido en carga ligera va de 854 MB (q4) a 2.383 MB (fp16).
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) fue la GPU de referencia para las mediciones; las variantes fp8 y mxfp4 requieren TensorRT o CUDA.
- Cabe en GPU consumer: sí, todas las precisiones caben en GPUs consumer con 4 GB o más; las variantes q4f16 (711 MB) y mxfp4 (682 MB) son las más ligeras.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, WASM, WebNN, TensorRT, CUDA, NPU.
- Latencia y throughput estimados: 3,4 consultas/s en GPU con fp16 y 3,3 consultas/s en GPU con q4f16; 0,021 consultas/s en CPU con q4. No se midieron velocidades para fp8, int16 ni mxfp4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Younicorn/ettin-reranker-1b-v1-ONNX | 1.000 M (base) | no disponible | Apache 2.0 | ONNX (6 precisiones) | Conversión ONNX del cross-encoder Ettin |
| cross-encoder/ettin-reranker-1b-v1 | 1.000 M | no disponible | Apache 2.0 | safetensors (modelo base) | Modelo original en PyTorch |
| cross-encoder/ms-marco-MiniLM-L-6-v2 | ~22 M | 512 tokens (típico) | Apache 2.0 | safetensors | Reranker mucho más pequeño, menor calidad |
| BAAI/bge-reranker-v2-m3 | ~568 M | no disponible | MIT (según su model card) | safetensors | Reranker multilingüe popular |

La comparativa se limita a modelos de la misma categoría (cross-encoders de reranking). No se dispone de datos de benchmarks comparativos directos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al ser un modelo entrenado principalmente para inglés (evaluado en SQuAD-en), su rendimiento en otros idiomas no está verificado.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede asignar puntuaciones de relevancia incorrectas en dominios fuera de su distribución de entrenamiento.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; los idiomas soportados no están disponibles. La evaluación de calidad se realizó únicamente sobre SQuAD en inglés.
- Restricciones de licencia para uso comercial: Apache 2.0 permite uso comercial con atribución y sin garantías; hereda la licencia del modelo base.
- Caveats para producción: el repositorio ocupa 7,8 GB porque incluye todas las precisiones; en producción conviene descargar solo la variante necesaria. Las variantes fp8 y mxfp4 requieren TensorRT o CUDA y no se midieron en velocidad ni memoria. El grafo fp32 de referencia no se publica. La velocidad en CPU (q4) es muy baja (0,021 consultas/s), inadecuada para cargas interactivas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/ettin-reranker-1b-v1-ONNX
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-1b-v1

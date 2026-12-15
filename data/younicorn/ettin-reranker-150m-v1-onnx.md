# Younicorn/ettin-reranker-150m-v1-ONNX

## Resumen

`Younicorn/ettin-reranker-150m-v1-ONNX` es una conversión a ONNX del modelo cross-encoder `cross-encoder/ettin-reranker-150m-v1`, un reranker de 150 millones de parámetros basado en la arquitectura ModernBERT. El modelo original está pensado para reordenar documentos candidatos en tareas de recuperación de información (RAG, búsqueda semántica), y esta versión empaqueta en un único repositorio múltiples precisiones de cuantización en formato ONNX para su despliegue en distintos backends (CPU, GPU, WebGPU, WASM, TensorRT, NPU).

El interés de esta ficha radica en que permite ejecutar un reranker de calidad competitiva en entornos muy limitados de memoria: desde 94 MB (`yd-q4sf16`) hasta 300 MB (`fp16`), con una fidelidad respecto al grafo float32 de referencia entre el 95,74 % y el 97,53 % en NDCG@10 sobre SQuAD-en. El autor ha medido velocidad y memoria en una RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29, lo que facilita estimar requisitos de despliegue reales.

La relevancia actual es doble: por un lado, los rerankers son una pieza clave en pipelines RAG para reducir alucinaciones; por otro, la disponibilidad de grafos ONNX cuantizados en varias precisiones simplifica el despliegue en producción sin depender de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (cross-encoder) |
| Parametros totales | 150 millones (según nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | fp16, fp8, int16, mxfp4, q4, q4f16, q8, yd-q4sf16 |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es un cross-encoder basado en ModernBERT de 150 millones de parámetros. En un cross-encoder, la consulta y el documento candidato se concatenan y pasan conjuntamente por el transformer, que produce una puntuación de relevancia. ModernBERT introduce mejoras sobre BERT clásico como atención con rotación posicional (RoPE), capas de atención alternando atención local y global, y mayor eficiencia de entrenamiento e inferencia.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, número de tokens, ni si se emplearon técnicas de RLHF o DPO. El autor de la conversión ONNX no documenta el proceso de entrenamiento del modelo base, solo el proceso de exportación y cuantización.

La innovación destacable de esta versión es la disponibilidad de ocho precisiones distintas en un solo repositorio, con métricas de fidelidad (similitud coseno respecto al grafo float32) y rendimiento medidas en hardware concreto. Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas, lo que indica un proceso de selección empírico de cuantizaciones.

## Capacidades

- Reranking de pares consulta-documento: puntuación de relevancia para reordenar resultados de búsqueda o recuperación.
- Integración en pipelines RAG: reordenación de chunks recuperados antes de pasarlos al generador.
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, TensorRT y NPU.
- Cuantizaciones para distintos backends: fp16 (GPU/CPU/WebGPU/WASM), fp8 (TensorRT/CUDA), int16 (NPU/CPU/WebNN/WASM), mxfp4 (TensorRT/CPU), q4 y q8 (CPU/WASM), q4f16 y yd-q4sf16 (GPU/CPU/WebGPU/WASM).
- No es un modelo generativo: no soporta tool calling, agentes, generación de texto ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Reranking en pipelines RAG: el modelo reordena los documentos recuperados por un retriever vectorial antes de pasarlos al LLM generador, reduciendo el contexto irrelevante y las alucinaciones. Su tamaño de 150 M parámetros permite ejecutarlo en la misma máquina que el retriever sin GPU dedicada.
- Búsqueda semántica en producción con CPU: usando la cuantización `q8` (150 MB, 170 MB de memoria) o `q4` (214 MB, 231 MB), se puede desplegar un reranker en servidores sin GPU, con un throughput de 0,15-0,19 queries/s por núcleo en el i7-8700K medido por el autor.
- Despliegue en navegador con transformers.js: las variantes `fp16`, `q4f16` y `yd-q4sf16` corren en WebGPU/WASM, lo que permite reranking local en aplicaciones web sin enviar datos al servidor.
- Sistemas de recomendación de contenido: puntuación de relevancia entre una consulta de usuario y un catálogo de artículos o productos, usando `fp16` en GPU (15,4 queries/s en RTX 4070 Ti).
- Filtrado de resultados en motores de búsqueda internos: integración en un pipeline de búsqueda empresarial para reordenar los top-K resultados de un índice invertido o vectorial.
- Evaluación de calidad de recuperación: uso del reranker como juez de relevancia para generar datasets de evaluación o calibrar retrievers en un sistema de búsqueda.
- Despliegue en dispositivos edge con NPU: la variante `int16` (267 MB) está pensada para NPU, WebNN y WASM, útil en entornos con aceleradores de bajo consumo.
- Servicio de alto rendimiento con TensorRT: la variante `fp8` (151 MB, 26,1 queries/s en RTX 4070 Ti) ofrece el mayor throughput medido, adecuada para servicios con muchas consultas concurrentes.

## Benchmarks y rendimiento

El autor publica métricas de calidad (NDCG@10 en reranking sobre SQuAD-en, en porcentaje) y de rendimiento medidas en una RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Calidad (NDCG@10, %) | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 300 MB | 97,41 | 15,4 queries/s (GPU) | 547 MB |
| fp8 | 151 MB | 97,26 | 26,1 queries/s | 407 MB |
| int16 | 267 MB | 97,14 | no medido | no medido |
| mxfp4 | 137 MB | 96,79 | no medido | no medido |
| q4 | 214 MB | 97,53 | 0,15 queries/s (CPU) | 231 MB |
| q4f16 | 141 MB | 97,26 | 15,5 queries/s (GPU) | 345 MB |
| q8 | 150 MB | 95,74 | 0,19 queries/s (CPU) | 170 MB |
| yd-q4sf16 | 94 MB | 97,07 | 15,8 queries/s (GPU) | 305 MB |

Notas del autor: la calidad es la similitud coseno de las salidas respecto al grafo float32 sobre entradas reales (1 = idéntico); la memoria es la del proceso en carga ligera; el tamaño es lo que carga un programa (un decoder fusionado o su par dividido, no ambos). La velocidad y memoria de `fp8` son su ganancia sobre `fp16` en TensorRT aplicada a la fila `fp16`. Los grafos float32 de referencia no se publican.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, dado que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 170 MB (`q8`) y 547 MB (`fp16`) de memoria de proceso en carga ligera, según las mediciones del autor. Un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: RTX 4070 Ti (12 GB) es la GPU de referencia medida por el autor. Cualquier GPU con CUDA y al menos 1 GB de VRAM libre puede ejecutar las variantes `fp16`, `fp8`, `q4f16` y `yd-q4sf16`.
- Cabe en GPU consumer: sí, holgadamente en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.), dado el reducido tamaño del modelo.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT (para `fp8` y `mxfp4`), WebGPU y WASM (para `fp16`, `q4f16`, `yd-q4sf16`), WebNN y NPU (para `int16`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un cross-encoder ONNX.
- Latencia y throughput estimados: 15,4-15,8 queries/s en GPU (RTX 4070 Ti) para las variantes fp16/q4f16/yd-q4sf16; 26,1 queries/s para `fp8` en TensorRT; 0,15-0,19 queries/s en CPU (i7-8700K) para `q4` y `q8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (NDCG@10, %) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/ettin-reranker-150m-v1-ONNX | 150 M | no disponible | 95,74-97,53 (según precision) | apache-2.0 | Hugging Face (ONNX) |
| cross-encoder/ettin-reranker-150m-v1 | 150 M | no disponible | no disponible en la información | apache-2.0 | Hugging Face (PyTorch) |
| cross-encoder/ms-marco-MiniLM-L-6-v2 | ~22 M | no disponible | no disponible en la información | apache-2.0 | Hugging Face |
| BAAI/bge-reranker-base | ~278 M | no disponible | no disponible en la información | MIT | Hugging Face |

La comparativa se limita a modelos de la misma categoría (cross-encoders para reranking). No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que no se pueden comparar cifras de rendimiento directamente. La ventaja diferencial de esta versión ONNX es la disponibilidad de múltiples precisiones cuantizadas en un solo repositorio y métricas de rendimiento medidas en hardware concreto.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada. Al ser un derivado de un modelo entrenado sobre datos web, es probable que herede sesgos del corpus original, pero no se documentan.
- Riesgo de alucinación: el modelo no genera texto, por lo que no alucina en sentido estricto; sin embargo, puede asignar puntuaciones de relevancia incorrectas a documentos ambiguos o fuera de dominio.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada en la información proporcionada. Los idiomas soportados no están disponibles; el nombre "ettin" sugiere posible enfoque en inglés o multilingüe, pero no se confirma.
- Restricciones de licencia: apache-2.0, permisiva para uso comercial, con obligación de incluir el aviso de licencia y la atribución correspondiente.
- Caveats para producción: el autor advierte que las mediciones de memoria corresponden a carga ligera y que un batch mayor o el pool de memoria por defecto de ONNX Runtime consumen más. Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la fidelidad declarada sin acceso al modelo base. Las variantes que perdieron calidad fueron eliminadas, pero no se documenta el criterio exacto de selección.
- El repositorio tiene 33 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy limitado y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/ettin-reranker-150m-v1-ONNX
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-150m-v1
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.

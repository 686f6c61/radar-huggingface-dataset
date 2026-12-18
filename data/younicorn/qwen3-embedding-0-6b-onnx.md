# Younicorn/Qwen3-Embedding-0.6B-ONNX

## Resumen

Qwen3-Embedding-0.6B-ONNX es una conversión a formato ONNX del modelo de embeddings Qwen/Qwen3-Embedding-0.6B, publicada por el usuario Younicorn. El repositorio reúne en un único paquete cinco precisiones distintas (fp16, q8f16, int16, q4f16 y q4) de los grafos ONNX, junto con sus pesos externos en ficheros `.onnx_data`, de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente.

El modelo base es un transformer de 0,6 mil millones de parámetros especializado en extracción de características y similitud semántica de frases, orientado a tareas de recuperación de información (retrieval), búsqueda semántica y generación de embeddings. La conversión permite ejecutar el modelo tanto en GPU con CUDA como en CPU, WebGPU y WASM, lo que lo hace útil para despliegues en navegador y en entornos sin acelerador dedicado.

Su relevancia actual radica en que ofrece variantes cuantizadas con pérdidas de calidad mínimas medidas empíricamente (la fidelidad frente al grafo float32 se mantiene por encima del 99 % en retrieval bitext-fr-en en todas las precisiones) y con tamaños que van de 560 MB a 1.193 MB, facilitando la integración en pipelines de búsqueda y RAG en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-Embedding-0.6B) |
| Parametros totales | 0,6 mil millones (según nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q8f16 (8 bits pesos, cómputo fp16), int16 (activaciones int16, pesos int8, A16W8), q4f16 (4 bits pesos, cómputo fp16), q4 (4 bits pesos, cómputo fp32) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos `.onnx_data` |

## Arquitectura y entrenamiento

El modelo es una conversión a ONNX del modelo base Qwen/Qwen3-Embedding-0.6B, un transformer de 0,6 mil millones de parámetros. La model card del repositorio no detalla la arquitectura interna del modelo base ni los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO u otras técnicas de alineamiento), por lo que esa información no está disponible en la fuente proporcionada.

La innovación técnica destacable de este repositorio es la publicación de cinco grafos ONNX con distintas precisiones en un solo paquete, con métricas de fidelidad y rendimiento medidas en un entorno concreto (NVIDIA RTX 4070 Ti de 12 GB, Intel i7-8700K, ONNX Runtime 1.29). Las variantes que perdían calidad o no aportaban ganancias fueron eliminadas. Los grafos float32 de referencia no se publican.

## Capacidades

- Extracción de características (feature-extraction) y generación de embeddings de texto.
- Similitud semántica entre frases (sentence-similarity).
- Recuperación de información (retrieval), evaluada en los conjuntos bitext-fr-en y squad-en.
- Ejecución en múltiples backends: GPU con CUDA, CPU, WebGPU y WASM mediante ONNX Runtime.
- Compatibilidad con ONNX Runtime en Python, C++, C# y transformers.js.
- Compatibilidad con text-embeddings-inference y endpoints compatibles (según tags del repositorio).
- Soporte de WebGPU en navegador con onnxruntime-web 1.30 o superior (la importación `onnxruntime-web/webgpu` es necesaria para las capas de 8 bits y para evitar salidas incorrectas en algunos grafos fp16).
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Búsqueda semántica en producción: el modelo genera embeddings que se indexan en un motor vectorial; la variante q8f16 (780 MB, 691,3 queries/s en GPU) ofrece un equilibrio entre tamaño y calidad (ndcg10 85,61 % en squad-en) adecuado para servicios de búsqueda con baja latencia.
- RAG (retrieval-augmented generation): se usa para vectorizar documentos y consultas en pipelines de generación aumentada; la ventana de contexto y la calidad de recuperación en squad-en (ndcg10 85,87 % en fp16) lo hacen apto para recuperar pasajes relevantes antes de pasarlos a un LLM.
- Ejecución en navegador: con onnxruntime-web 1.30 o superior y el proveedor WebGPU, las variantes fp16, q8f16 y q4f16 pueden ejecutarse en el cliente, permitiendo búsqueda semántica local sin enviar datos a un servidor.
- Despliegue en CPU sin GPU: la variante q4 (857 MB, 6,0 queries/s en CPU) permite ejecutar el modelo en servidores sin acelerador, con una pérdida de calidad moderada (ndcg10 83,66 % en squad-en).
- Sistemas embebidos o edge con NPU: la variante int16 (1.066 MB, A16W8) está pensada para NPU, CPU, WebNN y WASM, con fidelidad de 99,69 % en bitext-fr-en y 85,61 % en squad-en.
- Clasificación y agrupamiento de documentos: los embeddings generados sirven para clustering, deduplicación y detección de temas en grandes corpus, aprovechando el rendimiento de 756,4 queries/s en GPU de la variante fp16.
- Integración en pipelines de CI/CD o servicios backend en C#/C++: al publicarse como grafos ONNX con pesos externos, cualquier aplicación nativa compatible con ONNX Runtime puede cargarlos sin dependencias de Python.

## Benchmarks y rendimiento

Los datos de calidad y rendimiento publicados en la model card son los siguientes (fidelidad = similitud coseno de las salidas frente al grafo float32; velocidad y memoria medidas en RTX 4070 Ti 12 GB con CUDA y en i7-8700K para CPU, con ONNX Runtime 1.29):

| Precision | Tamano | Calidad (bitext-fr-en ndcg10) | Calidad (squad-en ndcg10) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 1.193 MB | 99,71 % | 85,87 % | 756,4 queries/s (GPU) | 1.361 MB |
| q8f16 | 780 MB | 99,71 % | 85,61 % | 691,3 queries/s (GPU) | 1.055 MB |
| int16 | 1.066 MB | 99,69 % | 85,61 % | no disponible | no disponible |
| q4f16 | 560 MB | 99,75 % | 84,49 % | 679,8 queries/s (GPU) | 761 MB |
| q4 | 857 MB | 99,46 % | 83,66 % | 6,0 queries/s (CPU) | 884 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 761 MB (q4f16) y 1.361 MB (fp16) de memoria de proceso en carga ligera, según las mediciones publicadas; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: el repositorio reporta mediciones en una NVIDIA RTX 4070 Ti de 12 GB; no se especifican otras GPU, aunque cualquier GPU compatible con CUDA y ONNX Runtime debería poder ejecutar las variantes fp16, q8f16 y q4f16.
- Cabe en GPU de consumo: sí, todas las variantes caben holgadamente en GPU de consumo (la variante más grande, fp16, requiere 1.361 MB de memoria de proceso).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, onnxruntime-web (WebGPU y WASM; se requiere la versión 1.30 o superior para WebGPU), text-embeddings-inference y endpoints compatibles.
- Latencia y throughput estimados: 756,4 queries/s en GPU para fp16, 691,3 queries/s para q8f16, 679,8 queries/s para q4f16 y 6,0 queries/s en CPU para q4.

## Comparativa con modelos similares

No se dispone de datos de otros modelos de embeddings comparables en la información proporcionada, por lo que la comparativa con alternativas de la misma categoría no está disponible. Como referencia interna, la comparativa entre las propias precisiones del repositorio se recoge en la tabla de benchmarks.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base.
- Riesgo de alucinación: no aplica de forma directa a un modelo de embeddings, pero la calidad de recuperación puede degradarse en dominios distintos a los evaluados (bitext-fr-en y squad-en).
- Limitaciones de contexto e idioma: no se especifican la longitud de contexto ni los idiomas soportados en la información disponible.
- Restricciones de licencia: apache-2.0, la misma del modelo base Qwen/Qwen3-Embedding-0.6B; no se indican restricciones adicionales para uso comercial.
- Caveats para producción: las mediciones de memoria corresponden a carga ligera y pueden aumentar con batches mayores o con el pool de memoria por defecto de ONNX Runtime; en navegador, la importación `onnxruntime-web` sin el sufijo `/webgpu` usa el proveedor WebGPU antiguo, en el que las capas de 8 bits (q8f16) no cargan y algunos grafos fp16 producen salidas incorrectas; los grafos float32 de referencia no se publican.
- Las variantes que perdían calidad o no aportaban ganancias fueron eliminadas del repositorio, por lo que no están disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/Qwen3-Embedding-0.6B-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B

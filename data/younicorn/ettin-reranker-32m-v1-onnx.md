# Younicorn/ettin-reranker-32m-v1-ONNX

## Resumen

`Younicorn/ettin-reranker-32m-v1-ONNX` es una conversión a ONNX del cross-encoder `cross-encoder/ettin-reranker-32m-v1`, un modelo de reranking de 32 millones de parámetros orientado a reordenar resultados de búsqueda o recuperación. Lo publica el usuario Younicorn y su aportación principal es reunir en un único repositorio múltiples precisiones del grafo ONNX (fp32, fp16, fp8, int16, int8, mxfp4, q8 y una cuantización propia denominada `yd-q4sf16`), de modo que cualquier runtime compatible con ONNX Runtime pueda cargarlas directamente.

El modelo resuelve el problema de la segunda fase de un pipeline RAG o de búsqueda: dado un conjunto de documentos candidatos recuperados por un retriever, puntúa cada par consulta-documento y los reordena por relevancia. Su relevancia práctica reside en que ofrece versiones desde 20 MB hasta 128 MB con pérdidas de calidad mínimas (NDCG@10 entre 95,34 % y 96,22 % sobre SQuAD en inglés), lo que permite desplegarlo en GPU de consumo, CPU o incluso entornos WASM/WebGPU.

La arquitectura subyacente es ModernBERT, según las etiquetas del repositorio, y la licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (cross-encoder, segun tags del repositorio) |
| Parametros totales | 32 millones (segun nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32, fp16, fp8 (E4M3, W8A8), int16 (A16W8), int8 (W8A8 estatico), mxfp4 (bloques de 32), q8 (int8 dinamico), yd-q4sf16 (Youni Dynamic, 4,5 bits de media con computo fp16) |
| Idiomas soportados | No disponible (el benchmark publicado es sobre SQuAD en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en ModernBERT con 32 millones de parámetros, según la información disponible. En este repositorio no se ha entrenado nada nuevo: se han exportado y cuantizado los grafos ONNX del modelo base `cross-encoder/ettin-reranker-32m-v1`, manteniendo el grafo fp32 como referencia para medir la fidelidad de las demás precisiones.

La innovación técnica del repositorio está en la ingeniería de cuantización y empaquetado: se ofrecen ocho precisiones en un mismo repositorio con nomenclatura `onnx/{componente}_{precision}.onnx`, cada una con sus pesos externos. Las variantes que perdían calidad o no aportaban ganancia fueron descartadas. La precisión `yd-q4sf16` es una cuantización propia del autor (Youni Dynamic) que promedia 4,5 bits con cómputo en float16. No se dispone de detalles sobre los datos de entrenamiento, el número de tokens, el proceso de ajuste ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Reranking de pares consulta-documento: puntuación de relevancia para reordenar resultados de búsqueda.
- Integración en pipelines de recuperación (RAG, motores de búsqueda, sistemas de recomendación de documentos).
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, WebNN.
- Aceleración en GPU (CUDA, TensorRT), CPU y NPU según la precisión elegida.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales: es exclusivamente un modelo de scoring.

## Casos de uso

- Reranking en pipelines RAG: tras recuperar, por ejemplo, 50 fragmentos con un retriever vectorial, el modelo puntúa cada par consulta-fragmento y selecciona los 5 más relevantes para alimentar al LLM generador, mejorando la precisión de las respuestas.
- Búsqueda empresarial sobre documentación interna: reordenar los resultados de un buscador léxico o semántico para que los documentos más pertinentes aparezcan primero, con la versión `fp16` en GPU o `q8` en CPU según el presupuesto de infraestructura.
- Despliegue en el navegador: la versión `q8` (32 MB) o `yd-q4sf16` (20 MB) puede ejecutarse vía transformers.js con WASM o WebGPU, permitiendo búsqueda semántica local sin servidor.
- Filtrado de candidatos en sistemas de recomendación de contenido: puntuar pares usuario-ítem o consulta-ítem y descartar los de baja relevancia antes de etapas más costosas.
- Clasificación de relevancia en moderación o curación de contenidos: usar la puntuación del cross-encoder como señal para priorizar revisiones humanas.
- Evaluación offline de motores de búsqueda: emplear el modelo como juez de relevancia para comparar configuraciones de retriever con métricas NDCG.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos sobre SQuAD en inglés (NDCG@10, en porcentaje) con ONNX Runtime 1.29 en una RTX 4070 Ti (12 GB) e Intel i7-8700K:

| Precision | Tamano | Calidad (NDCG@10, %) | Velocidad | Memoria |
|---|---|---|---|---|
| fp32 | 128 MB | 95,96 | 36,3 queries/s (GPU) | 335 MB |
| fp16 | 64 MB | 95,96 | 44,9 queries/s (GPU) | 267 MB |
| fp8 | 33 MB | 96,22 | 73,5 queries/s | 234 MB |
| int16 | 91 MB | 95,80 | No disponible | No disponible |
| int8 | 91 MB | 95,73 | 0,72 queries/s | 106 MB |
| mxfp4 | 46 MB | 95,34 | No disponible | No disponible |
| q8 | 32 MB | 95,61 | 0,91 queries/s | 48 MB |
| yd-q4sf16 | 20 MB | 95,78 | 43,6 queries/s (GPU) | 225 MB |

La fidelidad se mide como similitud coseno de las salidas frente al grafo fp32. La velocidad y memoria de `fp8` son la ganancia sobre `fp16` en TensorRT aplicada a la fila de `fp16`. Las celdas vacías indican que no se midieron en las condiciones de esa precisión.

## Requisitos de hardware

- VRAM estimada: entre 48 MB (`q8` en CPU) y 335 MB (`fp32`), según la precisión y el runtime; con lotes mayores o el pool de memoria por defecto de ONNX Runtime el consumo aumenta.
- GPU recomendadas: cualquier GPU con CUDA para `fp16`/`fp32`/`yd-q4sf16`; TensorRT para `fp8` e `int8`; los datos publicados se midieron en una RTX 4070 Ti (12 GB).
- Cabe holgadamente en GPU de consumo: incluso una GPU de gama baja o integrada puede ejecutar las versiones cuantizadas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT, WebGPU, WASM, WebNN.
- Rendimiento estimado: hasta 73,5 queries/s con `fp8` en TensorRT sobre RTX 4070 Ti; 44,9 queries/s con `fp16`; 43,6 queries/s con `yd-q4sf16`; en CPU, 0,72 queries/s con `int8` y 0,91 queries/s con `q8` sobre i7-8700K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (NDCG@10, SQuAD-en) | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/ettin-reranker-32m-v1-ONNX | 32 M | No disponible | 95,34-96,22 % segun precision | Apache 2.0 | ONNX |
| cross-encoder/ettin-reranker-32m-v1 | 32 M | No disponible | No disponible en esta busqueda | Apache 2.0 | PyTorch |
| Otros rerankers de la familia Ettin | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa con alternativas de terceros no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un cross-encoder de scoring: no genera texto ni mantiene conversaciones, por lo que no sirve para tareas generativas.
- La evaluación publicada se limita a SQuAD en inglés; no hay datos de rendimiento multilingüe ni de dominios específicos.
- Riesgo de alucinación no aplicable en el sentido generativo, pero la puntuación de relevancia puede ser imprecisa fuera de la distribución de entrenamiento.
- La calidad de `mxfp4` (95,34 %) es la más baja de la tabla; para aplicaciones sensibles conviene preferir `fp16`, `fp8` o `yd-q4sf16`.
- Las cifras de velocidad y memoria son mediciones puntuales en un hardware concreto (RTX 4070 Ti, i7-8700K); el rendimiento real variará según el runtime y el lote.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `cross-encoder/ettin-reranker-32m-v1`.
- El repositorio tiene muy pocas descargas (34) y ningún like, por lo que no hay validación comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/ettin-reranker-32m-v1-ONNX
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-32m-v1

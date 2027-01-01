# Younicorn/ettin-reranker-1b-v1-ONNX

## Resumen

`Younicorn/ettin-reranker-1b-v1-ONNX` es la conversion a ONNX del cross-encoder `cross-encoder/ettin-reranker-1b-v1`, un modelo de reranking de 1.000 millones de parametros basado en la arquitectura ModernBERT. El repositorio empaqueta en un unico espacio seis precisiones distintas (fp16, fp8, int16, q4f16, q4 y mxfp4) con sus pesos externos en ficheros `*.onnx_data`, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlas directamente.

El problema que resuelve es el de la segunda fase de un pipeline de recuperacion de informacion: dado un par consulta-documento, el modelo devuelve una puntuacion de relevancia que permite reordenar los candidatos devueltos por un retriever. Frente a los bi-encoders, el cross-encoder atiende conjuntamente consulta y documento, lo que suele traducirse en una mejora sustancial del NDCG en la parte alta del ranking.

Su relevancia ahora mismo es practica: el modelo base esta en ingles, bajo licencia Apache 2.0, y esta publicacion ofrece variantes cuantizadas que van de 626 MB (q4f16) a 2.064 MB (fp16), lo que permite desplegar reranking de calidad casi identica a float32 en GPUs de consumo, en CPU, en WebGPU y en WASM dentro del navegador. El repositorio completo ocupa 9,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT, cross-encoder (encoder de doble entrada consulta-documento) |
| Parametros totales | 1.000 millones (segun el nombre del modelo base; cifra exacta no disponible) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q4f16, q4, mxfp4 |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es un cross-encoder basado en ModernBERT de aproximadamente 1.000 millones de parametros. La arquitectura ModernBERT sustituye el mecanismo de atencion completo por atencion local con atencion global intercalada, lo que reduce el coste computacional y de memoria en secuencias largas respecto a un transformer clasico. Al ser un cross-encoder, la consulta y el documento se concatenan en una unica secuencia y el modelo emite una puntuacion escalar de relevancia, en lugar de dos representaciones independientes como en un bi-encoder.

Los metadatos del repositorio indican un tamano de dataset de 143.393.475 y una funcion de perdida `MSELoss`, lo que sugiere un entrenamiento de regresion sobre puntuaciones de relevancia continuas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron fases de RLHF o DPO. Tampoco se detalla en la informacion disponible el proceso de conversion a ONNX ni si se aplico calibracion para las variantes cuantizadas.

## Capacidades

- Reranking de documentos para una consulta dada (pipeline `text-ranking`), devolviendo una puntuacion de relevancia por par consulta-documento.
- Integracion en pipelines de recuperacion en dos fases: el retriever obtiene candidatos y el cross-encoder los reordena.
- Ejecucion en multiples backends via ONNX Runtime: Python, C++, C#, transformers.js en navegador.
- Soporte de WebGPU (requiere `onnxruntime-web` 1.30 o superior, importando `onnxruntime-web/webgpu`) y de WASM.
- Compatibilidad con `text-embeddings-inference` y con endpoints compatibles.
- Procesamiento exclusivamente en ingles.

## Casos de uso

- Reranking en buscadores corporativos: tras una primera fase de recuperacion con BM25 o un bi-encoder, el modelo reordena los 50-100 candidatos y coloca arriba los documentos realmente relevantes; es el uso canonico de un cross-encoder y el que justifica su puntuacion medida en NDCG10 sobre SQuAD en ingles.
- Busqueda en documentacion tecnica interna: desplegando la variante `q4f16` (626 MB) en una GPU de consumo se puede servir reranking en tiempo real sobre una base de manuales y guias en ingles.
- RAG con filtrado de contexto: antes de pasar los fragmentos recuperados al modelo generador, el reranker descarta los irrelevantes, reduciendo el ruido en el prompt y el coste en tokens; la variante `fp8` en TensorRT ofrece 5,2 consultas por segundo con fidelidad 1,000 respecto a float32.
- Busqueda en el navegador sin backend: la variante `q4f16` corre en WebGPU y WASM, lo que permite ofrecer reranking local en aplicaciones web que no pueden enviar los documentos a un servidor.
- Deduplicacion y priorizacion de alertas o tickets: ordenar incidencias por similitud con una descripcion de problema conocida para dirigir cada caso al equipo adecuado.
- Evaluacion off-line de sistemas de recuperacion: usar el modelo como juez de relevancia para calcular NDCG sobre conjuntos de evaluacion propios en ingles.
- Servicio en CPU para cargas por lotes: la variante `q4` (862 MB) es apta para CPU y WASM, adecuada para reordenar grandes volumenes de forma asincrona aunque su rendimiento medido sea bajo (0,021 consultas por segundo).

## Benchmarks y rendimiento

La model card proporciona calidad de reranking en SQuAD en ingles (NDCG@10) y fidelidad respecto al grafo float32 de referencia:

| Precision | Tamano | Calidad (NDCG@10, %) | Fidelidad (a float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 2.064 MB | 97,59 | 1,000 | 3,4 consultas/s (GPU) | 2.383 MB |
| fp8 | 1.033 MB | 97,39 | 1,000 | 5,2 consultas/s | 1.376 MB |
| int16 | 1.306 MB | 97,16 | 0,999 | no medida | no medida |
| q4f16 | 626 MB | 97,36 | 0,999 | 3,3 consultas/s (GPU) | 951 MB |
| q4 | 862 MB | 97,33 | 0,997 | 0,021 consultas/s | 854 MB |
| mxfp4 | 682 MB | 97,57 | 0,994 | no disponible | no disponible |

Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29; la GPU con CUDA y la CPU para las precisiones disenadas para ella. La velocidad y memoria de `fp8` representan la mejora sobre `fp16` en TensorRT aplicada a la fila de `fp16`. La calidad de `mxfp4` se midio decodificando sus pesos a float16, ya que ONNX Runtime 1.29 no dispone de kernel que calcule FP4 en esa maquina. Los grafos float32 de referencia no se publican.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: entre 854 MB (q4) y 2.383 MB (fp16) segun lo medido por el autor con carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU medidas: NVIDIA RTX 4070 Ti (12 GB). Cualquier GPU de consumo moderna con al menos 4 GB de VRAM puede cargar holgadamente las variantes fp16 y q4f16.
- `fp8` requiere TensorRT o CUDA con soporte FP8; `mxfp4` esta pensado para GPUs capaces de computar FP4 y no tiene aun kernel en ONNX Runtime 1.29.
- `int16` esta orientado a NPU, CPU, WebNN y WASM.
- Despliegue: ONNX Runtime (Python, C++, C#, JavaScript), onnxruntime-web 1.30 o superior para WebGPU y WASM, transformers.js, Text Embeddings Inference y endpoints compatibles.
- Rendimiento medido: 3,4 consultas/s en GPU con fp16, 3,3 con q4f16, 5,2 con fp8 en TensorRT y 0,021 consultas/s en CPU con q4 (RTX 4070 Ti e i7-8700K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/ettin-reranker-1b-v1-ONNX` | ~1.000 M | no disponible | NDCG@10 97,59 (SQuAD-en, fp16) | Apache 2.0 | ONNX, 6 precisiones |
| `cross-encoder/ettin-reranker-1b-v1` | ~1.000 M | no disponible | referencia del modelo base | Apache 2.0 | Transformers (pesos originales) |
| Otros rerankers cross-encoder populares | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo esta entrenado y evaluado unicamente en ingles; su comportamiento en castellano no esta documentado.
- Riesgo de alucinacion en el sentido de puntuaciones mal calibradas: al ser un regresor de relevancia no genera texto, pero puede asignar puntuaciones espurias a documentos fuera de dominio o muy largos.
- Sesgos: no se documenta analisis de sesgos en la informacion disponible.
- Longitud de contexto: no se especifica el maximo de tokens aceptado por este cross-encoder; conviene verificarlo antes de usarlo con documentos largos.
- Licencia Apache 2.0, igual que el modelo base, por lo que el uso comercial esta permitido sin restricciones adicionales conocidas.
- Las variantes cuantizadas reducen la fidelidad respecto a float32 (la menor, mxfp4, con 0,994) y algunas carecen de mediciones de velocidad o memoria en sus condiciones propias.
- En WebGPU es imprescindible `onnxruntime-web` 1.30 o superior con el import `onnxruntime-web/webgpu`; el import clasico incluye un proveedor WebGPU antiguo que produce salidas incorrectas con algunos grafos fp16.
- El repositorio pesa 9,5 GB; conviene descargar solo la precision necesaria en lugar de clonar el espacio completo.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir directamente las metricas de fidelidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/ettin-reranker-1b-v1-ONNX
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-1b-v1

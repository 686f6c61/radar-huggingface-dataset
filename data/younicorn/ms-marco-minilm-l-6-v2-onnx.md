# Younicorn/ms-marco-MiniLM-L-6-v2-ONNX

## Resumen

`Younicorn/ms-marco-MiniLM-L-6-v2-ONNX` es una conversión a ONNX del cross-encoder `cross-encoder/ms-marco-MiniLM-L6-v2`, un modelo BERT de tipo MiniLM-L6 (6 capas) entrenado para reranking de pasajes en busqueda documental. El autor, Younicorn, publica en un unico repositorio los grafos ONNX en seis precisiones distintas (`fp32`, `fp16`, `fp8`, `q8`, `q4f16` y `mxfp4`), con pesos externos en ficheros `*.onnx_data` adjuntos, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente.

El modelo resuelve la segunda etapa de un pipeline de recuperacion de informacion: dado un par consulta-documento, devuelve una puntuacion de relevancia que permite reordenar los candidatos recuperados por un retriever de primera etapa (por ejemplo, un modelo bi-encoder o BM25). Al estar disponible en 4 y 8 bits, cabe en entornos con recursos muy limitados, incluidos navegador (WebGPU/WASM) y CPU, con una perdida de calidad medida inferior al 0,5 % en NDCG@10 frente al grafo en float32.

La relevancia actual del repositorio radica en que empaqueta todas las precisiones en un solo lugar con metricas de fidelidad, velocidad y memoria medidas sobre hardware concreto (RTX 4070 Ti de 12 GB e Intel i7-8700K), lo que facilita la eleccion de variante sin necesidad de recompilar ni reconvertir el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (MiniLM-L6, 6 capas), cross-encoder para reranking |
| Parametros totales | no disponible (el grafo `fp32` ocupa 91 MB, lo que corresponde a ~22,7 M parametros en float32) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | fp32, fp16, fp8 (E4M3, W8A8), q8 (int8 dinamico), q4f16 (pesos 4 bits, computo fp16), mxfp4 (4-bit float en bloques de 32) |
| Idiomas soportados | ingles (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano del repositorio | 0,3 GB |
| Pipeline | text-ranking |
| Libreria | onnx |
| Modelo base | cross-encoder/ms-marco-MiniLM-L-6-v2 |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en BERT MiniLM-L6: recibe conjuntamente la consulta y el pasaje como una sola secuencia y produce una puntuacion escalar de relevancia. Al ser un cross-encoder, la atencion se calcula de forma conjunta sobre ambos textos, lo que lo hace mas preciso que un bi-encoder para reranking, a costa de no poder precalcular representaciones de los documentos.

El repositorio no documenta el entrenamiento original; se limita a la conversion a ONNX del checkpoint `cross-encoder/ms-marco-MiniLM-L6-v2` publicado por la organizacion cross-encoder. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset (mas alla del nombre MS MARCO), ni si hubo tecnicas de ajuste como RLHF o DPO. La innovacion tecnica destacable del repositorio es la publicacion conjunta de seis precisiones con metricas de fidelidad (similitud coseno frente al grafo float32) y de rendimiento, incluyendo una variante `mxfp4` con formato OCP Microscaling.

## Capacidades

- Reranking de pasajes en busqueda documental: puntua pares consulta-documento para reordenar resultados de un retriever de primera etapa.
- Clasificacion de texto en ingles (etiqueta `text-classification` en los tags del modelo).
- Inferencia en multiplataforma via ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecucion en navegador mediante `onnxruntime-web` con proveedor WebGPU (requiere version 1.30 o superior) y WASM.
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think); es un modelo discriminativo de ranking, no generativo.

## Casos de uso

- Reranking en motores de busqueda: tras recuperar 100-1000 candidatos con BM25 o un bi-encoder, el modelo puntua cada par consulta-pasaje y reordena los resultados; su reducido tamano permite procesar cientos de pares por segundo en una GPU consumer.
- Busqueda semantica en aplicaciones web del lado del cliente: la variante `q8` (23 MB, 37 MB de memoria en ejecucion) o `q4f16` (30 MB) puede cargarse en el navegador con WASM o WebGPU para reranking local sin enviar datos a un servidor.
- Sistemas RAG (generacion aumentada por recuperacion): reordenar los fragmentos recuperados antes de pasarlos al modelo generador, mejorando la precision de las citas y reduciendo el contexto irrelevante enviado al LLM.
- Busqueda dentro de documentacion tecnica o bases de conocimiento internas: el modelo puntua fragmentos de manuales o articulos en ingles y permite construir un buscador sobre corpus propios con un coste de inferencia minimo.
- Filtrado de candidatos en pipelines de anotacion o moderacion: ordenar respuestas o comentarios por relevancia frente a una consulta o criterio textual antes de una revision humana.
- Despliegue en entornos sin GPU: la variante `q8` corre en CPU a 1,6 consultas por segundo con solo 37 MB de memoria, adecuada para servicios de bajo trafico o dispositivos embebidos.
- Evaluacion offline de sistemas de recuperacion: usar el modelo como juez de relevancia para calcular metricas NDCG@10 sobre conjuntos de prueba en ingles (el propio autor reporta 95,69 % en reranking squad-en).

## Benchmarks y rendimiento

El autor publica metricas de calidad (NDCG@10 en reranking squad-en), velocidad y memoria por precision, medidas sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Calidad NDCG@10 (%) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 91 MB | GPU, CPU, WebGPU, WASM | 95,69 | 49,3 queries/s (GPU) | 257 MB |
| fp16 | 46 MB | GPU, CPU, WebGPU, WASM | 95,69 | 49,1 queries/s (GPU) | 253 MB |
| fp8 | 23 MB | TensorRT, CUDA | 95,77 | 57,2 queries/s | 225 MB |
| q8 | 23 MB | CPU, WASM | 95,77 | 1,6 queries/s | 37 MB |
| q4f16 | 30 MB | GPU, CPU, WebGPU, WASM | 95,22 | 48,9 queries/s (GPU) | 181 MB |
| mxfp4 | 30 MB | TensorRT, CPU | 95,64 | no disponible | no disponible |

Notas del autor: la fidelidad se mide como similitud coseno de las salidas frente al grafo float32 (1 = identico); la velocidad y memoria de `fp8` son su ganancia sobre `fp16` en TensorRT aplicada a la fila `fp16`; la calidad de `mxfp4` se midio decodificando los pesos a float16 porque ONNX Runtime 1.29 no dispone de kernel para computar 4-bit floats en la maquina de pruebas.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 181 MB (`q4f16`) y 257 MB (`fp32`) de memoria de proceso en carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: cualquier GPU con CUDA para `fp32`/`fp16`/`q4f16`; TensorRT para `fp8` y `mxfp4`; el autor midio sobre una RTX 4070 Ti de 12 GB.
- Cabe en cualquier GPU consumer: el grafo `fp16` ocupa 46 MB y el `q4f16` 30 MB, por lo que funciona en GPUs integradas y en navegador con WebGPU.
- En CPU: la variante `q8` ocupa 37 MB y rinde 1,6 queries/s en un i7-8700K.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), `onnxruntime-web` 1.30+ con WebGPU o WASM, TensorRT para `fp8`/`mxfp4`, y Text Embeddings Inference (tag `text-embeddings-inference`).
- Latencia y throughput: 49,3 queries/s en GPU con `fp32`; 57,2 queries/s con `fp8` en TensorRT; 1,6 queries/s en CPU con `q8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (NDCG@10 squad-en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ms-marco-MiniLM-L-6-v2-ONNX (este) | ~22,7 M | no disponible | 95,69 (fp32) / 95,22 (q4f16) | apache-2.0 | ONNX en 6 precisiones |
| cross-encoder/ms-marco-MiniLM-L-6-v2 (original) | ~22,7 M | no disponible | no disponible en la informacion | apache-2.0 | PyTorch/HF |
| Otros cross-encoders MiniLM (L-12, L-4) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de otros modelos en la informacion proporcionada; la unica comparacion documentada es frente al propio grafo float32 del mismo modelo, que sirve de referencia de fidelidad.

## Limitaciones y advertencias

- Solo soporta ingles: el tag de idioma es `en` y el entrenamiento MS MARCO es en ingles; el rendimiento en castellano no esta garantizado.
- Es un modelo discriminativo de ranking, no un generador: no produce texto ni respuestas, solo puntuaciones de relevancia.
- La longitud maxima de secuencia no se documenta en la informacion disponible; los pasajes muy largos pueden truncarse.
- La variante `mxfp4` no tiene velocidad ni memoria medidas y requiere GPUs con soporte de computo FP4; en ONNX Runtime 1.29 no hay kernel nativo.
- En navegador, la importacion plana de `onnxruntime-web` usa un proveedor WebGPU antiguo que produce salidas incorrectas con algunos grafos `fp16`; es obligatorio importar `onnxruntime-web/webgpu` (1.30 o superior).
- Las metricas de memoria corresponden a carga ligera; lotes grandes o el pool de memoria por defecto de ONNX Runtime consumen mas.
- Riesgo de alucinacion no aplica en el sentido generativo, pero el modelo puede asignar puntuaciones altas a pasajes superficialmente relevantes; se recomienda validar con conjuntos propios.
- La licencia apache-2.0 permite uso comercial sin restricciones adicionales conocidas, heredada del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/ms-marco-MiniLM-L-6-v2-ONNX
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-6-v2
- ONNX Runtime: https://onnxruntime.ai/
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/

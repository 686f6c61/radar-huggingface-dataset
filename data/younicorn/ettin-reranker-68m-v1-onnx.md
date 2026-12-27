# Younicorn/ettin-reranker-68m-v1-ONNX

## Resumen

Ettin-reranker-68m-v1-ONNX es la publicacion en formato ONNX del modelo cross-encoder/ettin-reranker-68m-v1, un cross-encoder de 68 millones de parametros basado en la arquitectura ModernBERT y especializado en tareas de reranking de texto (pipeline text-ranking). Lo publica el usuario Younicorn como un repositorio que agrupa todas las precisiones de cuantizacion en un unico lugar, con grafos organizados como `onnx/{component}_{precision}.onnx` y pesos externos `*.onnx_data`.

El valor practico de esta ficha es que permite ejecutar el reranker en practicamente cualquier entorno: ONNX Runtime en Python, C++, C#, transformers.js en navegador (WebGPU o WASM con onnxruntime-web 1.30 o superior), TensorRT, NPU y CPU. Se ofrecen ocho variantes de precision (fp16, fp8, int16, int8, yd-q4sf16, q4f16, q4 y mxfp4) con tamanos que van de 43 MB a 147 MB, lo que facilita desplegar reranking de baja latencia en produccion y en el cliente.

Es relevante ahora porque el reranking es una pieza critica en pipelines RAG y busqueda semantica, y una version ONNX cuantizada de un modelo de 68M permite reducir costes de infraestructura manteniendo una calidad muy cercana al float32 (fidelidad coseno de 0,994 en int8 y ndcg10 en torno al 96,8-96,9 % en SQuAD-en).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en ModernBERT (transformer bidireccional con atencion eficiente) |
| Parametros totales | 68 millones (segun nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), int8 (W8A8 estatico), yd-q4sf16 (Youni Dynamic, 4,5 bits de media), q4f16, q4, mxfp4 (bloques de 32 con escala compartida) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con pesos externos `*.onnx_data`) |
| Tamano del repositorio | 1,1 GB (incluye todas las variantes) |
| Funcion de perdida declarada | MSELoss |
| Tamano declarado del dataset | 143.393.475 (segun la etiqueta dataset_size) |
| Compatibilidad | ONNX Runtime, TensorRT, WebNN, WASM, WebGPU, endpoints compatibles, text-embeddings-inference |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en ModernBERT: un transformer bidireccional con mejoras de eficiencia propias de esta familia (atencion lineal o eficiente, mayor longitud de contexto, normalizacion y embeddings modernos). Al ser un cross-encoder, procesa simultaneamente consulta y documento en una sola pasada para producir una puntuacion de relevancia, lo que lo hace mas preciso que un bi-encoder pero tambien mas costoso por par, motivo por el cual la cuantizacion ONNX resulta especialmente util.

El modelo original cross-encoder/ettin-reranker-68m-v1 tiene asociada una funcion de perdida MSELoss y un dataset de entrenamiento de 143.393.475 ejemplos segun las etiquetas del repositorio. No se dispone de informacion detallada sobre la composicion del dataset, el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO. La version ONNX no altera el entrenamiento del modelo base: solo exporta y cuantiza los grafos a distintas precisiones, descartando las variantes que perdian calidad o no aportaban mejoras.

## Capacidades

- Reranking de texto (pipeline `text-ranking`): asigna puntuaciones de relevancia a pares consulta-documento.
- Funciona como cross-encoder en pipelines de recuperacion en dos fases (retrieval seguido de rerank).
- Ejecucion multiplataforma: ONNX Runtime en Python, C++, C# y transformers.js en navegador (WebGPU y WASM).
- Compatible con TensorRT (precisiones fp8, int8 y mxfp4), WebNN y NPU (int16, int8).
- Compatible con text-embeddings-inference y endpoints compatibles, lo que facilita integrarlo en despliegues de modelos de embeddings.
- Precisiones muy compactas (desde 43 MB) aptas para entornos con poca memoria, incluidos navegadores.
- No dispone de modo thinking, vision, audio ni capacidades generativas: es exclusivamente un modelo de puntuacion de relevancia en ingles.

## Casos de uso

- Reranking en pipelines RAG: tras recuperar decenas de fragmentos con un retriever vectorial, el cross-encoder reordena los candidatos para que solo los mas relevantes lleguen al LLM generador, reduciendo ruido y contexto innecesario.
- Busqueda semantica en produccion: integrar el modelo con text-embeddings-inference como etapa de reranking en una API de busqueda, aprovechando la precision q4f16 o fp8 para servir cientos de consultas por segundo con baja huella de memoria.
- Reranking en el navegador: usar la variante yd-q4sf16 (43 MB) o fp16 con onnxruntime-web 1.30 en WebGPU o WASM para ordenar resultados de busqueda localmente sin enviar datos al servidor.
- Despliegue en CPU on-premise: utilizar int8 o q4 (25,3-25,5 ejecuciones por segundo en CPU i7-8700K medidas por el autor) en entornos sin GPU donde el coste energetico y la GPU no son viables.
- Evaluacion de relevancia en sistemas de QA extractivo: dado que el autor reporta ndcg10 sobre SQuAD-en en torno al 96,8-96,9 %, el modelo es adecuado para seleccionar los pasajes mas relevantes antes de extraer respuestas.
- Clasificacion de resultados en motores de busqueda interna: puntuar pares consulta-documento en un indice corporativo para priorizar articulos, tickets o documentacion relevante en ingles.
- Sistemas de recomendacion basados en texto: reordenar candidatos (descripciones, titulos, resenas) generados por un retriever rapido en funcion de una consulta del usuario.

## Benchmarks y rendimiento

Datos publicados por el autor del repositorio (medidos en una NVIDIA RTX 4070 Ti con 12 GB y un Intel i7-8700K, ONNX Runtime 1.29). La calidad se mide como ndcg10 sobre SQuAD-en o como fidelidad coseno frente al grafo float32:

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 137 MB | GPU, CPU, WebGPU, WASM | ndcg10 96,80 % (SQuAD-en) | 80,6 runs/s (GPU) | 349 MB |
| fp8 | 69 MB | TensorRT, CUDA | ndcg10 96,89 % | 132,2 runs/s (derivada) | 256 MB |
| int16 | 147 MB | NPU, CPU, WebNN, WASM | ndcg10 96,33 % | No disponible | No disponible |
| int8 | 147 MB | NPU, TensorRT, CPU, WebNN, WASM | fidelidad 0,994 frente a float32 | 25,3 runs/s (CPU) | 170 MB |
| yd-q4sf16 | 43 MB | GPU, CPU, WebGPU, WASM | ndcg10 96,94 % | 78,3 runs/s (GPU) | 249 MB |
| q4f16 | 76 MB | GPU, CPU, WebGPU, WASM | ndcg10 96,94 % | 76,7 runs/s (GPU) | 279 MB |
| q4 | 126 MB | CPU, WASM | ndcg10 96,90 % | 25,5 runs/s (CPU) | 139 MB |
| mxfp4 | 75 MB | TensorRT, CPU | ndcg10 96,74 % | No disponible | No disponible |

Notas de interpretacion: la velocidad de fp8 es la ganancia sobre fp16 en TensorRT aplicada a la fila fp16 (132,2 frente a 80,6 runs/s). La calidad mxfp4 se midio decodificando los pesos a float16 porque ONNX Runtime 1.29 no tiene kernel FP4 en la maquina de pruebas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~139 MB de memoria de proceso (q4) y ~349 MB (fp16) con carga ligera; el pico real depende del tamano de batch y del pool de memoria de ONNX Runtime (por defecto, conserva memoria reservada).
- GPU recomendadas: cualquier GPU NVIDIA con CUDA para fp16, fp8 y yd-q4sf16; TensorRT para fp8, int8 y mxfp4; WebGPU para las variantes fp16, yd-q4sf16 y q4f16 en navegador.
- Cabe en practicamente cualquier GPU de consumo: el autor midio las cifras de la tabla en una RTX 4070 Ti (12 GB), pero la huella (< 400 MB) permite ejecutarlo en GPUs de 4-8 GB o inferiores.
- CPU: int8 y q4 rinden a ~25 runs/s en un i7-8700K; int16 tambien esta orientado a CPU, NPU y WebNN.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), TensorRT, transformers.js (WebGPU y WASM con onnxruntime-web >= 1.30), WebNN, text-embeddings-inference y endpoints compatibles.
- Latencia y throughput: segun la tabla anterior, de 25,3-25,5 runs/s en CPU a 76,7-80,6 runs/s en GPU (fp16, q4f16, yd-q4sf16) y hasta 132,2 runs/s estimados en fp8 con TensorRT.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, la alternativa natural es el propio modelo original cross-encoder/ettin-reranker-68m-v1 en formato PyTorch/safetensors, con el mismo licenciamiento Apache 2.0 y calidad de referencia float32, pero sin las ventajas de tamano, portabilidad y despliegue en navegador que ofrece esta version ONNX. No se dispone de comparativas con otros rerankers como bge-reranker o similares en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo cubre ingles segun la etiqueta `language: ["en"]`; no hay soporte declarado para castellano.
- Riesgo de alucinacion: al ser un cross-encoder puro, no genera texto, pero puede puntuar como relevantes documentos que contengan coincidencias superficiales; conviene calibrar umbrales de relevancia por dominio.
- Sesgos: no se ha publicado informacion sobre sesgos en la model card; al entrenarse sobre un dataset de gran escala (143M ejemplos) puede heredar sesgos de la fuente no documentada.
- Longitud de contexto: no esta disponible en la informacion proporcionada; la arquitectura ModernBERT del modelo base suele admitir secuencias largas, pero no hay dato confirmado.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, atribucion y modificacion.
- Caveats de produccion: ONNX Runtime 1.29 no dispone de kernel para FP4, por lo que mxfp4 solo es util en GPUs que calculen FP4 de forma nativa; en navegador hay que usar onnxruntime-web >= 1.30 con el import `onnxruntime-web/webgpu`, ya que el import generico usa un proveedor WebGPU antiguo con fallos en las capas 8-bit y en algunos grafos fp16.
- Los grafos float32 de referencia no se publican; todas las variantes se derivan de un float32 no distribuido.
- La medicion de velocidad y memoria depende de la maquina de pruebas del autor y de un "run" definido como una llamada a cada componente con entradas grabadas; no equivale directamente a un benchmark de produccion con batch variable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/ettin-reranker-68m-v1-ONNX
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-68m-v1
- ONNX Runtime: https://onnxruntime.ai/
- onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
- Transformers.js: https://huggingface.co/docs/transformers.js
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference

# Younicorn/ettin-reranker-400m-v1-ONNX

## Resumen

Ettin-reranker-400m-v1-ONNX es una distribucion en formato ONNX del modelo cross-encoder/ettin-reranker-400m-v1, un reranker de 400 millones de parametros basado en la arquitectura ModernBERT. Lo publica el usuario Younicorn y su proposito es ofrecer el modelo base en multiples precisiones cuantizadas dentro de un unico repositorio, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlo directamente sin conversion previa.

El modelo resuelve la tarea de reranking: dado un par consulta-documento, devuelve una puntuacion de relevancia que permite reordenar los resultados de un sistema de recuperacion (RAG, busqueda semantica, motores de busqueda). Al ser un cross-encoder, evalua consulta y documento conjuntamente, lo que ofrece mayor precision que un bi-encoder a cambio de mayor coste computacional por par.

Su relevancia practica radica en la variedad de precisiones incluidas (fp16, fp8, int16, mxfp4, q4, q4f16, q8 y yd-q4sf16), que cubren desde GPU con TensorRT hasta CPU y WASM, con tamanos que van de 248 MB a 793 MB. El repositorio ocupa 3,8 GB e incluye pesos externos en ficheros `*.onnx_data`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (cross-encoder) |
| Parametros totales | 400 millones (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), mxfp4, q4, q4f16, q8, yd-q4sf16 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es cross-encoder/ettin-reranker-400m-v1, un cross-encoder basado en ModernBERT con 400 millones de parametros. ModernBERT es una variante de transformer encoder que incorpora mejoras como atencion con rotacion posicional (RoPE), atencion alternada local/global y mayor eficiencia en secuencias largas. Al tratarse de un cross-encoder, recibe pares (consulta, documento) y produce una puntuacion escalar de relevancia.

La model card de esta distribucion ONNX no aporta detalles sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO). La unica informacion tecnica adicional es la relativa a la conversion a ONNX: los grafos float32 son la referencia a partir de la cual se generan las demas precisiones, y las variantes que perdian calidad o no aportaban ganancia fueron eliminadas. La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = identico).

## Capacidades

- Reranking de pares consulta-documento: devuelve una puntuacion de relevancia para reordenar resultados de recuperacion.
- Ejecucion en multiples backends via ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, TensorRT, CUDA, NPU y WebNN segun la precision.
- Multiples precisiones en un mismo repositorio, con distintos compromisos de tamano, velocidad y calidad.
- Evaluado en la tarea de reranking sobre el conjunto squad-en (metrica ndcg10).
- No se documentan capacidades de generacion de texto, tool calling, agentes ni vision: es un modelo discriminativo de reranking.

## Casos de uso

- Reranking en pipelines RAG: tras una primera recuperacion con un bi-encoder (por ejemplo, busqueda vectorial), el cross-encoder puntua cada par consulta-fragmento y reordena los candidatos antes de pasarlos al LLM generador. Su precision de cross-encoder reduce el ruido en el contexto enviado al modelo.
- Busqueda semantica en produccion: integrado como etapa final de un motor de busqueda para reordenar los top-k resultados por relevancia real, usando la variante fp16 o fp8 en GPU para baja latencia.
- Despliegue en CPU sin GPU: con las variantes q4, q8 o int16 se puede ejecutar el reranker en servidores sin acelerador, a costa de menor throughput (0,054-0,075 queries/s medidos en q4/q8 en el hardware de referencia).
- Despliegue en navegador o edge: las variantes q4f16, fp16 y yd-q4sf16 estan pensadas para WebGPU y WASM, permitiendo reranking local en aplicaciones web o dispositivos sin servidor.
- Inferencia en TensorRT: la precision fp8 (W8A8) ofrece 13,3 queries/s frente a las 8,0 queries/s de fp16 en el hardware de referencia, adecuada para entornos con NVIDIA TensorRT.
- Evaluacion de calidad de recuperacion: usar el modelo para puntuar pares consulta-documento en conjuntos de evaluacion y medir ndcg10 u otras metricas de ranking.

## Benchmarks y rendimiento

La model card proporciona datos de calidad y velocidad medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La metrica de calidad es ndcg10 sobre reranking squad-en.

| Precision | Tamano | Ejecucion | Calidad (ndcg10 squad-en) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 793 MB | GPU, CPU, WebGPU, WASM | 97,50 % | 8,0 queries/s (GPU) | 1.051 MB |
| fp8 | 397 MB | TensorRT, CUDA | 97,32 % | 13,3 queries/s | 674 MB |
| int16 | 554 MB | NPU, CPU, WebNN, WASM | fidelidad float32: 1,000 | no disponible | no disponible |
| mxfp4 | 287 MB | TensorRT, CPU | 97,31 % | no disponible | no disponible |
| q4 | 391 MB | CPU, WASM | 97,22 % | 0,054 queries/s | 403 MB |
| q4f16 | 298 MB | GPU, CPU, WebGPU, WASM | 97,05 % | 7,7 queries/s (GPU) | 563 MB |
| q8 | 397 MB | CPU, WASM | 95,91 % | 0,075 queries/s | 412 MB |
| yd-q4sf16 | 248 MB | GPU, CPU, WASM | 97,64 % | 7,7 queries/s (GPU) | 525 MB |

La velocidad y memoria de fp8 corresponden a la ganancia sobre fp16 en TensorRT aplicada a la fila fp16. Las celdas vacias no se midieron en las condiciones de esa precision.

## Requisitos de hardware

- VRAM estimada: entre 403 MB (q4) y 1.051 MB (fp16) de memoria de proceso en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime consume mas.
- GPU recomendadas: la medicion de referencia se hizo en una NVIDIA RTX 4070 Ti (12 GB). Para fp8 se requiere TensorRT/CUDA; para fp16 y q4f16 basta con GPU compatible con ONNX Runtime (CUDA, WebGPU).
- Cabe en GPU consumer: si, con margen amplio; la precision fp16 usa aproximadamente 1 GB de memoria, por lo que cabe en cualquier GPU consumer moderna con al menos 2-4 GB de VRAM.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, WASM, WebNN, TensorRT, CUDA y NPU (segun precision).
- Latencia y throughput estimados: 8,0 queries/s en fp16 (GPU), 13,3 queries/s en fp8 (TensorRT), 7,7 queries/s en q4f16 y yd-q4sf16 (GPU), 0,054 queries/s en q4 (CPU) y 0,075 queries/s en q8 (CPU), segun las mediciones del autor en RTX 4070 Ti e i7-8700K.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|
| Younicorn/ettin-reranker-400m-v1-ONNX | 400 M | ONNX (8 precisiones) | Apache 2.0 | Distribucion ONNX cuantizada del modelo base |
| cross-encoder/ettin-reranker-400m-v1 | 400 M | safetensors (formato original) | Apache 2.0 | Modelo base, sin cuantizar |
| Otros rerankers cross-encoder (p. ej. familia BGE-reranker) | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

El modelo base y esta distribucion ONNX son equivalentes en arquitectura y calidad; la diferencia esta en el formato y las precisiones disponibles. No se dispone de datos de benchmarks comparativos con otros rerankers en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo discriminativo de reranking: no genera texto ni soporta tool calling, agentes o vision.
- La model card no documenta sesgos conocidos ni riesgos de alucinacion; al no generar texto, el riesgo de alucinacion se limita a puntuaciones de relevancia erroneas.
- La longitud de contexto e idiomas soportados no estan documentados en la informacion disponible; la evaluacion de calidad se realizo unicamente sobre squad-en (ingles).
- La precision q8 muestra una caida apreciable de calidad (95,91 % frente a 97,50 % en fp16), por lo que debe evaluarse antes de usarla en produccion.
- Las variantes q4 y q8 en CPU tienen un throughput muy bajo (0,054-0,075 queries/s) en el hardware de referencia, lo que las hace poco adecuadas para cargas de alta concurrencia.
- Los grafos float32 de referencia no se publican; solo se distribuyen las precisiones listadas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base cross-encoder/ettin-reranker-400m-v1.
- El repositorio tiene 3,8 GB por incluir todas las precisiones; en despliegues concretos conviene descargar solo la variante necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/ettin-reranker-400m-v1-ONNX
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-400m-v1

# Younicorn/ettin-reranker-1b-v1-ONNX

## Resumen

Ettin-reranker-1b-v1-ONNX es la distribucion en formato ONNX del modelo cross-encoder/ettin-reranker-1b-v1, un modelo de reranking de 1.000 millones de parametros basado en la arquitectura ModernBERT. Lo publica el usuario Younicorn como conversiones cuantizadas del modelo base de la organizacion cross-encoder, empaquetando todas las precisiones en un unico repositorio con ficheros del tipo `onnx/{component}_{precision}.onnx` y pesos externos adyacentes.

El modelo resuelve la tarea de text-ranking: dado un par consulta-documento, devuelve una puntuacion de relevancia que permite reordenar resultados de una primera fase de recuperacion (retrieval). Su relevancia practica radica en que ofrece variantes cuantizadas (fp16, fp8, int16, q4f16, q4 y mxfp4) que pueden ejecutarse con ONNX Runtime en GPU, CPU, NPU, WebGPU y WASM, lo que facilita el despliegue en entornos muy distintos sin reentrenar ni reconvertir el modelo.

El repositorio ocupa 8,9 GB e incluye las distintas precisiones; las variantes que perdian calidad o no aportaban nada fueron eliminadas segun la model card. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (cross-encoder) |
| Parametros totales | 1.000 millones (segun el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q4f16, q4, mxfp4 (bloques de 32) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es un cross-encoder basado en ModernBERT, una arquitectura transformer de tipo encoder con mejoras sobre BERT clasico (atencion con rotaciones posicionales, capas de atencion mas eficientes y mayor longitud de contexto). Al ser un cross-encoder, procesa conjuntamente consulta y documento en una sola pasada y produce una puntuacion escalar de relevancia, en lugar de generar embeddings independientes como haria un bi-encoder.

La model card indica que el entrenamiento del modelo base uso un dataset de 143.393.475 elementos y una funcion de perdida MSELoss, lo que sugiere un objetivo de regresion sobre puntuaciones de relevancia. No se detallan en la informacion disponible la composicion del dataset, el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

Las conversiones ONNX se midieron en una NVIDIA RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29. La fidelidad se reporta como similitud coseno frente al grafo float32 de referencia (1 = identico). Las variantes que perdian calidad o no aportaban ganancias fueron eliminadas.

## Capacidades

- Reranking de pares consulta-documento mediante cross-encoder, devolviendo una puntuacion de relevancia.
- Ejecucion en multiples backends: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU y WASM.
- Soporte de cuantizacion mixta: pesos y activaciones en fp16, fp8, int16, q4f16, q4 y mxfp4.
- Despliegue en navegador con onnxruntime-web 1.30 o posterior (WebGPU y WASM).
- Compatible con text-embeddings-inference y endpoints compatibles segun los tags del repositorio.
- Capacidad multilingue limitada al ingles (`en`).
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision ni audio: es un modelo exclusivamente de ranking.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperacion inicial con un bi-encoder, el cross-encoder reordena los candidatos para mejorar la precision de los fragmentos que se pasan al generador. Su naturaleza de cross-encoder le permite capturar interacciones finas consulta-documento que un bi-encoder no modela.
- Busqueda empresarial sobre documentacion interna: se usa como segunda fase de ranking sobre los resultados de un indice vectorial, con la variante fp16 o q4f16 para equilibrar calidad y coste en GPU.
- Despliegue en navegador sin servidor: la variante q4f16 o fp16 puede ejecutarse con onnxruntime-web en WebGPU o WASM, permitiendo reranking local en aplicaciones web sin enviar datos a un backend.
- Sistemas de recomendacion de contenido textual: puntuar la relevancia de articulos, noticias o fichas respecto a una consulta o perfil de usuario.
- Filtrado de resultados en motores de busqueda de bajo coste: la variante q4 (862 MB) o mxfp4 (682 MB) permite ejecutar el reranker en CPU o en hardware con soporte FP4, reduciendo el coste de infraestructura.
- Evaluacion offline de calidad de recuperacion: usar el modelo para calcular metricas como NDCG@10 sobre conjuntos de validacion (la model card reporta 97,59 % en fp16 sobre squad-en).
- Clasificacion de relevancia en moderacion o triaje de tickets: ordenar incidencias o mensajes por afinidad a una consulta de soporte.

## Benchmarks y rendimiento

La model card reporta calidad de reranking medida como NDCG@10 (%) sobre squad-en, junto con tamano, velocidad y memoria por precision, medidos en una RTX 4070 Ti (12 GB) con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Calidad (NDCG@10, %) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 2.064 MB | GPU, CPU, WebGPU, WASM | 97,59 | 3,4 queries/s (GPU) | 2.383 MB |
| fp8 | 1.033 MB | TensorRT, CUDA | 97,39 | 5,2 queries/s | 1.376 MB |
| int16 | 1.306 MB | NPU, CPU, WebNN, WASM | 97,16 | no disponible | no disponible |
| q4f16 | 711 MB | GPU, CPU, WebGPU, WASM | 97,36 | 3,3 queries/s (GPU) | 1.033 MB |
| q4 | 862 MB | CPU, WASM | 97,33 | 0,021 queries/s | 854 MB |
| mxfp4 | 682 MB | TensorRT, CPU | 97,57 | no disponible | no disponible |

Notas de la model card: la velocidad y memoria de fp8 corresponden a su ganancia sobre fp16 en TensorRT; mxfp4 se midio con los mismos pesos decodificados a float16 porque ONNX Runtime 1.29 no dispone de kernel para computar FP4 en el equipo de pruebas, por lo que no se reporta velocidad ni memoria. Los grafos float32 de referencia no se publican.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 682 MB (mxfp4) y 2.064 MB (fp16) de pesos; con el pool de memoria de ONNX Runtime la model card reporta entre 854 MB (q4) y 2.383 MB (fp16) en carga ligera.
- GPU recomendadas: la medicion de referencia se hizo en una NVIDIA RTX 4070 Ti (12 GB). fp8 requiere TensorRT o CUDA; mxfp4 esta pensado para GPUs con computo FP4.
- Cabe en GPU de consumo: si, la variante fp16 (2.383 MB de memoria) y q4f16 (1.033 MB) caben en cualquier GPU consumer moderna con 4 GB o mas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web 1.30+ (WebGPU y WASM), TensorRT, text-embeddings-inference y endpoints compatibles.
- Latencia y throughput estimados: 3,4 queries/s en GPU con fp16, 3,3 queries/s con q4f16, 5,2 queries/s con fp8 en TensorRT y 0,021 queries/s en CPU con q4 (mediciones de la model card en el equipo de referencia).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad NDCG@10 (squad-en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ettin-reranker-1b-v1-ONNX (este) | 1.000 M | no disponible | 97,59 % (fp16) | Apache 2.0 | ONNX, 6 precisiones |
| cross-encoder/ettin-reranker-1b-v1 (base) | 1.000 M | no disponible | no disponible | Apache 2.0 | safetensors (formato base) |
| Otros rerankers de ~1B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks de modelos comparables de la misma categoria, por lo que la comparativa se limita a la relacion con el modelo base del que deriva esta conversion.

## Limitaciones y advertencias

- El modelo solo soporta ingles (`en`); su uso en castellano u otros idiomas no esta respaldado por la model card.
- Al ser un cross-encoder, requiere emparejar la consulta con cada documento candidato, lo que limita su uso a una segunda fase de ranking sobre un conjunto reducido de candidatos.
- La calidad reportada (97,59 % en fp16) es sobre un unico conjunto (squad-en, NDCG@10); no hay datos de robustez en otros dominios.
- La variante mxfp4 no tiene velocidad ni memoria medidas en el equipo de referencia y depende de GPUs con computo FP4; en ONNX Runtime 1.29 no hay kernel para FP4.
- La variante q4 en CPU es muy lenta (0,021 queries/s), poco adecuada para produccion en tiempo real.
- En navegador, la model card advierte que la importacion estandar `onnxruntime-web` mantiene el proveedor WebGPU antiguo y algunos grafos fp16 dan salidas incorrectas; se requiere onnxruntime-web 1.30 o posterior con `executionProviders: ["webgpu"]`.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la fidelidad coseno declarada sin reconstruirlos.
- No se documentan sesgos especificos ni tasas de alucinacion (no es un modelo generativo), pero al ser un reranker puede heredar sesgos del dataset de entrenamiento de 143 millones de elementos, cuya composicion no se detalla.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base cross-encoder/ettin-reranker-1b-v1.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/ettin-reranker-1b-v1-ONNX
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-1b-v1
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios adicionales ni demos.

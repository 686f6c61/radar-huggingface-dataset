# Younicorn/ettin-reranker-400m-v1-ONNX

## Resumen

`Younicorn/ettin-reranker-400m-v1-ONNX` es un repositorio de grafos ONNX cuantizados del modelo base `cross-encoder/ettin-reranker-400m-v1`, un cross-encoder de arquitectura ModernBERT de aproximadamente 400 millones de parámetros especializado en tareas de reordenación (reranking) de textos. Lo publica el usuario Younicorn y su valor principal es que empaqueta en un único repositorio múltiples precisiones (fp16, fp8, int16, q8, q4, q4f16, mxfp4 y una variante propietaria `yd-q4sf16`) para poder ejecutar el modelo con ONNX Runtime en GPU, CPU, WebGPU y WASM sin depender de PyTorch.

El modelo resuelve el problema de la segunda etapa de recuperación en pipelines RAG y búsqueda semántica: dada una consulta y un conjunto de documentos candidatos, puntúa cada par consulta-documento y permite reordenarlos por relevancia. El repositorio está pensado para despliegues ligeros y portables (incluido navegador) y para integrarse con Text Embeddings Inference (el tag `text-embeddings-inference` y `endpoints_compatible` indican compatibilidad con endpoints de inferencia).

La relevancia actual reside en la combinación de un reranker ModernBERT de 400M con cuantizaciones agresivas (hasta 4 bits, con tamaños de 248-298 MB) que mantienen una calidad muy alta: en el benchmark `reranking squad-en` la variante `yd-q4sf16` obtiene ndcg10 de 97,64 % frente al 97,50 % del grafo fp16, es decir, prácticamente sin pérdida de calidad y con una reducción de tamaño de más del 65 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (cross-encoder, transformer encoder) |
| Parametros totales | ~400M (según el nombre del modelo base `ettin-reranker-400m-v1`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), q8 (int8 dinámico), q4, q4f16, mxfp4 (4-bit float, bloques de 32), yd-q4sf16 (Youni Dynamic, 4,5 bits de media, cómputo fp16) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/{component}_{precision}.onnx` con pesos externos `*.onnx_data`) |

Tamaños de los grafos publicados (según la model card):

| Precision | Tamano | Ejecuta en | Calidad (ndcg10 squad-en) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 793 MB | GPU, CPU, WebGPU, WASM | 97,50 % | 8,0 queries/s (GPU) | 1.051 MB |
| fp8 | 397 MB | TensorRT, CUDA | 97,32 % | 13,3 queries/s | 674 MB |
| int16 | 554 MB | NPU, CPU, WebNN, WASM | fidelidad a float32: 1,000 | no disponible | no disponible |
| q8 | 397 MB | CPU, WASM | 95,91 % | 0,075 queries/s | 412 MB |
| yd-q4sf16 | 248 MB | GPU, CPU, WebGPU, WASM | 97,64 % | 7,7 queries/s (GPU) | 525 MB |
| q4f16 | 298 MB | GPU, CPU, WebGPU, WASM | 97,05 % | 7,7 queries/s (GPU) | 563 MB |
| q4 | 391 MB | CPU, WASM | 97,22 % | 0,054 queries/s | 403 MB |
| mxfp4 | 287 MB | TensorRT, CPU | 97,31 % | no disponible | no disponible |

## Arquitectura y entrenamiento

El modelo base es `cross-encoder/ettin-reranker-400m-v1`, un cross-encoder basado en ModernBERT de aproximadamente 400 millones de parámetros. Los cross-encoders procesan conjuntamente la consulta y el documento en una única pasada del encoder y producen una puntuación de relevancia, lo que los hace más precisos que los bi-encoders pero más costosos por par evaluado; por eso se emplean típicamente en la etapa de reranking sobre un top-k ya recuperado.

La model card del repositorio ONNX indica un tamaño de dataset de 143.393.475 (según el tag `dataset_size`) y una función de pérdida `MSELoss`, lo que sugiere un entrenamiento de regresión sobre puntuaciones de relevancia. No se detalla la composición del dataset, el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO. La innovación principal de este repositorio no es arquitectónica sino de despliegue: publica todas las precisiones en un solo lugar con pesos externos y una variante propia (`yd-q4sf16`, "Youni Dynamic") que promedia 4,5 bits con cómputo en fp16 y mantiene la calidad del fp16.

## Capacidades

- Reranking de textos: puntuación de pares consulta-documento mediante cross-encoder (`pipeline_tag: text-ranking`).
- Ejecución en múltiples backends vía ONNX Runtime: Python, C++, C#, transformers.js.
- Soporte de GPU (CUDA), CPU, WebGPU y WASM.
- Compatibilidad con Text Embeddings Inference (`text-embeddings-inference`, `endpoints_compatible`).
- Variantes para hardware específico: fp8 para TensorRT/CUDA, int16 para NPU/WebNN, mxfp4 para GPUs que computan FP4.
- No es un modelo generativo: no hace tool calling, agentes, razonamiento multi-paso ni generación de texto.
- Idioma: únicamente inglés.

## Casos de uso

- Reranking en pipelines RAG: tras recuperar un top-k de documentos con un bi-encoder o búsqueda léxica, el cross-encoder puntúa cada par consulta-documento y reordena para entregar al LLM los fragmentos más relevantes; la variante `yd-q4sf16` (248 MB) permite ejecutarlo en la misma GPU que el modelo generativo con consumo mínimo.
- Búsqueda semántica en producción con CPU: las variantes `q8` y `q4` están pensadas para CPU y WASM; aunque su throughput es bajo (0,054-0,075 queries/s en el equipo de prueba), son adecuadas para volúmenes pequeños o entornos sin GPU.
- Reranking en el navegador: las variantes `fp16`, `q4f16` y `yd-q4sf16` funcionan con WebGPU/WASM mediante `onnxruntime-web` 1.30 o superior, lo que permite reordenar resultados de búsqueda localmente sin enviar datos al servidor.
- Servicio de inferencia con Text Embeddings Inference: el tag `text-embeddings-inference` y `endpoints_compatible` permiten desplegar el reranker como endpoint compatible con el ecosistema TEI.
- Despliegue en edge/NPU: la variante `int16` (A16W8) está orientada a NPU, CPU y WebNN con fidelidad 1,000 respecto al grafo float32, útil en dispositivos con aceleradores de bajo consumo.
- Evaluación de relevancia a gran escala: el modelo puntúa pares consulta-documento para construir datasets de entrenamiento o validar sistemas de recuperación (por ejemplo, calcular ndcg10 sobre conjuntos propios).
- Aceleración con TensorRT: la variante `fp8` ofrece 13,3 queries/s frente a 8,0 del fp16 en el equipo de prueba, adecuada para servicios de búsqueda con requisitos de latencia estrictos en GPUs NVIDIA.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de la model card, medidas en un equipo con NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29:

| Precision | ndcg10 (reranking squad-en) | Velocidad | Memoria |
|---|---|---|---|
| fp16 | 97,50 % | 8,0 queries/s (GPU) | 1.051 MB |
| fp8 | 97,32 % | 13,3 queries/s | 674 MB |
| int16 | fidelidad a float32: 1,000 | no disponible | no disponible |
| q8 | 95,91 % | 0,075 queries/s | 412 MB |
| yd-q4sf16 | 97,64 % | 7,7 queries/s (GPU) | 525 MB |
| q4f16 | 97,05 % | 7,7 queries/s (GPU) | 563 MB |
| q4 | 97,22 % | 0,054 queries/s | 403 MB |
| mxfp4 | 97,31 % | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el modelo no es generativo y esos benchmarks no aplican.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~400 MB y ~1,1 GB según la precisión (fp16 ~1.051 MB de proceso, yd-q4sf16 ~525 MB, q4 ~403 MB, q8 ~412 MB, fp8 ~674 MB).
- GPU recomendadas: cualquier GPU NVIDIA con CUDA para fp16/fp8/q4f16/yd-q4sf16; las mediciones se hicieron en una RTX 4070 Ti (12 GB). Las variantes fp8 y mxfp4 están orientadas a TensorRT y a GPUs con soporte de FP8/FP4.
- Cabe en GPU de consumo: sí, holgadamente; incluso en GPUs de gama media y en iGPU con WebGPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebGPU, WASM), `onnxruntime-web` 1.30+ para navegador, TensorRT para fp8/mxfp4, Text Embeddings Inference para endpoint compatible.
- Latencia y throughput estimados: en el equipo de prueba, 8,0 queries/s en fp16 (GPU), 13,3 queries/s en fp8 (TensorRT), 7,7 queries/s en q4f16 y yd-q4sf16 (GPU), y 0,054-0,075 queries/s en q4/q8 (CPU).
- Nota sobre mxfp4: ONNX Runtime 1.29 no dispone de kernel para cómputo en 4-bit float en el equipo de prueba; su calidad se midió decodificando los pesos a fp16, por lo que no se publican velocidad ni memoria.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el propio modelo base `cross-encoder/ettin-reranker-400m-v1` (formato PyTorch, licencia Apache 2.0) es la alternativa directa, y este repositorio añade las variantes cuantizadas ONNX; no se dispone de datos de otros rerankers (por ejemplo, de la familia BGE o MiniLM) en la información proporcionada para establecer una comparación numérica.

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/ettin-reranker-400m-v1-ONNX | ~400M | no disponible | ONNX (cuantizado) | Apache 2.0 | Hugging Face |
| cross-encoder/ettin-reranker-400m-v1 | ~400M | no disponible | PyTorch (safetensors) | Apache 2.0 | Hugging Face |
| Otros rerankers comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: el modelo está entrenado y etiquetado únicamente para inglés (`language: ["en"]`); el rendimiento en castellano u otros idiomas no está garantizado.
- Es un cross-encoder: no genera texto ni razona; solo puntúa pares consulta-documento. No debe usarse como modelo generativo.
- Riesgo de alucinación no aplica en el sentido generativo, pero las puntuaciones de relevancia pueden ser imprecisas fuera de la distribución de entrenamiento (dominio squad-en).
- La variante `q8` muestra una caída apreciable de calidad (ndcg10 95,91 % frente a 97,50 % en fp16); para producción se recomienda `yd-q4sf16`, `q4f16` o `fp16`.
- Las variantes `q8` y `q4` tienen throughput muy bajo en CPU (0,054-0,075 queries/s en el equipo de prueba); no son adecuadas para cargas de producción en CPU sin evaluar el rendimiento real.
- `mxfp4` requiere GPUs con cómputo FP4; en ONNX Runtime 1.29 no hay kernel y no se han publicado velocidad ni memoria.
- En navegador, la variante `yd-q4sf16` y algunos grafos `fp16` requieren `onnxruntime-web` 1.30 o superior con el import `onnxruntime-web/webgpu`; el import antiguo puede dar salidas incorrectas.
- Los grafos float32 de referencia no se publican.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `cross-encoder/ettin-reranker-400m-v1`.
- Los datos de velocidad y memoria se midieron con carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/ettin-reranker-400m-v1-ONNX
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-400m-v1
- ONNX Runtime Web (WebGPU/WASM): https://www.npmjs.com/package/onnxruntime-web
- Resultado de búsqueda web proporcionado (no relacionado con el modelo): https://www.asme.org/topics-resources/content/9-cool-iot-devices-for-our-daily-lives

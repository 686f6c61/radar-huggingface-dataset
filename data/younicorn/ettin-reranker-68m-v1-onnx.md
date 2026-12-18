# Younicorn/ettin-reranker-68m-v1-ONNX

## Resumen

`Younicorn/ettin-reranker-68m-v1-ONNX` es un repositorio de grafos ONNX del modelo `cross-encoder/ettin-reranker-68m-v1`, un cross-encoder de reordenamiento (reranking) de 68 millones de parámetros basado en la arquitectura ModernBERT. Lo publica el usuario Younicorn y su propósito es ofrecer el mismo modelo base en múltiples precisiones (fp16, fp8, int16, int8, q4f16, q4, mxfp4 y una cuantización dinámica propia llamada yd-q4sf16) dentro de un único repositorio, de modo que cualquier programa compatible con ONNX Runtime pueda cargarlas directamente, tanto en servidor como en navegador.

El modelo resuelve la tarea de `text-ranking`: dado un par consulta-documento, devuelve una puntuación de relevancia que permite reordenar los resultados de una primera fase de recuperación (por ejemplo, búsqueda léxica o vectorial). Al tratarse de un cross-encoder, evalúa conjuntamente consulta y documento, lo que mejora la precisión frente a bi-encoders a costa de mayor coste computacional por par.

Su relevancia actual radica en que el modelo base es pequeño (68M parámetros) y las variantes cuantizadas ocupan entre 43 MB y 147 MB, lo que permite desplegar un reranker de calidad cercana a fp32 en CPU, GPU de consumo, NPU o incluso en el navegador mediante WebGPU/WASM, con una pérdida de calidad mínima (ndcg10 entre 96,33 % y 96,94 % frente al grafo fp32 de referencia). El repositorio tiene 111 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (cross-encoder) |
| Parametros totales | 68 millones (según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8 estático), yd-q4sf16 (dinámica, 4,5 bits de media), q4f16, q4, mxfp4 |
| Idiomas soportados | inglés (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`onnx/{component}_{precision}.onnx` con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es un cross-encoder basado en ModernBERT, una arquitectura transformer encoder con mejoras de eficiencia respecto a BERT clásico (atención con rotary embeddings, capas de activación GeGLU y otras optimizaciones). El repositorio no contiene el modelo original sino sus grafos ONNX exportados en distintas precisiones; el grafo fp32 de referencia no se publica, solo las variantes cuantizadas.

Los metadatos del modelo base indican un tamaño de dataset de 143.393.475 ejemplos y una función de pérdida `MSELoss`, lo que es coherente con un entrenamiento de regresión sobre puntuaciones de relevancia. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La innovación técnica destacable del repositorio es la cuantización dinámica `yd-q4sf16` ("Youni Dynamic"), que usa 4,5 bits de media con cómputo en float16, y la inclusión de `mxfp4` (OCP Microscaling, bloques de 32 con una escala compartida) orientado a GPUs con cómputo FP4.

## Capacidades

- Reordenamiento de documentos para búsqueda y recuperación de información (pipeline `text-ranking`).
- Puntuación de pares consulta-documento mediante cross-encoder, con salida numérica de relevancia.
- Ejecución en múltiples backends: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU y WASM.
- Compatibilidad con Text Embeddings Inference (tag `text-embeddings-inference`) y endpoints compatibles.
- Ejecución en navegador con `onnxruntime-web` 1.30 o posterior (WebGPU y WASM).
- Soporte de despliegue en GPU (CUDA, TensorRT), CPU, NPU y WebNN según la precisión elegida.
- Capacidad multilingüe: limitada al inglés según la model card.
- No se documentan capacidades de generación de texto, tool calling, agentes ni visión: es un modelo exclusivamente de ranking.

## Casos de uso

- Reordenamiento en pipelines RAG: tras una recuperación inicial con un bi-encoder o búsqueda léxica, el cross-encoder puntúa los candidatos y reordena los resultados; su tamaño reducido permite ejecutarlo en la misma máquina que el resto del pipeline.
- Búsqueda empresarial en CPU: la variante `int8` o `q4` (139-170 MB de memoria) permite desplegar reranking en servidores sin GPU, con un throughput de 0,25-0,31 queries/s por proceso, adecuado para volúmenes moderados.
- Reranking de alta throughput en GPU: la variante `fp8` alcanza 39,7 queries/s en una RTX 4070 Ti con TensorRT, útil para servicios de búsqueda con muchas consultas concurrentes.
- Ejecución en el navegador: con `onnxruntime-web` 1.30 y WebGPU, la variante `yd-q4sf16` (43 MB) permite reordenar resultados localmente en aplicaciones web sin enviar datos al servidor.
- Despliegue en dispositivos edge o NPU: las variantes `int16` e `int8` están pensadas para NPU, WebNN y WASM, lo que facilita integrar el reranker en aplicaciones de escritorio o móviles.
- Filtrado y priorización de resultados en motores de búsqueda internos: el modelo puntúa pares consulta-documento para ordenar tickets, artículos de knowledge base o documentación técnica en inglés.
- Evaluación de relevancia en pipelines de anotación: la salida numérica del cross-encoder puede usarse como señal para pre-anotar o validar pares consulta-documento en conjuntos de datos en inglés.

## Benchmarks y rendimiento

Los datos de calidad y rendimiento publicados en la model card se midieron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La calidad se expresa como ndcg10 (%) en el conjunto `squad-en` de reranking, y la fidelidad como similitud coseno frente al grafo fp32.

| Precision | Tamano | Ejecuta en | Calidad (ndcg10, %) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 137 MB | GPU, CPU, WebGPU, WASM | 96,80 | 24,2 queries/s (GPU) | 349 MB |
| fp8 | 69 MB | TensorRT, CUDA | 96,89 | 39,7 queries/s | 256 MB |
| int16 | 147 MB | NPU, CPU, WebNN, WASM | 96,33 | no disponible | no disponible |
| int8 | 147 MB | NPU, TensorRT, CPU, WebNN, WASM | 96,47 | 0,25 queries/s (CPU) | 170 MB |
| yd-q4sf16 | 43 MB | GPU, CPU, WebGPU, WASM | 96,94 | 24,6 queries/s (GPU) | 249 MB |
| q4f16 | 76 MB | GPU, CPU, WebGPU, WASM | 96,94 | 18,9 queries/s (GPU) | 279 MB |
| q4 | 126 MB | CPU, WASM | 96,90 | 0,31 queries/s | 139 MB |
| mxfp4 | 75 MB | TensorRT, CPU | 96,74 | no disponible | no disponible |

Notas de la model card: la velocidad y memoria de `fp8` son su ganancia sobre `fp16` en TensorRT aplicada a la fila de `fp16`; `mxfp4` se midió decodificando sus pesos a float16 porque ONNX Runtime 1.29 no tiene kernel de cómputo FP4 en la máquina de prueba, por lo que no se reportan velocidad ni memoria. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada: entre 43 MB y 147 MB de pesos según la precisión; el proceso completo ocupa entre 139 MB y 349 MB en carga ligera según la tabla de la model card.
- GPU recomendadas: cualquier GPU con CUDA para `fp16`, `fp8`, `yd-q4sf16` y `q4f16`; TensorRT para `fp8` y `mxfp4`; GPUs con cómputo FP4 para aprovechar `mxfp4`.
- Cabe en GPU de consumo: sí, con holgura; se midió en una RTX 4070 Ti (12 GB), y por el tamaño de pesos cabría en GPUs con mucha menos VRAM.
- CPU: las variantes `int8`, `q4`, `int16` y `mxfp4` están orientadas a CPU; con `int8` se midieron 0,25 queries/s y con `q4` 0,31 queries/s en un i7-8700K.
- Navegador: WebGPU y WASM requieren `onnxruntime-web` 1.30 o posterior; la importación `onnxruntime-web/webgpu` es necesaria para el proveedor WebGPU actual (la importación simple usa el proveedor antiguo, donde `yd-q4sf16` no carga y algunos grafos `fp16` dan salidas incorrectas).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), Text Embeddings Inference, TensorRT, WebNN y WASM.
- Latencia y throughput: 24,2 queries/s (fp16, GPU), 39,7 queries/s (fp8, TensorRT), 24,6 queries/s (yd-q4sf16, GPU), 18,9 queries/s (q4f16, GPU), 0,25 queries/s (int8, CPU) y 0,31 queries/s (q4, CPU).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparativa se limita a características estructurales.

| Modelo | Parametros | Contexto | Calidad (ndcg10, squad-en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ettin-reranker-68m-v1-ONNX (este) | 68M | no disponible | 96,33-96,94 % (según precisión) | apache-2.0 | Hugging Face, ONNX |
| cross-encoder/ettin-reranker-68m-v1 (base) | 68M | no disponible | no disponible | apache-2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: el modelo está entrenado y etiquetado únicamente para inglés (`en`); su rendimiento en castellano u otros idiomas no está garantizado.
- Tarea restringida: es un cross-encoder de ranking; no genera texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la puntuación de relevancia puede ser poco fiable fuera de la distribución de entrenamiento.
- Longitud de contexto: no disponible en la información proporcionada; conviene verificar la model card del modelo base antes de usarlo con documentos largos.
- Licencia: apache-2.0, permisiva para uso comercial, heredada del modelo base.
- Precisión y backends: `mxfp4` requiere GPUs con cómputo FP4 para obtener ventajas reales; en ONNX Runtime 1.29 no hay kernel FP4 y solo se midió su calidad decodificando a float16.
- Navegador: con la importación simple de `onnxruntime-web` (proveedor WebGPU antiguo) la variante `yd-q4sf16` no carga y algunos grafos `fp16` producen salidas incorrectas; es necesario usar `onnxruntime-web/webgpu` 1.30 o posterior.
- Memoria: las cifras de memoria corresponden a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.
- El grafo fp32 de referencia no se publica, por lo que no es posible reproducir la comparación de fidelidad directamente desde el repositorio.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/ettin-reranker-68m-v1-ONNX
- Modelo base: https://huggingface.co/cross-encoder/ettin-reranker-68m-v1
- ONNX Runtime Web (documentación de WebGPU): no disponible en la información proporcionada
- Paper de ModernBERT: no disponible en la información proporcionada
- Demos o blogs adicionales: no disponible en la información proporcionada

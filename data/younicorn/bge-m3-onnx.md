# Younicorn/bge-m3-ONNX

## Resumen

Younicorn/bge-m3-ONNX es una conversión a ONNX del modelo de embeddings BAAI/bge-m3, publicada por el usuario Younicorn. El modelo original, desarrollado por el Beijing Academy of Artificial Intelligence (BAAI), es un modelo de recuperación de información multilingüe basado en la arquitectura XLM-RoBERTa que genera representaciones densas, dispersas y multi-vectoriales para tareas de búsqueda y similitud semántica.

Esta versión ONNX empaqueta el modelo en un único repositorio con múltiples precisiones (fp16, fp8, int16, q8, yd-q4sf16 y mxfp4), lo que permite ejecutarlo en cualquier entorno compatible con ONNX Runtime (Python, C++, C#, navegador mediante WebGPU o WASM). El repositorio ocupa 8,4 GB en total y ofrece grafos con pesos externos (`*.onnx_data`) listos para carga directa.

Su relevancia radica en que facilita el despliegue de bge-m3 en entornos donde no hay GPU o donde se requiere ejecución en navegador, manteniendo una fidelidad muy alta respecto al grafo float32 de referencia (cosine similarity prácticamente idéntica en las métricas de retrieval reportadas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder) |
| Parametros totales | no disponible (modelo base BAAI/bge-m3, ~568 M según el modelo original) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q8 (int8 dinámico), yd-q4sf16 (4,5 bits promedio, cómputo fp16), mxfp4 (4-bit float, bloques de 32) |
| Idiomas soportados | no disponible en la información proporcionada (el modelo base bge-m3 es multilingüe) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es BAAI/bge-m3, un encoder basado en XLM-RoBERTa entrenado para generar embeddings útiles en recuperación de información. La conversión a ONNX mantiene la arquitectura del transformer original y ofrece seis precisiones distintas, cada una orientada a un entorno de ejecución concreto:

- `fp16`: pesos y cómputo en float16, compatible con GPU, CPU, WebGPU y WASM.
- `fp8`: pesos y activaciones FP8 E4M3 (W8A8), pensado para TensorRT y CUDA.
- `int16`: activaciones int16 con pesos int8 (A16W8), orientado a NPU, CPU, WebNN y WASM.
- `q8`: cuantización dinámica int8 en pesos y activaciones, para CPU y WASM.
- `yd-q4sf16`: esquema propietario "Youni Dynamic" de 4,5 bits de media con cómputo en float16, compatible con GPU, CPU, WebGPU y WASM.
- `mxfp4`: pesos MXFP4 (4-bit float en bloques de 32 con escala compartida, OCP Microscaling), destinado a GPUs que computan FP4.

Los grafos float32 de referencia no se publican; las variantes que perdían calidad o no aportaban ganancia fueron eliminadas. No se detallan en la información disponible los datos de entrenamiento del modelo original ni si hubo etapas de ajuste fino adicionales en esta conversión.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación de información (pipeline `sentence-similarity`).
- Extracción de características (`feature-extraction`) mediante el encoder XLM-RoBERTa.
- Recuperación multilingüe y bilingüe (el modelo base bge-m3 está diseñado para múltiples idiomas; los benchmarks reportados incluyen retrieval bitext fr-en y squad-en).
- Ejecución en múltiples backends: ONNX Runtime en Python, C++, C#, y en navegador mediante `onnxruntime-web` (WebGPU y WASM).
- Compatibilidad con Text Embeddings Inference (etiqueta `text-embeddings-inference`) y endpoints compatibles.
- No se reportan capacidades de generación de texto, tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Búsqueda semántica en aplicaciones web sin backend GPU: el grafo `q8` (569 MB, 326 MB de memoria) puede ejecutarse en WASM dentro del navegador, permitiendo búsqueda local sobre documentos del usuario sin enviar datos a un servidor.
- Recuperación aumentada (RAG) en producción con GPU: el grafo `fp16` alcanza 1698,6 queries/s en una RTX 4070 Ti con 1295 MB de memoria, adecuado para indexar y consultar grandes corpus documentales.
- Búsqueda bilingüe o multilingüe: los benchmarks de retrieval bitext fr-en reportan ndcg10 del 100 % en todas las precisiones, lo que lo hace apto para sistemas de búsqueda cross-lingual.
- Despliegue en dispositivos edge con NPU: la variante `int16` está pensada para NPU, CPU, WebNN y WASM, útil en entornos sin GPU dedicada.
- Servicio de embeddings de alto rendimiento con TensorRT: la variante `fp8` ofrece 2186,0 queries/s (ganancia sobre fp16 en TensorRT), adecuada para pipelines de búsqueda a gran escala.
- Indexación de corpus en CPU: la variante `q8` con 23,9 queries/s en CPU (i7-8700K) permite generar embeddings en servidores sin acelerador.
- Sistemas de recomendación basados en similitud textual: el modelo puede calcular embeddings de ítems y usuarios para recuperación por similitud coseno.

## Benchmarks y rendimiento

| Precisión | Tamaño | Calidad (bitext-fr-en ndcg10) | Calidad (squad-en ndcg10) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 1.136 MB | 100,00 % | 86,82 % | 1698,6 q/s (GPU) | 1.295 MB |
| fp8 | 645 MB | 100,00 % | 85,80 % | 2186,0 q/s | 1.104 MB |
| int16 | 1.589 MB | 100,00 % | 86,86 % | no disponible | no disponible |
| q8 | 569 MB | 100,00 % | 86,47 % | 23,9 q/s (CPU) | 326 MB |
| yd-q4sf16 | 591 MB | 100,00 % | 86,60 % | 1655,8 q/s (GPU) | 785 MB |
| mxfp4 | 801 MB | 100,00 % | 86,56 % | no disponible | no disponible |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad se mide como similitud coseno de las salidas respecto al grafo float32 en entradas reales. Los valores de velocidad y memoria de `fp8` corresponden a la ganancia sobre `fp16` en TensorRT aplicada a la fila de `fp16`. La calidad de `mxfp4` se midió decodificando los pesos a float16 (ONNX Runtime 1.29 no tiene kernel para FP4 en la máquina de pruebas).

## Requisitos de hardware

- VRAM estimada: entre 326 MB (`q8`) y 1.295 MB (`fp16`) en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementa el consumo.
- GPU recomendadas: RTX 4070 Ti (12 GB) fue la GPU de pruebas; cualquier GPU con CUDA es compatible con `fp16`, `fp8` y `yd-q4sf16`. Las variantes `fp8` y `mxfp4` requieren TensorRT o GPUs con soporte FP4/FP8.
- Cabe en GPU consumer: sí, todas las variantes caben en GPUs de 12 GB o menos; `q8` y `yd-q4sf16` incluso en GPUs de gama baja.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), `onnxruntime-web` 1.30 o posterior para WebGPU/WASM, Text Embeddings Inference, TensorRT.
- Latencia y throughput estimados: 1698,6 queries/s en GPU con `fp16`, 2186,0 queries/s con `fp8`, 23,9 queries/s en CPU (i7-8700K) con `q8`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Younicorn/bge-m3-ONNX | ~568 M (base) | no disponible | MIT | ONNX (6 precisiones) | Conversión ONNX de bge-m3 para múltiples backends |
| BAAI/bge-m3 | ~568 M | 8.192 tokens (según el modelo original) | MIT | safetensors/PyTorch | Modelo original, requiere PyTorch |
| BAAI/bge-large-en-v1.5 | ~335 M | 512 tokens | MIT | safetensors | Solo inglés, sin versión ONNX oficial |
| intfloat/multilingual-e5-large | ~560 M | 512 tokens | MIT | safetensors | Multilingüe, sin conversión ONNX en este repo |

La ventaja diferencial de esta versión es la disponibilidad de múltiples precisiones ONNX en un único repositorio, algo que los modelos comparables no ofrecen directamente.

## Limitaciones y advertencias

- No se han publicado detalles sobre sesgos del modelo en la información disponible; al ser una conversión de bge-m3, hereda los sesgos del modelo original.
- Riesgo de alucinación no aplica directamente (es un modelo de embeddings, no generativo), pero los embeddings pueden producir recuperaciones erróneas en dominios muy especializados.
- La información sobre idiomas soportados no está disponible en esta ficha; el modelo base bge-m3 es multilingüe, pero no se detalla la cobertura exacta.
- La variante `mxfp4` no tiene kernel de cómputo FP4 en ONNX Runtime 1.29; su velocidad y memoria no se han medido en condiciones reales.
- En navegador, la variante `yd-q4sf16` no carga con el proveedor WebGPU antiguo de `onnxruntime-web`; se requiere `onnxruntime-web/webgpu` 1.30 o posterior.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir exactamente la fidelidad reportada sin acceso al modelo original.
- La licencia MIT permite uso comercial, pero se recomienda verificar los términos del modelo base BAAI/bge-m3.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/bge-m3-ONNX
- Modelo base: https://huggingface.co/BAAI/bge-m3

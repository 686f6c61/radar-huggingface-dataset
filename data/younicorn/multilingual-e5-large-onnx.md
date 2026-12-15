# Younicorn/multilingual-e5-large-ONNX

## Resumen

Younicorn/multilingual-e5-large-ONNX es un repositorio de grafos ONNX del modelo de embeddings intfloat/multilingual-e5-large, una familia de modelos de recuperación de información basada en la arquitectura XLM-RoBERTa. El autor, Younicorn, publica un paquete que contiene el modelo en múltiples precisiones cuantizadas (fp16, fp8, int16, mxfp4, q4f16, q8 y yd-q4sf16) con pesos externos en archivos `.onnx_data`, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente.

El modelo resuelve el problema de generar embeddings de texto multilingües para tareas de recuperación y búsqueda semántica, pero empaquetado en formatos optimizados para inferencia en producción. La relevancia de esta versión radica en la variedad de precisiones cuantizadas con métricas de fidelidad medidas frente al grafo float32 de referencia, lo que permite elegir el equilibrio entre calidad, tamaño y velocidad según el hardware disponible.

El tamaño total del repositorio es de 5,9 GB, y el modelo base es intfloat/multilingual-e5-large, del que hereda la licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder, modelo de embeddings) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16, fp8 (W8A8), int16 (A16W8), mxfp4, q4f16, q8 (int8 dinámico), yd-q4sf16 (Youni Dynamic, 4,5 bits de media) |
| Idiomas soportados | multilingüe (idiomas concretos no disponibles) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base, intfloat/multilingual-e5-large, es un encoder basado en XLM-RoBERTa orientado a la generación de embeddings de texto multilingües para tareas de recuperación (retrieval). Esta versión ONNX no modifica la arquitectura: reproduce el grafo del modelo base en distintas precisiones numéricas, con los pesos externos almacenados junto a cada archivo `.onnx`.

No se dispone de información sobre los datos de entrenamiento, el número de tokens utilizados, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable de esta versión es la cuantización Youni Dynamic (`yd-q4sf16`), con 4,5 bits de media y cómputo en float16, además de la publicación de métricas de fidelidad (similitud coseno frente al grafo float32) para cada precisión.

## Capacidades

- Generación de embeddings de texto multilingües para búsqueda semántica y recuperación de información.
- Recuperación bilingüe y multilingüe (medida en el benchmark bitext-fr-en).
- Recuperación sobre dominios en inglés (medida en el benchmark squad-en).
- Ejecución en múltiples backends de ONNX Runtime: GPU con CUDA, CPU, TensorRT, NPU, WebGPU, WASM y WebNN, según la precisión.
- Integración directa en programas en Python, C++, C# y transformers.js.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio (el modelo es un encoder de embeddings, no un modelo generativo).

## Casos de uso

- Búsqueda semántica multilingüe: el modelo genera embeddings para indexar y consultar documentos en varios idiomas, permitiendo recuperar resultados relevantes independientemente del idioma de la consulta.
- Sistemas RAG (retrieval-augmented generation): integrado como componente de recuperación en un pipeline RAG, genera embeddings de fragmentos de documentos y de las preguntas del usuario para seleccionar el contexto más relevante antes de pasarlo a un modelo generativo.
- Recuperación bilingüe: el benchmark bitext-fr-en con ndcg10 superior al 99 % en todas las precisiones lo hace adecuado para sistemas de búsqueda que cruzan francés e inglés.
- Despliegue en navegador: las precisiones q4f16, q8, fp16 y yd-q4sf16 se ejecutan en WASM y WebGPU, lo que permite búsqueda semántica en el cliente sin servidor.
- Inferencia en CPU de bajo consumo: la precisión q8 ocupa 329 MB de memoria y 561 MB de tamaño, adecuada para entornos con recursos limitados donde no hay GPU.
- Servicio de alto rendimiento en GPU: fp8 en TensorRT alcanza 1565 queries/s y fp16 en CUDA 1245,7 queries/s, apropiado para servicios de búsqueda con alta concurrencia.
- Procesamiento en NPU: la precisión int16 está orientada a NPU, WebNN, CPU y WASM, útil en dispositivos con aceleradores de IA integrados.

## Benchmarks y rendimiento

| Precisión | Tamaño | Calidad retrieval bitext-fr-en (ndcg10) | Calidad retrieval squad-en (ndcg10) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 1.118 MB | 99,88 % | 91,91 % | 1245,7 queries/s (GPU) | 1.275 MB |
| fp8 | 561 MB | 99,83 % | 91,50 % | 1565,0 queries/s | 993 MB |
| int16 | 1.332 MB | 99,83 % | 91,74 % | no disponible | no disponible |
| mxfp4 | 675 MB | 99,63 % | 90,91 % | no disponible | no disponible |
| q4f16 | 684 MB | 99,54 % | 91,23 % | 1228,5 queries/s (GPU) | 873 MB |
| q8 | 561 MB | 99,66 % | 91,01 % | 17,5 queries/s | 329 MB |
| yd-q4sf16 | 351 MB | 99,71 % | 91,44 % | 1354,9 queries/s (GPU) | 555 MB |

Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La calidad es la similitud coseno de las salidas frente al grafo float32 (1 = idéntico). La velocidad y memoria de fp8 corresponden a su ganancia sobre fp16 en TensorRT aplicada a la fila de fp16.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 329 MB (q8, memoria de proceso) y 1.275 MB (fp16), según la precisión.
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) como referencia de medición; cualquier GPU con CUDA para fp16, fp8, q4f16 y yd-q4sf16; TensorRT para fp8 y mxfp4.
- Cabe en GPU de consumo: sí, todas las precisiones caben holgadamente en GPUs de consumo con 4 GB o más de VRAM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), TensorRT, WebGPU, WASM, WebNN, transformers.js.
- Latencia y throughput estimados: 1245,7 queries/s en fp16 (GPU), 1565,0 queries/s en fp8 (TensorRT), 1228,5 queries/s en q4f16 (GPU), 1354,9 queries/s en yd-q4sf16 (GPU) y 17,5 queries/s en q8 (CPU).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/multilingual-e5-large-ONNX | no disponible | no disponible | MIT | ONNX (7 precisiones) | Hugging Face, 51 descargas |
| intfloat/multilingual-e5-large | no disponible | no disponible | MIT | safetensors | Hugging Face (modelo base) |
| Otras alternativas de embeddings multilingües | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento frente a otros modelos de embeddings multilingües en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un encoder de embeddings, no un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir las mediciones de fidelidad directamente desde el repositorio.
- Las métricas de calidad y velocidad solo cubren dos benchmarks de recuperación (bitext-fr-en y squad-en); no hay datos de otros idiomas ni dominios.
- La memoria indicada corresponde a una carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.
- No se especifican los idiomas concretos soportados ni la longitud de contexto.
- La precisión q8 en CPU ofrece un throughput bajo (17,5 queries/s) frente a las variantes en GPU.
- El repositorio tiene 51 descargas y 0 likes, lo que indica un uso muy limitado y poca validación comunitaria.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base intfloat/multilingual-e5-large.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/multilingual-e5-large-ONNX
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large

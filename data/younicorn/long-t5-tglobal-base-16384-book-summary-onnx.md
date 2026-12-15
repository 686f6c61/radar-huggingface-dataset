# Younicorn/long-t5-tglobal-base-16384-book-summary-ONNX

## Resumen

`Younicorn/long-t5-tglobal-base-16384-book-summary-ONNX` es una exportación a formato ONNX del modelo `pszemraj/long-t5-tglobal-base-16384-book-summary`, un LongT5-base ajustado para resumen de documentos largos (hasta 16 384 tokens de contexto). El modelo original lo desarrolla el usuario pszemraj de Hugging Face sobre la arquitectura LongT5 de Google, y esta variante la publica el usuario Younicorn con grafos ONNX en varias precisiones para su uso en ONNX Runtime.

El problema que resuelve es el resumen de textos muy largos (libros, informes, artículos extensos) en una sola pasada, algo que los modelos T5 estándar no pueden abordar por su ventana de contexto limitada. La relevancia de esta versión concreta reside en la disponibilidad de grafos ONNX cuantizados (fp16, fp8 e int16) que reducen el peso a 356-699 MB y permiten ejecución en GPU de consumo, CPU, WebGPU, WASM y NPU.

Es un modelo de tipo encoder-decoder de aproximadamente 250 millones de parámetros (LongT5-base), con contexto de 16 384 tokens y licencia dual Apache 2.0 y BSD 3-Clause. No es un modelo de chat ni de propósito general: está especializado en resumen abstractivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LongT5 (encoder-decoder transformer con atención global local, TGlobal) |
| Parametros totales | ~250 M (base de LongT5; no confirmado en la información proporcionada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16 384 tokens |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8) |
| Idiomas soportados | no disponibles (el modelo base se entrenó principalmente en inglés) |
| Licencia | apache-2.0-and-bsd-3-clause |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es un LongT5-base, variante de T5 que sustituye la atención estándar por atención global local (TGlobal) para escalar la longitud de contexto hasta 16 384 tokens sin el coste cuadrático de la atención completa. El checkpoint original (`pszemraj/long-t5-tglobal-base-16384-book-summary`) fue ajustado sobre el modelo LongT5-base de Google para la tarea de resumen de libros y documentos largos, presumiblemente sobre datasets tipo BookSum y CNN/DailyMail.

Esta variante concreta no introduce entrenamiento nuevo: es una conversión y cuantización del checkpoint original a grafos ONNX. El autor indica que las precisiones que perdían calidad o no aportaban ganancia fueron eliminadas, y que los grafos float32 de referencia no se publican. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en el modelo original.

## Capacidades

- Resumen abstractivo de documentos largos (hasta 16 384 tokens) en una sola pasada.
- Generación de texto condicionada a entrada larga (encoder-decoder).
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM y NPU.
- Cuantización integrada con tres precisiones (fp16, fp8, int16) para distintos compromisos de tamaño y calidad.
- No soporta tool calling ni function calling (no es un modelo instructivo de chat).
- No dispone de modo de razonamiento ni etiquetas think.
- No tiene capacidades multimodales (visión, audio) ni de agentes.
- Capacidad multilingüe no confirmada; el modelo base está orientado a inglés.

## Casos de uso

- Resumen de libros completos: el modelo puede procesar hasta 16 384 tokens de una obra y generar un resumen abstractivo en una sola inferencia, algo inviable con T5 estándar (512-1024 tokens).
- Resumen de informes técnicos y legales extensos: útil para condensar documentación corporativa o contratos largos antes de revisión humana, aprovechando la ventana de contexto extendida.
- Generación de resúmenes en pipelines de procesamiento por lotes: los grafos ONNX permiten integrar el modelo en servicios C++, C# o Python con ONNX Runtime sin dependencias de PyTorch.
- Ejecución en navegador o edge: la precisión fp16 (699 MB) y fp8 (356 MB) permiten desplegar resumen de documentos en WebGPU/WASM o en dispositivos con NPU, sin GPU de datacenter.
- Resumen de artículos científicos o noticias largas: el modelo está ajustado sobre datos tipo CNN/DailyMail (RougeL 19,02 % en fp16), adecuado para condensar piezas periodísticas o papers.
- Prototipado de aplicaciones de resumen con bajo presupuesto de memoria: con 1,25-1,44 GB de memoria en carga ligera, cabe en GPUs de consumo como la RTX 4070 Ti empleada en las mediciones del autor.
- Preprocesado para sistemas RAG: resumir documentos largos antes de indexarlos o pasarlos a un LLM de contexto limitado.

## Benchmarks y rendimiento

El autor proporciona una tabla de prestaciones por precisión medida en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 699 MB | GPU, CPU, WebGPU, WASM | summary cnn-dailymail: rougeL 19,02 % | 0,29 articles/s (GPU) | 1 437 MB |
| fp8 | 356 MB | TensorRT, CUDA | fidelidad a float32: 0,999 | 0,28 articles/s | 1 254 MB |
| int16 | 649 MB | NPU, CPU, WebNN, WASM | fidelidad a float32: 0,998 | no medido | no medido |

Notas del autor: la fidelidad es la similitud coseno de las salidas frente al grafo float32 en entradas reales (1 = idéntico); la memoria es la del proceso en carga ligera; la velocidad y memoria de fp8 son su ganancia sobre fp16 en TensorRT aplicada a la fila fp16. No hay `encoder_model` en fp8 (usar el de fp16). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~1,25 GB en fp8 y ~1,44 GB en fp16 en carga ligera (medido por el autor en RTX 4070 Ti).
- GPU recomendadas: NVIDIA RTX 4070 Ti (usada en las mediciones), cualquier GPU con CUDA para fp16/fp8; fp8 requiere TensorRT o CUDA con soporte FP8.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos ~2 GB de VRAM; también en CPU, WebGPU, WASM y NPU según la precisión.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT (para fp8), WebGPU, WASM, WebNN.
- Latencia y throughput: ~0,29 articles/s en GPU (fp16) y ~0,28 articles/s (fp8 en TensorRT) según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/long-t5-tglobal-base-16384-book-summary-ONNX | ~250 M (base) | 16 384 | Resumen | apache-2.0 + bsd-3-clause | ONNX en HF |
| pszemraj/long-t5-tglobal-base-16384-book-summary | ~250 M (base) | 16 384 | Resumen | apache-2.0 + bsd-3-clause | PyTorch en HF |
| LongT5-base (google/long-t5-tglobal-base) | ~250 M | 16 384 | Base (no ajustado) | Apache 2.0 | PyTorch en HF |
| T5-base | ~220 M | 512-1024 | Base | Apache 2.0 | PyTorch en HF |

La ventaja de esta variante frente al checkpoint original es la disponibilidad de grafos ONNX cuantizados y multiplataforma; frente a LongT5-base y T5-base, está ajustada específicamente para resumen de documentos largos.

## Limitaciones y advertencias

- Es un modelo especializado en resumen: no es un modelo de chat, instrucciones generales ni tool calling.
- Riesgo de alucinación inherente a los modelos de resumen abstractivo: puede introducir información no presente en el texto fuente.
- Idiomas no confirmados; el modelo base está orientado a inglés, por lo que el rendimiento en castellano no está garantizado.
- El grafo float32 de referencia no se publica; no se puede reproducir la fidelidad exacta frente a la versión original.
- En fp8 no hay `encoder_model`: hay que combinar con el de fp16.
- La licencia es dual (apache-2.0 y bsd-3-clause) heredada del modelo base; conviene revisar los términos antes de uso comercial.
- Modelo con muy pocas descargas (29) y 0 likes: poca validación comunitaria.
- El repositorio ocupa 2,8 GB por contener varias precisiones; cargar solo la precisión necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/long-t5-tglobal-base-16384-book-summary-ONNX
- Modelo base: https://huggingface.co/pszemraj/long-t5-tglobal-base-16384-book-summary
- Licencia del modelo base: https://huggingface.co/pszemraj/long-t5-tglobal-base-16384-book-summary

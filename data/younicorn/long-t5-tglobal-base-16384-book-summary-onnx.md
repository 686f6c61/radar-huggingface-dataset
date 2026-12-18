# Younicorn/long-t5-tglobal-base-16384-book-summary-ONNX

## Resumen

`Younicorn/long-t5-tglobal-base-16384-book-summary-ONNX` es la exportación a formato ONNX del modelo `pszemraj/long-t5-tglobal-base-16384-book-summary`, un LongT5-base ajustado para resumen de documentos largos (hasta 16 384 tokens de contexto) sobre el corpus BookSum. Lo publica el usuario Younicorn y su aportación principal no es el modelo en sí, sino empaquetar en un único repositorio varias precisiones cuantizadas (fp16, fp8 e int16) listas para ejecutarse con ONNX Runtime en Python, C++, C#, WebGPU o WASM.

El modelo subyacente es un encoder-decoder tipo T5 con atención global local (LongT5), de tamaño base (unos 247 millones de parámetros según la configuración estándar de T5-base/LongT5-base, dato no confirmado en la información proporcionada). Su propósito es resumir libros, artículos y documentos extensos sin truncar el contexto, una tarea donde los modelos T5 convencionales fallan por su ventana de 512 tokens.

Es relevante porque demuestra un patrón de despliegue práctico: un mismo checkpoint en múltiples precisiones con métricas de fidelidad y velocidad medidas sobre hardware consumer (RTX 4070 Ti de 12 GB e Intel i7-8700K), lo que facilita elegir el compromiso calidad/tamaño/latencia según el entorno de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LongT5 (encoder-decoder transformer con atención global local), variante base |
| Parametros totales | no disponible (no confirmado en la información proporcionada; LongT5-base estándar ronda 247 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 16 384 tokens |
| Tipos de cuantizacion | fp16 (float16 pesos y cómputo), fp8 (FP8 E4M3, W8A8), int16 (activaciones int16, pesos int8, A16W8) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0-and-bsd-3-clause (heredada del modelo base) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); grafos `onnx/{component}_{precision}.onnx` |

Tamaños por precisión según la model card: fp16 699 MB, fp8 356 MB, int16 649 MB. Tamaño total del repositorio: 2,8 GB.

## Arquitectura y entrenamiento

El modelo base es un LongT5-base, una variante de T5 que sustituye la atención estándar por atención global local (TGlobal), lo que permite escalar la longitud de contexto hasta 16 384 tokens con un coste computacional menor que la atención densa cuadrática. El ajuste fino se realizó sobre BookSum, un corpus de resúmenes de libros y capítulos largos, orientado a resumen de documentos extensos (long-form summarization).

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO. La contribución técnica de esta ficha concreta es la exportación a ONNX con tres precisiones y la medición de fidelidad frente al grafo float32 de referencia (cosine similarity 0.999 para fp8 y 0.998 para int16). El grafo float32 de referencia no se publica.

## Capacidades

- Generación de resúmenes de documentos largos (hasta 16 384 tokens de entrada), orientado a libros, capítulos e informes extensos.
- Generación de texto text2text (pipeline `summarization`).
- Ejecución multiplataforma vía ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y WASM (con onnxruntime-web 1.30 o superior).
- Soporte de cuantización mixta: fp16 para GPU/CPU/WASM, fp8 para TensorRT/CUDA, int16 para NPU/CPU/WebNN/WASM.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Resumen de libros y capítulos completos: el modelo procesa hasta 16 384 tokens de una sola pasada, lo que permite resumir obras extensas sin dividirlas en fragmentos y sin perder coherencia global del documento.
- Resumen de informes técnicos o legales largos: útil en pipelines de análisis documental donde el texto supera ampliamente la ventana de un T5 estándar (512 tokens).
- Despliegue en navegador: la precisión int16 y el soporte WASM/WebGPU permiten resumir documentos localmente en el cliente sin enviar datos a un servidor, útil para aplicaciones de privacidad.
- Inferencia en CPU o NPU: las precisiones int16 y fp16 están pensadas para ejecutarse en CPU (i7-8700K) y NPU/WebNN, lo que facilita despliegues sin GPU dedicada.
- Servicio de resumen en producción con TensorRT: la precisión fp8 (356 MB, 0.28 artículos/s en RTX 4070 Ti) reduce huella de memoria (1 254 MB) para servir resúmenes con latencia controlada.
- Integración en aplicaciones Rust o C#: al ser grafos ONNX con pesos externos, cualquier programa ONNX Runtime puede cargarlos directamente, lo que encaja en backends no-Python.
- Preprocesado de corpus para RAG: resumir documentos largos antes de indexarlos reduce el tamaño de los embeddings y mejora la recuperación en sistemas de búsqueda aumentada.

## Benchmarks y rendimiento

Datos de la model card medidos en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29:

| Precisión | Tamaño | Ejecuta en | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 699 MB | GPU, CPU, WASM | summary cnn-dailymail: rougeL 19,02 % | 0,29 artículos/s (GPU) | 1 437 MB |
| fp8 | 356 MB | TensorRT, CUDA | fidelidad a float32: 0,999 | 0,28 artículos/s | 1 254 MB |
| int16 | 649 MB | NPU, CPU, WebNN, WASM | fidelidad a float32: 0,998 | no disponible | no disponible |

Notas: la velocidad y memoria de fp8 son su ganancia sobre fp16 en TensorRT aplicada a la fila fp16. No hay encoder_model en fp8; debe usarse el de fp16. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,4 GB en fp16 y 1,25 GB en fp8 según las mediciones de la model card (carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más).
- GPU recomendadas: RTX 4070 Ti (12 GB) es el hardware de referencia medido; cualquier GPU con soporte CUDA y al menos 2 GB de VRAM libre debería bastar para fp16/fp8. Para fp8 se requiere TensorRT o CUDA con soporte FP8.
- Cabe en GPU consumer: sí, en cualquier GPU moderna con 2-4 GB de VRAM libre (por ejemplo, RTX 3060 en adelante).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Rust vía bindings), TensorRT (fp8), onnxruntime-web 1.30+ para navegador (WebGPU y WASM), WebNN para NPU.
- Latencia y throughput estimados: 0,29 artículos/s en fp16 sobre GPU (RTX 4070 Ti) y 0,28 artículos/s en fp8; no se reportan mediciones en CPU ni en int16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/long-t5-tglobal-base-16384-book-summary-ONNX | base LongT5 (no confirmado) | 16 384 | ONNX (fp16/fp8/int16) | apache-2.0 + bsd-3-clause | Hugging Face, 93 descargas |
| pszemraj/long-t5-tglobal-base-16384-book-summary | base LongT5 (no confirmado) | 16 384 | PyTorch/safetensors (no confirmado) | apache-2.0 + bsd-3-clause | Hugging Face (modelo base) |
| LongT5-base original (google/long-t5-tglobal-base) | ~247 M (no confirmado en la información) | 16 384 | PyTorch | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de datos de rendimiento comparativos con otros modelos de resumen de documentos largos (por ejemplo, LED, BigBird-Pegasus o modelos generativos de mayor tamaño), por lo que la comparativa se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al derivar de un corpus de libros (BookSum), puede reflejar sesgos literarios y de dominio.
- Riesgo de alucinación: inherente a los modelos encoder-decoder de resumen; no se reportan evaluaciones de fidelidad factual (faithfulness) en la información disponible.
- Limitaciones de contexto o idioma: la ventana es de 16 384 tokens, pero no se especifican idiomas soportados; el ajuste sobre BookSum (mayoritariamente inglés) sugiere un rendimiento inferior en otros idiomas.
- Restricciones de licencia: licencia compuesta apache-2.0-and-bsd-3-clause heredada del modelo base; conviene revisar los términos exactos del repositorio original antes de uso comercial.
- Caveats para producción: no existe grafo encoder_model en fp8 (usar el de fp16); el grafo float32 de referencia no se publica, por lo que la reproducibilidad de la fidelidad depende de las mediciones del autor; las cifras de memoria son en carga ligera y pueden crecer con lotes mayores o el pool de memoria por defecto de ONNX Runtime; no hay mediciones de velocidad ni memoria para int16.
- El repositorio tiene muy pocas descargas (93) y ningún like, lo que indica un nivel de validación comunitario bajo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/long-t5-tglobal-base-16384-book-summary-ONNX
- Modelo base: https://huggingface.co/pszemraj/long-t5-tglobal-base-16384-book-summary
- Enlace de licencia (según la model card): https://huggingface.co/pszemraj/long-t5-tglobal-base-16384-book-summary
- Resultado de búsqueda web (no relevante para el modelo): https://www.linkedin.com/posts/presley-sargent-b37282192_today-marks-7-years-with-carters-ive-held-activity-7198838469366886400-G8lI

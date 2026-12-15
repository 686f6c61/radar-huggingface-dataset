# Younicorn/opus-mt-en-fr-ONNX

## Resumen

`Younicorn/opus-mt-en-fr-ONNX` es una conversión a ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-en-fr`, de la familia OPUS-MT basada en la arquitectura Marian (transformer encoder-decoder). El autor, Younicorn, publica en un único repositorio los grafos ONNX en varias precisiones (fp16, fp8, int16, int8, mxfp4 y q8), con pesos externos en ficheros `*.onnx_data`, de modo que cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente.

El modelo resuelve la traducción de inglés a francés y su relevancia radica en la disponibilidad de versiones cuantizadas de bajo peso (desde 107 MB en q8 hasta 438 MB en int16) que permiten desplegar traducción neuronal en CPU, WebGPU, WASM o aceleradores NPU y TensorRT, sin depender de frameworks de deep learning completos. El repositorio ocupa 2,6 GB e incluye todas las precisiones publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8 estatico), mxfp4 (bloques de 32), q8 (int8 dinamico) |
| Idiomas soportados | ingles y frances (tarea en-fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-en-fr` pertenece a la familia OPUS-MT de Helsinki-NLP, construida sobre la arquitectura Marian: un transformer encoder-decoder entrenado para traducción automática neuronal. Esta versión concreta no aporta entrenamiento nuevo: es una exportación a ONNX del modelo original y su posterior cuantización en seis precisiones distintas, con el grafo float32 como referencia (no publicado).

El autor indica que se eliminaron las variantes que perdían calidad o no aportaban ganancia. Las precisiones publicadas y sus tamanos por programa cargado son: fp16 (212 MB), fp8 (163 MB), int16 (438 MB), int8 (437 MB), mxfp4 (148 MB) y q8 (107 MB). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que la model card no los incluye.

## Capacidades

- Traducción automática de inglés a francés, tarea única del modelo.
- Ejecución en múltiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js.
- Despliegue en GPU (CUDA, TensorRT), CPU, WebGPU, WASM, WebNN y NPU, según la precisión elegida.
- Precisión fp8 (E4M3, W8A8) orientada a TensorRT y CUDA; int16 (A16W8) orientada a NPU, CPU, WebNN y WASM; q8 (int8 dinámico) orientada a CPU y WASM.
- No dispone de tool calling, modo de razonamiento, visión, audio ni capacidades de agente: es un modelo de traducción puro.

## Casos de uso

- Traducción de documentación técnica en pipelines de CI/CD: el grafo q8 (107 MB) o mxfp4 (148 MB) puede integrarse en un paso de build para traducir ficheros Markdown o cadenas de recursos antes de publicar, sin necesidad de GPU.
- Traducción en el navegador con transformers.js: la versión fp16 (212 MB) o q8 (107 MB) se ejecuta en WebGPU o WASM, permitiendo traducir contenido en cliente sin enviar datos a un servidor.
- Servicio de traducción de bajo coste en CPU: con q8 se obtienen 3,2 frases/s y 328 MB de memoria en un Intel i7-8700K, adecuado para volúmenes moderados en servidores sin GPU.
- Traducción de alto rendimiento en GPU: la versión fp16 alcanza 43,5 frases/s en una RTX 4070 Ti con 621 MB de memoria, suficiente para procesar lotes de textos en tiempo casi real.
- Despliegue en dispositivos con NPU: la versión int16 (A16W8) está pensada para NPU y WebNN, útil en portátiles o equipos de borde con aceleradores de inferencia.
- Traducción de contenido editorial o soporte multilingüe en aplicaciones internas: al ser un modelo pequeño y con licencia Apache 2.0, puede incrustarse en herramientas de gestión de contenidos para traducir artículos o tickets del inglés al francés sin coste de API.

## Benchmarks y rendimiento

Datos medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad es la similitud coseno de las salidas frente al grafo float32 en entradas reales (1 = idéntico). La velocidad y memoria corresponden a carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime consumen más.

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 212 MB | GPU, CPU, WebGPU, WASM | chrf 62,06 en wmt-en-fr | 43,5 frases/s (GPU) | 621 MB |
| fp8 | 163 MB | TensorRT, CUDA | fidelidad a float32: 0,998 | 42,9 frases/s | 554 MB |
| int16 | 438 MB | NPU, CPU, WebNN, WASM | fidelidad a float32: 1,000 | no disponible | no disponible |
| int8 | 437 MB | NPU, TensorRT, CPU, WebNN, WASM | chrf 2,91 en wmt-en-fr | 1,0 frases/s | 737 MB |
| mxfp4 | 148 MB | TensorRT, CPU | chrf 62,32 en wmt-en-fr | no disponible | no disponible |
| q8 | 107 MB | CPU, WASM | chrf 62,12 en wmt-en-fr | 3,2 frases/s | 328 MB |

La velocidad y memoria de fp8 son su ganancia sobre fp16 en TensorRT aplicada a la fila de fp16. Los valores vacíos no se midieron en las condiciones propias de esa precisión. La precisión int8 estática muestra una caída severa de calidad (chrf 2,91) y velocidad (1,0 frases/s).

## Requisitos de hardware

- VRAM estimada: entre 328 MB (q8) y 737 MB (int8) de memoria de proceso en carga ligera; fp16 requiere 621 MB y fp8 554 MB.
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) es la plataforma de medida del autor; cualquier GPU con CUDA o TensorRT puede ejecutar fp16 y fp8.
- Cabe en GPU de consumo: sí, todas las precisiones caben en GPUs consumer con 4 GB o más de VRAM; q8 y mxfp4 también funcionan en CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT (fp8, int8, mxfp4), WebGPU, WASM y WebNN.
- Latencia y throughput: 43,5 frases/s en fp16 con GPU, 42,9 frases/s en fp8, 3,2 frases/s en q8 con CPU y 1,0 frases/s en int8 con CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en-fr | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt-en-fr-ONNX (q8) | no disponible | no disponible | chrf 62,12 | Apache 2.0 | ONNX, 6 precisiones |
| Helsinki-NLP/opus-mt-en-fr | no disponible | no disponible | no disponible en la informacion | Apache 2.0 | PyTorch/Transformers |
| Otros modelos OPUS-MT en-fr | no disponible | no disponible | no disponible | Apache 2.0 | Transformers |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a formato y disponibilidad.

## Limitaciones y advertencias

- El modelo solo traduce de inglés a francés; no soporta otros pares de idiomas.
- La cuantización int8 estática presenta una caída drástica de calidad (chrf 2,91 frente a 62,06 en fp16) y no debería usarse en producción sin validación.
- La fidelidad de int16 es 1,000 frente a float32, pero no se han medido su velocidad ni su memoria.
- No se han publicado datos sobre sesgos, riesgo de alucinación ni limitaciones de longitud de contexto.
- El grafo float32 de referencia no está publicado, lo que impide reproducir las métricas de fidelidad sin el modelo original.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base Helsinki-NLP/opus-mt-en-fr.
- El repositorio ocupa 2,6 GB por incluir todas las precisiones; en despliegue conviene descargar solo la precisión necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/opus-mt-en-fr-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-fr

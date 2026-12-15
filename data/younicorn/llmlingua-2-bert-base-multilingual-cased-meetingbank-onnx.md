# Younicorn/llmlingua-2-bert-base-multilingual-cased-meetingbank-ONNX

## Resumen

`Younicorn/llmlingua-2-bert-base-multilingual-cased-meetingbank-ONNX` es una conversión a ONNX del modelo `microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank`, una herramienta de compresión de prompts basada en BERT multilingüe. El modelo original de Microsoft se emplea para reducir la longitud de los prompts antes de enviarlos a un LLM, eliminando tokens poco informativos mediante clasificación token a token, lo que reduce costes de inferencia y latencia sin degradar significativamente la calidad de las respuestas.

Este repositorio de Younicorn empaqueta el modelo en formato ONNX con múltiples precisiones (fp16, fp8, int16, q4f16 y yd-q4sf16) en un único lugar, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlo directamente. Es relevante ahora porque permite desplegar la compresión de prompts en entornos sin PyTorch, incluidos navegadores (WebGPU/WASM) y dispositivos con NPU, con tamaños que van desde 112 MB hasta 455 MB según la precisión.

El modelo base es un BERT base multilingüe (arquitectura transformer encoder) orientado a la tarea de compresión de prompts, no a generación de texto. La conversión no altera la funcionalidad del modelo original; solo cambia el formato y las precisiones disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base multilingüe (transformer encoder) para compresión de prompts |
| Parametros totales | no disponible (modelo base BERT base; el repo ocupa 1.5 GB en total con todas las precisiones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q4f16 (4-bit pesos, cómputo fp16), yd-q4sf16 (Youni Dynamic, 4.5 bits de media, cómputo fp16) |
| Idiomas soportados | no disponible (el modelo base es multilingüe según su nombre) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (grafos `onnx/{component}_{precision}.onnx` con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es `microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank`, un encoder BERT base multilingüe ajustado para la tarea de compresión de prompts de LLMLingua-2. En lugar de generar texto, el modelo clasifica cada token del prompt original para decidir si se conserva o se elimina, produciendo una versión comprimida del prompt. El nombre del checkpoint indica que fue ajustado sobre el conjunto de datos MeetingBank.

Esta conversión de Younicorn no modifica la arquitectura ni el entrenamiento del modelo original: genera grafos ONNX en distintas precisiones a partir de los pesos del modelo base. Las precisiones publicadas son fp16, fp8 (FP8 E4M3 con pesos y activaciones de 8 bits, W8A8), int16 (activaciones int16 y pesos int8, A16W8), q4f16 (pesos de 4 bits con cómputo fp16) y yd-q4sf16 (Youni Dynamic, 4.5 bits de media con cómputo fp16). Los grafos en float32 son la referencia de la que se derivan las demás precisiones y no se publican. Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas.

## Capacidades

- Compresión de prompts: reduce la longitud de prompts antes de enviarlos a un LLM, manteniendo la calidad de la tarea (según la model card, 77 % de tokens conservados en prompt compression squad-en para fp16, fp8, int16 y yd-q4sf16; 76,5 % para q4f16).
- Clasificación token a token para decidir qué tokens conservar o eliminar.
- Ejecución en múltiples runtimes de ONNX Runtime (Python, C++, C#, transformers.js).
- Soporte de GPU (CUDA, TensorRT, WebGPU), CPU, WASM, WebNN y NPU según la precisión.
- Capacidades multilingües heredadas del modelo base (BERT base multilingüe), aunque no se detallan idiomas concretos.
- No es un modelo generativo: no produce texto, código ni razonamiento; su salida es una versión comprimida del prompt de entrada.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento.

## Casos de uso

- Reducción de costes en pipelines de LLM: insertar el modelo antes de la llamada a un LLM para comprimir prompts largos y reducir el número de tokens facturados, manteniendo aproximadamente el 77 % de los tokens en la evaluación squad-en.
- Despliegue en navegador: usar la precisión fp16 o q4f16 con WebGPU o WASM para comprimir prompts en el cliente sin enviar datos a un servidor, gracias a que los grafos ONNX se cargan directamente en transformers.js.
- Inferencia en dispositivos con NPU: emplear la precisión int16 (A16W8) en entornos con WebNN o NPU, donde el formato ONNX es el soporte nativo.
- Servicios de compresión de alta concurrencia: usar fp8 en TensorRT o CUDA para alcanzar 182,5 textos/s en una RTX 4070 Ti, según los datos medidos por el autor.
- Procesamiento de documentos largos en entornos con poca memoria: usar yd-q4sf16 (112 MB de tamaño, 331 MB de memoria en carga ligera) para comprimir prompts en máquinas con recursos limitados.
- Integración en aplicaciones C++ o C#: cargar los grafos ONNX directamente en aplicaciones de escritorio o servicios backend sin dependencia de PyTorch.
- Evaluación y prototipado de técnicas de compresión de prompts: comparar precisiones (fp16 frente a q4f16 o yd-q4sf16) para medir el equilibrio entre tamaño, velocidad y fidelidad (coseno frente al grafo float32).

## Benchmarks y rendimiento

Datos medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La calidad se mide como porcentaje de tokens conservados en prompt compression squad-en; la fidelidad es la similitud coseno frente al grafo float32.

| Precision | Tamano | Ejecuta en | Calidad (tokens conservados, %) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 355 MB | GPU, CPU, WebGPU, WASM | 77,00 | 147,0 textos/s (GPU) | 623 MB |
| fp8 | 178 MB | TensorRT, CUDA | 77,00 | 182,5 textos/s | 519 MB |
| int16 | 455 MB | NPU, CPU, WebNN, WASM | 77,00 | no disponible | no disponible |
| q4f16 | 233 MB | GPU, CPU, WebGPU, WASM | 76,50 | 109,4 textos/s (GPU) | 445 MB |
| yd-q4sf16 | 112 MB | GPU, CPU, WASM | 77,00 | 133,1 textos/s (GPU) | 331 MB |

Notas del autor: la velocidad y memoria de fp8 son su ganancia sobre fp16 en TensorRT, aplicada a la fila de fp16. La memoria es la que consume el proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más. Los datos vacíos no fueron medidos en las condiciones propias de esa precisión.

## Requisitos de hardware

- VRAM estimada: entre 331 MB (yd-q4sf16) y 623 MB (fp16) en carga ligera según las mediciones del autor; fp8 requiere 519 MB y q4f16 445 MB.
- GPU recomendadas: RTX 4070 Ti (12 GB) es la GPU de referencia del autor; fp8 requiere TensorRT o CUDA; fp16 y q4f16 funcionan en GPU con CUDA, WebGPU y WASM.
- Cabe en GPU de consumo: sí, todas las precisiones caben holgadamente en cualquier GPU de consumo con 1 GB o más de VRAM; el modelo más grande (int16, 455 MB) también es apto para GPU de consumo.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT para fp8, WebGPU y WASM para navegador, WebNN y NPU para int16.
- Latencia y throughput: 147,0 textos/s (fp16 en GPU), 182,5 textos/s (fp8 en TensorRT/CUDA), 109,4 textos/s (q4f16 en GPU) y 133,1 textos/s (yd-q4sf16 en GPU), medidos en RTX 4070 Ti con ONNX Runtime 1.29.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Younicorn/llmlingua-2-bert-base-multilingual-cased-meetingbank-ONNX | BERT base (no detallado) | no disponible | ONNX (fp16, fp8, int16, q4f16, yd-q4sf16) | apache-2.0 | Conversión ONNX con múltiples precisiones; 112-455 MB por precisión |
| microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank | BERT base (no detallado) | no disponible | PyTorch (modelo base) | apache-2.0 | Modelo original del que deriva esta conversión |
| LLMLingua-2 (otros checkpoints de Microsoft) | no disponible | no disponible | PyTorch | no disponible | Familia de modelos de compresión de prompts; no se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks comparativos con otros modelos de compresión de prompts en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, código ni respuestas; solo comprime prompts. No debe usarse como LLM.
- La calidad se ha medido únicamente en prompt compression squad-en (inglés); el rendimiento en otros idiomas no está documentado, pese a que el modelo base es multilingüe.
- La memoria indicada corresponde a carga ligera; lotes grandes o el pool de memoria por defecto de ONNX Runtime consumen más.
- Los grafos float32 de referencia no se publican; la fidelidad de las precisiones se mide frente a ellos con similitud coseno, pero no se ofrecen los valores numéricos de fidelidad.
- La precisión fp8 solo funciona en TensorRT y CUDA; int16 está orientada a NPU, CPU, WebNN y WASM; yd-q4sf16 no soporta WebGPU según la tabla del autor.
- La licencia apache-2.0 permite uso comercial, pero hereda las condiciones del modelo base de Microsoft.
- No se documentan sesgos, riesgo de alucinación ni restricciones de contexto del modelo base en la información proporcionada.
- El repositorio tiene 185 descargas y 0 likes en el momento de la consulta; es una conversión de terceros, no oficial de Microsoft.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/llmlingua-2-bert-base-multilingual-cased-meetingbank-ONNX
- Modelo base: https://huggingface.co/microsoft/llmlingua-2-bert-base-multilingual-cased-meetingbank

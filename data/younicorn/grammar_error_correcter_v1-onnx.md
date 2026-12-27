# Younicorn/grammar_error_correcter_v1-ONNX

## Resumen

`Younicorn/grammar_error_correcter_v1-ONNX` es una colección de grafos ONNX cuantizados del modelo `prithivida/grammar_error_correcter_v1`, un modelo basado en la arquitectura T5 orientado a la corrección de errores gramaticales y la reescritura de texto. Lo publica el usuario Younicorn en Hugging Face y su aportación principal no es el modelo en sí, sino la conversión a ONNX Runtime de todas sus precisiones relevantes (fp16, fp8, int16, int8, q8, q4f16, q4 y mxfp4) en un único repositorio de 6,9 GB.

La relevancia de esta ficha radica en la portabilidad: los grafos ONNX permiten ejecutar el modelo en Python, C++, C#, transformers.js y directamente en navegador mediante WebGPU o WASM con `onnxruntime-web` 1.30 o superior. El autor proporciona además métricas de fidelidad (similitud coseno frente al grafo float32 de referencia), velocidad y memoria medidas en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29.

No se dispone de detalles del entrenamiento del modelo original en la información proporcionada, ni de la longitud de contexto o el número exacto de parámetros del T5 base. La licencia es MIT, lo que facilita el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | T5 (transformer encoder-decoder) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16, fp8 (E4M3, W8A8), int16 (A16W8), int8 (W8A8), q8 (dinámico), q4f16, q4, mxfp4 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/{componente}_{precisión}.onnx` con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es `prithivida/grammar_error_correcter_v1`, identificado en las etiquetas del repositorio como T5, una arquitectura transformer encoder-decoder orientada a tareas de generación condicionada (seq2seq), adecuada para corrección gramatical y reescritura de frases. La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

La innovación técnica de este repositorio es la conversión a ONNX Runtime en múltiples precisiones, incluyendo formatos modernos como FP8 E4M3 (W8A8), int16 con activaciones enteras (A16W8) y MXFP4 con bloques de 32 pesos de 4 bits y una escala compartida (OCP Microscaling). El autor indica que se eliminaron las variantes que perdían calidad o no aportaban ganancias, y que los grafos float32 de referencia no se publican.

## Capacidades

- Generación de texto condicionada y tareas seq2seq propias de T5, en particular corrección de errores gramaticales.
- Reescritura y normalización de frases en inglés presumiblemente (idiomas no confirmados en la model card, marcados como "no disponible").
- Ejecución en múltiples backends: Python, C++, C#, transformers.js, WebGPU y WASM.
- Compatible con `onnxruntime-web` 1.30 o superior para WebGPU; el import clásico `onnxruntime-web` usa un proveedor WebGPU antiguo que en algunos grafos fp16 produce salidas incorrectas.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento (etiquetas think) en la información disponible.

## Casos de uso

- Corrección gramatical en formularios web y editores en línea: los grafos q4f16 (216 MB) o q8 (348 MB) pueden ejecutarse en el navegador con WASM o WebGPU, permitiendo corregir texto sin enviar datos al servidor.
- Normalización de texto en pipelines de datos: usar la variante fp16 o fp8 sobre GPU para corregir lotes de frases antes de entrenar otros modelos o de poblar bases de conocimiento.
- Aplicaciones de escritorio con ONNX Runtime (C++ o C#): un editor de texto o un plugin de IDE puede integrar el grafo int8 o q8 y ofrecer sugerencias de reescritura sin dependencias de Python.
- Despliegue en dispositivos con NPU: las variantes int16 (A16W8) e int8 (W8A8) están orientadas a NPU, WebNN y WASM, pensadas para hardware sin GPU dedicada.
- Inferencia de bajo consumo en servidor CPU: q8 a 11,3 runs/s en i7-8700K o int8 a 8,5 runs/s permiten atender tráfico moderado sin GPU.
- Integración en extensiones de navegador: al cargar los grafos con `onnxruntime-web/webgpu` 1.30+, se puede ofrecer corrección gramatical local sin backend ni coste de API.
- Uso como componente de preprocesado en sistemas de generación aumentada: aplicar la corrección a consultas de usuario para mejorar la recuperación semántica cuando las entradas contienen errores tipográficos o gramaticales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí publica métricas de fidelidad, velocidad y memoria del proceso para cada precisión:

| Precisión | Tamaño | Plataformas | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 722 MB | GPU, CPU, WebGPU, WASM | 1,000 | 24,3 runs/s (GPU) | 1.139 MB |
| fp8 (E4M3 W8A8) | 387 MB | TensorRT, CUDA | 0,998 | 22,5 runs/s | 679 MB |
| int16 (A16W8) | 597 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| int8 (W8A8) | 597 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,998 | 8,5 runs/s (CPU) | 1.137 MB |
| q8 (int8 dinámico) | 348 MB | CPU, WASM | 0,993 | 11,3 runs/s | 528 MB |
| q4f16 | 216 MB | GPU, CPU, WebGPU, WASM | 0,992 | 22,7 runs/s (GPU) | 631 MB |
| q4 | 304 MB | CPU, WASM | 0,988 | 6,9 runs/s | 625 MB |
| mxfp4 | 205 MB | TensorRT, CPU | 0,988 | no disponible | no disponible |

Una "run" corresponde a una llamada de cada componente sobre entradas grabadas. Las mediciones se realizaron en una RTX 4070 Ti de 12 GB con CUDA y en un Intel i7-8700K para las precisiones orientadas a CPU, con ONNX Runtime 1.29. La métrica de fp8 combina su ganancia frente a fp16 en TensorRT con la fila fp16.

## Requisitos de hardware

- VRAM estimada: entre 205 MB (mxfp4) y 722 MB (fp16) de pesos; el proceso completo puede consumir entre 528 MB (q8) y 1.139 MB (fp16) en carga ligera.
- GPU de referencia validada: NVIDIA RTX 4070 Ti (12 GB) con CUDA. Previsiblemente funciona en cualquier GPU NVIDIA con soporte CUDA y TensorRT para las variantes fp8 y mxfp4.
- Cabe holgadamente en GPUs de consumo, incluidas GTX y RTX antiguas y GPUs integradas con soporte ONNX Runtime, porque ningún grafo supera 1,2 GB de huella.
- Ejecución en CPU: i7-8700K soporta q8 (11,3 runs/s), int8 (8,5 runs/s) y q4 (6,9 runs/s).
- Despliegue: ONNX Runtime (Python, C++, C#), transformers.js, onnxruntime-web 1.30+ con WebGPU o WASM, WebNN y TensorRT. No se indica soporte directo de vLLM, llama.cpp ni Ollama en la información disponible.
- Latencia y throughput: los "runs/s" del autor equivalen a llamadas completas por segundo; p. ej., fp16 en GPU rinde 24,3 runs/s y q4f16 22,7 runs/s.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamaño | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/grammar_error_correcter_v1-ONNX | T5 (ONNX, múltiples precisiones) | 205–722 MB | no disponible | MIT | ONNX |
| prithivida/grammar_error_correcter_v1 | T5 | no disponible | no disponible | MIT | safetensors (presumible) |
| Otros correctores gramaticales open source | no disponible | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite comparar con el modelo original del que deriva; no se han encontrado otros modelos comparables en los datos proporcionados.

## Limitaciones y advertencias

- La model card no documenta sesgos, composición del dataset ni idiomas soportados; no se puede confirmar el comportamiento fuera del inglés.
- Riesgo de alucinación no caracterizado: T5 puede reescribir frases de formas inesperadas, especialmente en variantes q4 y mxfp4 con fidelidad 0,988.
- Los grafos fp16 requieren `onnxruntime-web/webgpu` 1.30 o superior para WebGPU; con el import clásico algunos grafos fp16 producen salidas incorrectas.
- MXFP4 requiere hardware que compute FP4; con ONNX Runtime 1.29 no hay kernel de 4 bits de punto flotante y la calidad se midió decodificando los pesos a float16.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir exactamente las mediciones de fidelidad.
- El tamaño del repositorio (6,9 GB) incluye todas las precisiones y pesos externos; conviene descargar solo la componente y precisión necesarias.
- Licencia MIT, sin restricciones de uso comercial conocidas, aunque se recomienda revisar la licencia del modelo base `prithivida/grammar_error_correcter_v1`.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/grammar_error_correcter_v1-ONNX
- Modelo base: https://huggingface.co/prithivida/grammar_error_correcter_v1

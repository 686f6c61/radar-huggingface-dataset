# Younicorn/moonshine-base-ONNX

## Resumen

`moonshine-base-ONNX` es una exportación a ONNX del modelo de reconocimiento automático de voz (ASR) `moonshine-base`, desarrollado originalmente por UsefulSensors y redistribuido por el usuario Younicorn en un único repositorio que agrupa varias precisiones. El paquete incluye grafos ONNX con pesos externos (`*.onnx_data`) listos para cargarse desde cualquier runtime compatible con ONNX (Python, C++, C#, transformers.js, WebGPU, WASM).

El interés práctico del repositorio reside en que ofrece cuatro precisiones verificadas (fp32, fp16, int16 y `yd-q4mf16`) con métricas de calidad y rendimiento medidas sobre hardware concreto (RTX 4070 Ti e Intel i7-8700K), lo que facilita elegir el equilibrio entre tamaño, memoria y precisión sin tener que reexportar el modelo. La versión cuantizada `yd-q4mf16` ocupa 85 MB y reporta un WER de 8,54 % en fleurs-en, mientras que fp16/fp32 reportan 15,23 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR base Moonshine, exportado a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), yd-q4mf16 (Youni Dynamic, ~4,85 bits de media) |
| Idiomas soportados | no disponible (evaluado en fleurs-en) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base `UsefulSensors/moonshine-base` en la información proporcionada. El repositorio redistribuye grafos ONNX por componente y precisión (`onnx/{component}_{precision}.onnx`), e incluye el grafo float32 de referencia junto con las variantes cuantizadas.

La cuantización `yd-q4mf16` (Youni Dynamic) promedia 4,85 bits con cómputo en float16; `int16` usa activaciones int16 y pesos int8 (A16W8). Según la model card, las variantes que perdían calidad o no aportaban ganancia fueron eliminadas.

## Capacidades

- Reconocimiento automático de voz (transcripción de audio a texto).
- Ejecución mediante ONNX Runtime en Python, C++, C#, transformers.js, WebGPU y WASM.
- Despliegue en GPU (CUDA), CPU y NPU según la precisión elegida.
- No se documentan capacidades de tool calling, agentes, visión ni audio multimodal.

## Casos de uso

- Transcripción en tiempo real en aplicaciones de escritorio: el grafo `fp16` (124 MB) corre a 19,0x tiempo real en GPU, adecuado para dictado o subtitulado local.
- Procesamiento por lotes en servidor CPU: la variante `int16` (195 MB) está orientada a NPU/CPU/WebNN/WASM y permite transcripción sin GPU.
- Despliegue en navegador: las variantes fp16/fp32/yd-q4mf16 son compatibles con WebGPU y WASM, habilitando transcripción en cliente sin backend.
- Integración en aplicaciones .NET o C++: los grafos ONNX se cargan directamente desde C# o C++ sin dependencias de Python.
- Edge computing con memoria limitada: `yd-q4mf16` ocupa 85 MB y 437 MB de memoria en carga ligera, apto para dispositivos con menos de 1 GB disponibles.
- Pipelines de transcripción de bajo coste: el WER reportado de 8,54 % en fleurs-en con `yd-q4mf16` permite usar la variante más pequeña en tareas donde la precisión exacta no es crítica.

## Benchmarks y rendimiento

Métricas reportadas en la model card (medidas en RTX 4070 Ti 12 GB e Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Calidad | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 124 MB | WER 15,23 % (fleurs-en) | 19,0x tiempo real (GPU) | 607 MB |
| fp32 | 247 MB | WER 15,23 % (fleurs-en) | 21,4x tiempo real (GPU) | 871 MB |
| int16 | 195 MB | Fidelidad a float32: 1,000 | no disponible | no disponible |
| yd-q4mf16 | 85 MB | WER 8,54 % (fleurs-en) | 19,5x tiempo real (GPU) | 437 MB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM/memoria en carga ligera: 437 MB (`yd-q4mf16`), 607 MB (`fp16`), 871 MB (`fp32`).
- GPU probadas: NVIDIA RTX 4070 Ti (12 GB) con CUDA.
- CPU probada: Intel i7-8700K.
- Cabe en cualquier GPU consumer con más de 1 GB de VRAM libre en carga ligera; en CPU funciona con las variantes int16 y yd-q4mf16.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebGPU, WASM, WebNN), transformers.js.
- Throughput aproximado: 19,0x–21,4x tiempo real en GPU según precisión.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de otros modelos ASR comparables.

## Limitaciones y advertencias

- No se documentan los idiomas soportados; la única evaluación reportada es en inglés (fleurs-en).
- La variante `yd-q4mf16` reporta un WER de 8,54 % frente al 15,23 % de fp16/fp32 en fleurs-en, lo que sugiere diferencias de calidad entre precisiones que conviene validar en el caso de uso concreto.
- El rendimiento medido corresponde a condiciones específicas (RTX 4070 Ti, i7-8700K, ONNX Runtime 1.29); lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- No se dispone de información sobre sesgos, alucinaciones ni restricciones adicionales más allá de la licencia MIT heredada del modelo base.
- Repositorio con muy pocas descargas (36) y sin likes; conviene verificar la procedencia de los grafos frente al modelo base original.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/moonshine-base-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-base

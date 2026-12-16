# Younicorn/Medical-Whisper-Large-v3-ONNX

## Resumen

Medical-Whisper-Large-v3-ONNX es una exportación a formato ONNX del modelo de reconocimiento automático del habla Na0s/Medical-Whisper-Large-v3, un Whisper Large v3 ajustado al dominio médico. Lo publica el usuario Younicorn en Hugging Face bajo licencia Apache 2.0, con el objetivo de ofrecer grafos ONNX listos para ejecutar en cualquier runtime compatible (Python, C++, C#, transformers.js), incluyendo navegador mediante WebGPU y WASM.

El repositorio agrupa varias precisiones en un mismo espacio (`onnx/{componente}_{precision}.onnx` con pesos externos `*.onnx_data`). La model card documenta dos variantes: `fp16` (pesos y cómputo en float16) y `fp8` (pesos y activaciones FP8 E4M3, W8A8), esta última orientada a TensorRT y CUDA. El tamaño total del repositorio es de 12,1 GB.

Su relevancia radica en que permite desplegar un Whisper Large v3 especializado en transcripción médica en entornos sin PyTorch, con opciones de cuantización que reducen el peso a 3.222 MB (fp16) o 2.594 MB (fp8) y con métricas de fidelidad y WER publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Large v3 (transformer encoder-decoder para ASR), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | fp16 (float16, pesos y cómputo), fp8 (FP8 E4M3, W8A8) |
| Idiomas soportados | en (según la model card; el modelo base declara inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper Large v3, un transformer encoder-decoder diseñado para reconocimiento automático del habla, en su variante ajustada al dominio médico (Na0s/Medical-Whisper-Large-v3). Este repositorio no entrena un modelo nuevo: exporta los pesos del modelo base a grafos ONNX y genera variantes cuantizadas.

Según la model card, las variantes que perdían calidad o no aportaban ganancia fueron eliminadas, y los grafos float32 se usan como referencia pero no se publican. Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Transcripción de audio a texto (pipeline `automatic-speech-recognition`).
- Ejecución en múltiples runtimes ONNX: Python, C++, C#, transformers.js.
- Ejecución en navegador mediante WebGPU (onnxruntime-web 1.30 o superior, importando `onnxruntime-web/webgpu`) y WASM.
- Inferencia en GPU con CUDA y, para fp8, con TensorRT.
- Especialización en dominio médico heredada del modelo base.
- Soporte de tool calling, agentes, visión o audio adicional: no disponible.

## Casos de uso

- Transcripción de notas clínicas dictadas: el modelo convierte audio médico en texto en inglés, aprovechando el ajuste al dominio para vocabulario clínico.
- Despliegue en aplicaciones web sin backend pesado: la variante fp16 puede ejecutarse en el navegador con WebGPU (onnxruntime-web 1.30+), permitiendo transcripción local en el cliente.
- Integración en aplicaciones de escritorio en C# o C++: los grafos ONNX se cargan directamente sin dependencia de PyTorch.
- Procesamiento por lotes en servidor con TensorRT: la variante fp8 (W8A8) reduce el peso a 2.594 MB y el consumo de memoria a 3.420 MB, adecuada para despliegues con GPU CUDA.
- Transcripción en tiempo casi real: con 12,3x tiempo real en GPU (fp16), permite procesar audio más rápido que en directo en una RTX 4070 Ti.
- Prototipado rápido con transformers.js: útil para integrar transcripción en pipelines JavaScript sin infraestructura GPU dedicada.
- Evaluación de calidad en dominio médico: el WER publicado (8,24 % en fleurs-en, 5,77 % en fleurs-fr) sirve como referencia para validar despliegues.

## Benchmarks y rendimiento

Datos publicados en la model card (medidos en RTX 4070 Ti 12 GB e Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 3.222 MB | GPU, CPU, WebGPU, WASM | WER fleurs-en 8,24 %; fleurs-fr 5,77 %; long-fr 9,97 % | 12,3x tiempo real (GPU) | 5.077 MB |
| fp8 | 2.594 MB | TensorRT, CUDA | fidelidad a float32: 0,989 | 12,1x tiempo real | 3.420 MB |

La fidelidad se define como la similitud coseno de las salidas frente al grafo float32 (1 = idéntico). La velocidad y memoria de fp8 son su ganancia sobre fp16 en TensorRT aplicada a la fila de fp16. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 5.077 MB en fp16 (carga ligera, GPU); 3.420 MB en fp8 con TensorRT.
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) es la referencia medida; fp8 requiere TensorRT/CUDA.
- Compatibilidad consumer: sí, cabe en GPU de 12 GB como la RTX 4070 Ti; también ejecutable en CPU, WebGPU y WASM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), onnxruntime-web (WebGPU/WASM, versión 1.30+), TensorRT para fp8.
- Latencia y throughput: 12,3x tiempo real en GPU (fp16) y 12,1x tiempo real (fp8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Medical-Whisper-Large-v3-ONNX | no disponible | no disponible | WER fleurs-en 8,24 % (fp16) | apache-2.0 | ONNX (Hugging Face) |
| Na0s/Medical-Whisper-Large-v3 | no disponible | no disponible | no disponible en la informacion | apache-2.0 | modelo base en Hugging Face |
| Whisper Large v3 (original) | no disponible | no disponible | no disponible en la informacion | no disponible en la informacion | disponible en Hugging Face |

No se dispone de datos suficientes en la información proporcionada para una comparativa numérica con alternativas de la misma categoría.

## Limitaciones y advertencias

- Riesgo de alucinación: como todo modelo de transcripción, puede generar texto plausible no presente en el audio, especialmente en segmentos ruidosos o silenciosos.
- Limitaciones de idioma: la model card declara únicamente inglés (`en`), aunque se publican métricas en fleurs-fr y long-fr; el soporte multilingüe no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Na0s/Medical-Whisper-Large-v3.
- WebGPU: la model card advierte de que el import `onnxruntime-web` antiguo puede dar salidas incorrectas con algunos grafos fp16; se requiere onnxruntime-web 1.30+ con `executionProviders: ["webgpu"]`.
- fp8 restringido a TensorRT/CUDA; no funciona en CPU ni en navegador.
- Memoria: los valores publicados corresponden a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.
- Los grafos float32 de referencia no se publican, lo que limita la verificación independiente de la fidelidad declarada.
- El repositorio tiene 56 descargas y 0 likes; es un artefacto reciente con poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/Medical-Whisper-Large-v3-ONNX
- Modelo base: https://huggingface.co/Na0s/Medical-Whisper-Large-v3

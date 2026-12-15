# Younicorn/whisper-base.en-ONNX

## Resumen

`Younicorn/whisper-base.en-ONNX` es una exportación a formato ONNX del modelo de reconocimiento automático de voz `openai/whisper-base.en`, publicada por el usuario Younicorn. El repositorio reúne en un único espacio los grafos ONNX del encoder y del decoder en varias precisiones (`fp16`, `fp8`, `int16` y `q8f16`), con los pesos externos almacenados junto a cada grafo en ficheros `*.onnx_data`. El objetivo es facilitar el despliegue de Whisper base en inglés sobre ONNX Runtime desde Python, C++, C#, WebGPU, WASM o transformers.js sin necesidad de convertir el modelo original.

El modelo subyacente es Whisper base en su variante solo-inglés, una arquitectura encoder-decoder de tipo transformer con unos 74 millones de parámetros y una ventana de audio de 30 segundos. La aportación de este repositorio no es un modelo nuevo, sino un paquete de inferencia optimizado con métricas de fidelidad y velocidad medidas por el autor sobre una RTX 4070 Ti y un Intel i7-8700K. Es relevante para desarrolladores que necesitan transcripción local de audio en inglés con requisitos de memoria bajos (entre 105 MB y 289 MB de pesos según precisión) y compatibilidad multiplataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | no disponible (el modelo base Whisper base ronda los 74 M, dato no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s; no se indica en la informacion proporcionada) |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q8f16 (pesos 8 bits, computo fp16) |
| Idiomas soportados | ingles (variante `.en`) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El repositorio contiene grafos ONNX derivados de `openai/whisper-base.en`, un modelo de reconocimiento de voz de tipo encoder-decoder transformer entrenado por OpenAI. No se proporciona información sobre el corpus de entrenamiento, el número de tokens ni si hubo etapas de ajuste fino o RLHF en esta ficha; esos detalles corresponden al modelo original de OpenAI y no se detallan aquí.

La innovación técnica de esta publicación es la exportación multiformato a ONNX Runtime con cuatro precisiones seleccionadas tras descartar las variantes que perdían calidad o no aportaban ganancia. El autor reporta métricas de fidelidad (similitud coseno frente al grafo float32 de referencia) y de calidad de transcripción (WER en fleurs-en) para cada precisión. Los grafos float32 de referencia no se publican.

## Capacidades

- Transcripción de audio en inglés (speech-to-text) mediante Whisper base.
- Ejecución sobre ONNX Runtime en Python, C++, C#, WebGPU, WASM, TensorRT, CUDA, NPU y WebNN según la precisión.
- Inferencia en GPU, CPU y aceleradores especializados según la variante elegida.
- Procesamiento de audio en ventanas de 30 segundos (característica estándar de Whisper, no confirmada explícitamente en la ficha).
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni razonamiento multi-paso.

## Casos de uso

- Transcripción local de reuniones en inglés: el modelo puede ejecutarse en CPU o GPU con ONNX Runtime y una huella de memoria de 632-745 MB en las precisiones medidas, adecuado para portátiles sin GPU dedicada.
- Subtitulado automático de vídeo en inglés: la variante `fp16` reporta 50,3x tiempo real en GPU, lo que permite transcribir contenido en lotes con margen amplio.
- Aplicaciones web en el navegador: las variantes `fp16`, `int16` y `q8f16` son compatibles con WebGPU y WASM, lo que habilita transcripción en cliente sin servidor.
- Integración en pipelines de C# o C++: los grafos ONNX se cargan directamente desde ONNX Runtime en aplicaciones de escritorio o servicios backend.
- Despliegue en dispositivos con NPU: la variante `int16` está pensada para NPU, CPU, WebNN y WASM, con fidelidad 1.000 frente a float32.
- Servicios de transcripción de bajo coste en inglés: la variante `q8f16` ocupa 105 MB y mantiene un WER de 8,97 % en fleurs-en, útil para entornos con memoria limitada.
- Aceleración con TensorRT: la variante `fp8` está orientada a TensorRT y CUDA, con 52,6x tiempo real y 632 MB de memoria.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (medidos en una RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 146 MB | GPU, CPU, WebGPU, WASM | WER fleurs-en: 8,97 % | 50,3x tiempo real (GPU) | 745 MB |
| fp8 | 127 MB | TensorRT, CUDA | Fidelidad a float32: 0,969 | 52,6x tiempo real | 632 MB |
| int16 | 289 MB | NPU, CPU, WebNN, WASM | Fidelidad a float32: 1,000 | no disponible | no disponible |
| q8f16 | 105 MB | GPU, CPU, WASM | WER fleurs-en: 8,97 % | 57,1x tiempo real (GPU) | 711 MB |

Notas del autor: la velocidad y memoria de `fp8` son su ganancia sobre `fp16` en TensorRT aplicada a la fila `fp16`. La memoria corresponde a carga ligera del proceso; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.

## Requisitos de hardware

- VRAM/memoria estimada: entre 632 MB y 745 MB de memoria de proceso en las precisiones medidas (`fp8` y `fp16`/`q8f16`); `int16` no reporta memoria.
- GPU recomendadas: el autor midió en una NVIDIA RTX 4070 Ti (12 GB); `fp8` requiere TensorRT o CUDA; `fp16` funciona en GPU, CPU, WebGPU y WASM.
- Cabe en GPU de consumo: sí, con menos de 1 GB de memoria de proceso en las variantes medidas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT, CUDA, WebGPU, WASM, WebNN y NPU.
- Latencia y throughput: 50,3x tiempo real en `fp16` (GPU), 52,6x en `fp8` (TensorRT) y 57,1x en `q8f16` (GPU); no se reportan latencias absolutas ni throughput en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/whisper-base.en-ONNX | no disponible (base: Whisper base) | no disponible | WER fleurs-en 8,97 % (fp16/q8f16) | apache-2.0 | Hugging Face, ONNX |
| openai/whisper-base.en | no disponible | no disponible | no disponible en la ficha | apache-2.0 | Hugging Face, PyTorch |
| openai/whisper-small.en | no disponible | no disponible | no disponible en la ficha | apache-2.0 | Hugging Face |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés (variante `.en`); no transcribe otros idiomas.
- El WER de 8,97 % en fleurs-en implica errores de transcripción no despreciables en audio real.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir exactamente las métricas de fidelidad.
- La variante `fp8` depende de TensorRT/CUDA y no es portable a CPU, WebGPU o WASM.
- La memoria reportada corresponde a carga ligera; lotes grandes o el pool por defecto de ONNX Runtime incrementan el consumo.
- El repositorio tiene muy pocas descargas (33) y ningún like, lo que reduce la validación comunitaria.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base de OpenAI.
- No se documentan sesgos, riesgos de alucinación ni limitaciones específicas más allá de las inherentes a Whisper base.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/whisper-base.en-ONNX
- Modelo base: https://huggingface.co/openai/whisper-base.en

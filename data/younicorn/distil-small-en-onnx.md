# Younicorn/distil-small.en-ONNX

## Resumen

`distil-small.en-ONNX` es un repositorio de grafos ONNX generados por el usuario Younicorn a partir de `distil-whisper/distil-small.en`, un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado originalmente por el equipo Distil-Whisper (Hugging Face) como destilación de Whisper small.en. El problema que resuelve es doble: por un lado, ofrece un modelo ASR pequeño y rápido para transcripción en inglés; por otro, empaqueta en un único repositorio cinco precisiones distintas (`fp16`, `yd-q8xf16`, `fp8`, `int16`, `q8`) listas para cargar desde cualquier runtime ONNX (Python, C++, C#, transformers.js, WebGPU, WASM).

La relevancia actual del repositorio radica en la portabilidad: los grafos ONNX con pesos externos (`*.onnx_data`) permiten ejecutar transcripción en entornos sin PyTorch, incluyendo navegador (WebGPU/WASM con onnxruntime-web 1.30 o superior) y CPU/NPU, con tamaños que van de 172 MB (`q8`) a 333 MB (`fp16`). El repositorio completo ocupa 3,2 GB e incluye tanto decodificadores fusionados como sus pares divididos.

El modelo base es una destilación de Whisper small.en, orientada exclusivamente a inglés, con licencia MIT y pipeline `automatic-speech-recognition`. La ficha se centra en lo que el autor documenta explícitamente: precisiones, fidelidad respecto a float32, WER medido en fleurs-en, velocidad y memoria en una RTX 4070 Ti de 12 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), exportado a grafos ONNX. El modelo base es una destilación de Whisper small.en |
| Parametros totales | No disponible (el autor no publica el recuento; el tamaño de los grafos oscila entre 172 MB en `q8` y 333 MB en `fp16`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (ventana de audio de Whisper no explicita en la model card) |
| Tipos de cuantizacion | `fp16` (float16 pesos y computo), `yd-q8xf16` (Youni Dynamic, 9,0 bits de media, computo float16), `fp8` (FP8 E4M3 pesos y activaciones, W8A8), `int16` (activaciones int16, pesos int8, A16W8), `q8` (int8 dinamico en pesos y activaciones) |
| Idiomas soportados | Ingles (`language: ["en"]`) |
| Licencia | MIT (heredada de distil-whisper/distil-small.en) |
| Formato de pesos | ONNX con pesos externos (`onnx/{component}_{precision}.onnx` + `*.onnx_data`); se incluyen decodificador fusionado y decodificador dividido |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper (transformer encoder-decoder para audio a texto), en su variante destilada `distil-small.en`. La destilación de Distil-Whisper reduce el número de capas del decodificador respecto al Whisper small.en original manteniendo el encoder, lo que baja el coste de inferencia a cambio de una ligera pérdida de calidad. El autor de este repositorio no entrena el modelo: únicamente produce los grafos ONNX a partir de los pesos del modelo base.

Las innovaciones de este repositorio son de empaquetado y cuantización: se publican cinco precisiones en un mismo repositorio, con variantes descartadas si perdían calidad o no aportaban ganancia. `yd-q8xf16` (Youni Dynamic) usa 9,0 bits de media con cómputo float16; `fp8` aplica FP8 E4M3 en pesos y activaciones (W8A8) pensado para TensorRT y CUDA; `int16` usa activaciones int16 y pesos int8 (A16W8) orientado a NPU, CPU, WebNN y WASM; `q8` es int8 dinámico para CPU y WASM. Los grafos float32 de referencia no se publican.

## Capacidades

- Reconocimiento automático del habla (transcripción audio a texto) en inglés.
- Ejecución en múltiples backends ONNX Runtime: CUDA, CPU, TensorRT, WebGPU, WASM, WebNN y NPU (según precisión).
- Ejecución en navegador mediante `onnxruntime-web` 1.30 o superior; el proveedor WebGPU propio de ONNX Runtime permite cargar `yd-q8xf16` y `fp16` (con la advertencia de que la importación genérica `onnxruntime-web` usa el proveedor WebGPU antiguo, donde las capas de 8 bits no cargan y algunos grafos `fp16` dan salidas incorrectas).
- No se documenta soporte de tool calling, agentes, visión, audio más allá de ASR, ni modo de razonamiento.
- Multilingüe: no; el modelo base está restringido a inglés.

## Casos de uso

- Transcripción de reuniones y notas de voz en inglés en aplicaciones de escritorio: los grafos `fp16` o `yd-q8xf16` (294-333 MB) se cargan con ONNX Runtime en CPU o GPU sin dependencia de PyTorch, con 61,9-64,5 veces tiempo real en GPU.
- Subtitulado en el navegador: con `onnxruntime-web/webgpu` (1.30+) y el grafo `fp16` o `yd-q8xf16`, se puede transcribir audio capturado por el micrófono o ficheros subidos sin enviar datos a un servidor.
- Transcripción en dispositivos de borde con NPU o WebNN: la precisión `int16` (254 MB) está diseñada para NPU, CPU, WebNN y WASM, útil en portátiles con NPU o entornos embebidos.
- Despliegue en servidores CPU de bajo coste: `q8` (172 MB) rinde a 5,0 veces tiempo real en un Intel i7-8700K con un consumo de memoria de 666 MB, adecuado para lotes de audio en máquinas sin GPU.
- Integración en aplicaciones C#/.NET o C++: al ser grafos ONNX con pesos externos, cualquier runtime ONNX puede cargarlos directamente, lo que facilita incrustar transcripción en aplicaciones de escritorio empresariales.
- Pipelines de transcripción masiva con TensorRT: `fp8` (248 MB, W8A8) ofrece un 66,0 veces tiempo real en GPU, con fidelidad 0,997 respecto a float32, para procesar grandes volúmenes de audio en inglés.
- Evaluación comparativa de cuantizaciones: el repositorio reúne cinco precisiones con métricas de fidelidad y WER, lo que permite medir el compromiso calidad/tamaño/velocidad en un mismo entorno.

## Benchmarks y rendimiento

El autor publica métricas de WER sobre fleurs-en, fidelidad (similitud coseno respecto al grafo float32), velocidad y memoria en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29.

| Precision | Tamano | Ejecuta en | Calidad (WER fleurs-en) | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| `fp16` | 333 MB | GPU, CPU, WebGPU, WASM | 8,33 % | 1,000 | 64,5x tiempo real (GPU) | 1.195 MB |
| `yd-q8xf16` | 294 MB | GPU, CPU, WebGPU, WASM | 8,33 % | 1,000 | 61,9x tiempo real (GPU) | 1.019 MB |
| `fp8` | 248 MB | TensorRT, CUDA | no disponible | 0,997 | 66,0x tiempo real | 1.062 MB |
| `int16` | 254 MB | NPU, CPU, WebNN, WASM | no disponible | 1,000 | no disponible | no disponible |
| `q8` | 172 MB | CPU, WASM | 8,07 % | 0,994 | 5,0x tiempo real | 666 MB |

Notas del autor: la velocidad y memoria de `fp8` son su ganancia sobre `fp16` en TensorRT aplicada a la fila `fp16`; las celdas vacías no se midieron en las condiciones propias de esa precisión. No se publican resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, al tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor mide memoria de proceso de 1.195 MB (`fp16`), 1.019 MB (`yd-q8xf16`), 1.062 MB (`fp8`) y 666 MB (`q8`); son consumos de carga ligera, y un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementan el uso.
- GPU recomendadas: el autor valida en una NVIDIA RTX 4070 Ti (12 GB); `fp8` está orientado a TensorRT y CUDA, y `fp16`/`yd-q8xf16` funcionan en CUDA, CPU, WebGPU y WASM.
- Cabe sobradamente en GPU de consumo: con ~1 GB de memoria por proceso, cualquier GPU con 4 GB o más puede ejecutar `fp16`, y `q8` (666 MB) funciona incluso solo en CPU.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, TensorRT (para `fp8`), onnxruntime-web 1.30+ con WebGPU o WASM, WebNN y NPU para `int16`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (son herramientas de LLM, no de ASR).
- Latencia y throughput estimados: en RTX 4070 Ti, 61,9-66,0x tiempo real para `fp16`, `yd-q8xf16` y `fp8` (GPU); en Intel i7-8700K, 5,0x tiempo real para `q8`. No hay datos de latencia absoluta (ms por segundo de audio) ni de `int16`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| `Younicorn/distil-small.en-ONNX` | no disponible | no disponible | en | MIT | ONNX (5 precisiones) | Hugging Face, 118 descargas |
| `distil-whisper/distil-small.en` | no disponible | no disponible | en | MIT | safetensors/PyTorch | Hugging Face (modelo base) |
| Whisper small.en original | no disponible | no disponible | en | MIT | PyTorch | Hugging Face |
| Whisper base.en | no disponible | no disponible | en | MIT | PyTorch | Hugging Face |

La comparación relevante es con el modelo base `distil-whisper/distil-small.en`: idéntica arquitectura y calidad esperada, pero el repositorio ONNX añade las cinco precisiones cuantizadas y la portabilidad a runtimes sin PyTorch. Frente a Whisper small.en original, la destilación reduce coste de inferencia con cierta pérdida de calidad no cuantificada en la informacion proporcionada. No se dispone de datos de benchmarks comparativos entre estos modelos en el material consultado.

## Limitaciones y advertencias

- Modelo exclusivamente en inglés; no transcribe otros idiomas ni traduce.
- Riesgo de alucinación típico de Whisper en audio con ruido, silencios o voces no inglesas (no cuantificado por el autor).
- Sesgos: al ser una destilación de Whisper entrenado con datos web, puede heredar sesgos de dominio, acentos y vocabulario del corpus original; el autor no documenta evaluación de sesgos.
- La calidad del repositorio depende de la cuantización: `q8` obtuvo WER 8,07 % (mejor que `fp16` en la medición del autor, aunque con fidelidad 0,994), y `fp8`/`int16` no tienen WER publicado.
- En navegador, la importación `onnxruntime-web` genérica usa el proveedor WebGPU antiguo: las capas de 8 bits (`yd-q8xf16`) no cargan y algunos grafos `fp16` dan salidas incorrectas; es necesario importar `onnxruntime-web/webgpu` (1.30+).
- El consumo de memoria medido es de carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime elevan el uso.
- No se publican los grafos float32 de referencia, por lo que no es posible reproducir la fidelidad desde el propio repositorio.
- Licencia MIT: permite uso comercial sin restricciones, pero conviene verificar el cumplimiento de las condiciones del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/distil-small.en-ONNX
- Modelo base: https://huggingface.co/distil-whisper/distil-small.en
- ONNX Runtime (documentación WebGPU): https://onnxruntime.ai/docs/execution-providers/WebGPU-ExecutionProvider.html
- ONNX Runtime Web (paquete `onnxruntime-web`): https://www.npmjs.com/package/onnxruntime-web
- Transformers.js (consumidor de modelos ONNX): https://github.com/huggingface/transformers.js

# Younicorn/moonshine-tiny-ONNX

## Resumen
`moonshine-tiny-ONNX` es una conversión a ONNX del modelo de reconocimiento automático de voz `moonshine-tiny` de UsefulSensors. El repositorio lo publica el usuario Younicorn y empaqueta en un mismo lugar todos los grafos de precisión disponibles (`fp32`, `fp16`, `fp8`, `int16` y `yd-q4sf16`), lo que lo hace directamente cargable desde cualquier runtime de ONNX (Python, C++, C#, transformers.js y navegador vía WebGPU/WASM).

El modelo resuelve transcripción de voz a texto en inglés con un objetivo de despliegue ligero: el grafo de menor huella ocupa 45 MB y permite inferencia a 23-25 veces el tiempo real en una RTX 4070 Ti. Con apenas 27 millones de parámetros en el modelo base, es candidato para ejecución en dispositivos, navegador o embedded.

La relevancia actual radica en que ofrece múltiples precisiones cuantizadas con métricas de fidelidad frente al grafo float32, facilitando la selección de precisión según hardware sin tener que convertir el modelo uno mismo. El repositorio pesa 0,8 GB y se publica bajo licencia MIT, lo que permite uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Moonshine) |
| Parametros totales | No disponible (modelo base tiny de Moonshine) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32, fp16, fp8 (E4M3 W8A8), int16 (A16W8), yd-q4sf16 (Youni Dynamic, 4,5 bits medios) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | ONNX (grafos separados por componente y precision, con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento
El modelo base `UsefulSensors/moonshine-tiny` es un transformer encoder-decoder orientado a ASR, de tamano "tiny" (la nomenclatura corresponde al modelo moonshine original). El repositorio ONNX expone grafos por componente (`onnx/{component}_{precision}.onnx`) con pesos externos, e incluye el grafo float32 como referencia junto a las variantes cuantizadas.

Las precisiones publicadas difieren en como se cuantizan pesos y activaciones: `fp8` usa FP8 E4M3 en W8A8 para TensorRT y CUDA; `int16` emplea activaciones int16 y pesos int8 (A16W8) orientado a NPU, CPU, WebNN y WASM; `yd-q4sf16` aplica la cuantizacion propietaria "Youni Dynamic" con 4,5 bits medios y computo float16. El autor indica que variantes que perdian calidad o no aportaban ganancia fueron eliminadas. No se aportan datos de tokens de entrenamiento, composicion del dataset ni fases de RLHF/DPO en la informacion disponible.

## Capacidades
- Reconocimiento automatico de voz (speech-to-text) en ingles (`en`).
- Transcripcion de audio con salida de texto; el pipeline declarado es `automatic-speech-recognition`.
- Inferencia en GPU, CPU, WebGPU y WASM segun la precision seleccionada.
- Ejecucion en navegador mediante `onnxruntime-web` (WebGPU requiere version 1.30 o superior; WASM funciona en ambas versiones).
- Integracion multiplataforma: Python, C++, C# y transformers.js consumen los grafos ONNX directamente.
- No hay informacion sobre tool calling, agentes, vision, audio de salida ni capacidades multilingues adicionales (el modelo esta restringido a ingles).

## Casos de uso
- Subtitulado local en desktop: ejecutar el grafo `fp16` o `yd-q4sf16` con ONNX Runtime en aplicaciones de escritorio para transcribir audio en ingles sin dependencias de nube, aprovechando el rendimiento de 23-25x tiempo real en GPU.
- Transcripcion en navegador: integrar `onnxruntime-web` con WebGPU (1.30+) para dictado o subtitulado en aplicaciones web sin servidor backend, usando `fp32`/`fp16`/`yd-q4sf16`/`int16`.
- Asistentes de voz embebidos: desplegar la variante `int16` (A16W8) en dispositivos con NPU o WebNN donde se requiere baja huella (53 MB) y bajo consumo.
- Pipelines de accesibilidad: transcribir voces grabadas para generar transcripciones de video o podcast en herramientas offline con requisitos de tamaño reducido (grafo de 45-55 MB).
- Prototipado rapido de ASR en produccion: comparar fidelidad y WER entre precisiones directamente usando las metricas del autor (fidelidad frente a float32 y WER evaluado en fleurs-en) antes de fijar una variante.
- Despliegue en servidores TensorRT: usar la variante `fp8` (E4M3 W8A8) para maximizar velocidad (27,4x tiempo real frente a 25,8x de `fp32`) y reducir memoria (389 MB frente a 575 MB).

## Benchmarks y rendimiento

| Precision | Tamano | WER fleurs-en | Fidelidad a fp32 (cosine) | Velocidad (RTX 4070 Ti) | Memoria |
|---|---|---|---|---|---|
| `fp32` | 109 MB | 13,27 % | 1,000 (referencia) | 25,8x tiempo real | 575 MB |
| `fp16` | 55 MB | 13,12 % | 1,000 | 25,6x tiempo real | 471 MB |
| `fp8` | 47 MB | no disponible | 0,995 | 27,4x tiempo real | 389 MB |
| `int16` | 53 MB | no disponible | 1,000 | no disponible | no disponible |
| `yd-q4sf16` | 45 MB | 15,52 % | 0,989 | 23,3x tiempo real | 391 MB |

Mediciones realizadas por el autor en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29. Fidelidad definida como similitud coseno frente a las salidas del grafo float32 en entradas reales (1 = identico). Los datos de memoria corresponden a carga ligera del proceso. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: entre 389 MB (`fp8`) y 575 MB (`fp32`) de memoria de proceso a carga ligera; por tamano de pesos el modelo es extremadamente ligero (45-109 MB).
- GPU recomendadas: cualquier GPU NVIDIA con CUDA; el autor midio en RTX 4070 Ti. Para `fp8` se requiere TensorRT o CUDA con soporte FP8. `int16` apunta a NPU/CPU/WebNN.
- Cabe en cualquier GPU consumer moderna; el pico medido de 575 MB es muy inferior a 8 GB, por lo que tambien corre en GPUs integradas via WASM o CPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, CUDA/TensorRT), `onnxruntime-web` (WebGPU 1.30+ y WASM), transformers.js.
- Latencia y throughput: 25,8x tiempo real (`fp32`, GPU), 25,6x (`fp16`), 27,4x (`fp8`, TensorRT), 23,3x (`yd-q4sf16`); sin datos para `int16`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|---|
| `moonshine-tiny-ONNX` | no disponible | no disponible | en | MIT | ONNX | WER 13,27 % (`fp32`), 15,52 % (`yd-q4sf16`) |
| `UsefulSensors/moonshine-tiny` | no disponible | no disponible | en | MIT | safetensors | referencia del modelo base; WER equivalente en `fp32`/`fp16` |
| Whisper (tiny/small) | no disponible | no disponible | multilingue | MIT | Múltiples (safetensors, ONNX, GGUF) | no disponible en esta ficha |
| wav2vec 2.0 (base) | no disponible | no disponible | en | MIT/Apache | safetensors / PyTorch | no disponible en esta ficha |

Nota: las comparativas con Whisper o wav2vec 2.0 se indican de forma cualitativa; no se dispone de cifras de rendimiento en la informacion proporcionada para cuantificar la comparacion.

## Limitaciones y advertencias
- Solo soporta ingles (`en`); no es valido para transcripcion multilingue.
- El modelo puede presentar alucinaciones o transcripciones incorrectas en audio con ruido, acentos no vistos o vocabulario tecnico; el WER medido en fleurs-en es 13,27 % (`fp32`) y empeora a 15,52 % con `yd-q4sf16`.
- No se dispone de informacion sobre sesgos, dominios evaluados ni tamaños de dataset de entrenamiento.
- La variante `fp8` requiere TensorRT o CUDA con soporte FP8; no es portable a WebGPU ni WASM.
- `int16` no cuenta con metricas de velocidad y memoria publicadas en este repositorio.
- En navegador, usar la importacion `onnxruntime-web/webgpu` (1.30+): la importacion `onnxruntime-web` mantiene el proveedor WebGPU antiguo donde las capas de 8 bits (`yd-q4sf16`) no cargan y algunos grafos `fp16` dan salidas incorrectas.
- La licencia MIT es permisiva y permite uso comercial sin restricciones, siempre que se conserve el aviso de copyright.
- La memoria medida por el autor es a carga ligera y con ONNX Runtime 1.29; batch mayores o el pool de memoria por defecto de ONNX Runtime consumiran mas.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Younicorn/moonshine-tiny-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny
- Modelo original de Moonshine: https://huggingface.co/moonshine-ai/moonshine-tiny

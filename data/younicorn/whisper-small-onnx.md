# Younicorn/whisper-small-ONNX

## Resumen

`whisper-small-ONNX` es una conversión a ONNX de `openai/whisper-small`, el modelo de reconocimiento automático de habla de OpenAI de 244 millones de parámetros. Lo publica el usuario Younicorn (repositorio creado el 12 de diciembre de 2026) y empaqueta en un único repositorio varias precisiones del grafo ONNX: `fp16`, `q8f16` e `int16`, con los pesos externos en ficheros `*.onnx_data` adyacentes.

El objetivo es el despliegue de ASR fuera del stack de PyTorch: cualquier programa con ONNX Runtime (Python, C++, C#, transformers.js) puede cargar los grafos directamente, incluido el navegador mediante onnxruntime-web 1.30 o posterior, con proveedores WebGPU y WASM. Es relevante porque la variante cuantizada `q8f16` ocupa 299 MB y mantiene fidelidad 1.000 respecto al grafo float32 en las pruebas del autor, además de sostener un WER de 7,27 % en fleurs-en frente a contenedores completos de varios gigabytes.

El repositorio, de 3,4 GB en total, incluye empaquetado de todas las precisiones en subrutas `onnx/{component}_{precision}.onnx`, lo que permite distribuir un solo artefacto y elegir la precisión en tiempo de despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer seq2seq con encoder y decoder (Whisper, encoder-decoder con atención) |
| Parámetros totales | 244 M (heredados de openai/whisper-small) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por fragmento (característica estándar de Whisper; no se detalla en la información proporcionada) |
| Tipos de cuantización | `fp16` (pesos float16, compute float16), `q8f16` (pesos 8 bits, compute float16), `int16` (activaciones int16, pesos int8, esquema A16W8) |
| Idiomas soportados | 99 idiomas declarados en la model card (entre ellos en, zh, de, es, ru, fr, ja, pt, it, ar, hi, así como cat, gl, eu, ca, oc, la, entre otros) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); grafo de referencia float32 no publicado (solo fp16, q8f16 e int16) |

## Arquitectura y entrenamiento

Sigue exactamente la arquitectura de `openai/whisper-small`: modelo transformer encoder-decoder con encoder de audio y decoder de texto, entrenado por OpenAI sobre pares audio-transcripción a gran escala y multilingües. La conversión a ONNX no reentrena pesos: el autor no describe ningún proceso de entrenamiento adicional, fine-tuning ni destilación, y la model card solo indica que los grafos derivan de la versión float32 del modelo original.

Las precisiones ofrecidas son: `int16` como A16W8 (activaciones int16 con pesos int8), pensado para NPU, CPU, WebNN y WASM; `fp16` como float16 en pesos y cómputo; y `q8f16` como pesos de 8 bits con cómputo en float16. El autor explica que las variantes que perdían calidad o no aportaban nada se eliminaron, y que el grafo float32 únicamente sirve como referencia — no se publica. En la model card también se documentan particularidades de despliegue: el proveedor WebGPU más antiguo de `onnxruntime-web` no carga las capas de 8 bits y produce salidas incorrectas con algunos grafos `fp16`, por lo que recomienda `onnxruntime-web/webgpu` 1.30 o posterior.

## Capacidades

- Reconocimiento automático de habla multilingüe en 99 idiomas declarados, con salida de transcripción (`automatic-speech-recognition`).
- Identificación de idioma: la model card reporta acierto 100,00 % en fleurs-5 con `fp16` y con `q8f16`.
- Transcripción más allá de 30 segundos mediante fragmentado de audio ("long-fr" en las pruebas del autor).
- Ejecución en entornos heterogéneos: GPU (CUDA), CPU, NPU, WebGPU y WASM.
- Integración directa con aplicaciones nativas vía ONNX Runtime (Python, C++, C#) y aplicaciones web vía transformers.js y onnxruntime-web.
- Carga de todas las precisiones desde un único repositorio, seleccionando la variante en tiempo de despliegue.

## Casos de uso

- Transcripción en el navegador sin backend: cargar el grafo `q8f16` (299 MB) con `onnxruntime-web/webgpu` 1.30 o posterior permite transcribir grabaciones de voz en cliente, sin enviar audio a servidores, con un throughput de ~19,6x tiempo real en GPU según el autor.
- Subtitulado de vídeo multilingüe en pipelines de contenido: el modelo detecta idioma y transcribe en 99 idiomas; los fragmentos de audio de 30 segundos encajan con el formato nativo de Whisper.
- Integración en aplicaciones de escritorio en C++ o C#: ONNX Runtime permite incrustar el grafo en binarios sin arrastrar PyTorch ni dependencias de Python en el bundle final.
- Servicio de transcripción en CPU para entornos donde no hay GPU: la precisión `int16` está orientada a CPU, WebNN y WASM, y el modelo base de 244 M es lo bastante pequeño para correr sin aceleración CUDA.
- Transcripción de audio en dispositivos con NPU: la precisión `int16` (A16W8) está apuntando explícitamente a NPU y WebNN, lo que habilita despliegue en portátiles y móviles con aceleradores dedicados.
- Reconocimiento de idioma previo a enrutamiento: el 100 % de acierto en fleurs-5 documentado con `fp16` y `q8f16` lo hace útil para clasificar el idioma de una grabación antes de asignarla a un equipo o pipeline.
- Integración en pipelines de CI para evaluar quantizaciones: al incluir varias precisiones del mismo modelo en un repositorio, se pueden comparar WER y latencia entre `fp16` y `q8f16` sin exportar múltiples grafos manualmente.

## Benchmarks y rendimiento

Datos publicados en la model card del autor (medidos en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K, con ONNX Runtime 1.29):

| Precisión | Tamaño | Plataformas | Calidad | Fidelidad vs float32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| `fp16` | 485 MB | GPU, CPU, WebGPU, WASM | idioma fleurs-5: 100,00 % · WER fleurs-en: 7,27 % · WER fleurs-fr: 11,94 % · WER long-fr: 14,95 % | 1,000 | 18,5x tiempo real (GPU) | 1.591 MB |
| `q8f16` | 299 MB | GPU, CPU, WebGPU, WASM | idioma fleurs-5: 100,00 % · WER fleurs-en: 7,27 % · WER fleurs-fr: 11,83 % · WER long-fr: 15,22 % | 1,000 | 19,6x tiempo real (GPU) | 1.215 MB |
| `int16` | 399 MB | NPU, CPU, WebNN, WASM | No medido | 1,000 | No medido | No medido |

No se publican resultados de benchmarks sobre el modelo original `openai/whisper-small` en esta información, ni comparativas directas con otros modelos ASR en la model card.

## Requisitos de hardware

- VRAM estimada: el propio autor mide 1.591 MB en `fp16` y 1.215 MB en `q8f16` bajo carga ligera en RTX 4070 Ti; una carga mayor o el pool de memoria por defecto de ONNX Runtime consumirá más.
- GPU recomendadas: el autor ha validado con RTX 4070 Ti (CUDA); cualquier GPU compatible con CUDA y con al menos ~2 GB de VRAM disponible debería bastar para `fp16` o `q8f16` (no se detallan otros modelos).
- Cabe en GPU de consumo: sí, con los requisitos anteriores; `q8f16` (299 MB) es especialmente idóneo para GPUs de gama media.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web 1.30+ (WebGPU y WASM), transformers.js, WebNN (para `int16`), y cualquier runtime ONNX compatible. No se documenta soporte específico de vLLM, llama.cpp ni Ollama.
- Latencia y throughput: 18,5x tiempo real con `fp16` y 19,6x con `q8f16` en GPU según las mediciones del autor; `int16` no tiene medición publicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (WER fleurs-en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/whisper-small-ONNX (`q8f16`) | 244 M | 30 s por ventana (20,5 M tokens de salida según Whisper) | 7,27 % | Apache 2.0 | ONNX, 299 MB |
| openai/whisper-small (PyTorch) | 244 M | 30 s por ventana | No disponible en la información | Apache 2.0 | PyTorch, ~967 MB |
| openai/whisper-base | 74 M | 30 s por ventana | No disponible en la información | Apache 2.0 | PyTorch/ONNX (versiones aparte) |
| openai/whisper-medium | 769 M | 30 s por ventana | No disponible en la información | Apache 2.0 | PyTorch |

Nota: los WER de los modelos comparables no están disponibles en la información proporcionada; la tabla refleja únicamente los datos publicados por el autor de este repositorio.

## Limitaciones y advertencias

- Los benchmarks solo cubren `fp16` y `q8f16`, y sobre fleurs. `int16` no tiene mediciones de calidad, velocidad ni memoria publicadas.
- La conversión a ONNX no introduce fine-tuning ni alineación adicional; hereda los sesgos y errores del encoder original entrenado por OpenAI sobre datos web grandes.
- El grafo float32 de referencia no se publica; la fidelidad 1.000 se mide frente a un grafo que el usuario final no puede descargar para comprobar por sí mismo.
- El autor advierte de que el proveedor WebGPU antiguo de `onnxruntime-web` no carga `q8f16` y da salidas erróneas con algunos grafos `fp16`; es obligatorio usar `onnxruntime-web/webgpu` 1.30 o posterior en navegador.
- La cuantización `int16` apunta a NPU/WebNN, cuyo soporte y resultados dependen del fabricante y del runtime; no se ofrecen mediciones que permitan garantizar su calidad.
- Los consumos de memoria publicados corresponden a carga ligera; con batch mayores o el pool de memoria por defecto de ONNX Runtime, el uso aumentará.
- Licencia Apache 2.0, compatible con uso comercial, sin cláusulas específicas documentadas en la model card.
- El tamaño del repositorio (3,4 GB) incluye todas las precisiones y pesos externos; para un despliegue concreto conviene descargar solo los archivos de la precisión elegida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/whisper-small-ONNX
- Modelo base: https://huggingface.co/openai/whisper-small
- Documentación de onnxruntime-web: https://onnxruntime.ai/docs/tutorials/web/
- Documentación de ONNX Runtime: https://onnxruntime.ai/docs/
- Transformers.js: https://huggingface.co/docs/transformers.js/

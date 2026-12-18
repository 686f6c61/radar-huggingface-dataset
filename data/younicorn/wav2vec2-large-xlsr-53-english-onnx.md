# Younicorn/wav2vec2-large-xlsr-53-english-ONNX

## Resumen

`Younicorn/wav2vec2-large-xlsr-53-english-ONNX` es una conversión a formato ONNX del modelo de reconocimiento automático del habla (ASR) `jonatasgrosman/wav2vec2-large-xlsr-53-english`, un wav2vec2-large fine-tuneado sobre XLSR-53 para inglés. Lo publica el usuario Younicorn y su aportación principal no es un nuevo entrenamiento, sino empaquetar en un único repositorio los grafos ONNX del modelo base en tres precisiones (`fp16`, `q8f16` e `int16`), con pesos externos en ficheros `*.onnx_data`.

El objetivo es el despliegue ubicuo: cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) puede cargar los grafos directamente, incluyendo ejecución en navegador vía WebGPU y WASM con onnxruntime-web 1.30 o superior. El modelo transcribe audio en inglés y está pensado para integrarse en aplicaciones donde no se quiere depender de PyTorch ni de un servidor dedicado.

El repositorio ocupa 1,3 GB e incluye las variantes cuantizadas que el autor consideró que mantenían calidad suficiente; las que perdían fidelidad o no aportaban nada fueron eliminadas. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2-large (transformer encoder sobre representaciones convolucionales de audio), fine-tune de XLSR-53 |
| Parametros totales | no disponible (el modelo base wav2vec2-large ronda los 300 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; ventana dependiente de la duracion del clip, no especificada) |
| Tipos de cuantizacion | fp16, q8f16 (pesos 8-bit, computo fp16), int16 (activaciones int16, pesos int8, A16W8) |
| Idiomas soportados | ingles (`en`) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); un grafo por componente y precision (`onnx/{component}_{precision}.onnx`) |
| Tamano del repositorio | 1,3 GB |
| Libreria | onnx |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo subyacente es `jonatasgrosman/wav2vec2-large-xlsr-53-english`, un wav2vec2-large preentrenado con el esquema XLSR-53 (multilingue) y posteriormente fine-tuneado para reconocimiento de voz en ingles. La arquitectura es la estándar de wav2vec2: un extractor de características convolucional seguido de un encoder transformer que produce representaciones de audio, con una cabeza de clasificación CTC para la transcripción. No hay detalles en la información disponible sobre el número exacto de tokens de entrenamiento, la composición del dataset de fine-tuning ni si se aplicaron técnicas de RLHF o DPO (no aplican habitualmente a ASR CTC).

La aportación de este repositorio es la conversión a ONNX y la cuantización. El autor generó grafos en tres precisiones y midió la fidelidad como similitud coseno de las salidas frente al grafo float32 de referencia sobre entradas reales (1 = idéntico). Según la model card, las variantes que perdían calidad o no aportaban ganancia fueron descartadas, y los grafos float32 de referencia no se publican. Las mediciones se hicieron en una NVIDIA RTX 4070 Ti (12 GB) con CUDA y en un Intel i7-8700K para CPU, usando ONNX Runtime 1.29.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés, con salida de transcripción vía CTC.
- Ejecución en múltiples backends: GPU (CUDA), CPU, WebGPU, WASM, NPU y WebNN según la precisión.
- Carga directa desde ONNX Runtime en Python, C++, C# y transformers.js.
- Ejecución en navegador con onnxruntime-web 1.30 o superior (WebGPU y WASM).
- Tres niveles de precisión para ajustar calidad, tamaño y consumo de memoria.
- No soporta tool calling, agentes, visión, audio generativo ni razonamiento multi-paso: es un modelo puramente de transcripción.

## Casos de uso

- Transcripción de audio en aplicaciones de escritorio: cargar el grafo `fp16` o `q8f16` con ONNX Runtime en Python o C++ para transcribir grabaciones en inglés sin dependencia de PyTorch, con 632 MB o 348 MB de pesos respectivamente.
- Transcripción en el navegador: usar `q8f16` o `fp16` con onnxruntime-web (WebGPU o WASM) para dictado o subtitulado en cliente, evitando enviar audio a un servidor.
- Subtitulado de vídeo en inglés: procesar clips de audio con el grafo `fp16` (7,5 clips/s en GPU según la model card) para generar transcripciones en pipelines de postproducción.
- Integración en dispositivos con NPU: emplear la variante `int16` (A16W8) en hardware con aceleración de red neuronal o WebNN, donde el autor la orienta específicamente.
- Atención al cliente con voz: transcribir llamadas o mensajes de voz en inglés antes de pasarlos a un sistema de análisis o a un LLM, usando `q8f16` para reducir memoria (795 MB en carga ligera).
- Procesamiento por lotes en servidor: desplegar el grafo `fp16` en un servicio ONNX Runtime con CUDA para transcribir lotes de audio en inglés con throughput medido de 7,5 clips/s en una RTX 4070 Ti.
- Aplicaciones embebidas o de bajo consumo: la variante `int16` reduce el tamaño a 356 MB y está pensada para CPU, NPU, WebNN y WASM, útil en entornos sin GPU.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (WER en Common Voice, FLEURS, etc.). Sí incluye métricas de fidelidad y rendimiento de las conversiones ONNX medidas por el autor:

| Precision | Tamano | Ejecuta en | Calidad (similitud coseno vs float32, %) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 632 MB | GPU, CPU, WebGPU, WASM | 99,73 | 7,5 clips/s (GPU) | 1.065 MB |
| q8f16 | 348 MB | GPU, CPU, WebGPU, WASM | 99,29 | 7,1 clips/s (GPU) | 795 MB |
| int16 | 356 MB | NPU, CPU, WebNN, WASM | 98,75 | no disponible | no disponible |

La calidad se midió como similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = idéntico). La memoria corresponde al proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más. Las celdas vacías de velocidad y memoria para `int16` indican que no se midieron en las condiciones de esa precisión.

## Requisitos de hardware

- VRAM/memoria estimada: 1.065 MB de proceso en carga ligera con `fp16`; 795 MB con `q8f16`; `int16` sin medición publicada (tamaño de pesos 356 MB).
- GPU recomendadas: el autor midió en una NVIDIA RTX 4070 Ti (12 GB) con CUDA; cabe holgadamente en GPUs consumer con 8 GB o más en `fp16` y `q8f16`.
- CPU: probado en un Intel i7-8700K; `int16` está orientado a CPU, NPU, WebNN y WASM.
- Navegador: WebGPU y WASM requieren onnxruntime-web 1.30 o superior; con el import `onnxruntime-web` antiguo las capas de 8 bits (`q8f16`) no cargan y algunos grafos `fp16` dan salidas incorrectas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, onnxruntime-web (WebGPU/WASM), WebNN. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR ONNX).
- Throughput medido: 7,5 clips/s (GPU) con `fp16` y 7,1 clips/s (GPU) con `q8f16` en RTX 4070 Ti. Latencia por clip no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/wav2vec2-large-xlsr-53-english-ONNX | no disponible (base wav2vec2-large) | no disponible | fidelidad 98,75-99,73 % vs float32; 7,1-7,5 clips/s GPU | apache-2.0 | ONNX en HF |
| jonatasgrosman/wav2vec2-large-xlsr-53-english | no disponible (base wav2vec2-large) | no disponible | no disponible en la informacion | apache-2.0 | PyTorch en HF |
| Whisper (variantes) | no disponible en la informacion | no disponible | no disponible en la informacion | MIT (segun conocimiento general, no confirmado aqui) | multiples formatos |

La comparación directa con Whisper u otros ASR no está respaldada por datos en la información proporcionada; solo se confirma que este repositorio es una conversión ONNX del modelo de jonatasgrosman, por lo que su calidad de transcripción es la del modelo base, no medida aquí en términos de WER.

## Limitaciones y advertencias

- Solo inglés: el modelo está fine-tuneado para `en`; no transcribe otros idiomas.
- No se publican métricas de WER ni benchmarks ASR estándar; la calidad solo se reporta como fidelidad frente al grafo float32, no como precisión de transcripción.
- Los grafos float32 de referencia no se publican, por lo que no se puede reproducir la comparación de fidelidad desde el repositorio.
- En navegador, usar el import `onnxruntime-web` antiguo provoca fallos con `q8f16` y salidas incorrectas en algunos grafos `fp16`; es obligatorio onnxruntime-web 1.30 o superior para WebGPU.
- La memoria medida es en carga ligera; lotes grandes o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- La variante `int16` no tiene mediciones publicadas de velocidad ni memoria.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `jonatasgrosman/wav2vec2-large-xlsr-53-english` y de los datasets usados en su entrenamiento (Common Voice 6.0, robust-speech-event) si se redistribuye o se usa en producción.
- Riesgo de alucinación propio de ASR CTC en audio ruidoso o con acentos no vistos; no hay datos en la información sobre sesgos específicos.
- El repositorio tiene pocas descargas (86) y 0 likes en el momento de la consulta; es una conversión de terceros, no oficial del autor del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/wav2vec2-large-xlsr-53-english-ONNX
- Modelo base: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-english

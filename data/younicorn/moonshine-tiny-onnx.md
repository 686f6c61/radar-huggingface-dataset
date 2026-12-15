# Younicorn/moonshine-tiny-ONNX

## Resumen

`Younicorn/moonshine-tiny-ONNX` es una conversión a formato ONNX del modelo de reconocimiento automático del habla (ASR) `UsefulSensors/moonshine-tiny`, publicada por el usuario Younicorn. El repositorio reúne en un único lugar los grafos ONNX del modelo en varias precisiones (`fp16`, `fp32`, `fp8`, `int16` y una cuantización dinámica propietaria `yd-q4sf16`), de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js, WebGPU o WASM) puede cargarlos directamente sin depender de frameworks específicos de PyTorch.

El interés de esta publicación es práctico: ofrece una alternativa lista para desplegar en entornos de inferencia heterogéneos (GPU CUDA, CPU, NPU, navegador) con pesos externos junto a cada grafo y métricas de calidad, velocidad y memoria medidas por el autor. El modelo base es un ASR ligero orientado a transcripción de voz en inglés, con un tamaño de repositorio de 0,7 GB y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR; el repositorio distribuye grafos ONNX del modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp32, fp8 (E4M3, W8A8), int16 (A16W8), yd-q4sf16 (4,5 bits de media, cómputo fp16) |
| Idiomas soportados | inglés (evaluado en fleurs-en); no se detallan otros |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo base `UsefulSensors/moonshine-tiny` ni sus datos de entrenamiento; solo indica que se trata de una conversión a ONNX del modelo original. Cada componente se publica como `onnx/{component}_{precision}.onnx` acompañado de sus pesos externos `*.onnx_data`, y el autor señala que se publica también el grafo `fp32` de referencia a partir del cual se generan las demás precisiones.

Las precisiones incluidas y sus características declaradas son: `fp16` (pesos y cómputo float16), `fp32` (pesos y cómputo float32), `fp8` (pesos y activaciones FP8 E4M3, W8A8), `int16` (activaciones int16 y pesos int8, A16W8) y `yd-q4sf16` ("Youni Dynamic": 4,5 bits de media con cómputo float16). El autor indica que las variantes que perdían calidad o no aportaban ganancia fueron eliminadas.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en inglés.
- Ejecución mediante ONNX Runtime en múltiples backends: GPU con CUDA, CPU, NPU, WebGPU y WASM.
- Carga directa desde Python, C++, C# y transformers.js.
- Selección de precisión según el hardware disponible (fp16/fp32 para máxima fidelidad, fp8 para TensorRT/CUDA, int16 para NPU/CPU/WebNN, yd-q4sf16 para mínimo tamaño).
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes.

## Casos de uso

- Transcripción de audio en servidor con GPU: cargando el grafo `fp16` o `fp32` en ONNX Runtime con CUDA se obtiene una velocidad declarada de 25,6-25,8 veces el tiempo real, adecuada para procesar lotes de audio en pipelines de subtitulado.
- Despliegue en navegador: los grafos `fp16`, `fp32`, `int16` y `yd-q4sf16` pueden ejecutarse en WebGPU o WASM, lo que permite transcripción local en aplicaciones web sin enviar audio a un servidor.
- Inferencia en dispositivos con NPU: la precisión `int16` (A16W8) está pensada para NPU, CPU, WebNN y WASM, útil en portátiles o equipos embebidos con acelerador neuronal.
- Optimización con TensorRT: la precisión `fp8` (W8A8) está orientada a TensorRT y CUDA, con una ganancia declarada de 27,4 veces el tiempo real y 389 MB de memoria, para entornos de producción con GPU NVIDIA.
- Aplicaciones de bajo consumo de memoria: `yd-q4sf16` ocupa 45 MB y consume 391 MB en carga ligera, apto para contenedores o servicios con límites estrictos de RAM.
- Integración en aplicaciones de escritorio multiplataforma: al ser ONNX, puede embeberse en programas C++ o C# sin dependencias de PyTorch, por ejemplo en herramientas de dictado o accesibilidad.

## Benchmarks y rendimiento

Datos medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 55 MB | GPU, CPU, WebGPU, WASM | WER fleurs-en: 13,12 % | 25,6x tiempo real (GPU) | 471 MB |
| fp32 | 109 MB | GPU, CPU, WebGPU, WASM | WER fleurs-en: 13,27 % | 25,8x tiempo real (GPU) | 575 MB |
| fp8 | 47 MB | TensorRT, CUDA | fidelidad a float32: 0,995 | 27,4x tiempo real | 389 MB |
| int16 | 109 MB | NPU, CPU, WebNN, WASM | fidelidad a float32: 1,000 | no disponible | no disponible |
| yd-q4sf16 | 45 MB | GPU, CPU, WASM | WER fleurs-en: 15,52 % | 23,3x tiempo real (GPU) | 391 MB |

Notas del autor: la fidelidad es la similitud coseno de las salidas frente al grafo float32 en entradas reales (1 = idéntico); la memoria corresponde a la carga ligera del proceso; el tamaño es lo que carga un programa (decodificador fusionado o su par dividido, no ambos). La velocidad y memoria de `fp8` son su ganancia sobre `fp16` en TensorRT aplicada a la fila `fp16`.

## Requisitos de hardware

- VRAM/RAM estimada: entre 389 MB (`fp8`) y 575 MB (`fp32`) en carga ligera según las mediciones del autor; un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementa el consumo.
- GPU recomendadas: el autor midió con una RTX 4070 Ti (12 GB); `fp8` requiere TensorRT o CUDA.
- Cabe en GPU de consumo: sí, con menos de 1 GB de memoria en carga ligera según los datos publicados.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, WASM, WebNN, TensorRT.
- Latencia y throughput: 23,3-27,4 veces el tiempo real en GPU según la precisión; no se publican datos de latencia absoluta ni de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/moonshine-tiny-ONNX | no disponible | no disponible | WER fleurs-en 13,12 % (fp16) | MIT | Hugging Face (ONNX) |
| UsefulSensors/moonshine-tiny | no disponible | no disponible | no disponible en la informacion | MIT | Hugging Face (modelo base) |

No se dispone de datos de otros modelos ASR comparables en la información proporcionada.

## Limitaciones y advertencias

- La información disponible no documenta sesgos del modelo base ni su comportamiento fuera del inglés.
- Riesgo de alucinación en transcripción: no se publican métricas de errores de inserción ni evaluaciones en audio ruidoso o con acentos.
- La cuantización `yd-q4sf16` degrada el WER de 13,12 % a 15,52 % en fleurs-en; `fp8` e `int16` solo reportan fidelidad coseno, no WER.
- Las mediciones de velocidad y memoria provienen de un único equipo (RTX 4070 Ti e i7-8700K) y pueden no extrapolarse a otro hardware.
- El repositorio tiene 33 descargas y 0 likes, sin pipeline declarado; es una conversión de terceros, no una publicación oficial del autor del modelo base.
- Licencia MIT: permite uso comercial, pero conviene verificar los términos del modelo base `UsefulSensors/moonshine-tiny`.

## Enlaces

- https://huggingface.co/Younicorn/moonshine-tiny-ONNX
- https://huggingface.co/UsefulSensors/moonshine-tiny
- https://huggingface.co/moonshine-ai/moonshine-tiny

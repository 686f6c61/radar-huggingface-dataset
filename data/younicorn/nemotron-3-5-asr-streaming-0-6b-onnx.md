# Younicorn/nemotron-3.5-asr-streaming-0.6b-ONNX

## Resumen

Repositorio de grafos ONNX cuantizados del modelo de reconocimiento automático del habla (ASR) en streaming `nvidia/nemotron-3.5-asr-streaming-0.6b`, publicado por el usuario Younicorn. El modelo base es un sistema ASR de NVIDIA con 0,6 mil millones de parámetros diseñado para transcripción en tiempo real. Este repositorio empaqueta en un único lugar todas las precisiones disponibles (`fp16`, `int16`, `q8f16` y `yd-q4sf16`) para su uso directo con ONNX Runtime desde Python, C++, C#, WebGPU, WASM o transformers.js.

La relevancia de esta conversión radica en que permite desplegar el modelo en hardware muy diverso: desde GPU de consumo (RTX 4070 Ti) hasta CPU, NPU y navegador, con tamaños que van de 508 MB a 1.277 MB. Incluye métricas medidas de WER (Word Error Rate) sobre datasets Fleurs en inglés y francés, así como velocidad y consumo de memoria en condiciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base ASR en streaming; grafos ONNX con componentes separados y decodificador) |
| Parametros totales | 0,6 mil millones (según nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de audio en streaming) |
| Tipos de cuantizacion | fp16, int16 (activaciones int16 / pesos int8, A16W8), q8f16 (pesos 8 bits, cómputo fp16), yd-q4sf16 (Youni Dynamic, 4,5 bits de media, cómputo fp16) |
| Idiomas soportados | no disponibles (se reportan métricas en inglés y francés) |
| Licencia | other — base-model-licence (licencia del modelo base de NVIDIA) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

No se dispone en la información proporcionada de detalles sobre la arquitectura interna del modelo base, los datos de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de RLHF o DPO. El repositorio documenta que el modelo se organiza en varios componentes (`onnx/{component}_{precision}.onnx`), incluyendo un decodificador fusionado o su par dividido, y que existe un componente `joint` ausente en la variante `yd-q4sf16`.

La innovación técnica principal de este repositorio es el esquema de cuantización Youni Dynamic (`yd-q4sf16`), que logra una media de 4,5 bits manteniendo cómputo en float16, con una fidelidad de 0,958 en similitud coseno respecto al grafo float32 de referencia. Los grafos float32 de referencia no se publican; las variantes que perdían calidad o no aportaban ganancias fueron eliminadas.

## Capacidades

- Transcripción de audio en streaming (reconocimiento automático del habla).
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, WebGPU, WASM y transformers.js.
- Soporte de distintas precisiones según el hardware objetivo: GPU (CUDA), CPU, NPU, WebNN y WASM.
- Transcripción de audio largo (se reportan métricas en `long-fr`).
- Capacidad multilingüe: se reportan métricas en inglés y francés; no se confirma el conjunto completo de idiomas.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes ni visión.

## Casos de uso

- Transcripción en tiempo real en aplicaciones de escritorio: el grafo `fp16` ejecuta 16,6 runs/s en GPU (RTX 4070 Ti) con 1.577 MB de memoria, adecuado para dictado o subtitulado en vivo.
- Despliegue en navegador: las variantes `fp16`, `q8f16` y `yd-q4sf16` son compatibles con WebGPU y WASM, lo que permite transcripción local en aplicaciones web sin servidor.
- Inferencia en CPU sin GPU: la variante `int16` (915 MB) está pensada para NPU, CPU, WebNN y WASM, útil en entornos de servidor sin acelerador.
- Dispositivos con memoria limitada: `yd-q4sf16` ocupa 508 MB en disco y 851 MB en memoria, viable en equipos con menos de 1 GB disponible para el modelo.
- Integración en pipelines C++/C#: los grafos ONNX se cargan directamente en aplicaciones nativas sin dependencias de Python.
- Procesamiento de audio largo: la métrica `long-fr` (WER 13,09 % en fp16) indica uso en transcripción de grabaciones extensas, como reuniones o entrevistas.
- Sistemas embebidos con NPU: la variante `int16` está orientada a aceleradores NPU y WebNN, para dispositivos de borde.

## Benchmarks y rendimiento

Métricas medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Calidad | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 1.277 MB | fleurs-en WER 12,57 %; fleurs-fr WER 8,34 %; long-fr WER 13,09 % | 16,6 runs/s (GPU) | 1.577 MB |
| int16 | 915 MB | fleurs-en WER 12,66 %; fleurs-fr WER 8,46 %; long-fr WER 13,25 % | no disponible | no disponible |
| q8f16 | 772 MB | fleurs-en WER 12,48 %; fleurs-fr WER 8,46 %; long-fr WER 13,24 % | 15,3 runs/s (GPU) | 1.093 MB |
| yd-q4sf16 | 508 MB | fidelidad a float32: 0,958 (similitud coseno) | 16,8 runs/s (GPU) | 851 MB |

Un "run" corresponde a una llamada de todos los componentes sobre entradas grabadas. Los valores vacíos no fueron medidos en las condiciones propias de esa precisión.

## Requisitos de hardware

- VRAM/memoria estimada: 1.577 MB (`fp16`), 1.093 MB (`q8f16`), 851 MB (`yd-q4sf16`); `int16` no reporta memoria medida (tamaño en disco 915 MB).
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) es la referencia medida; cualquier GPU con CUDA y al menos 2 GB de VRAM libre debería poder ejecutar `fp16`.
- Cabe en GPU de consumo: sí, todas las variantes caben en GPU de gama media y alta; incluso `fp16` requiere menos de 2 GB de memoria.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebGPU, WASM, WebNN), transformers.js; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 16,6 runs/s (`fp16`), 15,3 runs/s (`q8f16`) y 16,8 runs/s (`yd-q4sf16`) en GPU; `int16` sin medición de velocidad.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. La comparativa natural sería con el modelo base `nvidia/nemotron-3.5-asr-streaming-0.6b` en su formato original, pero no se dispone de sus métricas ni de su tamaño para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La licencia es `other` y remite a la licencia del modelo base de NVIDIA (`base-model-licence`); es necesario revisar los términos de uso comercial en el repositorio del modelo base antes de desplegar en producción.
- La variante `yd-q4sf16` no incluye el componente `joint`; para ese componente hay que usar la versión `fp16`.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la fidelidad reportada desde cero.
- Las métricas de calidad solo cubren inglés y francés; el rendimiento en otros idiomas no está documentado.
- El WER en audio largo (13,09 % en fp16) es superior al de audio corto, lo que indica degradación en grabaciones extensas.
- La memoria reportada corresponde a una carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.
- No se documentan sesgos del modelo, riesgo de alucinación ni limitaciones específicas de contexto.
- El repositorio tiene 33 descargas y 0 likes, sin validación comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/nemotron-3.5-asr-streaming-0.6b-ONNX
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Licencia del modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b

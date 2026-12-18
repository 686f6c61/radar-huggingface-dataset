# Younicorn/whisper-base-ONNX

## Resumen

whisper-base-ONNX es una colección de grafos ONNX del modelo de reconocimiento automático de voz openai/whisper-base, publicada por el usuario Younicorn. El repositorio reúne en un mismo lugar varias precisiones del modelo (fp16, q8f16, fp8 e int16) para que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlas directamente, tanto en servidor como en navegador mediante WebGPU o WASM.

El modelo base es Whisper base, un transformer encoder-decoder de OpenAI entrenado para transcripción y traducción de voz a texto. Esta versión no altera la arquitectura ni reentrena: su valor está en la distribución de pesos cuantizados y optimizados para inferencia en distintos entornos de ejecución. La licencia Apache 2.0 heredada del modelo original permite uso comercial.

Es relevante ahora porque la inferencia de ASR en el borde (navegador, CPU, NPU) exige formatos portables y cuantizados; este repositorio ofrece variantes medidas con métricas concretas de WER, velocidad y memoria, lo que facilita elegir la precisión adecuada sin reexportar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base) |
| Parametros totales | no disponible (modelo base Whisper base, ~74 M segun la documentacion publica de OpenAI) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper base usa ventanas de audio de 30 s) |
| Tipos de cuantizacion | fp16, q8f16 (pesos 8 bits, computo fp16), fp8 E4M3 (W8A8), int16 (activaciones int16, pesos int8, A16W8) |
| Idiomas soportados | 99 idiomas listados en la model card (en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Whisper base de OpenAI: un transformer encoder-decoder diseñado para procesar espectrogramas de audio de 30 segundos y generar transcripciones o traducciones. El repositorio no incluye información sobre el entrenamiento original (número de tokens, composición del dataset, uso de RLHF o DPO); esos datos pertenecen al modelo base openai/whisper-base y no se detallan en la model card.

La innovación técnica de esta publicación es la exportación a ONNX en múltiples precisiones, con pesos externos al lado de cada grafo (`onnx/{componente}_{precision}.onnx`). Se documentan cuatro variantes: `fp16` (pesos y cómputo float16), `q8f16` (pesos de 8 bits con cómputo float16), `fp8` (FP8 E4M3 en pesos y activaciones, W8A8) e `int16` (activaciones int16 con pesos int8, A16W8). Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas. Los grafos float32 de referencia no se publican. En `fp8` no existe `decoder_with_past_model`, por lo que debe tomarse el de `fp16`.

## Capacidades

- Reconocimiento automático de voz (transcripción) en 99 idiomas.
- Traducción de voz a texto al inglés (capacidad heredada de Whisper).
- Ejecución con ONNX Runtime en Python, C++, C#, transformers.js y entornos web.
- Soporte de WebGPU y WASM en navegador con onnxruntime-web 1.30 o posterior (importando `onnxruntime-web/webgpu` y creando la sesión con `executionProviders: ["webgpu"]`).
- Ejecución en GPU (CUDA, TensorRT), CPU, NPU y WebNN según la precisión elegida.
- No se documentan capacidades de tool calling, agentes, visión, audio de salida ni modo de razonamiento.

## Casos de uso

- Transcripción en navegador sin servidor: cargando el grafo `q8f16` o `fp16` con onnxruntime-web y WebGPU, una aplicación web puede transcribir audio del usuario localmente, sin enviar datos a la nube, con 105 MB o 146 MB de pesos respectivamente.
- Subtitulado de vídeo en tiempo real: con una velocidad de 38,7 a 44,8 veces tiempo real en GPU (RTX 4070 Ti), el modelo puede generar subtítulos para directos o grabaciones con margen amplio sobre el tiempo de reproducción.
- Aplicaciones de escritorio multiplataforma: al estar en ONNX con pesos externos, puede integrarse en clientes C++, C# o Python que ya usen ONNX Runtime, sin dependencias de PyTorch.
- Dictado por voz en dispositivos con NPU: la variante `int16` (A16W8, 289 MB) está pensada para NPU, CPU, WebNN y WASM, lo que permite dictado local en portátiles y móviles compatibles.
- Procesamiento por lotes en servidor con TensorRT: la variante `fp8` (78 MB, 663 MB de memoria de proceso) ofrece la mayor reducción de memoria y velocidad sobre `fp16` en TensorRT, adecuada para pipelines de transcripción masiva.
- Transcripción multilingüe de contenido diverso: con 99 idiomas soportados, puede emplearse en plataformas de atención al cliente o archivos de audio que mezclan idiomas (español, inglés, catalán, etc.).
- Integración en pipelines de accesibilidad: generación de transcripciones para contenido educativo o institucional ejecutándose en CPU con `q8f16` o `int16`, sin GPU dedicada.

## Benchmarks y rendimiento

Datos medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 146 MB | GPU, CPU, WebGPU, WASM | fleurs-en WER 11,15 %; fleurs-fr WER 25,10 %; long-fr WER 30,54 % | 38,7x tiempo real (GPU) | 755 MB |
| `q8f16` | 105 MB | GPU, CPU, WebGPU, WASM | fleurs-en WER 11,34 %; fleurs-fr WER 25,63 %; long-fr WER 30,63 % | 44,8x tiempo real (GPU) | 721 MB |
| `fp8` | 78 MB | TensorRT, CUDA | fidelidad a float32: 0,996 (coseno) | 39,1x tiempo real | 663 MB |
| `int16` | 289 MB | NPU, CPU, WebNN, WASM | fidelidad a float32: 0,999 | no medido | no medido |

Notas del autor: la memoria corresponde al proceso en carga ligera (lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más); el tamaño es lo que carga un programa (decoder fusionado o su par dividido, no ambos). La velocidad y memoria de `fp8` son su ganancia sobre `fp16` en TensorRT aplicada a la fila `fp16`. No hay resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: entre 663 MB y 755 MB de memoria de proceso en carga ligera según la precisión (`fp8` 663 MB, `q8f16` 721 MB, `fp16` 755 MB); `int16` no medido.
- GPU recomendadas: RTX 4070 Ti (12 GB) es la referencia medida; cualquier GPU NVIDIA con CUDA o TensorRT es apta para `fp16`, `q8f16` y `fp8`.
- Cabe en GPU de consumo: sí, con menos de 1 GB de memoria de proceso; también en CPU (i7-8700K medido) y en NPU/WebNN con `int16`.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), onnxruntime-web con WebGPU o WASM (versión 1.30 o posterior para WebGPU), TensorRT y CUDA para `fp8`.
- Latencia y throughput: 38,7x tiempo real (`fp16`), 44,8x tiempo real (`q8f16`) y 39,1x tiempo real (`fp8`) en GPU RTX 4070 Ti; `int16` sin datos de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-base-ONNX (este) | Whisper base (~74 M, no confirmado en la ficha) | ventanas de 30 s (no disponible) | fleurs-en WER 11,15 % (`fp16`) | apache-2.0 | Hugging Face, formatos ONNX cuantizados |
| openai/whisper-base | ~74 M | ventanas de 30 s | no disponible en esta ficha | apache-2.0 | Hugging Face, pesos PyTorch/safetensors |
| Otras variantes ONNX de Whisper base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a formato y licencia.

## Limitaciones y advertencias

- El modelo hereda los sesgos y errores de Whisper base; no se documentan evaluaciones de sesgo en esta ficha.
- Riesgo de alucinación en audio con ruido, silencios largos o idiomas poco representados, comportamiento conocido en la familia Whisper.
- El WER en francés (25,10 % en fleurs-fr y 30,54 % en long-fr con `fp16`) indica que el rendimiento varía mucho según el idioma; no hay métricas publicadas para español.
- `fp8` no incluye `decoder_with_past_model`; hay que usar el de `fp16`, lo que complica el despliegue si se busca un único grafo.
- En navegador, el import `onnxruntime-web` antiguo no carga las capas de 8 bits (`q8f16`) y algunos grafos `fp16` dan salidas incorrectas; es obligatorio onnxruntime-web 1.30 o posterior con `onnxruntime-web/webgpu`.
- Los grafos float32 de referencia no se publican, lo que limita la reproducibilidad de las métricas de fidelidad.
- La memoria medida es en carga ligera; lotes mayores o el pool por defecto de ONNX Runtime incrementan el consumo.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de atribución del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/whisper-base-ONNX
- Modelo base: https://huggingface.co/openai/whisper-base
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.

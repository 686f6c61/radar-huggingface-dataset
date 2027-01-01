# Younicorn/ast-finetuned-audioset-10-10-0.4593-ONNX

## Resumen

Repositorio de grafos ONNX cuantizados del modelo Audio Spectrogram Transformer (AST) `ast-finetuned-audioset-10-10-0.4593`, derivado de `onnx-community/ast-finetuned-audioset-10-10-0.4593-ONNX` y publicado por el usuario Younicorn. El modelo original es un transformer de visión aplicado a espectrogramas de audio, afinado sobre AudioSet para clasificación de eventos sonoros (527 clases), y aquí se distribuye en múltiples precisiones (fp16, q8f16, fp8, int16, q8 y una cuantización dinámica propia de 4 bits) dentro de un único repositorio.

La relevancia práctica está en que permite ejecutar clasificación de audio en CPU, GPU, NPU, WebGPU y WASM con ONNX Runtime, sin dependencias de PyTorch. El repositorio ocupa 0,7 GB y cada variante individual pesa entre 60 MB y 173 MB, lo que lo hace apto para despliegue en navegador y en dispositivos con recursos limitados. No se declaran idiomas soportados ni datos de parámetros en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio Spectrogram Transformer (AST), transformer sobre espectrogramas de audio |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, q8f16, fp8 (E4M3, W8A8), int16 (A16W8), q8 (int8 dinamico), yd-q4mf16 (4,85 bits de media) |
| Idiomas soportados | no disponible |
| Licencia | other (base-model-licence, la del modelo base) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es un Audio Spectrogram Transformer: un transformer de tipo ViT que opera sobre espectrogramas de audio en lugar de imágenes, afinado sobre AudioSet (527 clases de eventos sonoros). Los detalles concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO, hiperparámetros) no están disponibles en la información proporcionada.

La innovación de este repositorio es de despliegue, no de arquitectura: se publican grafos ONNX en seis precisiones medidas sobre una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29. Las variantes `q8f16`, `int16`, `q8`, `fp8` y `yd-q4mf16` mantienen una fidelidad de 1,000 (similitud coseno frente al grafo float32) y solo `yd-q4mf16` pierde 0,67 puntos de precisión top-1 en ESC-50 (58,00 % frente a 58,67 %). Los grafos float32 de referencia no se publican, y las variantes que perdían calidad o no aportaban ganancia fueron eliminadas.

## Capacidades

- Clasificación de eventos sonoros en 527 clases de AudioSet (pipeline `audio-classification`).
- Inferencia en ONNX Runtime desde Python, C++, C# y `transformers.js`.
- Ejecución en navegador mediante `onnxruntime-web` 1.30 o superior con el proveedor WebGPU (`onnxruntime-web/webgpu`), y también en WASM.
- Ejecución en NPU con la variante `int16` (A16W8) y en TensorRT/CUDA con `fp8`.
- No se declaran capacidades de generación de texto, tool calling, agentes ni multilingüismo; el modelo es exclusivamente de clasificación de audio.

## Casos de uso

- **Detección de eventos sonoros en tiempo real en el navegador**: la variante `q8` (90 MB, 292 MB de memoria) o `q8f16` (94 MB, 535 MB) pueden ejecutarse con `onnxruntime-web` en WebGPU sin backend, útil para aplicaciones web que etiquetan audio del micrófono.
- **Monitorización acústica en dispositivos embebidos**: `int16` (91 MB) está pensado para NPU y WebNN, adecuado para clasificar sonidos ambientales en hardware de bajo consumo.
- **Servicio de clasificación por lotes en CPU**: `q8` corre a 1,6 clips/s en un i7-8700K con 292 MB de memoria, suficiente para procesado offline de archivos de audio en servidores sin GPU.
- **Procesado masivo en GPU**: `fp16` alcanza 93,7 clips/s en una RTX 4070 Ti con 641 MB de memoria, apto para indexar grandes catálogos de audio.
- **Despliegue de alta eficiencia con TensorRT**: `fp8` (88 MB) ofrece 86,3 clips/s con 440 MB de memoria en TensorRT/CUDA, con fidelidad 1,000 frente a float32.
- **Aplicaciones de accesibilidad**: etiquetado de sonidos ambientales para subtitulado o alertas en tiempo real en dispositivos de usuario final, apoyándose en la variante más ligera (`yd-q4mf16`, 60 MB).

## Benchmarks y rendimiento

Los únicos datos publicados son mediciones de precisión en ESC-50 (top-1, %) y métricas de despliegue sobre RTX 4070 Ti e i7-8700K:

| Precision | Tamano | Calidad (ESC-50 top-1, %) | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 173 MB | 58,67 | 1,000 | 93,7 clips/s (GPU) | 641 MB |
| q8f16 | 94 MB | 58,67 | 1,000 | 90,9 clips/s (GPU) | 535 MB |
| fp8 | 88 MB | 57,67 | 1,000 | 86,3 clips/s | 440 MB |
| int16 | 91 MB | 58,67 | 1,000 | no disponible | no disponible |
| q8 | 90 MB | 58,67 | 1,000 | 1,6 clips/s (CPU) | 292 MB |
| yd-q4mf16 | 60 MB | 58,00 | 1,000 | 89,9 clips/s (GPU) | 461 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al tratarse de un modelo de audio.

## Requisitos de hardware

- VRAM: entre 292 MB y 641 MB de memoria de proceso según la variante, en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) validada por el autor; cualquier GPU con CUDA para `fp16`/`q8f16`/`yd-q4mf16`, TensorRT o CUDA para `fp8`.
- Cabe en GPU de consumo: sí, todas las variantes (60-173 MB) caben en tarjetas de gama media y en iGPU con WebGPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), `onnxruntime-web` 1.30+ con WebGPU o WASM, WebNN y NPU con `int16`.
- Latencia y throughput: 93,7 clips/s (`fp16` GPU), 90,9 clips/s (`q8f16`), 89,9 clips/s (`yd-q4mf16`), 86,3 clips/s (`fp8` en TensorRT), 1,6 clips/s (`q8` en CPU i7-8700K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad ESC-50 top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ast-finetuned-audioset-10-10-0.4593-ONNX (este repo) | no disponible | no disponible | 58,00-58,67 % | other (base-model-licence) | ONNX, 6 precisiones |
| onnx-community/ast-finetuned-audioset-10-10-0.4593-ONNX (modelo base) | no disponible | no disponible | no disponible | no disponible | ONNX |
| Otras variantes de AudioSet/AST | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- El modelo solo realiza clasificación de audio; no genera texto ni admite instrucciones.
- La licencia es `other` (base-model-licence) y remite a la del modelo base; las condiciones de uso comercial no están detalladas en la información disponible y deben consultarse en el enlace de licencia.
- Los grafos float32 de referencia no se publican, por lo que no es posible verificar la fidelidad frente al original sin reconstruirlos.
- En navegador, la importación simple de `onnxruntime-web` mantiene el proveedor WebGPU antiguo: las capas de 8 bits (`q8f16`, `yd-q4mf16`) no cargan y algunos grafos `fp16` producen salidas incorrectas; es necesario `onnxruntime-web/webgpu` 1.30 o superior.
- La variante `fp8` requiere TensorRT o CUDA; no funciona en CPU ni en WebGPU.
- La variante `q8` en CPU es muy lenta (1,6 clips/s), inadecuada para tiempo real en ese entorno.
- No hay información sobre sesgos, riesgo de alucinación ni cobertura idiomática del modelo.
- Las medidas de memoria corresponden a carga ligera; en producción con lotes grandes o pools por defecto el consumo aumenta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/ast-finetuned-audioset-10-10-0.4593-ONNX
- Modelo base: https://huggingface.co/onnx-community/ast-finetuned-audioset-10-10-0.4593-ONNX
- Licencia (enlace declarado): https://huggingface.co/onnx-community/ast-finetuned-audioset-10-10-0.4593-ONNX

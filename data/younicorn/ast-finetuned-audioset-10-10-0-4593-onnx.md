# Younicorn/ast-finetuned-audioset-10-10-0.4593-ONNX

## Resumen

`Younicorn/ast-finetuned-audioset-10-10-0.4593-ONNX` es un repositorio de grafos ONNX cuantizados del modelo Audio Spectrogram Transformer (AST) `onnx-community/ast-finetuned-audioset-10-10-0.4593-ONNX`, afinado sobre AudioSet (10.10, mAP 0.4593) para clasificación de eventos sonoros. Lo publica el usuario Younicorn y su valor principal es reunir en un único repositorio todas las precisiones de cuantización (fp16, q8f16, fp8, int16, q8 y una variante propia llamada `yd-q4mf16`), de modo que cualquier programa de ONNX Runtime pueda cargarlas directamente.

El modelo resuelve la tarea de audio classification (etiquetado de eventos acústicos a partir de espectrogramas) con un tamaño muy reducido: los grafos publicados ocupan entre 60 MB y 173 MB, frente a los 0,7 GB del repositorio completo. La variante `yd-q4mf16` comprime a 4,85 bits de media manteniendo 58,00 % de top-1 en ESC-50, muy cerca del 58,67 % de la referencia fp16.

Es relevante ahora porque la cuantización está medida y documentada por el autor sobre hardware concreto (RTX 4070 Ti de 12 GB e Intel i7-8700K con ONNX Runtime 1.29), e incluye rutas de despliegue en navegador mediante WebGPU y WASM, lo que habilita clasificación de audio en cliente sin servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio Spectrogram Transformer (AST), transformer de visión aplicado a espectrogramas de audio |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (ventana de audio de entrada no especificada en la información) |
| Tipos de cuantizacion | fp16, q8f16, fp8 (E4M3, W8A8), int16 (A16W8), q8 (int8 dinámico), yd-q4mf16 (4,85 bits de media, cómputo fp16) |
| Idiomas soportados | no disponible (clasificación de audio, no depende de idioma) |
| Licencia | other, `base-model-licence` (remite a la licencia del modelo base) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

Se trata de un Audio Spectrogram Transformer: un transformer de tipo ViT que opera sobre espectrogramas de audio convertidos en parches, afinado sobre AudioSet para clasificación multi-etiqueta de eventos sonoros. El identificador `10-10-0.4593` hace referencia a la configuración de parches (10x10) y al mAP obtenido en AudioSet.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; el autor del repositorio no documenta el entrenamiento, solo la conversión a ONNX y las mediciones de cuantización. La innovación técnica destacable es la publicación de múltiples precisiones comparadas con métricas de fidelidad (similitud coseno frente al grafo float32), rendimiento y memoria, además de la variante propietaria `yd-q4mf16` ("Youni Dynamic"), que promedia 4,85 bits con cómputo en float16. Los grafos en float32 son la referencia de construcción y no se publican.

## Capacidades

- Clasificación de eventos sonoros (audio classification) sobre AudioSet, con etiquetas multi-clase.
- Inferencia en GPU, CPU, WebGPU y WASM mediante ONNX Runtime (Python, C++, C#, transformers.js).
- Ejecución en navegador con `onnxruntime-web` 1.30 o superior (importación `onnxruntime-web/webgpu` para el proveedor WebGPU).
- Soporte de aceleración en NPU y WebNN con la variante `int16`.
- Soporte de TensorRT y CUDA con la variante `fp8`.
- No se documentan capacidades de generación de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo discriminativo de clasificación.

## Casos de uso

- Monitorización acústica ambiental en dispositivos de borde: la variante `q8` (90 MB, 292 MB de memoria, 1,6 clips/s en CPU) permite clasificar eventos sonoros en un i7-8700K sin GPU, adecuada para sensores de ciudad o edificios.
- Detección de eventos en navegador: con `fp16` o `q8f16` y el proveedor WebGPU de ONNX Runtime 1.30, se puede clasificar audio en cliente sin enviar datos a un servidor, útil para aplicaciones de privacidad.
- Procesamiento por lotes en servidor con GPU: `fp16` alcanza 93,7 clips/s en una RTX 4070 Ti con 641 MB de memoria, lo que sirve para etiquetar archivos de audio a escala en pipelines de datos.
- Integración en aplicaciones .NET o C++: al ser grafos ONNX con pesos externos, cualquier programa ONNX Runtime los carga directamente, sin dependencias de Python.
- Despliegue con TensorRT en producción: la variante `fp8` (88 MB, 86,3 clips/s) ofrece el mayor ahorro de memoria (440 MB) con una pérdida de 1 punto de top-1 en ESC-50 (57,67 % frente a 58,67 %).
- Sistemas de vigilancia o seguridad acústica: clasificación de sonidos de alarma o eventos anómalos con la variante `int16` en NPU, pensada para hardware de bajo consumo.
- Prototipado y evaluación rápida: el repositorio reúne todas las precisiones, lo que permite comparar calidad, velocidad y memoria con el mismo código de carga.

## Benchmarks y rendimiento

El autor publica mediciones de calidad (top-1 en ESC-50, %), velocidad y memoria por precisión, realizadas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Calidad (ESC-50 top-1, %) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 173 MB | GPU, CPU, WebGPU, WASM | 58,67 | 93,7 clips/s (GPU) | 641 MB |
| q8f16 | 94 MB | GPU, CPU, WebGPU, WASM | 58,67 | 90,9 clips/s (GPU) | 535 MB |
| fp8 | 88 MB | TensorRT, CUDA | 57,67 | 86,3 clips/s | 440 MB |
| int16 | 91 MB | NPU, CPU, WebNN, WASM | 58,67 | no disponible | no disponible |
| q8 | 90 MB | CPU, WASM | 58,67 | 1,6 clips/s (CPU) | 292 MB |
| yd-q4mf16 | 60 MB | GPU, CPU, WebGPU, WASM | 58,00 | 89,9 clips/s (GPU) | 461 MB |

Notas del autor: la fidelidad se mide como similitud coseno frente al grafo float32; la velocidad y memoria de `fp8` son su ganancia sobre `fp16` en TensorRT aplicada a la fila de `fp16`. Las celdas vacías no se midieron en las condiciones de esa precisión.

## Requisitos de hardware

- VRAM/memoria estimada: entre 292 MB (`q8`) y 641 MB (`fp16`) en carga ligera, según las mediciones del autor; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.
- GPU recomendadas: RTX 4070 Ti (12 GB) es la referencia medida; cualquier GPU con CUDA sirve para `fp16`, `q8f16`, `yd-q4mf16` y `fp8` (esta última con TensorRT o CUDA).
- Cabe en GPU de consumo: sí, con un consumo de memoria inferior a 700 MB en todas las variantes medidas.
- CPU: `q8` funciona en CPU a 1,6 clips/s en un i7-8700K; `fp16`, `q8f16`, `yd-q4mf16` e `int16` también declaran soporte de CPU.
- Navegador: WebGPU requiere `onnxruntime-web` 1.30 o superior con `executionProviders: ["webgpu"]`; WASM funciona desde cualquiera de las dos importaciones. Con la importación antigua `onnxruntime-web`, las capas de 8 bits (`q8f16`, `yd-q4mf16`) no cargan y algunos grafos `fp16` dan salidas incorrectas.
- Despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT, CUDA, WebNN y WASM.
- Throughput estimado: 86,3 a 93,7 clips/s en GPU según precisión; 1,6 clips/s en CPU con `q8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/ast-finetuned-audioset-10-10-0.4593-ONNX | no disponible | no disponible | 58,67 % top-1 ESC-50 (fp16) | other (base-model-licence) | ONNX, 6 precisiones |
| onnx-community/ast-finetuned-audioset-10-10-0.4593-ONNX | no disponible | no disponible | no disponible | no disponible | ONNX (modelo base) |
| AST original (MIT/ast-finetuned-audioset-10-10-0.4593) | no disponible | no disponible | no disponible | no disponible | PyTorch |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada; la única referencia cuantitativa es la del propio repositorio.

## Limitaciones y advertencias

- Es un modelo de clasificación de audio, no un modelo de lenguaje: no genera texto ni responde instrucciones.
- La licencia es `other` con nombre `base-model-licence` y remite a la licencia del modelo base; no se detallan las condiciones de uso comercial en la información disponible, por lo que hay que consultar el enlace de licencia antes de usarlo en producción.
- La variante `fp8` pierde 1 punto de top-1 en ESC-50 (57,67 % frente a 58,67 %) y solo funciona en TensorRT y CUDA.
- En navegador, las capas de 8 bits y algunos grafos `fp16` fallan con la importación antigua de `onnxruntime-web`; es obligatorio usar la versión 1.30 o superior.
- Las mediciones de velocidad y memoria corresponden a un único entorno (RTX 4070 Ti, i7-8700K, ONNX Runtime 1.29) y a carga ligera; no son extrapolables sin validación.
- No se documentan sesgos, riesgo de alucinación ni limitaciones de idioma; al ser un clasificador, el riesgo principal es la confusión entre clases de AudioSet.
- Los grafos float32 de referencia no se publican, lo que dificulta reproducir las métricas de fidelidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/ast-finetuned-audioset-10-10-0.4593-ONNX
- Modelo base: https://huggingface.co/onnx-community/ast-finetuned-audioset-10-10-0.4593-ONNX
- Licencia (enlace declarado en la model card): https://huggingface.co/onnx-community/ast-finetuned-audioset-10-10-0.4593-ONNX

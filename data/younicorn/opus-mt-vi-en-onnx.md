# Younicorn/opus-mt-vi-en-ONNX

## Resumen

`Younicorn/opus-mt-vi-en-ONNX` es un paquete de grafos ONNX del modelo de traduccion automatica `Helsinki-NLP/opus-mt-vi-en`, un sistema neuronal vietnamita-ingles basado en la arquitectura Marian (transformer encoder-decoder) desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki y distribuido por Younicorn en multiples precisiones cuantizadas. El problema que resuelve es el despliegue de traduccion vi->en en entornos donde no se dispone de PyTorch, como navegadores (WebGPU/WASM con onnxruntime-web 1.30 o superior), aplicaciones C++/C#, moviles y CPUs sin GPU dedicada.

Su relevancia radica en que un unico repositorio cubre desde `fp16` (200 MB) hasta `q8` (101 MB) y `mxfp4` (136 MB), permitiendo escoger entre calidad casi identica al grafo float32 de referencia (fidelidad coseno 0.976-1.000) y huella de memoria minima (305 MB en `q8`). El repositorio ocupa 2,2 GB y usa la licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder Marian (NMT) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `fp16`, `fp8` (E4M3 W8A8), `int16` (A16W8), `int8` (W8A8 estatico), `q8` (int8 dinamico), `yd-q4sf16` (Youni Dynamic, 4,5 bits de media), `mxfp4` (FP4 de 4 bits en bloques de 32, OCP Microscaling) |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos con pesos externos en ficheros `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-vi-en` es un traductor neuronal del proyecto OPUS de la Universidad de Helsinki, basado en la arquitectura Marian. Esta implementacion de Younicorn no reentrena nada: convierte los pesos y operaciones del modelo a grafos ONNX de inferencia para traducir sistematicamente entre vietnamita e ingles en ambos sentidos del par (aunque el pipeline declarado es `translation` y el par de idiomas `vi`->`en`).

La innovacion destacable de este repositorio es la bateria de cuantizaciones listas para cada proveedor de ejecucion: `int16` para NPU, CPU, WebNN y WASM; `int8` estatico para NPU, TensorRT, CPU y WASM; `q8` dinamico para CPU y WASM; `fp8` y `mxfp4` para TensorRT y CUDA; y `yd-q4sf16` (Youni Dynamic, 4,5 bits promedio) para GPU, CPU y WASM. Los grafos float32 son la referencia de calidad pero no se publican. No se ha publicado informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO para este modelo.

## Capacidades

- Traduccion automatica de vietnamita a ingles (par vi-en).
- Ejecucion en multiples backends: ONNX Runtime con CUDA, TensorRT, CPU, NPU, WebNN, WebGPU y WASM.
- Uso en navegador via `onnxruntime-web` (1.30 o superior para WebGPU; WASM funciona con cualquier version).
- Carga directa desde Python, C++, C# y transformers.js.
- Variantes cuantizadas con fidelidad coseno declarada de 0.990-1.000 respecto al grafo float32.
- Soporte de `mxfp4` para GPUs que ejecutan aritmetica de 4 bits en punto flotante (OCP Microscaling).
- No incluye tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Traduccion de documentacion tecnica de vietnamita a ingles en pipelines CI/CD: el grafo `fp16` (200 MB) o `q8` (101 MB) puede cargarse en servidores sin dependencia de PyTorch y procesar lotes de articulos con fidelidad coseno >= 0,99 respecto al float32.
- Traduccion en el navegador sin backend: `onnxruntime-web` con WebGPU y `fp16` (35,9 runs/s en RTX 4070 Ti) permite ofrecer traduccion vi->en en una SPA sin enviar el texto a un servidor.
- Aplicaciones de escritorio C++ o C# que necesitan un traductor integrado offline: los ficheros `int8` (402 MB) se ejecutan via ONNX Runtime en CPU con unos 21,3 runs/s, sin necesidad de GPU.
- Despliegue en dispositivos con NPU: la variante `int16` optimizada para NPU/WebNN/WASM mantiene calidad 1,000 frente al float32 y esta pensada para portatiles o moviles con aceleracion dedicada.
- Microservicio de traduccion en contenedor ligero: la variante `q8` (101 MB de pesos, 305 MB de memoria pico en carga ligera) cabe en instancias CPU modestas y reduce el coste frente a un modelo float32.
- Procesado en el edge con GPU integrada o tarjeta de consumo: `yd-q4sf16` (152 MB) con compute float16 aporta alrededor de 37,0 runs/s en GPU con 989 MB de pico, adecuado para aplicar traduccion en tiempo real sobre textos cortos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o BLEU en la informacion disponible. La unica tabla rendimiento publicada por el autor mide fidelidad coseno frente al grafo float32, velocidad y memoria:

| Precision | Tamano | Backend | Fidelidad (coseno vs fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 200 MB | GPU, CPU, WebGPU, WASM | 1.000 | 35,9 runs/s (GPU) | 1.215 MB |
| `fp8` | 154 MB | TensorRT, CUDA | 0.997 | no disponible | no disponible |
| `int16` | 402 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| `int8` | 402 MB | NPU, TensorRT, CPU, WebNN, WASM | 0.990 | 21,3 runs/s (CPU) | 677 MB |
| `q8` | 101 MB | CPU, WASM | 0.990 | 18,0 runs/s | 305 MB |
| `yd-q4sf16` | 152 MB | GPU, CPU, WASM | 0.991 | 37,0 runs/s (GPU) | 989 MB |
| `mxfp4` | 136 MB | TensorRT, CPU | 0.976 | no disponible | no disponible |

Mediciones realizadas con ONNX Runtime 1.29 sobre una NVIDIA RTX 4070 Ti (12 GB) con CUDA y un Intel i7-8700K para las precisiones destinadas a CPU. Un "run" significa una llamada a cada componente sobre las mismas entradas grabadas. La calidad de `mxfp4` se midio con los pesos decodificados a float16 porque ONNX Runtime 1.29 no tiene kernel de FP4 en la maquina de pruebas.

## Requisitos de hardware

- Gamificacion de VRAM: por debajo de 1,3 GB en todos los casos medidos (1.215 MB con `fp16`, 989 MB con `yd-q4sf16`, 677 MB con `int8`, 305 MB con `q8`).
- GPUs recomendadas: RTX 4070 Ti (12 GB) verificada por el autor con 35,9-37,0 runs/s; cualquier GPU con CUDA, TensorRT o WebGPU compatible; `fp8` y `mxfp4` requieren soporte de FP8/FP4 (TensorRT, CUDA reciente o GPUs con aritmetica FP4).
- Cabe en GPU de consumo sin problemas: con los tamanos de 100-400 MB de pesos, cualquier GPU con 1-2 GB o integrada con WebGPU es suficiente.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, C), `onnxruntime-web` (WASM y WebGPU 1.30+), `onnxruntime-node`, transformers.js, TensorRT y WebNN.
- Latencia y throughput: alrededor de 36-37 runs/s en GPU RTX 4070 Ti (`fp16`, `yd-q4sf16`) y 18-21 runs/s en CPU i7-8700K (`q8`, `int8`). Un run implica todos los componentes sobre las entradas grabadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/opus-mt-vi-en-ONNX` (este) | no disponible | no disponible | fidelidad coseno >= 0,976 vs fp32 | Apache-2.0 | HF, multiples precisiones ONNX |
| `Helsinki-NLP/opus-mt-vi-en` (base) | no disponible | no disponible | referencia | Apache-2.0 | HF, formato PyTorch/safetensors |
| Opus-MT vi-en alternativos de OPUS-MT-tc-big | no disponible | no disponible | no disponible | Apache-2.0 (segun modelo) | HF |
| Modelos NMT generalistas (NLLB-200, M2M-100) | ~600M-3B | ~512 tokens | no disponible en esta ficha | CC-BY-NC / MIT segun modelo | HF |

Los datos de los modelos alternativos listados no estan confirmados en la informacion proporcionada; se indican como referencia general de categoria. La ventaja concreta de este repositorio es el empaquetado ONNX cuantizado listo para ejecucion fuera de PyTorch, no una mejora de calidad frente al modelo base de Helsinki-NLP.

## Limitaciones y advertencias

- Es un par de traduccion unico (vietnamita-ingles); no soporta otros idiomas ni tareas generativas.
- No se han publicado evaluaciones con metricas NMT estandar (BLEU, chrF) en el repositorio; la unica medida de calidad es una fidelidad coseno frente al grafo float32.
- La variante `mxfp4` no tiene velocidad ni memoria medidas y su calidad es de 0,976; el autor la restringe a GPUs con aritmetica FP4.
- La variante `fp8` y `mxfp4` no pueden ejecutarse en CPU con el runtime estandar; `fp8` solo cubre TensorRT/CUDA.
- En navegador, WebGPU requiere `onnxruntime-web` 1.30 o superior; la importacion estandar `onnxruntime-web` usa un proveedor WebGPU antiguo que da salidas incorrectas con algunos grafos `fp16`.
- Los grafos float32 de referencia no se publican, por lo que no se puede reproducir completamente el ajuste de calidad.
- Descargas y "likes" mostrados en el momento de consulta son 0, lo que indica un paquete reciente sin adopcion verificada.
- No se detalla el procotolo de revision ni versionado de pesos, lo que introduce riesgo de cambios en ficheros `.onnx_data`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/opus-mt-vi-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-vi-en
- ONNX Runtime: https://onnxruntime.ai
- onnxruntime-web (WebGPU/WASM): https://www.npmjs.com/package/onnxruntime-web
- Especificacion OCP Microscaling (MXFP4): https://www.opencompute.org/documents/ocp-microscaling-formats-mx-v1-0-spec-final-pdf

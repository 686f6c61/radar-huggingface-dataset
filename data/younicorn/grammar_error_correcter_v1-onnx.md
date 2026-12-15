# Younicorn/grammar_error_correcter_v1-ONNX

## Resumen

`grammar_error_correcter_v1-ONNX` es la conversion a formato ONNX del modelo `prithivida/grammar_error_correcter_v1`, un modelo T5 orientado a la correccion de errores gramaticales en ingles. Lo publica el usuario Younicorn y su aportacion principal no es un modelo nuevo, sino un repositorio que agrupa el grafo ONNX en ocho precisiones distintas (fp16, fp8, int16, int8, mxfp4, q4, q4f16 y q8) con sus pesos externos, de modo que cualquier runtime de ONNX (Python, C++, C#, transformers.js) puede cargarlos directamente.

El interes practico esta en la variedad de precisiones y en las mediciones publicadas sobre un RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29: las variantes q4, q4f16 y q8 conservan la calidad de fp16 (chrf 90,68 % en jfleg-en) con tamanos de entre 216 MB y 348 MB, y q4f16 alcanza 22,7 ejecuciones por segundo en GPU. El repositorio ocupa 6,3 GB porque incluye todas las precisiones y sus ficheros de pesos externos.

Es relevante para desarrolladores que necesitan corregir gramatica en ingles en entornos con recursos limitados (CPU, WASM, WebGPU o NPU) sin depender de un framework de Python completo, y para quienes despliegan en produccion con TensorRT o CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5 (transformer encoder-decoder), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), int8 (W8A8), mxfp4 (bloques de 32), q4, q4f16, q8 |
| Idiomas soportados | no disponible (la evaluacion publicada es en ingles, jfleg-en) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano del repositorio | 6,3 GB (contiene todas las precisiones) |
| Biblioteca | onnx |
| Modelo base | prithivida/grammar_error_correcter_v1 |

## Arquitectura y entrenamiento

El modelo subyacente es un T5 (transformer encoder-decoder) de `prithivida/grammar_error_correcter_v1`, orientado a la tarea de correccion gramatical en ingles. Esta ficha se centra en la exportacion a ONNX: el repositorio contiene un grafo por componente y precision con la ruta `onnx/{component}_{precision}.onnx`, acompanado de sus ficheros de pesos externos `*.onnx_data`. Los grafos en float32 son la referencia a partir de la cual se construyen las demas precisiones y no se publican.

Las precisiones disponibles cubren un rango amplio de destinos de ejecucion: `fp16` (float16 en pesos y computo), `fp8` (FP8 E4M3 con pesos y activaciones, W8A8), `int16` (activaciones int16 y pesos int8, A16W8), `int8` (int8 estatico W8A8), `mxfp4` (pesos en float de 4 bits en bloques de 32), `q4` (pesos de 4 bits con computo float32), `q4f16` (pesos de 4 bits con computo float16) y `q8` (int8 dinamico en pesos y activaciones). El autor indica que las variantes que perdian calidad o no aportaban ganancia fueron eliminadas. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Correccion de errores gramaticales en ingles: el modelo recibe texto con errores y devuelve la version corregida (tarea de seq2seq).
- Evaluacion publicada en el conjunto `jfleg-en` con metrica chrf: 90,68 % en fp16, q4, q4f16 y q8; 90,52 % en mxfp4.
- Ejecucion multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, WebNN, NPU, CUDA y TensorRT.
- Soporte de varias precisiones en un mismo repositorio, lo que permite elegir entre tamano, velocidad y fidelidad.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Correccion de gramatica en aplicaciones web del lado del cliente: la variante `q4f16` (216 MB) o `q8` (348 MB) puede cargarse en el navegador con WebGPU o WASM mediante transformers.js y ONNX Runtime Web, eliminando la necesidad de un backend de inferencia.
- Procesado por lotes en servidores sin GPU: las variantes `q4` (6,9 ejecuciones/s en CPU) y `q8` (11,3 ejecuciones/s en CPU) permiten corregir grandes volumenes de texto en un Intel i7-8700K con un consumo de memoria de 528-625 MB.
- Despliegue en produccion con TensorRT: `fp8` (387 MB, 22,5 ejecuciones/s) y `int8` ofrecen el mejor equilibrio de velocidad en GPU NVIDIA, adecuado para servicios de correccion en tiempo real.
- Integracion en pipelines de edicion o publicacion: corregir automaticamente textos antes de enviarlos a revision humana, usando `fp16` (24,3 ejecuciones/s en GPU) para minimizar la latencia.
- Correccion en dispositivos de borde con NPU: la variante `int16` (fidelidad 1,000 respecto a float32) esta pensada para NPU, CPU, WebNN y WASM, lo que permite ejecutar el modelo en portatiles y equipos de bajo consumo.
- Normalizacion de texto en tareas de preprocesado para NLP: limpiar errores gramaticales antes de alimentar otros modelos (clasificacion, extraccion de informacion) en pipelines que ya usan ONNX Runtime.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos en un NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 722 MB | GPU, CPU, WebGPU, WASM | jfleg-en chrf 90,68 % | 24,3 runs/s (GPU) | 1.139 MB |
| fp8 | 387 MB | TensorRT, CUDA | fidelidad a float32: 0,998 | 22,5 runs/s | 679 MB |
| int16 | 597 MB | NPU, CPU, WebNN, WASM | fidelidad a float32: 1,000 | no disponible | no disponible |
| int8 | 597 MB | NPU, TensorRT, CPU, WebNN, WASM | fidelidad a float32: 0,905 | 9,4 runs/s | 1.135 MB |
| mxfp4 | 205 MB | TensorRT, CPU | jfleg-en chrf 90,52 % | no disponible | no disponible |
| q4 | 304 MB | CPU, WASM | jfleg-en chrf 90,68 % | 6,9 runs/s | 625 MB |
| q4f16 | 216 MB | GPU, CPU, WebGPU, WASM | jfleg-en chrf 90,68 % | 22,7 runs/s (GPU) | 631 MB |
| q8 | 348 MB | CPU, WASM | jfleg-en chrf 90,68 % | 11,3 runs/s | 528 MB |

Notas del autor: una ejecucion es una llamada a todos los componentes sobre entradas grabadas; la velocidad y la memoria de `fp8` son su ganancia sobre `fp16` en TensorRT aplicada a la fila de `fp16`; la memoria se mide en carga ligera y un lote mayor o el pool de memoria por defecto de ONNX Runtime consume mas; el tamano corresponde a lo que carga un programa (un decodificador fusionado o su par separado, no ambos). No se publican resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada: entre 528 MB y 1.139 MB de memoria de proceso segun precision (q8 es la mas ligera con 528 MB; fp16 la mas pesada con 1.139 MB), medido en carga ligera.
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) es la referencia medida; las variantes fp8 e int8 estan pensadas para TensorRT y CUDA; fp16 y q4f16 funcionan en GPU, CPU, WebGPU y WASM.
- Cabe en GPU de consumo: si, con margen amplio; incluso la variante fp16 (722 MB de pesos) cabe en cualquier GPU consumer con 2 GB o mas de VRAM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT, CUDA, WebGPU, WASM, WebNN y NPU.
- Latencia y throughput: 24,3 runs/s en fp16 (GPU), 22,7 runs/s en q4f16 (GPU), 22,5 runs/s en fp8 (TensorRT), 11,3 runs/s en q8 (CPU), 9,4 runs/s en int8 y 6,9 runs/s en q4 (CPU), medidos en RTX 4070 Ti e i7-8700K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grammar_error_correcter_v1-ONNX | no disponible | no disponible | jfleg-en chrf 90,68 % (fp16/q4/q4f16/q8) | MIT | Hugging Face (ONNX, 8 precisiones) |
| prithivida/grammar_error_correcter_v1 | no disponible | no disponible | no disponible en esta ficha | MIT | Hugging Face (modelo base) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta orientado a la correccion gramatical en ingles; no hay datos sobre soporte de otros idiomas.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- La variante `int8` pierde fidelidad respecto a float32 (0,905), lo que puede degradar la calidad de las correcciones; las variantes q4, q4f16 y q8 conservan la calidad de fp16 en la evaluacion publicada.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la comparacion de fidelidad sin el modelo base.
- El repositorio ocupa 6,3 GB al incluir todas las precisiones; en produccion conviene descargar solo la variante necesaria.
- Las mediciones de velocidad y memoria son del autor en un hardware concreto (RTX 4070 Ti, i7-8700K) y pueden variar en otros entornos; los valores de `fp8` son una extrapolacion de la ganancia sobre `fp16` en TensorRT.
- La licencia MIT del modelo base se mantiene, por lo que el uso comercial esta permitido, pero no se detallan restricciones adicionales.
- No se dispone de informacion sobre la longitud de contexto, el numero de parametros ni el proceso de entrenamiento del modelo base.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/grammar_error_correcter_v1-ONNX
- Modelo base: https://huggingface.co/prithivida/grammar_error_correcter_v1

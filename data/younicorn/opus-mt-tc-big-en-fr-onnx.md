# Younicorn/opus-mt-tc-big-en-fr-ONNX

## Resumen

Younicorn/opus-mt-tc-big-en-fr-ONNX es un repositorio de grafos ONNX cuantizados del modelo de traduccion automatica Helsinki-NLP/opus-mt-tc-big-en-fr, desarrollado por el usuario Younicorn. El modelo original lo publica el grupo de investigacion NLP de la Universidad de Helsinki y pertenece a la familia OPUS-MT, basada en la arquitectura Marian, orientada a traduccion neuronal ingles-frances. El repositorio recoge el modelo en multiples precisiones (fp16, fp8, int16, int8, q8, yd-q4sf16, q4f16 y mxfp4) en un unico lugar, con pesos externos al lado de cada grafo `*.onnx_data`.

El problema que resuelve este repositorio es la distribucion de un traductor neuronal en entornos donde no es practico ejecutar PyTorch: navegadores web (WebGPU y WASM con onnxruntime-web 1.30 o superior), Python, C++, C#, transformers.js y despliegues en CPU, NPU o TensorRT. La cuantizacion reduce el tamano de 683 MB (fp16) hasta 343 MB (q8) con fidelidad coseno entre 0,971 y 1,000 respecto al grafo float32 de referencia.

El repositorio tiene 141 descargas y 8,8 GB de peso total (todas las precisiones juntas). La ficha del modelo base en Hugging Face no aporta el numero de parametros del modelo Marian original, por lo que ese dato se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (encoder-decoder transformer para traduccion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), int8 (W8A8 estatico), q8 (int8 dinamico), yd-q4sf16 (4.5 bits promedio, computo fp16), q4f16 (4 bits, computo fp16), mxfp4 (bloques de 32) |
| Idiomas soportados | ingles, frances |
| Licencia | apache-2.0-and-cc-by-4.0 (heredada de Helsinki-NLP/opus-mt-tc-big-en-fr) |
| Formato de pesos | ONNX con pesos externos (`onnx/{component}_{precision}.onnx` y `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es Marian, la arquitectura seq2seq encoder-decoder basada en transformer que el proyecto OPUS-MT de Helsinki-NLP usa para sus modelos de traduccion. Se trata de un modelo de traduccion directa ingles a frances, del grupo "big" de la serie opus-mt-tc. No se dispone en la informacion proporcionada de datos sobre el corpus de entrenamiento (numero de tokens, composicion, uso de tecnicas de ajuste como RLHF o DPO). El repositorio cuantizado no reentrena el modelo: genera grafos ONNX en distintas precisiones a partir del modelo original y los valida por fidelidad coseno frente al grafo float32 de referencia.

La aportacion tecnica del repositorio es el paquete de precisiones: `fp8` W8A8 para TensorRT, `int16` A16W8 para NPU/WebNN/WASM, `int8` estatico, `q8` dinamico, `yd-q4sf16` (4,5 bits promedio con computo fp16), `q4f16` y `mxfp4` (floats de 4 bits en bloques de 32 con una escala compartida, OCP Microscaling). El modelo se sirve como varios componentes ONNX (encoder y decoder, opcionalmente decoder fusionado o en pareja).

## Capacidades

- Traduccion automatica directa de ingles a frances mediante pipeline `translation`.
- Inferencia en ONNX Runtime en Python, C++, C#, JavaScript/transformers.js, WebGPU y WASM.
- Ejecucion en CPU, NPU, WebNN, WebGPU, CUDA, TensorRT y WASM segun la precision.
- Precisiones cuantizadas que permiten desplegar el modelo en navegador y en hardware limitado.
- No hay soporte declarado de tool calling, agentes, vision, audio ni razonamiento multi-paso: es un traductor puro.

## Casos de uso

- Traduccion de documentacion tecnica en pipelines de CI: usar el grafo `fp16` o `yd-q4sf16` con ONNX Runtime en Python para traducir ficheros Markdown o cadenas de interfaz de un proyecto de forma reproducible y sin dependencias de PyTorch.
- Integracion en una aplicacion web: usar `q4f16` o `q8` con onnxruntime-web 1.30 (WebGPU o WASM) para traducir texto de usuario en el navegador sin enviar datos a un servidor.
- Servicio de traduccion de bajo coste en CPU: servir `int8` o `q8` en contenedores ligeros con ONNX Runtime, midiendo 18,4 runs/s (int8) o 13,1 runs/s (q8) en i7-8700K segun la tabla del autor.
- Despliegue en GPU con TensorRT: servir `fp8` (37,0 runs/s, 752 MB en RTX 4070 Ti) cuando se necesita throughput y memoria reducida.
- Traduccion en dispositivos NPU o Windows ML: usar `int16` (A16W8) sobre NPU/WebNN, orientado a escenarios de portatiles con aceleracion integrada.
- Traduccion por lotes en servidor con GPU consumer: usar `fp16` (683 MB, 36,8 runs/s en RTX 4070 Ti) o `q4f16` (352 MB, 34,9 runs/s) en una tarjeta de 12 GB.
- Prototipado en notebooks y scripts: usar el paquete `C#` o `JavaScript` con los grafos ONNX para integrar traduccion en aplicaciones de escritorio.

## Benchmarks y rendimiento

Los datos de la model card se refieren a calidad de traduccion (chrF en wmt-en-fr) y a fidelidad coseno frente al grafo float32, medidos en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 para GPU y un Intel i7-8700K para CPU.

| Precision | Tamano | Plataformas | chrF wmt-en-fr | Fidelidad | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 683 MB | GPU, CPU, WebGPU, WASM | 63,93 | 1,000 | 36,8 runs/s (GPU) | 959 MB |
| fp8 | 554 MB | TensorRT, CUDA | no disponible | 0,997 | 37,0 runs/s | 752 MB |
| int16 | 1.041 MB | NPU, CPU, WebNN, WASM | no disponible | 1,000 | no disponible | no disponible |
| int8 | 553 MB | NPU, TensorRT, CPU, WebNN, WASM | no disponible | 0,996 | 18,4 runs/s (CPU) | 1.004 MB |
| q8 | 343 MB | CPU, WASM | 63,61 | 0,995 | 13,1 runs/s | 363 MB |
| yd-q4sf16 | 363 MB | GPU, CPU, WebGPU, WASM | 63,85 | 0,987 | 35,6 runs/s (GPU) | 665 MB |
| q4f16 | 352 MB | GPU, CPU, WebGPU, WASM | 63,20 | 0,986 | 34,9 runs/s (GPU) | 805 MB |
| mxfp4 | 345 MB | TensorRT, CPU | 63,75 | 0,971 | no disponible (sin kernel FP4 en la maquina de pruebas) | no disponible |

Nota del autor: no se han publicado graficos float32 de referencia; solo se listan las variantes que no perdieron calidad ni ganaron nada.

## Requisitos de hardware

- GPU consumer: cabe de sobra en una RTX 4070 Ti (12 GB), con consumes de proceso de 363 MB a 1.004 MB segun precision; tambien entra en tarjetas de 8 GB o menos.
- CPU: funciona con `int8`, `q8`, `int16`, `yd-q4sf16`, `q4f16` y `mxfp4`; el i7-8700K da 18,4 runs/s en `int8` y 13,1 runs/s en `q8`.
- Aceleracion especializada: `fp8` en TensorRT/CUDA; `mxfp4` para GPUs que calculan FP4; `int16` para NPU y WebNN.
- Navegador: WebGPU y WASM con onnxruntime-web 1.30 o superior (la importacion `onnxruntime-web/webgpu`; la importacion plana `onnxruntime-web` mantiene un proveedor WebGPU antiguo donde fallan `yd-q4sf16` y algunos grafos `fp16`).
- Despliegue: ONNX Runtime en Python, C++, C#, transformers.js; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia/throughput medidos: ver tabla de la seccion anterior.

## Comparativa con modelos similares

La informacion proporcionada no incluye datos comparativos con otros modelos. El modelo base es Helsinki-NLP/opus-mt-tc-big-en-fr; este repositorio es su version cuantizada en ONNX. No hay datos para comparar con otros modelos de traduccion en el material disponible.

## Limitaciones y advertencias

- Sesgos: no se describen en la informacion disponible; al ser un modelo de traduccion hereda los sesgos del corpus OPUS-MT del modelo base.
- Alucinacion: no hay datos especificos, pero la calidad se evalua con chrF (63,20 a 63,93 en wmt-en-fr) y la fidelidad coseno frente a float32 (0,971 a 1,000); las variantes mas agresivas (`mxfp4`, `q4f16`, `yd-q4sf16`) pueden degradar calidad.
- Idiomas: solo ingles y frances segun la model card. No es multilingue.
- Licencia: `apache-2.0-and-cc-by-4.0`, heredada del modelo base; hay que cumplir ambas condiciones para uso comercial, incluyendo atribucion CC BY 4.0.
- Restriccion importante de mxfp4: no se pudo medir velocidad ni memoria porque ONNX Runtime 1.29 no tiene kernels de FP4 en la maquina de pruebas; el rendimiento real depende de hardware con soporte FP4.
- En navegador, onnxruntime-web antiguo (importacion plana) da salidas incorrectas en algunos grafos `fp16` y no carga `yd-q4sf16`.
- El repositorio pesa 8,8 GB en total: hay que descargar solo la precision necesaria para evitar consumo innecesario de disco y red.
- No se publican los grafos float32 de referencia, solo las variantes listadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt-tc-big-en-fr-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-fr
- Licencia heredada: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-fr
- No se han encontrado en la busqueda web otros enlaces (paper, blog, repositorio o demo) para este modelo.

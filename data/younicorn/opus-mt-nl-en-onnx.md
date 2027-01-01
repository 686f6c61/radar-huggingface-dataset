# Younicorn/opus-mt-nl-en-ONNX

## Resumen

`Younicorn/opus-mt-nl-en-ONNX` es un paquete de grafos ONNX derivados del modelo de traduccion automatica `Helsinki-NLP/opus-mt-nl-en`, un transformer Marian entrenado para traducir de neerlandes (nl) a ingles (en). El autor, Younicorn, publica un unico repositorio con todas las precisiones disponibles en rutas del tipo `onnx/{component}_{precision}.onnx`, con los pesos externos al lado (`*.onnx_data`), de modo que cualquier programa con ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente.

El valor principal del repositorio es la variedad de cuantizaciones (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4) con mediciones de fidelidad frente al grafo en float32, tamano y velocidad en hardware modesto. Eso permite desplegar traduccion nl-en en GPU de consumo, CPU, NPU y navegador (WebGPU/WASM) sin reexportar el modelo. La licencia Apache 2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Marian (seq2seq), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8 estatico), q8 (int8 dinamico), yd-q4sf16 (4,5 bits de media, computo fp16), mxfp4 (4-bit, bloques de 32) |
| Idiomas soportados | neerlandes (nl), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Libreria | onnx |
| Tamano del repositorio | 2,8 GB |
| Pipeline | translation |

## Arquitectura y entrenamiento

El modelo base es `Helsinki-NLP/opus-mt-nl-en`, de la familia Marian (transformer encoder-decoder con atencion), del proyecto OPUS de Helsinki-NLP. Los grafos ONNX se generan a partir de la conversion original y se cuantizan a distintas precisiones; no se indica la composicion del dataset de entrenamiento ni el numero de tokens en la informacion disponible (se remite al modelo base para esos datos).

La innovacion tecnica del repositorio esta en la capa de cuantizacion: se publican variantes estaticas y dinamicas con metadatos de fidelidad (similitud coseno frente al grafo float32). Se ofrecen variantes pensadas para NPU y WebNN (`int16`, `int8`) y para GPUs que computan FP4 (`mxfp4`, formato OCP Microscaling con escala compartida en bloques de 32). Las variantes que perdian calidad o no ganaban nada se eliminaron del repositorio. Los grafos float32 de referencia no se publican.

## Capacidades

- Traduccion de texto neerlandes a ingles, tarea unica del pipeline `translation`.
- Ejecucion en ONNX Runtime: Python, C++, C# y transformers.js.
- Ejecucion en navegador con onnxruntime-web 1.30 o superior mediante WebGPU (proveedor nativo `onnxruntime-web/webgpu`) y WASM.
- Precision configurable por componente (`onnx/{component}_{precision}.onnx`).
- Modelo decoder publicado en version fusionada y en par dividido; se carga una u otra, no ambas a la vez.
- No disponible: vision, audio, tool calling, agentes, capacidades multilingues mas alla de nl-en.

## Casos de uso

- Traduccion de contenido neerlandes a ingles en aplicaciones web: usando la variante fp16 (227 MB) con onnxruntime-web y WebGPU, la traduccion se ejecuta en el propio navegador del usuario sin enviar el texto a un servidor.
- Traduccion en trabajos por lotes en CPU: la variante `int8` (176 MB) corre con CPU con una velocidad medida de 45,7 ejecuciones por segundo y un consumo de 762 MB de memoria en el proceso.
- Despliegue en hardware de bajo consumo: la variante `q8` (115 MB) necesita 368 MB de memoria y 17,0 ejecuciones por segundo en CPU, adecuada para contenedores ligeros o edge computing.
- Integracion en aplicaciones .NET o C++: al ser grafos ONNX, se cargan con ONNX Runtime desde C# o C++ sin dependencias de Python.
- Traduccion en dispositivos con NPU: las variantes `int16` (A16W8) e `int8` (W8A8) estan pensadas para proveedores de aceleracion tipo NPU y WebNN.
- Inferencia con TensorRT en servidores: la variante `fp8` (175 MB, W8A8) esta indicada para TensorRT y CUDA.
- Pruebas de calidad de cuantizacion: el autor publica la similitud coseno frente a float32 (fp16: 1,000; fp8: 0,998; int16: 1,000; int8: 0,969; q8: 0,984; yd-q4sf16: 0,992; mxfp4: 0,979), lo que permite elegir compromiso entre tamano y fidelidad.

## Benchmarks y rendimiento

Rendimiento medido por el autor en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano cargado | Ejecucion | Fidelidad (coseno vs float32) | Velocidad | Memoria del proceso |
|---|---|---|---|---|---|
| fp16 | 227 MB | GPU, CPU, WebGPU, WASM | 1,000 | 41,0 ejecuciones/s (GPU) | 1.961 MB |
| fp8 | 175 MB | TensorRT, CUDA | 0,998 | no disponible | no disponible |
| int16 | 176 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| int8 | 176 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,969 | 45,7 ejecuciones/s (CPU) | 762 MB |
| q8 | 115 MB | CPU, WASM | 0,984 | 17,0 ejecuciones/s | 368 MB |
| yd-q4sf16 | 175 MB | GPU, CPU, WASM | 0,992 | 38,4 ejecuciones/s (GPU) | 1.525 MB |
| mxfp4 | 163 MB | TensorRT, CPU | 0,979 | no disponible | no disponible |

Nota: una ejecucion equivale a una llamada de cada componente a traves de entradas grabadas. La memoria medida corresponde a una carga ligera con el pool de memoria por defecto de ONNX Runtime. El tamano es lo que carga un programa (decoder fusionado o su par dividido, no ambos). Para `mxfp4` la calidad se midio decodificando los mismos pesos a float16, ya que ONNX Runtime 1.29 no dispone de kernel para computar float4 en la maquina de pruebas; la licencia Apache 2.0 y demas datos no disponibles en el repositorio.

## Requisitos de hardware

- GPU: cualquier GPU con ONNX Runtime CUDA; el autor midio fp16, yd-q4sf16 y fp8 en una RTX 4070 Ti (12 GB). La fp16 considera 1,961 MB de memoria del proceso y 41,0 ejecuciones por segundo.
- CPU: `int8` (45,7 ejecuciones/s, 762 MB) y `q8` (17,0 ejecuciones/s, 368 MB) sobre Intel i7-8700K con ONNX Runtime 1.29.
- NPU y WebNN: `int16` e `int8`.
- Navegador: WebGPU necesita onnxruntime-web 1.30 o superior e importar `onnxruntime-web/webgpu`; la importacion generica `onnxruntime-web` conserva un proveedor WebGPU antiguo que produce salidas incorrectas en algunos grafos fp16. WASM funciona desde cualquiera de las dos importaciones.
- TensorRT: `fp8`, `int8`, `mxfp4` son las indicadas por el autor.
- mxfp4 esta destinada a GPUs que computan FP4; en ONNX Runtime 1.29 no hay kernel para ello.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, onnxruntime-web 1.30+), y las APIs nativas de TensorRT, WebNN y NPU segun la variante.
- Latencia y throughput de las variantes fp8, int16 y mxfp4: no disponibles (no se midieron en sus condiciones propias).

## Comparativa con modelos similares

| Modelo | Parameters | Contexto | Precisiones disponibles | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|---|
| Younicorn/opus-mt-nl-en-ONNX | no disponible (deriva de Helsinki-NLP/opus-mt-nl-en) | no disponible | fp16, fp8, int16, int8, q8, yd-q4sf16, mxfp4 | Apache 2.0 | ONNX | Fidelidad coseno 0,969-1,000 frente a float32 |
| Helsinki-NLP/opus-mt-nl-en | no disponible | no disponible | no disponible | Apache 2.0 | PyTorch/transformers | no disponible |
| no disponible | — | — | — | — | — | — |

## Limitaciones y advertencias

- El repositorio solo publica grafos ONNX; los grafos float32 de referencia no se distribuyen.
- mxfp4 no tiene kernel de computo en ONNX Runtime 1.29 en la maquina de pruebas: su calidad se midio decodificando los pesos a float16 y no hay datos de velocidad ni memoria.
- Algunos grafos fp16 dan salidas incorrectas si se carga onnxruntime-web mediante su importacion generica; es obligatorio usar `onnxruntime-web/webgpu` con version 1.30 o superior.
- La fidelidad coseno del grafo `int8` baja a 0,969 frente al float32; para tareas sensibles a calidad conviene preferir fp16, int16 o yd-q4sf16.
- El modelo es strictamente unidireccional nl -> en; no traduce en -> nl y carece de otras capacidades (tool calling, vision, agentes).
- No se detallan en la informacion disponible sesgos conocidos, riesgos de alucinacion especificos del modelo base ni limitaciones de contexto.
- El tamano reportado del repositorio (2,8 GB) incluye todas las precisiones; cada programa carga solo la variante que use.
- La licencia Apache 2.0 se hereda de Helsinki-NLP/opus-mt-nl-en; no se indican restricciones adicionales de uso comercial.

## Enlaces

- https://huggingface.co/Younicorn/opus-mt-nl-en-ONNX
- https://huggingface.co/Helsinki-NLP/opus-mt-nl-en
- onnxruntime-web 1.30 o superior: https://www.npmjs.com/package/onnxruntime-web

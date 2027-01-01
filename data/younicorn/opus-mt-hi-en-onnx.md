# Younicorn/opus-mt-hi-en-ONNX

## Resumen

`Younicorn/opus-mt-hi-en-ONNX` es un repositorio de grafos ONNX derivados del modelo de traduccion neuronal `Helsinki-NLP/opus-mt-hi-en`, un modelo Marian de traduccion automatica hindi-ingles. Publicado por el usuario Younicorn el 27 de diciembre de 2026, empaqueta en un unico repositorio multiples variantes de precision (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4) junto con sus pesos externos, de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente.

La propuesta no modifica el modelo base: es una conversion y cuantizacion orientada al despliegue en entornos diversos, desde GPU dedicadas hasta CPU, WASM en navegador o NPU. Cada variante se caracteriza por tamano, plataformas soportadas y fidelidad respecto al grafo float32 de referencia (medida como similitud coseno sobre entradas reales), con valores entre 0,979 y 1,000.

Su relevancia actual reside en que facilita la inferencia de traduccion hindi-ingles cuantizada en el navegador (WebGPU/WASM con onnxruntime-web 1.30 o superior) y en dispositivos sin GPU, sin necesidad de convertir los pesos uno mismo. El repositorio ocupa 2,7 GB y la licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 estatico (W8A8), q8 dinamico, yd-q4sf16 (4,5 bits de media, computo fp16), mxfp4 (floats de 4 bits en bloques de 32) |
| Idiomas soportados | hindi (hi) y ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-hi-en` pertenece a la familia Opus-MT, basada en la arquitectura Marian, un transformer encoder-decoder disenado originalmente para traduccion automatica neuronal. El repositorio de Younicorn contiene los grafos exportados a ONNX con nomenclatura `onnx/{component}_{precision}.onnx` y pesos externos adyacentes; el grafo float32 sirve de referencia para construir el resto y no se publica.

Las variantes cuantizadas aplican distintos esquemas: `fp16` usa pesos y computo en float16; `fp8` usa FP8 E4M3 en pesos y activaciones (W8A8); `int16` emplea activaciones int16 con pesos int8 (A16W8); `int8` es cuantizacion estatica W8A8; `q8` es int8 dinamico; `yd-q4sf16` (Youni Dynamic) promedia 4,5 bits con computo en float16; y `mxfp4` usa floats de 4 bits en bloques de 32 con una escala compartida segun el estandar OCP Microscaling. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del corpus ni tecnicas de ajuste como RLHF o DPO. Las mediciones de fidelidad, velocidad y memoria se realizaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29.

## Capacidades

- Traduccion automatica de hindi a ingles (pipeline `translation`).
- Ejecucion multiplataforma: GPU (CUDA), CPU, NPU, WebGPU, WebNN y WASM.
- Compatibilidad con onnxruntime-web 1.30 o superior para uso en navegador.
- Variantes optimizadas para hardware especifico: TensorRT y CUDA para fp8; NPU, TensorRT, CPU, WebNN y WASM para int8; CPU y WASM para q8.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Traduccion de documentos hindi-ingles en servidor: los grafos `fp16` (215 MB) o `int8` (167 MB) pueden cargarse con ONNX Runtime en Python o C++ para traducir lotes de texto con fidelidad respecto al float32 de 0,996-1,000.
- Inferencia en el navegador: la variante `fp16` con onnxruntime-web 1.30 y `executionProviders: ["webgpu"]` permite traducir texto hindi en el cliente sin enviar datos a un servidor; `q8` (109 MB) es la opcion mas ligera para WASM.
- Despliegue en dispositivos sin GPU: `int8` o `int16` estan pensados para NPU, CPU, WebNN y WASM; `int8` alcanza 50,2 ejecuciones/s en CPU i7-8700K con 675 MB de memoria, adecuado para servicios de traduccion en rutas de bajo coste.
- Aplicaciones moviles o embebidas con runtime ONNX: `int16` (167 MB) con pesos int8 y activaciones int16 reduce el consumo de memoria frente a fp16 en hardware con soporte NPU.
- Procesado por lotes de contenido en hindi: `yd-q4sf16` (4,5 bits, 162 MB) mantiene 0,993 de fidelidad con 41,1 ejecuciones/s en GPU y menos memoria que fp16 (981 MB frente a 1.227 MB).
- Investigacion comparativa de cuantizacion: el repositorio reune en un solo lugar siete precisiones del mismo grafo, lo que permite estudiar el equilibrio entre tamano, velocidad, memoria y fidelidad (por ejemplo, mxfp4 con 0,979 frente a fp16 con 1,000) bajo condiciones reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento proporcionados son mediciones de inferencia del propio autor (no benchmarks estandar):

| Precision | Tamano | Plataformas | Fidelidad (similitud coseno a float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 215 MB | GPU, CPU, WebGPU, WASM | 1,000 | 41,1 runs/s (GPU) | 1.227 MB |
| fp8 | 166 MB | TensorRT, CUDA | 0,998 | no disponible | no disponible |
| int16 | 167 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| int8 | 167 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,996 | 50,2 runs/s (CPU) | 675 MB |
| q8 | 109 MB | CPU, WASM | 0,997 | 19,1 runs/s | 335 MB |
| yd-q4sf16 | 162 MB | GPU, CPU, WASM | 0,993 | 41,1 runs/s (GPU) | 981 MB |
| mxfp4 | 151 MB | TensorRT, CPU | 0,979 | no disponible | no disponible |

Nota del autor: una ejecucion corresponde a una llamada de todos los componentes sobre entradas grabadas; las variantes que perdian calidad o no mejoraban se eliminaron. La calidad de `mxfp4` se midio decodificando los mismos pesos a float16 porque ONNX Runtime 1.29 no dispone de kernel para floats de 4 bits en la maquina de pruebas.

## Requisitos de hardware

- VRAM/memoria estimada: el proceso consume entre 335 MB (q8) y 1.227 MB (fp16) en carga ligera segun el autor; lotes mayores o el pool de memoria por defecto de ONNX Runtime aumentan el consumo.
- GPU recomendadas por variante: `fp8` para TensorRT/CUDA; `mxfp4` para GPU con soporte de computo FP4; `fp16` y `yd-q4sf16` para GPU CUDA, WebGPU y CPU.
- Cabe en GPU de consumo: si; las mediciones se hicieron en una RTX 4070 Ti (12 GB), y los tamanos de grafo (109-215 MB) permiten inferencia en GPUs de gama media.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web (WebGPU/WASM, version 1.30 o superior para WebGPU), TensorRT, WebNN y runtimes de NPU.
- Latencia y throughput: 41,1 ejecuciones/s en GPU con fp16 y yd-q4sf16; 50,2 ejecuciones/s en CPU con int8; 19,1 ejecuciones/s con q8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt-hi-en-ONNX | no disponible | no disponible | Fidelidad 0,979-1,000 a float32; 50,2 runs/s (CPU, int8) | apache-2.0 | Hugging Face, ONNX |
| Helsinki-NLP/opus-mt-hi-en | no disponible | no disponible | Referencia del anterior; datos del original no disponibles en la informacion proporcionada | apache-2.0 | Hugging Face (modelo base) |

No se dispone de datos sobre otros modelos comparables de traduccion hindi-ingles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos en la informacion disponible; al ser un derivado directo de Opus-MT, hereda las limitaciones del corpus de entrenamiento original, cuyos detalles no se indican.
- Riesgo de alucinacion: no evaluado; en traduccion automatica, las cuantizaciones agresivas pueden introducir desplazamientos de calidad medibles como la caida de fidelidad de mxfp4 (0,979).
- Limitaciones de contexto: la longitud de contexto no esta documentada; el modelo solo cubre los idiomas hi y en.
- Uso comercial: la licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `Helsinki-NLP/opus-mt-hi-en`.
- Caveats de produccion: con WebGPU en navegador, la importacion plana `onnxruntime-web` usa un proveedor WebGPU antiguo y algunos grafos `fp16` producen salidas incorrectas; hay que importar `onnxruntime-web/webgpu` (1.30 o superior). `mxfp4` requiere hardware con computo FP4 para tener rendimiento real; sin el, solo se midio calidad. El consumo de memoria depende del pool de ONNX Runtime y del tamano de lote.
- Advertencia sobre el repositorio: creado en diciembre de 2026 y con 31 descargas; no cuenta con validacion comunitaria significativa (0 likes).

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/opus-mt-hi-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-hi-en

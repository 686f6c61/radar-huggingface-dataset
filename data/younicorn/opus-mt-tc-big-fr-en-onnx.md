# Younicorn/opus-mt-tc-big-fr-en-ONNX

## Resumen

`opus-mt-tc-big-fr-en-ONNX` es una coleccion de grafos ONNX cuantizados del modelo de traduccion automatica `Helsinki-NLP/opus-mt-tc-big-fr-en`, publicada por el usuario Younicorn. El modelo base es un transformer Marian (familia opus-mt-tc) especializado en traduccion frances-ingles e ingles-frances, desarrollado originalmente por el grupo Language Technology de la Universidad de Helsinki (Helsinki-NLP). La aportacion de este repositorio es empaquetar el modelo en multiples precisiones (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4) con pesos externos en formato `.onnx_data`, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js o navegador via WebGPU/WASM) pueda cargarlo directamente.

El repositorio agrupa todas las precisiones bajo la nomenclatura `onnx/{componente}_{precision}.onnx` y documenta tamano, fidelidad respecto al grafo float32, velocidad y memoria para cada una, medidos sobre una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29. La precision mas ligera (`yd-q4sf16`, 268 MB) conserva un chrF de 61.80 en WMT fr-en frente al 62.65 de `fp16`, lo que permite desplegar traduccion neuronal de calidad competitiva en entornos con recursos muy limitados, incluido el navegador.

El repositorio ocupa 10,9 GB, acumula 122 descargas y se actualizo por ultima vez el 31 de diciembre de 2026. La licencia es dual (`apache-2.0-and-cc-by-4.0`), heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Marian (familia opus-mt-tc), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 (W8A8 estatica), q8 (int8 dinamica), yd-q4sf16 (4,5 bits medios, computo fp16), mxfp4 (MXFP4, bloques de 32) |
| Idiomas soportados | en, fr |
| Licencia | apache-2.0-and-cc-by-4.0 (dual, heredada del modelo base) |
| Formato de pesos | ONNX con pesos externos `.onnx_data` |

Tabla de precisiones documentada por el autor:

| Precision | Tamano | Plataformas | Calidad (WMT fr-en chrF) | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 683 MB | GPU, CPU, WebGPU, WASM | 62.65 | 1.000 | 38,8 runs/s (GPU) | 935 MB |
| fp8 | 554 MB | TensorRT, CUDA | no disponible | 0.997 | 39,0 runs/s | 756 MB |
| int16 | 553 MB | NPU, CPU, WebNN, WASM | no disponible | 1.000 | no disponible | no disponible |
| int8 | 553 MB | NPU, TensorRT, CPU, WebNN, WASM | no disponible | 0.996 | 21,3 runs/s (CPU) | 1.002 MB |
| q8 | 343 MB | CPU, WASM | 62.61 | 0.996 | 14,2 runs/s | 361 MB |
| yd-q4sf16 | 268 MB | GPU, CPU, WebGPU, WASM | 61.80 | 0.986 | 35,7 runs/s (GPU) | 725 MB |
| mxfp4 | 345 MB | TensorRT, CPU | 62.49 | 0.974 | no disponible | no disponible |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt-tc-big-fr-en`, un transformer seq2seq de tipo Marian perteneciente a la serie "big" del proyecto OPUS-MT-TC (Translation Corpora). Este repositorio no ha reentrenado el modelo: se limita a exportarlo a ONNX y producir cuantizaciones de distintas precisiones. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del corpus, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas propias del modelo base.

La innovacion destacable esta en el empaquetado: cada componente del modelo (codificador, decodificador fusionado o su par dividido) se publica en siete precisiones, con fidelidad medida por similitud coseno de las salidas frente al grafo float32 de referencia. El autor indica que las variantes que perdian calidad o no aportaban ganancia fueron eliminadas. La variante `yd-q4sf16` ("Youni Dynamic") es una cuantizacion propia del autor que promedia 4,5 bits con computo en float16, y `mxfp4` emplea el formato MXFP4 de OCP (flotantes de 4 bits en bloques de 32 con una escala compartida).

## Capacidades

- Traduccion automatica neuronal frances-ingles e ingles-frances.
- Ejecucion en Python, C++, C#, transformers.js y navegador (WebGPU y WASM mediante onnxruntime-web 1.30 o superior).
- Inferencia en GPU (CUDA, TensorRT), CPU y NPU segun la precision elegida.
- Seleccion de precision en funcion del compromiso entre tamano, velocidad y calidad (desde 268 MB en `yd-q4sf16` hasta 683 MB en `fp16`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Traduccion de documentacion tecnica en pipelines de CI/CD: el grafo `q8` (343 MB) corre en CPU a 14,2 runs/s y permite traducir ficheros Markdown o cadenas de interfaz sin GPU dedicada.
- Traduccion en el navegador sin servidor: con `yd-q4sf16` (268 MB) y onnxruntime-web 1.30+ via WebGPU, una aplicacion web puede traducir texto de usuario localmente sin enviar datos a terceros.
- Servicio de traduccion de alto rendimiento en GPU: `fp16` o `fp8` sobre RTX 4070 Ti o superiores alcanzan unas 39 runs/s con fidelidad 0.997-1.000 respecto a float32.
- Traduccion de correos y atencion al cliente bilingue: integracion en un backend C# o Python que recibe texto en frances o ingles y devuelve la traduccion en milisegundos.
- Despliegue en dispositivos de borde con NPU: la variante `int16` (553 MB, A16W8) esta orientada a NPU, CPU, WebNN y WASM, apta para portatiles o dispositivos sin GPU dedicada.
- Traduccion de subtitulos o transcripciones en lote: el throughput de 14-39 runs/s permite procesar cientos de segmentos por minuto en un solo equipo.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas de fidelidad y calidad por precision, util para estudiar el impacto de la cuantizacion en traduccion neuronal.

## Benchmarks y rendimiento

El autor solo publica la metrica chrF en WMT fr-en para las precisiones medidas, junto a la fidelidad (similitud coseno frente a float32):

| Precision | WMT fr-en chrF | Fidelidad a float32 |
|---|---|---|
| fp16 | 62.65 | 1.000 |
| q8 | 62.61 | 0.996 |
| mxfp4 | 62.49 | 0.974 |
| yd-q4sf16 | 61.80 | 0.986 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, BLEU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: entre 361 MB (`q8`) y 1.002 MB (`int8`); `fp16` ocupa 935 MB y `yd-q4sf16` 725 MB en carga ligera segun el autor.
- GPU recomendadas: el autor midio sobre NVIDIA RTX 4070 Ti (12 GB) con CUDA; `fp8` esta orientado a TensorRT y CUDA; `mxfp4` a GPUs que computen FP4.
- Cabe holgadamente en cualquier GPU de consumo reciente (RTX 3060, RTX 4060, RTX 4070 Ti) e incluso en CPU.
- Despliegue: ONNX Runtime en Python, C++, C#, NPU, TensorRT, WebNN, WASM y onnxruntime-web con WebGPU (version 1.30 o superior).
- Latencia y throughput estimados (un run = una llamada a todos los componentes): 38,8 runs/s en GPU con `fp16`, 39,0 runs/s con `fp8`, 21,3 runs/s en CPU con `int8`, 14,2 runs/s con `q8`, 35,7 runs/s en GPU con `yd-q4sf16`.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/opus-mt-tc-big-fr-en-ONNX | no disponible | fr, en | no disponible | apache-2.0-and-cc-by-4.0 | ONNX (7 precisiones) |
| Helsinki-NLP/opus-mt-tc-big-fr-en | no disponible | fr, en | no disponible | apache-2.0 / cc-by-4.0 | PyTorch / safetensors |
| Helsinki-NLP/opus-mt-fr-en | no disponible | fr, en | no disponible | apache-2.0 | PyTorch |

La comparativa de rendimiento frente a otras alternativas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo cubre frances e ingles; no debe usarse con otros idiomas.
- No se documentan sesgos conocidos ni tasas de alucinacion especificas, aunque como cualquier modelo seq2seq de traduccion puede producir omisiones o traducciones plausibles pero incorrectas.
- La longitud de contexto no esta publicada.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir directamente las mediciones de fidelidad sin reconstruirlos.
- `mxfp4` no dispone de kernel de computo FP4 en ONNX Runtime 1.29; su calidad se midio decodificando los pesos a float16, y no se aportan datos de velocidad ni memoria.
- En el navegador es obligatorio onnxruntime-web 1.30 o posterior para WebGPU; el proveedor WebGPU antiguo del import plano de `onnxruntime-web` no carga las capas de 8 bits (`yd-q4sf16`) y produce salidas erroneas en algunos grafos `fp16`.
- La licencia dual `apache-2.0-and-cc-by-4.0` implica que el uso comercial requiere cumplir la atribucion CC-BY-4.0 del modelo base.
- Solo hay 122 descargas y 0 likes: el repositorio no tiene validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/opus-mt-tc-big-fr-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-fr-en
- Licencia referenciada: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-fr-en (campo `license_link` de la model card)

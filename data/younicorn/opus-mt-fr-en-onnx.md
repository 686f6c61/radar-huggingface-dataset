# Younicorn/opus-mt-fr-en-ONNX

## Resumen

`Younicorn/opus-mt-fr-en-ONNX` es un paquete de grafos ONNX del modelo de traduccion automatica `Helsinki-NLP/opus-mt-fr-en` (familia OPUS-MT, arquitectura Marian), publicado por el usuario Younicorn. El repositorio reune en un unico lugar el modelo base convertido a ONNX en siete precisiones distintas (`fp16`, `fp8`, `int16`, `int8`, `q8`, `yd-q4sf16` y `mxfp4`), de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlas directamente sin pasar por PyTorch.

El modelo resuelve la traduccion de frances a ingles en entornos de inferencia donde el despliegue en ONNX es preferible a PyTorch: navegador (WebGPU/WASM), CPU sin GPU, NPU o TensorRT. La relevancia de esta ficha radica en que documenta de forma cuantitativa el compromiso entre tamano, calidad (chrF en wmt-fr-en y fidelidad coseno frente a float32), velocidad y memoria de cada precision, algo poco habitual en conversiones ONNX de modelos de traduccion.

El repositorio ocupa 2,9 GB e incluye pesos externos (`*.onnx_data`) junto a cada grafo; los grafos float32 de referencia no se publican.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder, text2text-generation) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 estatico (W8A8), q8 dinamico, yd-q4sf16 (4,5 bits de media, computo fp16), mxfp4 (4 bits float en bloques de 32) |
| Idiomas soportados | frances (fr) y ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es una conversion ONNX del modelo `Helsinki-NLP/opus-mt-fr-en`, de la familia OPUS-MT basada en la arquitectura Marian (transformer encoder-decoder para generacion texto-a-texto). El repositorio no aporta informacion sobre el entrenamiento original: no se indican numero de tokens, composicion del corpus ni si hubo ajuste por RLHF o DPO. Lo que si documenta el autor es el proceso de conversion y cuantizacion: cada grafo se deriva de un grafo float32 de referencia (no publicado) y se eliminan las variantes que perdian calidad o no aportaban ganancia.

La innovacion tecnica destacable es la precision `yd-q4sf16` ("Youni Dynamic"), que almacena pesos a 4,5 bits de media con computo en float16, y el soporte de `mxfp4` (OCP Microscaling: pesos float de 4 bits en bloques de 32 con una escala compartida), orientado a GPUs con computo FP4. El autor advierte que ONNX Runtime 1.29 no tiene kernel para computar float de 4 bits en la maquina de pruebas, por lo que la calidad de `mxfp4` se midio decodificando los mismos pesos a float16, sin datos de velocidad ni memoria.

## Capacidades

- Traduccion automatica de texto frances a ingles (pipeline `translation`).
- Generacion texto-a-texto con arquitectura encoder-decoder Marian.
- Ejecucion en multiples entornos mediante ONNX Runtime: Python, C++, C#, y en navegador con `onnxruntime-web` (WebGPU y WASM; se requiere la version 1.30 o posterior para WebGPU).
- Seleccion de precision segun el destino: `fp16`/`fp8`/`yd-q4sf16` para GPU, `int8`/`q8` para CPU, `int16` para NPU/WebNN/WASM, `mxfp4` para GPUs con FP4.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Traduccion de documentacion tecnica en pipelines de CI/CD: el grafo `q8` (107 MB, 5,1 frases/s en CPU) permite traducir ficheros Markdown o cadenas de recursos en un runner sin GPU, con una calidad chrF 60,39 en wmt-fr-en, practicamente identica a `fp16`.
- Traduccion en el navegador sin servidor: `fp16` o `yd-q4sf16` cargados con `onnxruntime-web/webgpu` (1.30+) permiten traducir contenido de usuario en cliente, con 48,8 y 44,0 frases/s respectivamente en una RTX 4070 Ti.
- Atencion al cliente multilingue en backend ligero: el modelo puede traducir mensajes entrantes en frances a ingles antes de pasarlos a un LLM o a un sistema de tickets, con `int8` (437 MB, 3,9 frases/s en CPU) para despliegues sin GPU.
- Procesamiento por lotes en servidor con GPU: `fp16` (212 MB, 623 MB de memoria en carga ligera) o `fp8` en TensorRT (163 MB, 523 MB de memoria, 48,6 frases/s) permiten traducir grandes volumenes de texto con latencia baja.
- Despliegue en dispositivos con NPU o WebNN: `int16` (438 MB, fidelidad 1,000 frente a float32) es la opcion indicada por el autor para NPU, CPU, WebNN y WASM cuando se prioriza fidelidad numerica sobre tamano.
- Traduccion en aplicaciones de escritorio o moviles con C#/C++: al ser grafos ONNX con pesos externos, se integran en cualquier programa ONNX Runtime sin dependencia de PyTorch, usando `q8` en CPU o `yd-q4sf16` con GPU.
- Evaluacion comparativa de cuantizaciones: el repositorio sirve como banco de pruebas para medir el impacto de cada precision (chrF y fidelidad coseno) en un modelo de traduccion concreto antes de adoptar una politica de cuantizacion.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La calidad se expresa como chrF en wmt-fr-en o como fidelidad coseno frente al grafo float32 (1 = identico). La memoria es la del proceso en carga ligera.

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 212 MB | GPU, CPU, WebGPU, WASM | chrF 60,30 (wmt-fr-en) | 48,8 frases/s (GPU) | 623 MB |
| `fp8` | 163 MB | TensorRT, CUDA | fidelidad 0,998 | 48,6 frases/s | 523 MB |
| `int16` | 438 MB | NPU, CPU, WebNN, WASM | fidelidad 1,000 | no disponible | no disponible |
| `int8` | 437 MB | NPU, TensorRT, CPU, WebNN, WASM | chrF 55,18 (wmt-fr-en) | 3,9 frases/s (CPU) | 733 MB |
| `q8` | 107 MB | CPU, WASM | chrF 60,39 (wmt-fr-en) | 5,1 frases/s (CPU) | 324 MB |
| `yd-q4sf16` | 157 MB | GPU, CPU, WebGPU, WASM | chrF 59,69 (wmt-fr-en) | 44,0 frases/s (GPU) | 515 MB |
| `mxfp4` | 148 MB | TensorRT, CPU | chrF 59,82 (wmt-fr-en) | no disponible | no disponible |

Notas del autor: la velocidad y memoria de `fp8` son su ganancia sobre `fp16` en TensorRT aplicada a la fila de `fp16`; los campos vacios no se midieron en las condiciones propias de esa precision; los grafos float32 de referencia no se publican.

## Requisitos de hardware

- VRAM estimada: el autor reporta memoria de proceso en carga ligera de 623 MB (`fp16`), 523 MB (`fp8`), 515 MB (`yd-q4sf16`), 733 MB (`int8`) y 324 MB (`q8`); lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.
- GPU recomendadas: los datos se midieron en una RTX 4070 Ti (12 GB); `fp8` requiere TensorRT o CUDA; `mxfp4` esta pensado para GPUs con computo FP4.
- Cabe en GPU de consumo: si, todas las precisiones caben ampliamente en una GPU de consumo; `fp16` y `yd-q4sf16` se ejecutan a 48,8 y 44,0 frases/s en la RTX 4070 Ti.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), `onnxruntime-web` 1.30+ para WebGPU y WASM, TensorRT, WebNN y NPU para `int16`.
- Latencia y throughput: 48,8 frases/s (`fp16`, GPU), 48,6 frases/s (`fp8`, TensorRT), 44,0 frases/s (`yd-q4sf16`, GPU), 5,1 frases/s (`q8`, CPU) y 3,9 frases/s (`int8`, CPU).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia estructural, el modelo base sin cuantizar es `Helsinki-NLP/opus-mt-fr-en` (misma arquitectura Marian, licencia Apache 2.0, pesos PyTorch), del que este repositorio es una conversion ONNX multi-precision.

| Modelo | Formato | Precisiones | Licencia | Datos de rendimiento |
|---|---|---|---|---|
| `Younicorn/opus-mt-fr-en-ONNX` | ONNX | 7 (fp16 a mxfp4) | Apache 2.0 | chrF y velocidad por precision (ver tabla) |
| `Helsinki-NLP/opus-mt-fr-en` | PyTorch | float32 | Apache 2.0 | no disponible en esta ficha |

## Limitaciones y advertencias

- Solo traduce de frances a ingles; no es un modelo multilingue general ni bidireccional.
- No se documentan sesgos conocidos, pero al ser un modelo de traduccion entrenado con corpus OPUS puede reflejar sesgos de esos datos.
- Riesgo de alucinacion en traduccion: no se aportan metricas de fidelidad semantica mas alla de chrF; `int8` pierde calidad de forma notable (chrF 55,18 frente a 60,30 de `fp16`).
- `mxfp4` no tiene kernel de computo FP4 en ONNX Runtime 1.29 en la maquina de pruebas; su calidad se midio decodificando a float16 y no hay datos de velocidad ni memoria.
- En navegador, la importacion `onnxruntime-web` clasica usa el proveedor WebGPU antiguo: las capas de 8 bits (`yd-q4sf16`) no cargan y algunos grafos `fp16` dan salidas incorrectas; hay que importar `onnxruntime-web/webgpu` 1.30 o posterior.
- Los grafos float32 de referencia no se publican, por lo que no se puede reproducir la fidelidad coseno sin reconstruirlos.
- Licencia Apache 2.0 (la del modelo base): permite uso comercial con las obligaciones habituales de atribucion y aviso.
- El repositorio ocupa 2,9 GB porque incluye todas las precisiones; en produccion conviene descargar solo el grafo necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt-fr-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-fr-en

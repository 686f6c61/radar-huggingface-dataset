# Younicorn/opus-mt-en-it-ONNX

## Resumen

`Younicorn/opus-mt-en-it-ONNX` es un paquete de grafos ONNX que reempaqueta el modelo de traduccion automatica `Helsinki-NLP/opus-mt-en-it` (familia OPUS-MT de la Universidad de Helsinki, arquitectura Marian) en siete precisiones distintas dentro de un unico repositorio. El objetivo es facilitar el despliegue de la traduccion ingles-italiano en entornos muy diversos: desde servidores con GPU y TensorRT hasta navegadores con WebGPU o WASM, pasando por CPU y NPU.

El modelo original es un transformer encoder-decoder de la familia Marian, entrenado para traduccion unidireccional EN-IT con los corpus OPUS. El reempaquetado no introduce cambios en los pesos ni en la calidad del modelo base; su valor anadido esta en la oferta de variantes cuantizadas y en las mediciones de fidelidad, velocidad y memoria que el autor publica para cada una.

La relevancia practica esta en la licencia Apache-2.0 heredada del modelo base, la disponibilidad de precisiones de tan solo 128 MB (`q8`) aptas para CPU y WASM, y variantes como `yd-q4sf16` (4,5 bits de media con computo float16, 201 MB, 35,5 ejecuciones por segundo en GPU) que permiten ejecutar traduccion en tiempo real con huella de memoria reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian transformer encoder-decoder (modelo base Helsinki-NLP/opus-mt-en-it) |
| Parametros totales | no disponible (no se indica en la informacion proporcionada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), int8 estatico (W8A8), q8 dinamico, yd-q4sf16 (4,5 bits medios, computo fp16), mxfp4 (bloques de 32) |
| Idiomas soportados | ingles (en) y italiano (it); traduccion unidireccional en -> it |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `Helsinki-NLP/opus-mt-en-it` pertenece a la familia OPUS-MT de la Universidad de Helsinki, basada en la arquitectura Marian: un transformer encoder-decoder disenado para traduccion automatica neuronal. El reempaquetado de Younicorn exporta cada componente del modelo (encoder, decoder y, segun la variante, decoder fusionado o emparejado) a grafos ONNX con pesos externos en archivos `*.onnx_data`.

No se dispone de informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del corpus OPUS utilizado ni si hubo etapas de RLHF o DPO. El proceso de reempaquetado no modifica los pesos: las precisiones se generan mediante cuantizacion post-entrenamiento y la calidad se evalua como similitud coseno frente al grafo float32 de referencia. Segun el autor, las variantes que perdian calidad o no aportaban ventajas fueron eliminadas y los grafos float32 de referencia no se publican.

## Capacidades

- Traduccion automatica unidireccional de ingles a italiano.
- Ejecucion multiplataforma de los grafos ONNX: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU y WASM (con onnxruntime-web 1.30 o posterior para WebGPU; la importacion `onnxruntime-web` simple conserva un proveedor WebGPU antiguo que da salidas incorrectas en algunos grafos `fp16`).
- Siete precisiones disponibles en un mismo repositorio: `fp16` (254 MB), `fp8` (195 MB), `int16` (564 MB), `int8` (563 MB), `q8` (128 MB), `yd-q4sf16` (201 MB) y `mxfp4` (190 MB).
- `mxfp4` esta pensado para GPU con computo FP4 (OCP Microscaling); ONNX Runtime 1.29 no dispone de kernel para floats de 4 bits en la maquina de prueba, por lo que su calidad se midio decodificando los pesos a float16.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso ni modo de pensamiento (etiquetas think), propias de modelos generativos conversacionales y no de un traductor Marian.

## Casos de uso

- Traduccion de documentacion tecnica de ingles a italiano en backend Python: el grafo `fp16` (254 MB, 39,0 runs/s en GPU) se carga con ONNX Runtime y traduce lotes de parrafos dentro de un pipeline ETL.
- Traduccion en el navegador con WebGPU: usando `onnxruntime-web/webgpu` 1.30 o posterior, la variante `q8` (128 MB) o `yd-q4sf16` (201 MB) permite traducir texto en cliente sin enviar datos al servidor.
- Servicios de traduccion en tiempo real en CPU: la variante `q8` alcanza 14,4 runs/s y 423 MB de memoria en un i7-8700K, suficiente para atender solicitudes interactivas en una maquina sin GPU.
- Despliegue en entornos edge o embebidos con NPU: `int8` e `int16` apuntan a NPU, WebNN y WASM, con 563-564 MB de huella y fidelidad coseno de 0,972 y 1,000 respectivamente.
- Traduccion de contenido de comercio electronico (fichas de producto, resenas) de forma masiva en GPU: `yd-q4sf16` (201 MB, 35,5 runs/s en RTX 4070 Ti) ofrece un equilibrio entre fidelidad (0,994) y throughput.
- Integracion en pipelines con TensorRT: `fp8` (195 MB, fidelidad 0,998) y `mxfp4` (190 MB, fidelidad 0,982) estan indicados para GPUs con kernels FP8/FP4.
- Traduccion en aplicaciones C#/.NET de escritorio: los grafos ONNX con pesos externos se cargan directamente desde ONNX Runtime sin dependencias de framework Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, BLEU u otros). El autor publica mediciones de fidelidad, velocidad y memoria por precision, realizadas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Plataformas | Fidelidad (coseno vs. float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 254 MB | GPU, CPU, WebGPU, WASM | 1,000 | 39,0 runs/s (GPU) | 2.167 MB |
| `fp8` | 195 MB | TensorRT, CUDA | 0,998 | no medido | no medido |
| `int16` | 564 MB | NPU, CPU, WebNN, WASM | 1,000 | no medido | no medido |
| `int8` | 563 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,972 | 20,6 runs/s (CPU) | 942 MB |
| `q8` | 128 MB | CPU, WASM | 0,989 | 14,4 runs/s | 423 MB |
| `yd-q4sf16` | 201 MB | GPU, CPU, WASM | 0,994 | 35,5 runs/s (GPU) | 1.483 MB |
| `mxfp4` | 190 MB | TensorRT, CPU | 0,982 | no medido | no medido |

Una ejecucion (run) corresponde a una llamada de todos los componentes con entradas grabadas. La memoria se mide con carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime la incrementan.

## Requisitos de hardware

- VRAM/memoria de proceso: entre 423 MB (`q8`) y 2.167 MB (`fp16`) segun la precision; `yd-q4sf16` ocupa 1.483 MB, `int8` 942 MB.
- Cabe en cualquier GPU de consumo: las mediciones se hicieron en una RTX 4070 Ti de 12 GB para `fp16` y `yd-q4sf16`, pero la huella real es inferior a 3 GB en todos los casos.
- CPU: Intel i7-8700K probado con `q8` (14,4 runs/s) e `int8` (20,6 runs/s); no requiere GPU.
- Aceleradores: `int16` e `int8` incluyen NPU y WebNN; `fp8` y `mxfp4` orientados a TensorRT/CUDA (FP8/FP4).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), onnxruntime-web 1.30+ para WebGPU, WASM, TensorRT y WebNN.
- Latencia/throughput: 39,0 runs/s en GPU con `fp16`, 35,5 runs/s con `yd-q4sf16`, 20,6 runs/s en CPU con `int8` y 14,4 runs/s con `q8`. No se informa latencia por token ni por secuencia individual.

## Comparativa con modelos similares

| Modelo | Tamano | Formato | Idiomas | Licencia | Observaciones |
|---|---|---|---|---|---|
| `Younicorn/opus-mt-en-it-ONNX` | 128-564 MB segun precision | ONNX | en -> it | Apache-2.0 | 7 precisiones, metricas de fidelidad y speed publicadas |
| `Helsinki-NLP/opus-mt-en-it` | no disponible en esta informacion | PyTorch/Transformers | en -> it | Apache-2.0 | Modelo base original; sin cuantizaciones ONNX |
| Otros modelos OPUS-MT ONNX de terceros | no disponible | ONNX | en -> it | Apache-2.0 (heredada) | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de datos en la informacion proporcionada sobre alternativas como NLLB-200 u otros traductores comparables en tamano o tarea.

## Limitaciones y advertencias

- Traduccion unidireccional en -> it: no traduce italiano a ingles ni otros pares.
- Calidad medida solo como similitud coseno frente al grafo float32 en entradas grabadas; no se publican metricas de calidad de traduccion (BLEU, COMET, etc.).
- `int8` pierde mas fidelidad (0,972) que el resto; en produccion sensible a calidad conviene validar con muestras propias.
- `mxfp4` no tiene kernel nativo en ONNX Runtime 1.29; su velocidad y memoria reales no estan medidas y solo es adecuado para GPUs con computo FP4.
- En WebGPU, la importacion `onnxruntime-web` simple (no `/webgpu` 1.30+) produce salidas incorrectas en algunos grafos `fp16`.
- La memoria del proceso puede crecer con lotes grandes o el pool de memoria por defecto de ONNX Runtime; las cifras publicadas son con carga ligera.
- Sesgos: no se documentan sesgos especificos en la model card; al heredar el modelo OPUS-MT, hereda los sesgos de los corpus OPUS.
- Riesgo de alucinacion en traduccion: no se documenta; como todo modelo neuronal puede producir omisiones o invenciones en textos fuera de dominio.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt-en-it-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-it
- Proyecto OPUS-MT (Helsinki-NLP): https://github.com/Helsinki-NLP/Opus-MT-train (referencia general del proyecto; no aparece enlazado en la model card)

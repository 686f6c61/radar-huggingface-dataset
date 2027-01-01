# Younicorn/opus-mt-en-hi-ONNX

## Resumen

`Younicorn/opus-mt-en-hi-ONNX` es un repositorio de grafos ONNX cuantizados del modelo de traduccion automatica `Helsinki-NLP/opus-mt-en-hi`, un transformer Marian entrenado para traducir de ingles a hindi. El autor, Younicorn, publica en un unico repositorio todas las precisiones disponibles (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4), con los pesos externos en ficheros `.onnx_data` adyacentes, de modo que cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente.

La relevancia practica del modelo reside en la disponibilidad de variantes ligeras: el grafo `q8` ocupa 110 MB y el `fp16` 217 MB, lo que permite ejecutar traduccion ingles-hindi en CPU, GPU, WebGPU o WASM, incluido el navegador. El autor documenta fidelidad respecto al grafo float32 de referencia (similitud coseno entre 0.988 y 1.000) y mediciones de velocidad y memoria sobre una RTX 4070 Ti de 12 GB y un Intel i7-8700K.

El modelo base es un transformer Marian de traduccion con licencia Apache 2.0 y soporte para los idiomas ingles y hindi. El repositorio tiene un tamano total de 2.7 GB, ya que agrupa todas las precisiones y sus pesos externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Marian (seq2seq) exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8), int8 estatico (W8A8), q8 dinamico, yd-q4sf16 (4.5 bits de media, computo fp16), mxfp4 (4 bits en bloques de 32) |
| Idiomas soportados | ingles (en), hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos `.onnx_data`; fp16, fp8, int16, int8, q8, yd-q4sf16, mxfp4 |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de la familia Marian, la arquitectura empleada por el proyecto OPUS-MT de Helsinki-NLP para traduccion automatica neuronal. El repositorio no incluye el grafo float32 de referencia, que el autor describe como la base a partir de la cual se generan las demas precisiones y que no se publica. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de RLHF o DPO.

La innovacion tecnica del repositorio es la publicacion conjunta de multiples precisiones con metricas de fidelidad frente al grafo float32: `fp16` (fidelidad 1.000, 217 MB), `fp8` (0.999, 167 MB), `int16` (1.000, 169 MB), `int8` (0.996, 168 MB), `q8` (0.998, 110 MB), `yd-q4sf16` (0.996, 165 MB) y `mxfp4` (0.988, 153 MB). Las variantes que perdian calidad o no aportaban nada fueron eliminadas y no aparecen listadas.

## Capacidades

- Traduccion automatica de ingles a hindi mediante pipeline `translation`.
- Ejecucion en multiples backends de ONNX Runtime: Python, C++, C#, WebGPU (onnxruntime-web 1.30 o posterior) y WASM.
- Inferencia en GPU con CUDA, en CPU, en NPU y en WebNN segun la precision elegida.
- Precisiones con fidelidad documentada frente al grafo float32, lo que permite seleccionar el equilibrio entre tamano, velocidad y calidad.
- Formato `mxfp4` orientado a GPUs que computan FP4 (OCP Microscaling).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Traduccion de contenido editorial en servidor: cargando el grafo `int8` o `q8` en ONNX Runtime sobre CPU se pueden traducir articulos, fichas de producto o documentacion de ingles a hindi sin GPU, con una huella de proceso de 335 MB en `q8` y 706 MB en `int8`.
- Traduccion en el navegador: con `onnxruntime-web` 1.30 o posterior y el proveedor WebGPU (o WASM) se puede integrar traduccion ingles-hindi del lado del cliente, cargando el grafo `fp16` (217 MB) o `q8` (110 MB) sin enviar texto a un servidor.
- Atencion al cliente multilingue: el modelo permite traducir mensajes de soporte en ingles a hindi en tiempo real dentro de un pipeline de chat, usando `fp16` en GPU (41.0 runs/s medidos en RTX 4070 Ti) para mantener baja latencia.
- Localizacion de interfaces y aplicaciones: traduccion por lotes de cadenas de texto en procesos de build o CI, con el grafo `q8` o `int8` ejecutandose en CPU y sin dependencia de servicios externos.
- Traduccion en dispositivos de borde: las variantes `int16`, `int8` y `mxfp4` estan pensadas para NPU, TensorRT o CPU, lo que permite desplegar traduccion en equipos con recursos limitados.
- Procesamiento de documentos en tarjetas graficas de consumo: el grafo `yd-q4sf16` (165 MB, 36.8 runs/s en GPU, 977 MB de memoria) cabe en GPUs de gama media y permite traducir lotes de documentos en local.
- Integracion en aplicaciones .NET o C++: al estar en formato ONNX estandar, puede embeberse en aplicaciones de escritorio sin stack Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de traduccion (BLEU, chrF, MMLU, etc.) en la informacion disponible. El autor si publica metricas de fidelidad, velocidad y memoria de cada precision, medidas con ONNX Runtime 1.29 en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K:

| Precision | Tamano | Ejecuta en | Fidelidad (coseno vs float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 217 MB | GPU, CPU, WebGPU, WASM | 1.000 | 41.0 runs/s (GPU) | 1.437 MB |
| `fp8` | 167 MB | TensorRT, CUDA | 0.999 | no disponible | no disponible |
| `int16` | 169 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| `int8` | 168 MB | NPU, TensorRT, CPU, WebNN, WASM | 0.996 | 39.7 runs/s (CPU) | 706 MB |
| `q8` | 110 MB | CPU, WASM | 0.998 | 18.4 runs/s | 335 MB |
| `yd-q4sf16` | 165 MB | GPU, CPU, WASM | 0.996 | 36.8 runs/s (GPU) | 977 MB |
| `mxfp4` | 153 MB | TensorRT, CPU | 0.988 | no disponible | no disponible |

Una ejecucion equivale a una llamada de todos los componentes del modelo sobre entradas grabadas. La velocidad y la memoria de las celdas vacias no se midieron en las condiciones propias de esa precision. En `mxfp4`, ONNX Runtime 1.29 no dispone de kernel para computar floats de 4 bits en la maquina de pruebas, por lo que la calidad se midio decodificando los mismos pesos a float16.

## Requisitos de hardware

- Memoria de proceso medida en carga ligera: 1.437 MB con `fp16` en GPU, 977 MB con `yd-q4sf16` en GPU, 706 MB con `int8` en CPU y 335 MB con `q8`. Un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendada segun la medicion del autor: NVIDIA RTX 4070 Ti de 12 GB para las variantes con CUDA. `fp8` requiere TensorRT o CUDA; `mxfp4` esta orientado a GPUs que computan FP4.
- Cabe en GPU de consumo: `fp16` y `yd-q4sf16` se ejecutaron en una RTX 4070 Ti con comodidad; por tamano de grafo (110-217 MB), las variantes ligeras caben en GPUs de gama media y baja.
- CPU: `int8` alcanza 39.7 runs/s y `q8` 18.4 runs/s en un Intel i7-8700K.
- Navegador: WebGPU requiere `onnxruntime-web` 1.30 o posterior importado como `onnxruntime-web/webgpu`; la importacion plana de `onnxruntime-web` usa el proveedor WebGPU antiguo, donde algunos grafos `fp16` dan salidas incorrectas.
- Proveedores de ejecucion soportados: CUDA, TensorRT, CPU, NPU, WebNN, WebGPU y WASM.
- Opciones de despliegue adicionales (vLLM, llama.cpp, Ollama, TGI): no aplicables o no documentadas para este formato ONNX de traduccion.
- Latencia: no se publica latencia por peticion; solo runs/s del conjunto completo de componentes sobre entradas grabadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| `Younicorn/opus-mt-en-hi-ONNX` | no disponible | no disponible | en, hi | Apache 2.0 | ONNX cuantizado (7 precisiones) | Hugging Face, 34 descargas, 1 like |
| `Helsinki-NLP/opus-mt-en-hi` | no disponible | no disponible | en, hi | Apache 2.0 | PyTorch/Transformers | Hugging Face (modelo base) |
| Otras variantes ONNX de OPUS-MT | no disponible | no disponible | segun par de idiomas | Apache 2.0 | ONNX | no disponible |

El modelo base `Helsinki-NLP/opus-mt-en-hi` es la alternativa directa en formato PyTorch; el repositorio ONNX anade las precisiones cuantizadas y la ejecucion sin Python/Transformers. No se dispone de datos de benchmarks para comparar la calidad de traduccion frente a otros sistemas.

## Limitaciones y advertencias

- El repositorio no publica metricas de calidad de traduccion (BLEU, chrF); la fidelidad coseno documentada mide la similitud con el grafo float32, no la calidad linguistica frente a una referencia humana.
- El grafo float32 de referencia no se publica, por lo que no es posible reproducir las mediciones de fidelidad desde el repositorio.
- `mxfp4` presenta la fidelidad mas baja (0.988) y no tiene mediciones propias de velocidad y memoria en las condiciones de prueba del autor.
- En navegador, usar la importacion plana de `onnxruntime-web` con el proveedor WebGPU antiguo puede producir salidas incorrectas con grafos `fp16`; es necesario `onnxruntime-web` 1.30 o posterior con `executionProviders: ["webgpu"]`.
- La memoria medida corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.
- El modelo solo soporta el par de idiomas ingles-hindi; no hay evidencia de cobertura multilingue adicional.
- No hay informacion disponible sobre sesgos del modelo base ni sobre evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan condiciones adicionales del autor del repositorio ONNX.
- La longitud de contexto del modelo base no esta documentada en la informacion disponible, lo que limita planificar traducciones de documentos largos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt-en-hi-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-hi

# Younicorn/opus-mt-es-en-ONNX

## Resumen

`Younicorn/opus-mt-es-en-ONNX` es un repositorio de grafos ONNX cuantizados del modelo de traduccion automatica `Helsinki-NLP/opus-mt-es-en`, basado en la arquitectura Marian NMT y orientado a la traduccion de espanol a ingles. El autor, Younicorn, publica en un unico repositorio todas las precisiones disponibles (`onnx/{component}_{precision}.onnx`) para que cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlas directamente, incluyendo entornos de navegador con WebGPU y WASM.

El valor diferencial del repositorio es la matriz de precisiones: fp16, fp8, int16, int8, q8, una cuantizacion propia denominada `yd-q4sf16` (Youni Dynamic, 4,5 bits de media con computo en float16) y `mxfp4` (floats de 4 bits en bloques de 32, formato OCP Microscaling). El autor incluye metricas de fidelidad (similitud coseno frente al grafo float32 de referencia), velocidad y memoria medidas en una RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29.

El modelo traduce exclusivamente entre espanol e ingles y se distribuye bajo licencia Apache 2.0, heredada del modelo base. Es relevante para despliegues de traduccion en produccion con requisitos estrictos de latencia y memoria, y especialmente para inferencia en navegador o en dispositivos sin GPU dedicada, donde la disponibilidad de variantes int8, q8 y mxfp4 permite ajustar el compromiso entre tamano y calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian NMT (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), int8 estatico (W8A8), q8 dinamico, yd-q4sf16 (4,5 bits de media, computo fp16), mxfp4 (4-bit floats en bloques de 32) |
| Idiomas soportados | espanol, ingles |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es una conversion a ONNX de `Helsinki-NLP/opus-mt-es-en`, un sistema de traduccion neuronal basado en la arquitectura Marian (transformer encoder-decoder) entrenado originalmente en el marco del proyecto OPUS de la Universidad de Helsinki. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

La innovacion tecnica del repositorio reside en la cadena de cuantizacion y en la publicacion de metricas de fidelidad frente al grafo float32 de referencia: fp16 y int16 alcanzan fidelidad 1.000, fp8 0.997, q8 0.993, yd-q4sf16 0.989, int8 0.985 y mxfp4 0.980. Los grafos float32 de referencia no se publican. El repo se actualizo el 31 de diciembre de 2026 y ocupa 2,8 GB en total.

## Capacidades

- Traduccion de texto de espanol a ingles (pipeline `translation`).
- Ejecucion en multiples backends de ONNX Runtime: Python, C++, C#, transformers.js.
- Inferencia en navegador mediante WebGPU y WASM (requiere onnxruntime-web 1.30 o posterior; la importacion `onnxruntime-web/webgpu` es necesaria para WebGPU, ya que `onnxruntime-web` a secas usa un proveedor WebGPU antiguo que produce salidas incorrectas en algunos grafos fp16).
- Despliegue en GPU (CUDA, TensorRT), CPU, NPU y WebNN segun la precision elegida.
- Soporte de cuantizacion MXFP4 (OCP Microscaling) para GPUs con computo FP4 nativo.
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento.

## Casos de uso

- Traduccion en navegador sin servidor: los grafos q8 (113 MB) y yd-q4sf16 (169 MB) se ejecutan en WASM o WebGPU con onnxruntime-web 1.30, permitiendo traducir espanol a ingles en el cliente sin enviar datos a un backend.
- Servicio de traduccion de alta concurrencia en CPU: la variante q8 alcanza 17,3 runs/s en un Intel i7-8700K con 352 MB de memoria de proceso, adecuada para APIs de traduccion de bajo coste.
- Traduccion en GPU de baja gama: fp16 (223 MB) rinde 40,2 runs/s en una RTX 4070 Ti con 1.493 MB de memoria, util para pipelines de localizacion de contenido.
- Procesamiento por lotes de documentos: integrable en pipelines ETL en Python con ONNX Runtime para traducir corpus de espanol a ingles antes de indexarlos o analizarlos.
- Inferencia en dispositivos edge con NPU: la variante int16 (173 MB, fidelidad 1.000) esta pensada para NPU, CPU, WebNN y WASM.
- Despliegue en TensorRT para produccion: fp8 e int8 estan soportados por TensorRT y CUDA, con fidelidades de 0.997 y 0.985 respectivamente.
- Traduccion en entornos C# o aplicaciones de escritorio: los grafos ONNX se cargan directamente desde ONNX Runtime para .NET sin dependencias de Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor publica metricas propias de fidelidad, velocidad y memoria:

| Precision | Tamano | Plataformas | Fidelidad (vs float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 223 MB | GPU, CPU, WebGPU, WASM | 1.000 | 40,2 runs/s (GPU) | 1.493 MB |
| fp8 | 172 MB | TensorRT, CUDA | 0.997 | no disponible | no disponible |
| int16 | 173 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| int8 | 173 MB | NPU, TensorRT, CPU, WebNN, WASM | 0.985 | 38,3 runs/s (CPU) | 731 MB |
| q8 | 113 MB | CPU, WASM | 0.993 | 17,3 runs/s | 352 MB |
| yd-q4sf16 | 169 MB | GPU, CPU, WASM | 0.989 | 40,4 runs/s (GPU) | 1.115 MB |
| mxfp4 | 159 MB | TensorRT, CPU | 0.980 | no disponible | no disponible |

Notas del autor: la velocidad se midio en una NVIDIA RTX 4070 Ti (12 GB) con CUDA y en un Intel i7-8700K para las precisiones de CPU, con ONNX Runtime 1.29. "Run" se define como una llamada de todos los componentes sobre entradas grabadas. La memoria corresponde al proceso en carga ligera. mxfp4 se midio decodificando sus pesos a float16 porque ONNX Runtime 1.29 no tiene kernel de computo FP4 en la maquina de pruebas.

## Requisitos de hardware

- VRAM/memoria estimada: entre 113 MB (q8) y 223 MB (fp16) de pesos; el proceso completo requiere 352 MB (q8) a 1.493 MB (fp16) en carga ligera.
- GPU recomendadas: RTX 4070 Ti (medida por el autor), GPUs con CUDA para fp16/fp8/yd-q4sf16, TensorRT para fp8/int8/mxfp4 y GPUs con computo FP4 para mxfp4.
- Cabe holgadamente en cualquier GPU de consumo actual (incluso integradas) y en CPU sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (Python, C++. C#, .NET), onnxruntime-web 1.30+ (WebGPU y WASM), TensorRT, WebNN y NPU.
- Rendimiento medido: 40,2-40,4 runs/s en GPU (RTX 4070 Ti) para fp16 y yd-q4sf16; 38,3 runs/s en CPU (i7-8700K) para int8; 17,3 runs/s en CPU para q8. Latencia por peticion no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Younicorn/opus-mt-es-en-ONNX | no disponible | no disponible | es-en | apache-2.0 | ONNX cuantizado (7 precisiones) | Conversion cuantizada con metricas de fidelidad |
| Helsinki-NLP/opus-mt-es-en | no disponible | no disponible | es-en | apache-2.0 | PyTorch | Modelo base original (Marian NMT) |
| Otros modelos de traduccion es-en | no disponible | no disponible | no disponible | no disponible | no disponible | No se han aportado datos comparativos en la informacion disponible |

## Limitaciones y advertencias

- Solo traduce de espanol a ingles; no soporta otras direcciones ni otros pares de idiomas.
- La cuantizacion introduce perdida de calidad medible: int8 (0.985), yd-q4sf16 (0.989) y mxfp4 (0.980) se alejan del float32 de referencia; para maxima fidelidad usar fp16 o int16 (1.000).
- mxfp4 no tiene medicion de velocidad ni memoria en la maquina de pruebas; su rendimiento real depende de GPUs con computo FP4.
- En navegador, usar `onnxruntime-web` sin la importacion `webgpu` puede producir salidas incorrectas en grafos fp16 con el proveedor WebGPU antiguo; se requiere onnxruntime-web 1.30 o posterior.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir las metricas de fidelidad desde el repositorio.
- Riesgo de alucinacion y sesgos del modelo base (Marian NMT entrenado sobre corpus OPUS) no documentados en la informacion disponible.
- La longitud maxima de contexto no esta documentada en la model card; conviene validarla empíricamente antes de traducir textos largos.
- El repositorio tiene un uso muy bajo (36 descargas, 0 likes) y fue creado el 27 de diciembre de 2026, por lo que no hay historial de validacion de la comunidad.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de licencia, sin restricciones adicionales conocidas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt-es-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-es-en

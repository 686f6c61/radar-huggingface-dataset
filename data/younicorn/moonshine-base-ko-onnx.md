# Younicorn/moonshine-base-ko-ONNX

## Resumen

`Younicorn/moonshine-base-ko-ONNX` es un repositorio de grafos ONNX cuantizados del modelo de reconocimiento automatico del habla `UsefulSensors/moonshine-base-ko`, una variante en coreano de la familia Moonshine. Lo publica el usuario Younicorn y su proposito es ofrecer el modelo base en multiples precisiones (fp32, fp16, int16, yd-q4sf16, q4f16 y q4) dentro de un unico repositorio, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlos directamente sin conversion previa.

El modelo resuelve la transcripcion de audio en coreano con una huella de memoria reducida: la variante mas ligera, `q4f16`, ocupa 60 MB y la de mayor fidelidad, `fp32`, 247 MB. El repositorio completo pesa 2.2 GB porque incluye todas las precisiones y sus pesos externos (`*.onnx_data`).

Su relevancia actual radica en que permite desplegar ASR en coreano en entornos con recursos limitados, incluidos navegadores mediante WebGPU y WASM, con una perdida de fidelidad medida y documentada frente al grafo float32 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Moonshine; grafo ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), yd-q4sf16 (4.5 bits medios), q4f16, q4 |
| Idiomas soportados | coreano (ko) |
| Licencia | other (base-model-licence, heredada de UsefulSensors/moonshine-base-ko) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, el numero de parametros ni el proceso de entrenamiento del modelo base `UsefulSensors/moonshine-base-ko` en la informacion proporcionada. El repositorio es una conversion a ONNX del modelo base, no un entrenamiento nuevo.

La innovacion tecnica destacable de este repositorio es la publicacion conjunta de todas las precisiones en una unica estructura `onnx/{component}_{precision}.onnx`, con el grafo float32 como referencia a partir del cual se construyen las demas variantes. La precision `yd-q4sf16` (Youni Dynamic) usa 4.5 bits de media con computo en float16. Se indica que las variantes que perdian calidad o no aportaban nada fueron eliminadas. En `int16` no existe `decoder_with_past_model`, por lo que debe tomarse el de `fp16`.

## Capacidades

- Reconocimiento automatico del habla (ASR) en coreano.
- Ejecucion en multiples precisiones con fidelidad medida frente a float32.
- Inferencia en GPU (CUDA), CPU, NPU, WebGPU y WASM segun la precision.
- Carga directa desde cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js).
- Uso en navegador con `onnxruntime-web` 1.30 o superior para WebGPU y WASM.
- No se documentan capacidades de tool calling, agentes, vision ni audio adicional.

## Casos de uso

- Transcripcion de audio en coreano en aplicaciones de escritorio: el grafo `q4f16` (60 MB) o `q4` (98 MB) permite integrar ASR en una app local sin GPU dedicada, cargando el modelo con ONNX Runtime en CPU.
- Subtitulado en tiempo real en navegador: usando `onnxruntime-web` con WebGPU y la variante `fp16` (124 MB), se puede transcribir audio capturado por el microfono directamente en el cliente.
- Procesamiento por lotes en servidor: la variante `fp32` (247 MB, 36.1 runs/s en RTX 4070 Ti) es adecuada para pipelines de transcripcion masiva donde prima la fidelidad.
- Despliegue en dispositivos edge con NPU: la variante `int16` (115 MB, A16W8) esta pensada para NPU, CPU, WebNN y WASM, con fidelidad 1.000 frente a float32.
- Integracion en aplicaciones C# o .NET: al ser grafos ONNX estandar, pueden cargarse desde ONNX Runtime para .NET sin dependencias de Python.
- Transcripcion en entornos con memoria muy restringida: `q4` reduce el consumo a 153 MB de memoria de proceso, aunque baja a 9.9 runs/s en CPU.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye todas las precisiones con metricas de fidelidad, lo que permite elegir el compromiso calidad/velocidad/memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad ASR (WER, CER) en la informacion disponible. Si se documentan metricas de fidelidad frente al grafo float32, medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Fidelidad (coseno vs fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 247 MB | GPU, CPU, WebGPU, WASM | referencia | 36.1 runs/s (GPU) | 613 MB |
| fp16 | 124 MB | GPU, CPU, WebGPU, WASM | 1.000 | 33.1 runs/s (GPU) | 429 MB |
| int16 | 115 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| yd-q4sf16 | 85 MB | GPU, CPU, WebGPU, WASM | 0.979 | 32.9 runs/s (GPU) | 351 MB |
| q4f16 | 60 MB | GPU, CPU, WebGPU, WASM | 0.954 | 34.0 runs/s (GPU) | 365 MB |
| q4 | 98 MB | CPU, WASM | 0.919 | 9.9 runs/s | 153 MB |

Una ejecucion ("run") corresponde a una llamada de todos los componentes sobre entradas grabadas. La memoria indicada es la del proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.

## Requisitos de hardware

- VRAM/memoria de proceso estimada: entre 153 MB (`q4`) y 613 MB (`fp32`) en carga ligera.
- GPU recomendadas: cualquier GPU con CUDA para las variantes GPU; las mediciones se hicieron en una RTX 4070 Ti (12 GB).
- Cabe en GPU de consumo: si, con amplio margen; el modelo es de tamano reducido (60-247 MB).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, .NET), onnxruntime-web 1.30+ (WebGPU y WASM), WebNN para `int16`.
- Latencia y throughput: 32.9-36.1 runs/s en GPU para fp32, fp16, yd-q4sf16 y q4f16; 9.9 runs/s en CPU para `q4`.
- Nota para navegador: en WebGPU debe importarse `onnxruntime-web/webgpu` (1.30+) y crear la sesion con `executionProviders: ["webgpu"]`; el import plano `onnxruntime-web` usa un proveedor WebGPU antiguo donde las capas de 8 bits (`yd-q4sf16`) no cargan y algunos grafos `fp16` dan salidas incorrectas.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El unico punto de referencia directo es el modelo base sin cuantizar `UsefulSensors/moonshine-base-ko`, del que este repositorio es una conversion ONNX.

| Modelo | Formato | Precisiones | Licencia | Disponibilidad |
|---|---|---|---|---|
| Younicorn/moonshine-base-ko-ONNX | ONNX | fp32, fp16, int16, yd-q4sf16, q4f16, q4 | other (base-model-licence) | Hugging Face |
| UsefulSensors/moonshine-base-ko | no disponible | no disponible | other (base-model-licence) | Hugging Face |

## Limitaciones y advertencias

- Solo soporta coreano; no hay datos de otros idiomas.
- No se han publicado metricas de calidad ASR (WER/CER); la fidelidad coseno mide similitud con float32, no precision de transcripcion.
- La cuantizacion `q4` reduce la fidelidad a 0.919 y la velocidad en CPU a 9.9 runs/s.
- En `int16` falta `decoder_with_past_model`; debe usarse el de `fp16`.
- En navegador, el import plano `onnxruntime-web` puede producir salidas incorrectas en `fp16` y no carga `yd-q4sf16`; es obligatorio `onnxruntime-web/webgpu` 1.30+.
- La licencia es `other` (base-model-licence); deben revisarse las condiciones de uso comercial en el enlace de licencia del modelo base antes de desplegar en produccion.
- No se documentan sesgos conocidos ni riesgo de alucinacion en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/moonshine-base-ko-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-base-ko
- Licencia: https://huggingface.co/UsefulSensors/moonshine-base-ko

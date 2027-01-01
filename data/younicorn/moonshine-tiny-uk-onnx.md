# Younicorn/moonshine-tiny-uk-ONNX

## Resumen

`moonshine-tiny-uk-ONNX` es la version en formato ONNX del modelo de reconocimiento automatico del habla (ASR) `moonshine-tiny-uk`, publicado por Younicorn. El modelo base pertenece a la familia Moonshine, una arquitectura de transcripcion de audio disenada para ser ligera y eficiente, y que en este caso esta especializada en el idioma ucraniano (`uk`). La variante ONNX agrupa en un solo repositorio todas las precisiones de cuantizacion disponibles (`fp32`, `fp16`, `int16`, `q8` y `q4`), cada una como grafos `onnx/{component}_{precision}.onnx` con pesos externos (`*.onnx_data`).

El problema que resuelve es el despliegue de ASR en ucraniano en entornos donde no es viable cargar un modelo grande: navegador (WebGPU y WASM), CPU, NPU o movil. La cuantizacion q8 reduce el modelo a 39 MB y opera en CPU a 11,0 ejecuciones por segundo con una fidelidad de 0,997 respecto al grafo fp32; la variante q4 ocupa 63 MB con velocidad de 18,8 ejecuciones por segundo y fidelidad 0,953. La referencia `fp32` ocupa 147 MB y alcanza 43,4 ejecuciones por segundo en GPU con CUDA.

Es relevante ahora porque cualquier runtime de ONNX (Python, C++, C#, transformers.js) puede cargar directamente estos grafos, permitiendo transcripcion local y privada en el navegador sin servidor. El repositorio pesa 1,7 GB por incluir todas las precisiones en un único lugar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Moonshine (ASR), exportado a ONNX; componentes encoder y decoder |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), q8 (int8 dinamico), q4 (pesos 4-bit con computo fp32) |
| Idiomas soportados | ucraniano (`uk`) |
| Licencia | `other` — base-model-licence (heredada de UsefulSensors/moonshine-tiny-uk) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Detalle de precisiones publicadas en el repositorio:

| Precision | Tamano | Ejecuta en | Fidelidad (vs fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 147 MB | GPU, CPU, WebGPU, WASM | referencia | 43,4 runs/s (GPU) | 479 MB |
| fp16 | 74 MB | GPU, CPU, WebGPU, WASM | 1,000 | 39,3 runs/s (GPU) | 409 MB |
| int16 | 72 MB | NPU, CPU, WebNN, WASM | 1,000 | no medido | no medido |
| q8 | 39 MB | CPU, WASM | 0,997 | 11,0 runs/s | 196 MB |
| q4 | 63 MB | CPU, WASM | 0,953 | 18,8 runs/s | 100 MB |

Mediciones realizadas sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad se define como la similitud coseno de las salidas frente al grafo fp32 sobre entradas reales.

## Arquitectura y entrenamiento

El modelo base es `UsefulSensors/moonshine-tiny-uk`, una variante del modelo Moonshine de Useful Sensors orientada al reconocimiento del habla en ucraniano. Moonshine se caracteriza por un pipeline encoder-decoder sin las costosas operaciones de padding fijo típicas de Whisper, pensado para inferencia en el borde. La exportacion a ONNX se organiza por componentes: encoder y decoder, con decoder separado en `decoder_with_past_model` para decodificacion autoconsciente de caché. En la precision `int16` no se incluye `decoder_with_past_model` propio y se recomienda usar el de `fp16`.

No se dispone en la informacion proporcionada de detalles sobre volumen de tokens de entrenamiento, composicion del dataset, ni si se aplico RLHF, DPO o fine-tuning supervisado durante el entrenamiento del modelo base. Las variantes que perdian calidad o no aportaban ganancia fueron eliminadas y no se listan; el grafo fp32 se publica como referencia desde el que se construyen las demas precisiones.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ucraniano.
- Transcripcion de audio a texto en tiempo de ejecucion ligero.
- Ejecucion en navegador mediante onnxruntime-web (WebGPU y WASM, version 1.30 o superior).
- Ejecucion en CPU, NPU y WebNN segun la precision elegida (`int16` orientada a NPU/CPU/WebNN; `q8` y `q4` a CPU/WASM).
- Carga directa desde programas ONNX Runtime en Python, C++, C# y transformers.js.
- Decodificacion con cache de clave/valor mediante `decoder_with_past_model` (salvo en `int16`).
- No se documentan capacidades de tool calling, agentes, vision, audio beyond ASR, razonamiento ni generacion de texto general; no disponible.

## Casos de uso

- Transcripcion en el navegador de audio grabado por el usuario: usando onnxruntime-web con WebGPU y el grafo `fp16` (74 MB, fidelidad 1,000), la transcripcion ocurre localmente sin enviar audio a un servidor, lo que es adecuado para aplicaciones de privacidad.
- Subtitulado o notas de reuniones en ucraniano en CPU: cargando `q8` (39 MB, 11,0 runs/s, 196 MB de memoria) en un servidor modesto o portatil, con una fidelidad de 0,997 respecto a fp32.
- Integracion en aplicaciones moviles o embebidas: `int16` (72 MB) orientada a NPU, CPU, WebNN y WASM permite ejecutar transcripcion en dispositivos sin GPU dedicada.
- Pipelines batch de transcripcion en servidor con GPU: `fp32` o `fp16` con CUDA alcanzan 43,4 y 39,3 runs/s en una RTX 4070 Ti, adecuado para procesar volumen de audio en cola.
- Aplicaciones de voz en ucraniano con restricciones de memoria: `q4` ocupa 63 MB y usa 100 MB de proceso con 18,8 runs/s, aunque con fidelidad reducida a 0,953.
- Despliegue en entornos C#/C++ sin Python: los grafos ONNX se cargan directamente con ONNX Runtime en aplicaciones de escritorio, permitiendo transcripcion local sin dependencias de Python.
- Uso desde transformers.js en aplicaciones web sin backend: WASM soportado por `q8`/`q4`/`fp16`/`fp32` facilita transcripcion en el cliente.

## Benchmarks y rendimiento

El repositorio publica mediciones de fidelidad, velocidad y memoria por precision (no de calidad ASR en datasets, como WER):

| Precision | Fidelidad vs fp32 | Velocidad | Memoria | Hardware |
|---|---|---|---|---|
| fp32 | referencia | 43,4 runs/s | 479 MB | RTX 4070 Ti (CUDA) |
| fp16 | 1,000 | 39,3 runs/s | 409 MB | RTX 4070 Ti (CUDA) |
| int16 | 1,000 | no medido | no medido | NPU, CPU, WebNN, WASM |
| q8 | 0,997 | 11,0 runs/s | 196 MB | CPU |
| q4 | 0,953 | 18,8 runs/s | 100 MB | CPU |

No se han publicado resultados de benchmarks de calidad ASR (WER/CER en datasets como Common Voice) en la informacion disponible.

## Requisitos de hardware

- Memoria de proceso segun precision: 479 MB (`fp32`), 409 MB (`fp16`), 196 MB (`q8`), 100 MB (`q4`); `int16` no medido.
- GPU probada por el autor: NVIDIA RTX 4070 Ti (12 GB) con CUDA para `fp32` y `fp16`.
- CPU probada: Intel i7-8700K (precisión `q8` y `q4`).
- Cabe en GPU de consumo: sí, con amplia holgura (menos de 500 MB de proceso incluso en fp32); funciona en cualquier GPU con CUDA o WebGPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web con WebGPU y WASM (version 1.30 o superior para los grafos fp16 en WebGPU), transformers.js, WebNN para `int16`. vLLM, llama.cpp, Ollama o TGI no aplican a este formato/modelo ASR; no disponibles.
- Latencia y throughput: 43,4 runs/s (fp32 GPU), 39,3 runs/s (fp16 GPU), 11,0 runs/s (q8 CPU), 18,8 runs/s (q4 CPU); un run es una llamada a cada componente sobre entradas grabadas.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| moonshine-tiny-uk-ONNX (este) | ASR ucraniano ONNX cuantizado | 39–147 MB segun precision | no disponible | Fidelidad vs fp32: 0,953–1,000 | other (base-model-licence) | Hugging Face, 114 descargas |
| moonshine-ai/moonshine-tiny-uk | ASR ucraniano base de Useful Sensors | no disponible | no disponible | no disponible | other (base-model-licence) | Hugging Face |
| UsefulSensors/moonshine-tiny-uk | ASR ucraniano base | no disponible | no disponible | no disponible | other (base-model-licence) | Hugging Face |

No se dispone en la informacion de comparables alternativos de ASR en ucraniano con datos de rendimiento (por ejemplo WER) para comparar directamente con estas variantes.

## Limitaciones y advertencias

- Solo soporta ucraniano (`uk`); no se documentan otros idiomas.
- No hay datos de calidad ASR (WER/CER) publicados en la informacion disponible, solo fidelidad respecto al grafo fp32, que no garantiza precision frente a audio real.
- La precision `q4` reduce la fidelidad a 0,953; puede degradar la calidad de transcripcion frente a `fp32`/`fp16`.
- En `int16` falta `decoder_with_past_model`; hay que usar el de `fp16`, lo que obliga a mezclar precisiones.
- En navegador, usar el import antiguo `onnxruntime-web` (sin `/webgpu`) puede dar salidas erroneas con algunos grafos `fp16`; se requiere onnxruntime-web 1.30 o posterior e importar `onnxruntime-web/webgpu`.
- Licencia `other` (base-model-licence): los terminos exactos vienen heredados de UsefulSensors/moonshine-tiny-uk y deben revisarse antes de uso comercial.
- El repositorio de 1,7 GB incluye todas las precisiones; en despliegue conviene descargar solo los archivos de la precision necesaria.
- Memoria y velocidad se midieron a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- Sesgos y riesgo de alucinacion no documentados en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/moonshine-tiny-uk-ONNX
- Modelo base / licencia: https://huggingface.co/UsefulSensors/moonshine-tiny-uk
- Modelo base alternativo (tag del repositorio): https://huggingface.co/moonshine-ai/moonshine-tiny-uk

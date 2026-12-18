# Younicorn/whisper-base.en-ONNX

## Resumen

`Younicorn/whisper-base.en-ONNX` es una coleccion de grafos ONNX cuantizados del modelo de reconocimiento automatico del habla `openai/whisper-base.en`, publicada por el usuario Younicorn. El modelo original es un transformer encoder-decoder de 74 millones de parametros entrenado por OpenAI para transcripcion de audio en ingles, y esta variante lo exporta a ONNX Runtime en cuatro precisiones distintas (`fp16`, `q8f16`, `fp8` e `int16`) para su despliegue en GPU, CPU, WebGPU, WASM, TensorRT y NPU.

El interes de esta ficha radica en que concentra en un unico repositorio todas las precisiones utiles del modelo, con tamanos que van de 105 MB (`q8f16`) a 289 MB (`int16`), lo que permite ejecutar transcripcion en navegador o en hardware modesto sin renunciar a la calidad del modelo original. Segun la model card, las variantes `fp16` y `q8f16` mantienen un WER de 8,97 % en fleurs-en, identico al de la referencia en float32.

La ficha se apoya exclusivamente en la informacion publicada en Hugging Face y en la model card; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper base), exportado a ONNX |
| Parametros totales | 74 millones (heredados de `openai/whisper-base.en`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s en Whisper base, no confirmada en la informacion proporcionada) |
| Tipos de cuantizacion | `fp16`, `q8f16` (pesos 8 bits, computo fp16), `fp8` (E4M3, W8A8), `int16` (activaciones int16, pesos int8, A16W8) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/{component}_{precision}.onnx` con pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper base en su variante solo-ingles: un transformer encoder-decoder con 74 millones de parametros, disenado para transcripcion de audio en ingles. El repositorio no reentrena el modelo, sino que exporta los grafos a ONNX Runtime en cuatro precisiones y elimina las variantes que perdian calidad o no aportaban ganancias, segun indica la model card.

El modelo original fue entrenado por OpenAI sobre datos de audio y texto; la model card de esta variante no detalla el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO. La innovacion tecnica destacable de esta publicacion es la disponibilidad simultanea de precisiones para distintos backends: `fp16` y `q8f16` para GPU, CPU, WebGPU y WASM; `fp8` para TensorRT y CUDA; e `int16` para NPU, CPU, WebNN y WASM. La model card advierte que los grafos en float32 son la referencia y no se publican.

## Capacidades

- Transcripcion automatica de voz (ASR) en ingles, tarea principal del pipeline `automatic-speech-recognition`.
- Ejecucion en multiples backends: GPU CUDA, CPU, WebGPU, WASM, TensorRT y NPU, segun la precision elegida.
- Uso en navegador mediante `onnxruntime-web` 1.30 o superior, con `executionProviders: ["webgpu"]` para WebGPU y WASM para CPU.
- Integracion directa en programas ONNX Runtime en Python, C++, C# y transformers.js.
- No se documentan capacidades de generacion de texto libre, codigo, matematicas, vision, tool calling ni agentes; el modelo esta orientado exclusivamente a ASR.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Transcripcion de reuniones y notas de voz en aplicaciones web: el grafo `q8f16` (105 MB) puede cargarse en el navegador con WebGPU o WASM y transcribir audio en ingles sin servidor, gracias a su tamano reducido y a un WER de 8,97 % en fleurs-en.
- Subtitulado de video en tiempo casi real: con `fp16` en GPU se alcanzan 50,3 veces tiempo real, lo que permite generar subtitulos de un video de una hora en aproximadamente un minuto y medio en una RTX 4070 Ti.
- Servicio de transcripcion en produccion con TensorRT: la variante `fp8` reduce el consumo a 632 MB de memoria y mejora la velocidad respecto a `fp16`, adecuada para despliegues con GPUs NVIDIA y cargas concurrentes.
- Procesamiento en dispositivos de borde con NPU: la variante `int16` (A16W8) esta pensada para NPU, CPU, WebNN y WASM, con fidelidad 1,000 respecto a float32, util en portatiles o dispositivos sin GPU dedicada.
- Accesibilidad y dictado por voz en escritorio: integracion en aplicaciones C# o C++ mediante ONNX Runtime para dictado en ingles con latencia baja en CPU.
- Pipelines de analisis de audio en lote: transcripcion de archivos de call center o grabaciones de investigacion en ingles, con la precision `q8f16` para minimizar memoria (711 MB) y mantener la calidad del modelo original.

## Benchmarks y rendimiento

La model card proporciona datos medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Backends | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 146 MB | GPU, CPU, WebGPU, WASM | WER 8,97 % en fleurs-en | 50,3x tiempo real (GPU) | 745 MB |
| `q8f16` | 105 MB | GPU, CPU, WebGPU, WASM | WER 8,97 % en fleurs-en | 57,1x tiempo real (GPU) | 711 MB |
| `fp8` | 127 MB | TensorRT, CUDA | Fidelidad a float32: 0,969 | 52,6x tiempo real | 632 MB |
| `int16` | 289 MB | NPU, CPU, WebNN, WASM | Fidelidad a float32: 1,000 | No medida | No medida |

La velocidad y memoria de `fp8` corresponden a su ganancia sobre `fp16` en TensorRT aplicada a la fila de `fp16`. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: entre 632 MB (`fp8`) y 745 MB (`fp16`) en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) es la referencia medida; cualquier GPU con CUDA para `fp16`, `q8f16` y `fp8`; TensorRT para `fp8`.
- Cabe en GPU de consumo: si, con menos de 1 GB de memoria en carga ligera, por lo que es viable en GPUs de gama media y baja con CUDA.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), `onnxruntime-web` 1.30+ (WebGPU y WASM), TensorRT, WebNN y NPU.
- Latencia y throughput: 50,3x tiempo real con `fp16` en GPU, 57,1x con `q8f16` y 52,6x con `fp8`; no se reportan cifras para CPU ni para `int16`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/whisper-base.en-ONNX` | 74 M | No disponible | WER 8,97 % en fleurs-en (`fp16`/`q8f16`) | Apache 2.0 | Hugging Face, ONNX |
| `openai/whisper-base.en` | 74 M | No disponible | Referencia float32 del anterior | Apache 2.0 | Hugging Face, PyTorch |
| `openai/whisper-small.en` | 244 M | No disponible | No disponible en esta ficha | Apache 2.0 | Hugging Face |
| `openai/whisper-tiny.en` | 39 M | No disponible | No disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia Whisper en ingles; no se dispone de datos de rendimiento de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para transcripcion multilingue.
- Riesgo de alucinacion en audio con ruido, silencios largos o dominios muy alejados del entrenamiento, comportamiento conocido de la familia Whisper.
- Los grafos en float32 no se publican, por lo que no se puede reproducir la referencia exacta de calidad.
- En navegador, la model card advierte que el import plano `onnxruntime-web` mantiene el proveedor WebGPU antiguo: las capas de 8 bits (`q8f16`) no cargan y algunos grafos `fp16` dan salidas incorrectas; es necesario `onnxruntime-web/webgpu` 1.30 o superior.
- Las variantes `fp8` e `int16` tienen restricciones de backend (TensorRT/CUDA y NPU/CPU/WebNN/WASM respectivamente), lo que limita la portabilidad.
- El consumo de memoria medido es en carga ligera; en produccion con batches grandes aumentara.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base `openai/whisper-base.en` y conviene revisar sus terminos.
- El repositorio tiene 89 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/whisper-base.en-ONNX
- Modelo base: https://huggingface.co/openai/whisper-base.en
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.

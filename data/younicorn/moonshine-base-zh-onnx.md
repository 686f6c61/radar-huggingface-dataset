# Younicorn/moonshine-base-zh-ONNX

## Resumen

`Younicorn/moonshine-base-zh-ONNX` es un paquete de grafos ONNX cuantizados del modelo de reconocimiento automatico del habla `UsefulSensors/moonshine-base-zh`, una variante en chino de la familia Moonshine orientada a transcripcion de audio. El autor, Younicorn, no entrena un modelo nuevo: exporta y cuantiza el modelo base a multiples precisiones para que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js, WebGPU o WASM) pueda cargarlo directamente sin depender de PyTorch.

El valor del repositorio esta en reunir en un unico lugar todas las precisiones (fp32, fp16, q8f16, int16, q4f16 y q4) con metricas de fidelidad frente al grafo float32 de referencia, tamano en disco, velocidad y memoria medida en una RTX 4070 Ti (12 GB) y un Intel i7-8700K. El modelo base es de tipo encoder-decoder para ASR con un tamano de parametros no especificado en la informacion disponible; el repo completo ocupa 2,6 GB y cada grafo individual va de 60 MB (q4f16) a 247 MB (fp32).

Es relevante para desarrolladores que necesitan desplegar ASR en chino en entornos sin GPU dedicada, en navegador o en dispositivos con NPU, donde las precisiones de 4 y 8 bits reducen el peso entre 2,5 y 4 veces respecto a fp32 con una fidelidad de salida del 96,7 % al 100 % respecto al modelo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder para reconocimiento automatico del habla (familia Moonshine); detalles internos no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32, fp16, q8f16 (8 bits pesos, compute fp16), int16 (A16W8), q4f16 (4 bits pesos, compute fp16), q4 (4 bits pesos, compute fp32) |
| Idiomas soportados | Chino (variante `-zh` del modelo base); lista completa de idiomas no disponible |
| Licencia | other — base-model-licence, heredada de `UsefulSensors/moonshine-base-zh` |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano del repositorio | 2,6 GB |
| Tamano por grafo | 60 MB (q4f16) a 247 MB (fp32) |
| Libreria | onnx |
| Pipeline | automatic-speech-recognition |
| Modelo base | UsefulSensors/moonshine-base-zh |

## Arquitectura y entrenamiento

El modelo base `moonshine-base-zh` es un sistema de reconocimiento automatico del habla de la familia Moonshine, orientado a transcripcion de audio en chino. La informacion disponible no detalla el numero de capas, dimensiones ocultas, cabezas de atencion ni la composicion del dataset de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifica la longitud maxima de audio procesable.

La innovacion tecnica de este repositorio concreto es la exportacion a ONNX con pesos externos y la cuantizacion sistematica a seis precisiones, cada una pensada para un hardware distinto: fp32 y fp16 para GPU/CPU/WebGPU/WASM, q8f16 para GPU/CPU/WebGPU/WASM, int16 para NPU/CPU/WebNN/WASM, q4f16 para GPU/CPU/WebGPU/WASM y q4 para CPU/WASM. El autor elimina las variantes que perdian calidad o no aportaban nada y publica el grafo fp32 como referencia. Una limitacion documentada: la variante `int16` no incluye `decoder_with_past_model`, por lo que debe tomarse el de `fp16`.

## Capacidades

- Reconocimiento automatico del habla (ASR) en chino, en modo encoder-decoder con decodificacion autoregresiva.
- Ejecucion en multiples backends de ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecucion en navegador mediante WebGPU (requiere onnxruntime-web 1.30 o superior) y WASM.
- Ejecucion en NPU y WebNN con la variante `int16`.
- Seleccion de precision segun el compromiso calidad/memoria/velocidad: desde fp32 (referencia) hasta q4 (4 bits, 148 MB de memoria).
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de audio en navegador: cargando el grafo `q8f16` o `q4f16` con `onnxruntime-web/webgpu` (1.30+) se puede transcribir voz en chino del lado del cliente sin enviar audio a un servidor, con 82 MB o 60 MB de pesos respectivamente.
- Subtitulado y actas en tiempo casi real en CPU: la variante `q4` ocupa 148 MB de memoria y corre a 10,3 runs/s en un i7-8700K, suficiente para transcripcion por lotes de reuniones o llamadas en equipos sin GPU.
- Despliegue en dispositivos con NPU: la variante `int16` (115 MB, A16W8) esta pensada para NPU, CPU, WebNN y WASM, util en portatiles y mini-PC con acelerador neuronal.
- Integracion en aplicaciones .NET o C++: al ser grafos ONNX con pesos externos, se cargan directamente desde ONNX Runtime en C# o C++ sin capa de PyTorch, lo que simplifica el empaquetado en software de escritorio.
- Servicio de transcripcion de alto rendimiento en GPU: con `fp16` (124 MB) se obtienen 32,7 runs/s en una RTX 4070 Ti con fidelidad 1.000 respecto a fp32, adecuado para procesar colas de audio en servidor.
- Prototipado y evaluacion de calidad: el grafo `fp32` (247 MB) sirve como referencia para medir la degradacion de las variantes cuantizadas antes de fijar una precision en produccion.
- Transcripcion embebida en extensiones o apps web sin backend: WASM permite ejecutar el modelo en entornos donde WebGPU no esta disponible, a costa de mayor latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad ASR (WER, CER) en la informacion disponible. El autor si publica metricas de fidelidad, velocidad y memoria medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 247 MB | GPU, CPU, WebGPU, WASM | referencia | 35,0 runs/s (GPU) | 623 MB |
| fp16 | 124 MB | GPU, CPU, WebGPU, WASM | 1.000 | 32,7 runs/s (GPU) | 449 MB |
| q8f16 | 82 MB | GPU, CPU, WebGPU, WASM | 1.000 | 30,8 runs/s (GPU) | 399 MB |
| int16 | 115 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| q4f16 | 60 MB | GPU, CPU, WebGPU, WASM | 0.979 | 30,8 runs/s (GPU) | 371 MB |
| q4 | 98 MB | CPU, WASM | 0.967 | 10,3 runs/s (CPU) | 148 MB |

La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = identico). Un run equivale a una llamada de todos los componentes sobre entradas grabadas. La memoria corresponde a lo que ocupa el proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la memoria de proceso medida va de 148 MB (q4 en CPU) a 623 MB (fp32), valores que en GPU se traducen en un consumo de VRAM del mismo orden.
- GPU recomendadas: el autor midio con una NVIDIA RTX 4070 Ti (12 GB); por el tamano de los grafos (60-247 MB) cabe en cualquier GPU consumer con CUDA, incluidas RTX 3060 o superiores.
- Cabe en GPU consumer: si, en todas las precisiones; `q4f16` (60 MB) es la opcion mas ligera para GPU.
- Cabe en CPU: si, con `q4` (148 MB de memoria, 10,3 runs/s en i7-8700K) como opcion mas eficiente.
- Navegador: WebGPU con onnxruntime-web 1.30 o superior; WASM desde cualquiera de los dos imports. Aviso del autor: el import plano `onnxruntime-web` mantiene el proveedor WebGPU antiguo, donde las capas de 8 bits (`q8f16`) no cargan y algunos grafos `fp16` dan salidas incorrectas.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, onnxruntime-web (WebGPU/WASM) y WebNN; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de texto generativo.
- Latencia y throughput: 35,0 runs/s (fp32 GPU), 32,7 (fp16 GPU), 30,8 (q8f16 y q4f16 GPU), 10,3 (q4 CPU). No hay datos de latencia por segundo de audio.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ASR (WER/CER) ni de especificaciones detalladas de modelos alternativos en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A nivel de empaquetado, este repositorio se distingue de una exportacion ONNX unica por ofrecer seis precisiones en un solo lugar con metricas de fidelidad y velocidad por precision.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/moonshine-base-zh-ONNX | no disponible | no disponible | fidelidad 0,967-1,000; 10,3-35,0 runs/s | other (base-model-licence) | ONNX, 6 precisiones |
| UsefulSensors/moonshine-base-zh | no disponible | no disponible | no disponible | other (base-model-licence) | modelo base original |
| Alternativas ASR en chino | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia es `other` (base-model-licence) heredada del modelo base; las condiciones exactas de uso comercial deben consultarse en el enlace de licencia del modelo base, no se detallan aqui.
- Solo se documenta soporte para chino; el comportamiento en otros idiomas no esta especificado.
- La variante `int16` carece de `decoder_with_past_model`; hay que usar el de `fp16`, lo que complica el despliegue si se mezclan precisiones.
- En navegador, usar el import plano `onnxruntime-web` provoca fallos con `q8f16` y salidas incorrectas en algunos grafos `fp16`; es obligatorio `onnxruntime-web/webgpu` 1.30 o superior para WebGPU.
- La cuantizacion a 4 bits reduce la fidelidad al 0,979 (q4f16) y 0,967 (q4); en produccion conviene validar la tasa de error de transcripcion real, que no se publica.
- No hay datos de sesgos, riesgo de alucinacion en transcripcion ni comportamiento con audio ruidoso o acentos; deben evaluarse con datos propios.
- El repositorio tiene 72 descargas y 0 likes en el momento de la consulta; es un artefacto reciente con poca validacion comunitaria.
- No se especifica la duracion maxima de audio ni el muestreo esperado; hay que consultar la documentacion del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/moonshine-base-zh-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-base-zh
- Licencia (enlace del modelo base): https://huggingface.co/UsefulSensors/moonshine-base-zh

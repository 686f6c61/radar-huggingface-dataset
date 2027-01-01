# Younicorn/moonshine-base-uk-ONNX

## Resumen

moonshine-base-uk-ONNX es un paquete de grafos ONNX cuantizados del modelo de reconocimiento automático del habla (ASR) UsefulSensors/moonshine-base-uk, publicado por el usuario Younicorn. El modelo base pertenece a la familia Moonshine, una arquitectura de ASR orientada a eficiencia en inferencia (pensada originalmente para ejecutarse en dispositivos de borde) y adaptada aquí al ucraniano. Esta ficha describe el repositorio ONNX, no el modelo original en PyTorch.

El repositorio reúne en un único lugar todas las precisiones disponibles (`fp16`, `q8f16`, `int16`, `q8`, `q4f16`, `q4`), con pesos externos en ficheros `*.onnx_data`. Cualquier programa que use ONNX Runtime (Python, C++, C#, transformers.js, onnxruntime-web) puede cargarlos directamente, lo que permite desplegar ASR en servidor, CPU, GPU, navegador (WebGPU/WASM) o aceleradores NPU/WebNN sin reconvertir el modelo.

Su relevancia actual es práctica: ofrece variantes de 69 MB a 152 MB por componente, con fidelidad frente a float32 entre 0,962 y 1,000, y un rendimiento medido de hasta 32,3 ejecuciones por segundo en una RTX 4070 Ti. El repositorio ocupa 2,6 GB en total porque agrupa todas las precisiones y sus ficheros de pesos externos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Moonshine (modelo base: UsefulSensors/moonshine-base-uk) |
| Parámetros totales | No disponible en la información proporcionada |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | fp16, q8f16, int16 (A16W8), q8 (int8 dinámico), q4f16, q4 |
| Idiomas soportados | No disponibles (modelo base orientado a ucraniano, según el sufijo `-uk`) |
| Licencia | other (`base-model-licence`, heredada de UsefulSensors/moonshine-base-uk) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Tabla de precisiones publicada por el autor (mediciones en una NVIDIA RTX 4070 Ti de 12 GB con CUDA y un Intel i7-8700K, con ONNX Runtime 1.29; una ejecución corresponde a una llamada a todos los componentes sobre entradas grabadas):

| Precisión | Tamaño | Ejecuta en | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 152 MB | GPU, CPU, WebGPU, WASM | 1,000 | 32,3 ejecuciones/s (GPU) | 465 MB |
| `q8f16` | 98 MB | GPU, CPU, WebGPU, WASM | 1,000 | 30,6 ejecuciones/s (GPU) | 411 MB |
| `int16` | 129 MB | NPU, CPU, WebNN, WASM | 1,000 | No disponible | No disponible |
| `q8` | 79 MB | CPU, WASM | 0,998 | 5,8 ejecuciones/s (CPU) | 300 MB |
| `q4f16` | 69 MB | GPU, CPU, WebGPU, WASM | 0,976 | 29,9 ejecuciones/s (GPU) | 383 MB |
| `q4` | 107 MB | CPU, WASM | 0,962 | 9,8 ejecuciones/s (CPU) | 155 MB |

## Arquitectura y entrenamiento

El modelo base es UsefulSensors/moonshine-base-uk, de la familia Moonshine, especializada en reconocimiento automático del habla. Este repositorio no aporta información sobre la arquitectura interna, los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo alineamiento (RLHF/DPO); dichos detalles no están disponibles en la información proporcionada.

La contribución técnica de este repositorio es la conversión y cuantización de los grafos a ONNX en seis precisiones, con algoritmos distintos en peso y activación: `fp16` con pesos y cómputo float16; `q8f16` con pesos de 8 bits y cómputo float16; `int16` con activaciones int16 y pesos int8 (A16W8); `q8` con int8 dinámico en pesos y activaciones; `q4f16` con pesos de 4 bits y cómputo float16; y `q4` con pesos de 4 bits y cómputo float32. El autor indica que las variantes que perdían calidad o no aportaban ganancia fueron eliminadas, y que los grafos float32 de referencia no se publican. También señala que `int16` no incluye `decoder_with_past_model` y debe usarse el de `fp16`.

## Capacidades

- Reconocimiento automático del habla (pipeline `automatic-speech-recognition`) sobre audio en ucraniano.
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js y onnxruntime-web.
- Inferencia en GPU (proveedor CUDA), CPU, WebGPU y WASM en navegador; `int16` además soporta NPU y WebNN.
- Dos modos de decodificación disponibles según el tamaño: decodificador fusionado o el par separado (no ambos a la vez).
- Cuantización selectiva con fidelidad medida frente a float32 (entre 0,962 y 1,000).
- Etiquetas think: no aplicable; no se menciona nada al respecto en la model card.
- Soporte de tool calling, agentes, visión, audio bidireccional o razonamiento multi-paso: no disponible; el modelo es exclusivamente ASR.

## Casos de uso

- Transcripción en ucraniano en servidor: desplegar `fp16` o `q8f16` con ONNX Runtime y el proveedor CUDA para transcribir audio de forma batcheada, usando la variante fusionada para simplificar el pipeline.
- Aplicación web de transcripción en el navegador: cargar `q4f16` o `q8f16` con onnxruntime-web 1.30 o superior y `executionProviders: ["webgpu"]`, de modo que el audio del usuario no salga del dispositivo; con `q8f16` la fidelidad medida es 1,000 y el tamaño es de 98 MB.
- Transcripción en CPU de bajo coste: usar `q8` (79 MB, 0,998 de fidelidad) o `q4` (107 MB, 0,962 de fidelidad, 155 MB de memoria) en servidores sin GPU, con velocidades medidas de 5,8 y 9,8 ejecuciones por segundo respectivamente en un i7-8700K.
- Integración en aplicaciones .NET o C++: cargar los `.onnx` y sus `.onnx_data` directamente con ONNX Runtime, útil en软件 de escritorio o sistemas embebidos con Windows o Linux donde no se quiere dependencia de Python.
- Ejecución en dispositivos con NPU: emplear `int16` (129 MB, fidelidad 1,000) con WebNN o proveedores de NPU, complementando el decodificador con el `decoder_with_past_model` de `fp16`.
- Pipelines de transcripción en el borde con WASM: usar `q4` o `q8` en entornos WASM sin acceso a GPU, con tamaños de 79 a 107 MB y memorias de 155 a 300 MB, adecuados para dispositivos con recursos limitados.
- Prototipado rápido con transformers.js: integrar los grafos en una página o script de Node mediante `@huggingface/transformers` y onnxruntime-web, con WASM como ruta de ejecución garantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (WER, MMLU, HumanEval, GSM8K u otros) en la información disponible. Las únicas métricas publicadas son de eficiencia y fidelidad de cuantización, recogidas en la tabla de especificaciones: fidelidad mediante similitud coseno frente a float32 (de 0,962 en `q4` a 1,000 en `fp16`, `q8f16` e `int16`) y velocidad en ejecuciones por segundo (de 5,8 en `q8` sobre CPU a 32,3 en `fp16` sobre GPU).

## Requisitos de hardware

- VRAM y memoria de proceso por precisión (según el autor): 465 MB en `fp16`, 411 MB en `q8f16`, 383 MB en `q4f16`, 300 MB en `q8` y 155 MB en `q4`. La memoria indicada es la del proceso con carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime consumen más.
- Tamaño de los ficheros por programa cargado: 152 MB (`fp16`), 129 MB (`int16`), 107 MB (`q4`), 98 MB (`q8f16`), 79 MB (`q8`) y 69 MB (`q4f16`). Se carga el decodificador fusionado o el par separado, no ambos.
- GPU recomendadas: el autor midió en una NVIDIA RTX 4070 Ti de 12 GB; no se publican recomendaciones adicionales. Por las cifras de memoria, cualquier GPU con 1 GB o más de VRAM libre puede ejecutar las variantes compatibles con CUDA.
- Cabe en GPU de consumo: sí; con 69 a 152 MB de pesos y menos de 470 MB de memoria de proceso, es viable en tarjetas de gama media y en iGPU con soporte de WebGPU o de proveedores de ONNX Runtime.
- CPU: el autor midió con un Intel i7-8700K; `q8` y `q4` están diseñadas para CPU y WASM.
- Aceleradores específicos: `int16` soporta NPU y WebNN; `fp16` y las variantes `f16` soportan WebGPU.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, onnxruntime-web (requiere la versión 1.30 o superior para el proveedor WebGPU propio) y onnxruntime-web/webgpu con `executionProviders: ["webgpu"]`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo ASR en formato ONNX.
- Latencia y throughput: 32,3 ejecuciones/s en GPU con `fp16`, 30,6 con `q8f16`, 29,9 con `q4f16`, 5,8 en CPU con `q8` y 9,8 en CPU con `q4`. Para `int16` no se midió velocidad.
- Repositorio completo: 2,6 GB, incluyendo todas las precisiones y sus ficheros `.onnx_data`.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño del artefacto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| moonshine-base-uk-ONNX | ASR Moonshine cuantizado en ONNX (6 precisiones) | 69–152 MB por componente | No disponible (base orientado a ucraniano) | other (`base-model-licence`) | Hugging Face, librería onnx |
| UsefulSensors/moonshine-base-uk | ASR Moonshine en PyTorch (modelo base) | No disponible | No disponible | other (licencia base) | Hugging Face |
| Otras variantes ASR ucraniano en ONNX | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de parámetros ni de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a formato, tamaño de artefactos, licencia y disponibilidad.

## Limitaciones y advertencias

- La licencia es "other", heredada de UsefulSensors/moonshine-base-uk, con enlace a la página del modelo base; no se especifican aquí los términos concretos de uso comercial.
- El repositorio no publica los grafos float32 de referencia, lo que dificulta reproducir internamente las mediciones de fidelidad.
- Las métricas de velocidad se obtuvieron en condiciones concretas (RTX 4070 Ti, CUDA, ONNX Runtime 1.29, i7-8700K, carga ligera); un lote mayor o la configuración de memoria por defecto cambian las cifras.
- `int16` carece de `decoder_with_past_model` propio; hay que usar el de `fp16`, lo que mezcla precisiones en el pipeline.
- En navegador con WebGPU se requiere onnxruntime-web 1.30 o superior: con la importación `onnxruntime-web` estándar el proveedor WebGPU es antiguo, las capas de 8 bits (`q8f16`) no cargan y algunos grafos `fp16` producen salidas incorrectas. WASM funciona con cualquiera de las dos importaciones.
- `q4` reduce la fidelidad a 0,962 y `q4f16` a 0,976 frente a float32; en aplicaciones sensibles a la precisión conviene preferir `fp16`, `q8f16` o `int16` (fidelidad 1,000).
- No hay información sobre sesgos, tasas de error de transcripción (WER), cobertura de acentos o dominios del modelo base de ASR en los datos proporcionados; no se pueden evaluar riesgos de alucinación o rendimiento en idiomas distintos del ucraniano.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/moonshine-base-uk-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-base-uk

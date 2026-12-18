# Younicorn/moonshine-tiny-ko-ONNX

## Resumen

`Younicorn/moonshine-tiny-ko-ONNX` es un paquete de grafos ONNX cuantizados del modelo de reconocimiento automatico del habla (ASR) `UsefulSensors/moonshine-tiny-ko`, una variante en coreano de la familia Moonshine. Lo publica el usuario Younicorn y su proposito es ofrecer todas las precisiones de ejecucion (fp32, fp16, int16, q8 y q4) en un unico repositorio, de modo que cualquier runtime de ONNX Runtime pueda cargarlas directamente en Python, C++, C#, transformers.js, WebGPU o WASM.

El modelo base es un modelo Moonshine de tamano "tiny" orientado a transcripcion de voz en coreano. El repositorio no contiene pesos en formato safetensors ni GGUF, sino grafos `.onnx` con pesos externos (`*.onnx_data`), y ocupa 1,4 GB en total. La relevancia actual radica en que permite desplegar ASR en coreano en navegador y en dispositivos de borde con requisitos de memoria muy bajos: la variante q8 pesa 28 MB y la fp32 109 MB.

No se dispone de informacion sobre el numero de parametros, la longitud de contexto de audio ni los datos de entrenamiento del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Moonshine (modelo base `UsefulSensors/moonshine-tiny-ko`); grafos ONNX con encoder y decoder |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), q8 (int8 dinamico), q4 (pesos de 4 bits con computo float32) |
| Idiomas soportados | coreano (ko) |
| Licencia | other (base-model-licence, heredada de UsefulSensors/moonshine-tiny-ko) |
| Formato de pesos | ONNX (`.onnx` con pesos externos `*.onnx_data`) |
| Libreria | onnx |
| Pipeline | automatic-speech-recognition |
| Tamano del repo | 1,4 GB |
| Modelo base | UsefulSensors/moonshine-tiny-ko |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: exporta a ONNX el modelo base `UsefulSensors/moonshine-tiny-ko`, que pertenece a la familia Moonshine, disenada para reconocimiento automatico del habla con encoder y decoder. Cada componente se publica como grafo ONNX independiente con la nomenclatura `onnx/{component}_{precision}.onnx`, acompanado de sus pesos externos `*.onnx_data`. Existe una variante de decoder fusionado y otra dividida en par (`decoder` y `decoder_with_past_model`); en `int16` no hay `decoder_with_past_model` y se recomienda usar el de `fp16`.

Las precisiones se describen asi: `fp32` con pesos y computo float32; `fp16` con pesos y computo float16; `int16` con activaciones int16 y pesos int8 (A16W8); `q8` con cuantizacion dinamica int8 en pesos y activaciones; y `q4` con pesos de 4 bits y computo float32. El autor indica que las variantes que perdian calidad o no aportaban nada fueron eliminadas, y que el grafo float32 de referencia tambien se publica. No hay informacion sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en coreano (transcripcion de audio a texto).
- Ejecucion multiplataforma via ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y WASM.
- Ejecucion en GPU con CUDA, en CPU, en NPU y en WebNN segun la precision elegida.
- Ejecucion en navegador con onnxruntime-web 1.30 o superior; el proveedor WebGPU requiere importar `onnxruntime-web/webgpu` y crear la sesion con `executionProviders: ["webgpu"]`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; el pipeline declarado es exclusivamente ASR.

## Casos de uso

- Transcripcion de voz en navegador: con la variante `q8` (28 MB) o `fp16` (55 MB) y onnxruntime-web 1.30+, se puede transcribir audio en coreano del lado del cliente sin enviar datos a un servidor, usando WebGPU o WASM.
- Subtitulado en tiempo real en aplicaciones web: la variante `fp32` alcanza 44,1 ejecuciones por segundo en GPU (RTX 4070 Ti) y `fp16` 39,0, lo que permite procesar fragmentos de audio cortos con baja latencia en un flujo de subtitulado.
- Asistentes de voz en dispositivos de borde: la variante `q8` requiere 79 MB de memoria de proceso y `q4` 104 MB, adecuadas para dispositivos con recursos limitados que ejecutan ONNX Runtime en CPU.
- Integracion en aplicaciones de escritorio en C# o C++: los grafos ONNX se cargan directamente con ONNX Runtime sin dependencias de Python, lo que facilita incrustar transcripcion en coreano en software nativo.
- Procesamiento por lotes en servidor con GPU: usar `fp32` o `fp16` con CUDA para transcribir grabaciones en coreano a mayor velocidad (hasta 44,1 ejecuciones por segundo en la GPU de referencia).
- Despliegue en NPU o WebNN: la precision `int16` (62 MB) esta pensada para NPU, CPU, WebNN y WASM, con fidelidad 1.000 respecto a float32, para entornos donde se busca aceleracion especifica sin perder calidad.
- Prototipado y evaluacion de ASR coreano: el repositorio incluye todas las precisiones en un solo lugar, lo que permite comparar calidad (fidelidad coseno) y rendimiento antes de elegir una variante de produccion.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad (similitud coseno de las salidas frente al grafo float32 sobre entradas reales, donde 1 = identico), velocidad y memoria, medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. Una ejecucion equivale a una llamada de todos los componentes sobre entradas grabadas.

| Precision | Tamano | Ejecuta en | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 109 MB | GPU, CPU, WebGPU, WASM | referencia | 44,1 ejecuciones/s (GPU) | 443 MB |
| fp16 | 55 MB | GPU, CPU, WebGPU, WASM | 1.000 | 39,0 ejecuciones/s (GPU) | 389 MB |
| int16 | 62 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| q8 | 28 MB | CPU, WASM | 0.879 | 7,5 ejecuciones/s | 79 MB |
| q4 | 56 MB | CPU, WASM | 0.879 | 19,3 ejecuciones/s | 104 MB |

No se han publicado resultados de benchmarks de calidad ASR (WER, MMLU u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 443 MB en `fp32`, 389 MB en `fp16`, 79 MB en `q8` y 104 MB en `q4` (memoria del proceso bajo carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas).
- GPU recomendadas: el autor midio con una NVIDIA RTX 4070 Ti (12 GB) usando CUDA; cualquier GPU compatible con CUDA y ONNX Runtime sirve para `fp32` y `fp16`.
- Cabe en GPU de consumo: si, las variantes `fp32` (109 MB de pesos) y `fp16` (55 MB) caben sobradamente en cualquier GPU de consumo actual; `q8` y `q4` estan pensadas para CPU y WASM.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, onnxruntime-web (WebGPU y WASM), WebNN y NPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: 44,1 ejecuciones/s en GPU con `fp32`, 39,0 con `fp16`; en CPU, 7,5 ejecuciones/s con `q8` y 19,3 con `q4` (medidas en Intel i7-8700K). Para `int16` no hay datos de velocidad ni memoria.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia interna del propio repositorio, las cinco precisiones publicadas se diferencian asi:

| Variante | Tamano | Fidelidad | Velocidad | Memoria | Uso previsto |
|---|---|---|---|---|---|
| fp32 | 109 MB | referencia | 44,1 ejec/s (GPU) | 443 MB | Referencia y maxima calidad |
| fp16 | 55 MB | 1.000 | 39,0 ejec/s (GPU) | 389 MB | GPU y WebGPU con calidad identica |
| int16 | 62 MB | 1.000 | no disponible | no disponible | NPU, WebNN, WASM |
| q8 | 28 MB | 0.879 | 7,5 ejec/s (CPU) | 79 MB | Minimo tamano y memoria |
| q4 | 56 MB | 0.879 | 19,3 ejec/s (CPU) | 104 MB | CPU con mayor velocidad que q8 |

## Limitaciones y advertencias

- Solo soporta coreano (`language: ["ko"]`); no se declaran otros idiomas.
- La cuantizacion `q8` y `q4` reduce la fidelidad a 0.879 respecto a float32, lo que puede degradar la calidad de transcripcion en produccion.
- En `int16` no existe `decoder_with_past_model`; hay que usar el de `fp16`, lo que implica mezclar precisiones.
- En navegador, el import plano `onnxruntime-web` usa un proveedor WebGPU antiguo en el que algunos grafos `fp16` dan salidas incorrectas; es necesario onnxruntime-web 1.30 o superior e importar `onnxruntime-web/webgpu`.
- La licencia es `other` (base-model-licence, la de `UsefulSensors/moonshine-tiny-ko`); deben revisarse los terminos del modelo base antes de cualquier uso comercial.
- No se dispone de datos sobre sesgos, riesgo de alucinacion, longitud maxima de audio ni condiciones de entrenamiento del modelo base.
- El repositorio tiene 73 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria extensa.
- Las metricas de velocidad y memoria se midieron con carga ligera y ONNX Runtime 1.29; lotes mayores o configuraciones por defecto del pool de memoria consumen mas recursos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/moonshine-tiny-ko-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-ko
- Licencia (enlace declarado por el autor): https://huggingface.co/UsefulSensors/moonshine-tiny-ko
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion proporcionada.

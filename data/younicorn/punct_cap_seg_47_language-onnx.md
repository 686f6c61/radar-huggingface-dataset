# Younicorn/punct_cap_seg_47_language-ONNX

## Resumen

`punct_cap_seg_47_language-ONNX` es una exportación a formato ONNX del modelo `1-800-BAD-CODE/punct_cap_seg_47_language`, una herramienta de procesamiento de texto orientada a la restauración de puntuación, capitalización y segmentación de oraciones. El autor de la exportación es Younicorn, que publica en un único repositorio todas las precisiones disponibles (fp32, fp16, int16, mxfp4, q8 y dos variantes dinámicas propietarias yd-q4sf16 y yd-q4xf16), cada una con sus pesos externos en ficheros `*.onnx_data`.

El modelo resuelve un problema clásico de preprocesado y postprocesado de ASR (reconocimiento automático del habla) y de normalización de texto: tomar texto sin puntuar o en minúsculas y devolverlo con puntuación, mayúsculas y segmentación oracional. Su relevancia práctica reside en que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, WASM) puede cargar los grafos directamente, sin depender de PyTorch ni de un stack de transformers, lo que facilita el despliegue en entornos ligeros, navegador o dispositivos con NPU.

El repositorio ocupa 0,9 GB e incluye todas las precisiones; el grafo individual más pequeño pesa 37 MB (yd-q4sf16) y el mayor 233 MB (fp32). La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de puntuacion, capitalizacion y segmentacion; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), mxfp4 (4-bit float, bloques de 32), q8 (int8 dinamico), yd-q4sf16 (Youni Dynamic, 4,5 bits de media, computo fp16), yd-q4xf16 (Youni Dynamic, 5,3 bits de media, computo fp16) |
| Idiomas soportados | no disponibles en la metadata; las metricas publicadas cubren ingles (fleurs-en) y frances (fleurs-fr) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `1-800-BAD-CODE/punct_cap_seg_47_language` ni sus datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO, etc.). Lo que si se documenta es la exportacion: cada componente se publica como grafo ONNX independiente con pesos externos, de modo que un programa puede cargar un decodificador fusionado o su par dividido, pero no ambos a la vez. El grafo float32 actua como referencia de fidelidad para el resto de precisiones.

Las precisiones se midieron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad se expresa como similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = identico). Las variantes que perdian calidad o no aportaban nada fueron eliminadas y no se listan. Las variantes `yd-q4sf16` y `yd-q4xf16` corresponden al esquema propietario "Youni Dynamic", con 4,5 y 5,3 bits de media respectivamente y computo en float16.

## Capacidades

- Restauracion de puntuacion en texto sin puntuar o mal puntuado.
- Capitalizacion automatica (mayusculas y minusculas).
- Segmentacion de oraciones.
- Ejecucion en multiples backends de ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, CPU, GPU CUDA, NPU, WebNN y TensorRT (segun la precision).
- Precisiones adaptadas a distintos entornos: `q8` y `int16` para CPU/NPU/WASM, `fp16` y `fp32` para GPU/CPU/WebGPU/WASM, `mxfp4` para TensorRT y CPU.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, audio, tool calling ni agentes; el modelo es especifico de tarea.

## Casos de uso

- Postprocesado de transcripciones ASR: tras un reconocedor de voz que emite texto en minusculas y sin puntuar, el modelo restaura puntos, comas y mayusculas; con `q8` (59 MB) o `yd-q4sf16` (37 MB) cabe en un servicio ligero junto al ASR.
- Segmentacion de subtitulos y transcripciones largas: la capacidad de segmentacion oracional permite dividir un flujo continuo en unidades de frase para subtitulado o para alimentar un TTS con pausas naturales.
- Normalizacion de texto en pipelines de datos: limpiar corpus de entrenamiento o de evaluacion que llegan sin puntuacion, antes de indexarlos o pasarlos a un modelo mayor.
- Despliegue en navegador con transformers.js o WASM: las variantes `fp16`, `fp32` y `q8` declaran soporte WASM/WebGPU, lo que permite puntuar texto en cliente sin servidor.
- Ejecucion en dispositivos con NPU o WebNN: la variante `int16` (A16W8, 157 MB) esta pensada para NPU, CPU, WebNN y WASM, util en portatiles y edge.
- Servicio de alta concurrencia en GPU: `fp16` alcanza 2550,2 textos/s en GPU y `yd-q4xf16` 2427,6 textos/s, adecuado para procesar lotes masivos de transcripciones en un servidor con una RTX 4070 Ti.
- Inferencia en CPU de bajo coste: `q8` rinde 108,5 textos/s en CPU con 77 MB de memoria, suficiente para servicios modestos sin GPU.

## Benchmarks y rendimiento

Metricas publicadas por el autor (punct_f1 en fleurs-en y fleurs-fr) y rendimiento medido en RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | punct_f1 fleurs-en | punct_f1 fleurs-fr | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 117 MB | 74,90 % | 75,30 % | 2550,2 textos/s (GPU) | 325 MB |
| fp32 | 233 MB | 74,90 % | 75,30 % | 1995,6 textos/s (GPU) | 373 MB |
| int16 | 157 MB | 74,68 % | 75,35 % | no disponible | no disponible |
| mxfp4 | 86 MB | 75,44 % | 75,48 % | no disponible | no disponible |
| q8 | 59 MB | 74,30 % | 74,95 % | 108,5 textos/s (CPU) | 77 MB |
| yd-q4sf16 | 37 MB | 74,84 % | 73,58 % | 2419,8 textos/s (GPU) | 241 MB |
| yd-q4xf16 | 43 MB | 75,33 % | 75,12 % | 2427,6 textos/s (GPU) | 247 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La fidelidad frente al grafo float32 se expresa como similitud coseno, pero no se proporcionan valores numericos por precision.

## Requisitos de hardware

- VRAM/memoria: desde 77 MB con `q8` en CPU hasta 373 MB con `fp32` en GPU, segun las mediciones del autor a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.
- GPU recomendadas: el autor midio en una RTX 4070 Ti (12 GB); no se publican requisitos minimos de GPU. Cualquier GPU con CUDA y al menos ~0,4 GB libres deberia poder cargar las variantes GPU.
- Consumer GPU: si, todas las precisiones caben sobradamente en cualquier GPU consumer moderna; incluso `fp32` ocupa 373 MB de memoria de proceso.
- Despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, WASM, WebNN, CPU, CUDA, NPU y TensorRT (segun precision). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de grafo.
- Latencia y throughput: 2550,2 textos/s (fp16, GPU), 2427,6 textos/s (yd-q4xf16, GPU), 2419,8 textos/s (yd-q4sf16, GPU), 1995,6 textos/s (fp32, GPU) y 108,5 textos/s (q8, CPU). No se publican latencias por texto ni throughput para int16 ni mxfp4.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia interna, la comparativa entre precisiones del propio repositorio se recoge en la tabla de benchmarks.

## Limitaciones y advertencias

- La informacion disponible no documenta sesgos conocidos del modelo base.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si puede haber errores de puntuacion o segmentacion en textos atipicos; las metricas rondan el 74-75 % de F1, lo que implica un margen de error no trivial.
- Idiomas: la metadata no declara idiomas soportados; las unicas evaluaciones publicadas son en ingles y frances, por lo que el rendimiento en castellano no esta verificado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `1-800-BAD-CODE/punct_cap_seg_47_language`, del que se hereda.
- Las variantes `yd-q4sf16` y `yd-q4xf16` usan un esquema de cuantizacion propietario ("Youni Dynamic"); su soporte depende de que el runtime cargue correctamente esos grafos.
- No se deben cargar simultaneamente el decodificador fusionado y su par dividido, segun advierte el autor.
- Las precisiones `mxfp4` e `int16` no tienen mediciones de velocidad ni memoria publicadas, por lo que su rendimiento en produccion es desconocido.
- El repositorio completo ocupa 0,9 GB; en despliegues conviene descargar solo la precision necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/punct_cap_seg_47_language-ONNX
- Modelo base: https://huggingface.co/1-800-BAD-CODE/punct_cap_seg_47_language

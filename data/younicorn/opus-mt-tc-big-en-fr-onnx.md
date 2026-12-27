# Younicorn/opus-mt-tc-big-en-fr-ONNX

## Resumen

`Younicorn/opus-mt-tc-big-en-fr-ONNX` es un repositorio de conversiones a ONNX del modelo de traduccion automatica `Helsinki-NLP/opus-mt-tc-big-en-fr`, un sistema neuronal ingles-frances de la familia OPUS-MT (arquitectura Marian). El autor, Younicorn, publica en un unico repositorio las distintas precisiones del grafo (`fp16`, `fp8`, `int16`, `int8`, `q8`, `yd-q4sf16`, `q4f16` y `mxfp4`) junto con sus pesos externos, de modo que cualquier programa con ONNX Runtime (Python, C++, C#, transformers.js) o el navegador mediante onnxruntime-web 1.30 o superior puede cargarlas directamente.

El valor diferencial no es el modelo base, que ya existia en Hugging Face, sino la coleccion de cuantizaciones medidas y documentadas con datos de fidelidad, velocidad y memoria sobre un equipo concreto (NVIDIA RTX 4070 Ti de 12 GB y CPU Intel i7-8700K, con ONNX Runtime 1.29). Esto permite elegir la precision adecuada segun el despliegue: `fp16` para GPU y WebGPU, `q8` para CPU con solo 343 MB, o `mxfp4` para GPUs con computo FP4.

El repositorio ocupa 8,2 GB porque agrupa todas las variantes, pero cada programa carga solo la suya (por ejemplo, 683 MB en `fp16` o 343 MB en `q8`). Es relevante para desarrolladores que necesitan traducir en el navegador o en entornos sin GPU dedicada, con una licencia permisiva CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder secuencial, modelo OPUS-MT) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3 W8A8), int16 (A16W8 estatico), int8 (W8A8 estatico), q8 (int8 dinamico), yd-q4sf16 (Youni Dynamic, 4,5 bits de media, computo fp16), q4f16 (4 bits + computo fp16), mxfp4 (MXFP4, bloques de 32 con escala compartida) |
| Idiomas soportados | en, fr (segun la model card) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX con pesos externos `*.onnx_data`; cada componente y precision en `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt-tc-big-en-fr`, un sistema de traduccion automatica de la familia OPUS-MT basado en Marian, con arquitectura transformer encoder-decoder. La informacion disponible no detalla el numero de parametros, la composicion del corpus de entrenamiento, el numero de tokens vistos ni si se aplicaron etapas de ajuste como RLHF o DPO; estos datos no aparecen en la model card proporcionada.

La aportacion tecnica del repositorio es la conversion y cuantizacion del grafo a ONNX. La model card describe cada precision y documenta la fidelidad respecto al grafo float32 (no publicado) como similitud coseno de las salidas en entradas reales: int16 alcanza 1,000, fp8 0,997, int8 0,996. Para las variantes de baja precision se reporta calidad de traduccion medida en el conjunto wmt-en-fr con chrF. El autor indica que las variantes que perdian calidad o no aportaban nada fueron eliminadas. MXFP4 almacena los pesos como flotantes de 4 bits en bloques de 32 con una escala compartida (OCP Microscaling) y, segun la model card, ONNX Runtime 1.29 no dispone de kernel que calcule FP4 en el equipo de pruebas, por lo que su calidad se midio decodificando los pesos a fp16; esta pensado para GPUs con computo nativo FP4.

## Capacidades

- Traduccion automatica de ingles a frances.
- Despliegue multiplataforma en ONNX Runtime: Python, C++, C#, transformers.js y navegador.
- Ejecucion en GPU con CUDA, en CPU, en NPU, en WebGPU y en WASM, segun la precision.
- Ejecucion en el navegador con onnxruntime-web 1.30 o superior (importando `onnxruntime-web/webgpu` y creando la sesion con `executionProviders: ["webgpu"]`).
- Aceleracion mediante TensorRT para las variantes `fp8`, `int8` y `mxfp4`.
- Soporte de WebNN para `int16` e `int8`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.

## Casos de uso

- Traduccion en el navegador: con `fp16` o `q4f16` en WebGPU, o `q8` en WASM, se puede integrar un traductor ingles-frances directamente en una aplicacion web sin servidor, usando onnxruntime-web 1.30 o superior.
- Servicios de traduccion de alto rendimiento en GPU: desplegando `fp16` con CUDA o `fp8` con TensorRT se alcanzan en torno a 36-37 ejecuciones por segundo por componente en la GPU de referencia (RTX 4070 Ti), suficiente para atender peticiones concurrentes.
- Procesamiento por lotes en CPU sin GPU: con `q8` (343 MB) o `mxfp4` se puede ejecutar en servidores convencionales; `q8` reporta 13,1 ejecuciones por segundo en la CPU i7-8700K.
- Aplicaciones de escritorio y moviles: los grafos `int8` e `int16` estan pensados para NPU y WebNN, lo que permite traducir en dispositivos con aceleradores de bajo consumo.
- Traduccion integrada en pipelines de localizacion: automatizar la traduccion de cadenas, documentacion o contenidos ingleses a frances dentro de un flujo de CI/CD usando ONNX Runtime desde Python o C++.
- Prototipado ligero con transformers.js: usar las variantes `q8` o `q4f16` para pruebas de integracion en entornos JavaScript sin dependencias pesadas.
- Despliegue con TensorRT en produccion: emplear `fp8` o `int8` para reducir memoria (752 MB en `fp8`, 1.122 MB en `int8`) y aprovechar la aceleracion del motor de TensorRT.

## Benchmarks y rendimiento

Los unicos datos de calidad publicados en la informacion disponible son los de la model card, medidos en wmt-en-fr con chrF, junto con fidelidad de similitud coseno frente al grafo float32. No se aportan resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

| Precision | Tamano | Plataformas | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 683 MB | GPU, CPU, WebGPU, WASM | chrF wmt-en-fr: 63,93 | 36,8 ejecuciones/s (GPU) | 959 MB |
| fp8 | 554 MB | TensorRT, CUDA | fidelidad a float32: 0,997 | 37,0 ejecuciones/s | 752 MB |
| int16 | 1.041 MB | NPU, CPU, WebNN, WASM | fidelidad a float32: 1,000 | no disponible | no disponible |
| int8 | 1.041 MB | NPU, TensorRT, CPU, WebNN, WASM | fidelidad a float32: 0,996 | 10,8 ejecuciones/s (CPU) | 1.122 MB |
| q8 | 343 MB | CPU, WASM | chrF wmt-en-fr: 63,61 | 13,1 ejecuciones/s | 363 MB |
| yd-q4sf16 | 363 MB | GPU, CPU, WebGPU, WASM | chrF wmt-en-fr: 63,85 | 35,6 ejecuciones/s (GPU) | 665 MB |
| q4f16 | 352 MB | GPU, CPU, WebGPU, WASM | chrF wmt-en-fr: 63,20 | 34,9 ejecuciones/s (GPU) | 805 MB |
| mxfp4 | 345 MB | TensorRT, CPU | chrF wmt-en-fr: 63,75 | no disponible | no disponible |

Las mediciones se realizaron con ONNX Runtime 1.29 sobre una NVIDIA RTX 4070 Ti (12 GB) y una Intel i7-8700K. La velocidad corresponde a una ejecucion consistente en una llamada a cada componente con entradas grabadas. La velocidad y memoria de `fp8` son su mejora sobre `fp16` en TensorRT aplicada a la fila de `fp16`.

## Requisitos de hardware

- VRAM/espacio en disco segun precision: 343 MB (`q8`), 345 MB (`mxfp4`), 352 MB (`q4f16`), 363 MB (`yd-q4sf16`), 554 MB (`fp8`), 683 MB (`fp16`); `int8` e `int16` ocupan 1.041 MB cada uno.
- Memoria del proceso a carga ligera: 363 MB (`q8`), 665 MB (`yd-q4sf16`), 752 MB (`fp8`), 805 MB (`q4f16`), 959 MB (`fp16`), 1.122 MB (`int8`).
- GPU de referencia: NVIDIA RTX 4070 Ti (12 GB) con CUDA; el modelo cabe ampliamente en cualquier GPU consumer moderna (por ejemplo, RTX 3060 en adelante) en todas las precisiones, dado que `fp16` consume menos de 1 GB de memoria de proceso.
- CPU de referencia: Intel i7-8700K, con la que se obtienen 13,1 ejecuciones/s en `q8` y 10,8 en `int8`.
- Despliegue compatible: ONNX Runtime (Python, C++, C#, transformers.js), onnxruntime-web 1.30 o superior para WebGPU y WASM (el import `onnxruntime-web/webgpu` es necesario para que funcionen las capas de 8 bits de `yd-q4sf16` y para evitar salidas incorrectas de algunos grafos `fp16` con el proveedor WebGPU antiguo), TensorRT (`fp8`, `int8`, `mxfp4`), WebNN (`int16`, `int8`) y NPU (`int16`, `int8`).
- `mxfp4` esta destinado a GPUs con computo nativo FP4; ONNX Runtime 1.29 no ejecuta el computo en FP4 en el equipo de pruebas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/opus-mt-tc-big-en-fr-ONNX | Marian (transformer encoder-decoder) | no disponible | no disponible | cc-by-4.0 | ONNX (multiples precisiones) |
| Helsinki-NLP/opus-mt-tc-big-en-fr | Marian (transformer encoder-decoder) | no disponible | no disponible | cc-by-4.0 | safetensors (formato original de Hugging Face) |
| Otras variantes OPUS-MT en-fr de Helsinki-NLP | Marian | no disponible | no disponible | cc-by-4.0 | no disponible |

El modelo comparativo directo es el original `Helsinki-NLP/opus-mt-tc-big-en-fr`, del que este repositorio es una derivacion cuantizada a ONNX. La ventaja de la version ONNX es la portabilidad multiplataforma y la disponibilidad de precisiones cuantizadas; el original mantiene el formato nativo de Hugging Face Transformers. No se dispone de datos para comparar rendimiento o calidad con modelos alternativos de traduccion ingles-frances.

## Limitaciones y advertencias

- Solo traduce de ingles a frances; no es un modelo multilingue general ni bidireccional en este repositorio.
- No hay informacion publicada sobre sesgos del modelo base ni sobre riesgos de alucinacion especificos; al ser un sistema de traduccion, las limitaciones tipicas incluyen errores en nombres propios, terminologia especializada y textos ambiguos.
- La longitud de contexto no esta documentada en la informacion disponible; hay que respetar los limites del modelo Marian original al segmentar textos largos.
- `int8` e `int16` ocupan mas espacio (1.041 MB) que el `fp16` (683 MB), un contrapunto a tener en cuenta al seleccionar la variante.
- `mxfp4` no tiene velocidad ni memoria medidas y depende de GPUs con computo FP4; no se recomienda como opcion por defecto en hardware sin soporte nativo.
- En el navegador es obligatorio usar onnxruntime-web 1.30 o superior e importar `onnxruntime-web/webgpu`; con el proveedor WebGPU antiguo, `yd-q4sf16` no carga y algunos grafos `fp16` producen salidas incorrectas.
- El grafo float32 de referencia no esta publicado en el repositorio, por lo que no se puede reproducir directamente la comparacion de fidelidad.
- La licencia CC-BY-4.0 permite uso comercial y modificaciones siempre que se atribuya la autoria; conviene conservar la atribucion a Helsinki-NLP y al autor de la conversion.
- El repositorio ocupa 8,2 GB por agrupar todas las precisiones; en despliegues hay que descargar solo los ficheros de la variante necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt-tc-big-en-fr-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-fr
- ONNX Runtime: https://onnxruntime.ai/
- onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
- TensorRT: https://developer.nvidia.com/tensorrt

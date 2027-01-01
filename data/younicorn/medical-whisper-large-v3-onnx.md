# Younicorn/Medical-Whisper-Large-v3-ONNX

## Resumen

Medical-Whisper-Large-v3-ONNX es una distribucion en formato ONNX del modelo de reconocimiento automatico del habla Na0s/Medical-Whisper-Large-v3, publicada por el usuario Younicorn. El repositorio agrupa en un unico lugar varias precisiones del mismo grafo (`fp16`, `yd-q10f16` y `fp8`), de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlas directamente, tanto en GPU como en CPU o navegador.

El modelo base es un Whisper Large v3 adaptado al dominio medico, orientado a transcripcion de audio en ingles. La relevancia de esta version es practica: permite desplegar un Whisper Large v3 especializado en medicina con requisitos de memoria sensiblemente menores que los del modelo original en float32, incluyendo una variante de 10 bits promedio y otra en FP8 con soporte para TensorRT y CUDA.

El repositorio ocupa 16,8 GB e incluye varios grafos y sus pesos externos (`*.onnx_data`), pero cada programa carga solo una precision (un decodificador fusionado o su pareja dividida, no ambos). No se ha publicado informacion sobre el numero de parametros ni la longitud de contexto en la documentacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Large v3 (transformer encoder-decoder) convertido a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, yd-q10f16 (Youni Dynamic, 10 bits de media, computo fp16), fp8 (FP8 E4M3, W8A8) |
| Idiomas soportados | en (ingles), segun la model card; el autor indica no disponibles en los metadatos |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a Whisper Large v3 en su variante encoder-decoder con atencion, exportada a ONNX. El repositorio no documenta el proceso de entrenamiento o adaptacion al dominio medico del modelo base Na0s/Medical-Whisper-Large-v3: no se indica el numero de tokens de audio utilizados, la composicion del dataset ni si hubo tecnicas de ajuste como RLHF o DPO.

La innovacion tecnica de este repositorio es la conversion y cuantizacion del grafo. Cada componente se distribuye como `onnx/{component}_{precision}.onnx` acompanado de sus pesos externos. Segun el autor, las variantes que perdian calidad o no aportaban ganancia fueron eliminadas, y los grafos en float32 se usan como referencia interna pero no se publican. Las precisiones disponibles son `fp16` (pesos y computo en float16), `yd-q10f16` (cuantizacion dinamica Youni de 10 bits de media con computo float16) y `fp8` (FP8 E4M3 en pesos y activaciones, W8A8, compatible con TensorRT y CUDA).

## Capacidades

- Reconocimiento automatico del habla en ingles, enfocado al dominio medico.
- Transcripcion de audio corto y largo (la model card reporta mediciones sobre conjuntos FLEURS en ingles y frances y sobre transcripcion larga en frances).
- Inferencia en GPU (CUDA), CPU, WebGPU y WASM mediante ONNX Runtime y onnxruntime-web 1.30 o superior.
- Carga directa desde Python, C++, C# y transformers.js sin conversion adicional.
- No se documentan capacidades de traduccion, tool calling, agentes, vision ni audio adicionales mas alla de la ASR.

## Casos de uso

- Transcripcion de consultas medicas: el modelo puede convertir grabaciones de voz de pacientes o profesionales sanitarios en texto en ingles, con un encoder-decoder Whisper Large v3 adaptado al dominio medico.
- Generacion de notas clinicas asistidas: transcripcion de audio de visitas para alimentar pipelines de documentacion clinica, ejecutando el grafo `fp16` o `yd-q10f16` en GPU o CPU segun recursos.
- Despliegue en navegador: integracion mediante onnxruntime-web 1.30+ (WebGPU o WASM) para aplicaciones web de transcripcion sin servidor, usando `fp16` o `yd-q10f16`.
- Inferencia en CPU: el grafo `yd-q10f16` (2.342 MB, ~3.913 MB de memoria en carga ligera) es adecuado para servidores sin GPU con ONNX Runtime.
- Despliegue optimizado con TensorRT: la variante `fp8` (W8A8, 2.594 MB, ~3.240 MB de memoria) ofrece ~12,5 veces tiempo real en GPU con CUDA/TensorRT.
- Integracion en aplicaciones .NET o C++: el formato ONNX permite cargar el modelo desde ONNX Runtime en entornos nativos sin dependencias de Python.
- Procesamiento de audio largo: la model card reporta mediciones de transcripcion larga (aunque en frances), por lo que el grafo soporta entradas extendidas.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Calidad | Fidelidad (float32) | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp16 | 3.222 MB | GPU, CPU, WebGPU, WASM | FLEURS-en WER 8,24 %; FLEURS-fr WER 5,77 %; long-fr WER 9,97 % | 0,999 | 12,6x tiempo real (GPU) | 4.809 MB |
| yd-q10f16 | 2.342 MB | GPU, CPU, WASM | FLEURS-en WER 8,33 %; FLEURS-fr WER 5,77 %; long-fr WER 10,30 % | 0,999 | 13,9x tiempo real (GPU) | 3.913 MB |
| fp8 | 2.594 MB | TensorRT, CUDA | no disponible | 0,989 | 12,5x tiempo real | 3.240 MB |

Notas del autor: la memoria se mide con carga ligera (batch mayor o el pool de memoria por defecto de ONNX Runtime consumen mas); el tamano es lo que carga un programa (decodificador fusionado o pareja dividida, no ambos); la velocidad y memoria de `fp8` son su mejora sobre `fp16` en TensorRT aplicada a la fila de `fp16`; los campos vacios no se midieron en sus propias condiciones.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el autor reporta memoria de proceso de ~4.809 MB para `fp16`, ~3.913 MB para `yd-q10f16` y ~3.240 MB para `fp8` en carga ligera.
- GPU recomendada: una NVIDIA RTX 4070 Ti (12 GB) fue la plataforma de medicion; el autor no especifica otras GPUs recomendadas.
- Consumidor: si, cabe en GPUs de consumo; la referencia medida usa una RTX 4070 Ti.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), onnxruntime-web 1.30+ (WebGPU/WASM), CUDA y TensorRT para la variante `fp8`.
- Latencia y throughput: no disponibles en milisegundos; se reportan 12,6x tiempo real (`fp16`), 13,9x (`yd-q10f16`) y 12,5x (`fp8`, TensorRT) en RTX 4070 Ti.
- CPU: el autor indica que `fp16` y `yd-q10f16` corren en CPU (medido con Intel i7-8700K), pero no publica su velocidad en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Medical-Whisper-Large-v3-ONNX | no disponible | no disponible | FLEURS-en WER 8,24 % (fp16) | Apache 2.0 | Hugging Face (ONNX) |
| Na0s/Medical-Whisper-Large-v3 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Whisper Large v3 original | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos adicionales de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no documentado; las metricas WER reportadas (hasta 10,30 % en transcripcion larga) indican errores de transcripcion que conviene validar en entornos clinicos.
- Idioma: el modelo esta orientado a ingles segun la model card; aunque se reportan mediciones en frances, no se documenta soporte multilingue formal.
- Licencia: Apache 2.0 heredada del modelo base, permisiva para uso comercial; el autor no especifica restricciones adicionales.
- Produccion: la variante `fp8` requiere TensorRT y CUDA y tiene fidelidad menor (0,989) que `fp16` y `yd-q10f16` (0,999).
- Navegador: la model card advierte de que, con la importacion `onnxruntime-web` estandar, algunos grafos `fp16` producen salidas incorrectas; es necesario usar `onnxruntime-web/webgpu` (version 1.30 o superior) para el proveedor WebGPU actual.
- Los grafos float32 de referencia no se publican, y algunas variantes fueron eliminadas por perdida de calidad o falta de ganancia.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/Medical-Whisper-Large-v3-ONNX
- Modelo base: https://huggingface.co/Na0s/Medical-Whisper-Large-v3

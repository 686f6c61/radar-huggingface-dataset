# Younicorn/opus-mt-fr-en-ONNX

## Resumen

`Younicorn/opus-mt-fr-en-ONNX` es una conversión a formato ONNX del modelo de traducción automática `Helsinki-NLP/opus-mt-fr-en`, publicado por el usuario Younicorn. El modelo original pertenece a la familia OPUS-MT desarrollada por el grupo de investigación de la Universidad de Helsinki, basada en la arquitectura Marian (un transformer encoder-decoder entrenado específicamente para traducción neuronal). Resuelve la tarea concreta de traducción de francés a inglés.

La relevancia de esta publicación radica en que empaqueta el modelo en múltiples precisiones ONNX (fp16, fp8, int16, int8, mxfp4, q8 y una cuantización dinámica propietaria `yd-q4sf16`) dentro de un único repositorio, con pesos externos en ficheros `*.onnx_data`. Esto permite cargar el modelo directamente desde cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, WASM), lo que facilita el despliegue en entornos de producción, navegador o dispositivos con recursos limitados sin necesidad de convertir el modelo uno mismo.

El repositorio ocupa 2,9 GB en total (sumando todas las precisiones) y la precisión más ligera, `q8`, ocupa 107 MB. El modelo base es un modelo de traducción pequeño, no un LLM generativo generalista, por lo que su uso está acotado a la tarea de traducción fr→en.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian, familia OPUS-MT) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), int8 (W8A8 estatico), mxfp4 (4-bit float, bloques de 32), q8 (int8 dinamico), yd-q4sf16 (Youni Dynamic, 4,5 bits de media con computo fp16) |
| Idiomas soportados | frances a ingles (modelo de traduccion dirigido fr→en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); organizados como `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

El modelo subyacente es `Helsinki-NLP/opus-mt-fr-en`, un modelo de traducción neuronal de la familia OPUS-MT basado en la arquitectura Marian, que emplea un transformer encoder-decoder con atención estándar. El entrenamiento original proviene del proyecto OPUS de la Universidad de Helsinki, orientado a traducción automática multilingüe con datos paralelos de corpus OPUS. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, composición del dataset ni si se aplicaron técnicas de RLHF o DPO (en modelos de traducción de esta familia no es habitual).

La contribución de esta publicación no es el entrenamiento sino la conversión y cuantización a ONNX. Se ofrecen siete precisiones distintas, cada una con compromisos diferentes entre tamaño, velocidad y fidelidad respecto al grafo float32 de referencia (que no se publica). La cuantización `yd-q4sf16` es una técnica propietaria del autor ("Youni Dynamic") que promedia 4,5 bits por peso manteniendo el cómputo en float16. Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas del repositorio.

## Capacidades

- Traducción automática de francés a inglés, tarea única y especializada del modelo.
- Inferencia en múltiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, TensorRT, CUDA, NPU, WebNN.
- Ejecución en GPU, CPU, navegador (WebGPU/WASM) y aceleradores NPU según la precisión elegida.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No es un modelo multimodal ni generativo generalista: no tiene visión, audio ni generación de código.
- Capacidad multilingüe limitada al par fr→en (el modelo base es un modelo de traducción dirigido, no multilingüe general).

## Casos de uso

- Traducción de documentación técnica en pipelines de localización: el modelo puede integrarse en un flujo automatizado que traduzca ficheros Markdown o XML de francés a inglés usando la precisión `fp16` o `q8` según los recursos del servidor.
- Traducción en el navegador con transformers.js: la precisión `q8` (107 MB) o `yd-q4sf16` (157 MB) permite ejecutar traducción fr→en en cliente vía WebGPU o WASM sin enviar datos a un servidor, útil para privacidad en aplicaciones web.
- Procesamiento por lotes en CPU de bajo coste: la precisión `q8` con 324 MB de memoria y 5,1 frases/s en un i7-8700K es adecuada para traducir grandes volúmenes de texto en servidores sin GPU.
- Servicio de traducción de baja latencia en GPU: `fp16` alcanza 48,8 frases/s en una RTX 4070 Ti con 623 MB de memoria, suficiente para atender peticiones concurrentes de traducción de correos o mensajes.
- Traducción en dispositivos edge con NPU: la precisión `int16` (438 MB) o `int8` (437 MB) está pensada para aceleradores NPU, útil en dispositivos embebidos que requieran traducción local.
- Traducción de contenido en aplicaciones móviles o de escritorio: el tamaño reducido de `mxfp4` (148 MB) y `q8` (107 MB) permite empaquetar el modelo dentro de una aplicación sin depender de la nube.
- Evaluación comparativa de técnicas de cuantización: el repositorio reúne siete precisiones con métricas de fidelidad y chrF, lo que lo convierte en un banco de pruebas práctico para estudiar el impacto de la cuantización en modelos de traducción.

## Benchmarks y rendimiento

Los datos de calidad se miden como chrF en el conjunto wmt-fr-en (traducción) o como similitud coseno respecto al grafo float32 (fidelidad). Las mediciones de velocidad y memoria se realizaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29.

| Precision | Tamano | Calidad | Velocidad | Memoria |
|---|---|---|---|---|
| fp16 | 212 MB | chrF 60,30 (wmt-fr-en) | 48,8 frases/s (GPU) | 623 MB |
| fp8 | 163 MB | fidelidad a float32: 0,998 | 48,6 frases/s | 523 MB |
| int16 | 438 MB | fidelidad a float32: 1,000 | no disponible | no disponible |
| int8 | 437 MB | chrF 55,18 (wmt-fr-en) | 3,9 frases/s | 733 MB |
| mxfp4 | 148 MB | chrF 59,82 (wmt-fr-en) | no disponible | no disponible |
| q8 | 107 MB | chrF 60,39 (wmt-fr-en) | 5,1 frases/s | 324 MB |
| yd-q4sf16 | 157 MB | chrF 59,69 (wmt-fr-en) | 44,0 frases/s (GPU) | 515 MB |

Notas: la velocidad y memoria de `fp8` son su ganancia sobre `fp16` en TensorRT aplicada a la fila `fp16`. Las celdas vacías de velocidad o memoria no se midieron en las condiciones propias de esa precisión. La memoria refleja el proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 324 MB (`q8`) y 733 MB (`int8`) según la precisión; `fp16` requiere 623 MB, `yd-q4sf16` 515 MB y `fp8` 523 MB.
- GPU recomendadas: RTX 4070 Ti (12 GB) es la GPU de referencia donde se midieron los datos; cualquier GPU con CUDA y al menos 1 GB de VRAM libre puede ejecutar las precisiones GPU (`fp16`, `fp8`, `yd-q4sf16`).
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna con CUDA (incluso GPUs de gama baja con 2-4 GB de VRAM) para las precisiones ligeras.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), TensorRT (para `fp8`, `mxfp4`, `int8`), CUDA, WebGPU y WASM (vía transformers.js), WebNN y NPU (para `int16`, `int8`).
- Latencia y throughput estimados: 48,8 frases/s en GPU con `fp16`, 44,0 frases/s con `yd-q4sf16`, 48,6 frases/s con `fp8`; en CPU, 5,1 frases/s con `q8` y 3,9 frases/s con `int8` (i7-8700K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad fr→en | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt-fr-en-ONNX | no disponible (base Marian pequeño) | no disponible | chrF 60,30 (fp16) / 60,39 (q8) | Apache 2.0 | Hugging Face, ONNX |
| Helsinki-NLP/opus-mt-fr-en | no disponible | no disponible | no disponible en la informacion | Apache 2.0 | Hugging Face, PyTorch/safetensors |
| Otros modelos OPUS-MT fr→en | no disponible | no disponible | no disponible | Apache 2.0 (segun familia) | Hugging Face |

La comparativa directa con el modelo base `Helsinki-NLP/opus-mt-fr-en` es la más relevante: este repositorio ofrece el mismo modelo en formato ONNX con siete precisiones y métricas de calidad y rendimiento medidas, mientras que el original se distribuye en formato PyTorch/safetensors. No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en traducción fr→en; no sirve para otras direcciones, otras tareas generativas ni como LLM generalista.
- Riesgo de alucinación y errores de traducción inherente a los modelos neuronales de traducción, especialmente en textos técnicos, nombres propios o dominios especializados.
- La precisión `int8` muestra una caída notable de calidad (chrF 55,18 frente a 60,30 de `fp16`) y una velocidad muy inferior en CPU (3,9 frases/s), por lo que no se recomienda para producción sensible a calidad.
- Las celdas vacías de velocidad y memoria en `int16` y `mxfp4` indican que no se midieron en sus condiciones propias; no deben asumirse rendimientos.
- La cuantización `yd-q4sf16` es una técnica propietaria del autor sin documentación técnica detallada más allá de la descripción de 4,5 bits de media con cómputo fp16.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base `Helsinki-NLP/opus-mt-fr-en` antes de desplegar en producción.
- El grafo float32 de referencia no se publica, por lo que no es posible reproducir las mediciones de fidelidad.
- No se dispone de información sobre longitud de contexto máxima, sesgos lingüísticos específicos ni comportamiento en dominios especializados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt-fr-en-ONNX
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-fr-en
- Proyecto OPUS-MT (Universidad de Helsinki): https://github.com/Helsinki-NLP/OPUS-MT
- ONNX Runtime: https://onnxruntime.ai/

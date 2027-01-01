# Younicorn/opus-mt-tc-big-en-pt-ONNX

## Resumen
`opus-mt-tc-big-en-pt-ONNX` es una redistribución en formato ONNX del modelo de traducción automática neuronal `Helsinki-NLP/opus-mt-tc-big-en-pt`, desarrollado originalmente por el grupo de investigación de Helsinki-NLP (Universidad de Helsinki) dentro del proyecto OPUS. La aportación de esta versión, publicada por el usuario Younicorn, consiste en exportar los grafos del modelo base a ONNX e incluir en un único repositorio varias precisiones cuantizadas (fp16, fp8, int16, int8, q8, yd-q4sf16 y mxfp4) junto con sus pesos externos, de modo que cualquier runtime de ONNX Runtime pueda cargarlas directamente en Python, C++, C#, transformers.js o en navegador.

El modelo resuelve la tarea de traducción automática bidireccional entre inglés (`en`) y portugués (`pt`). La arquitectura subyacente es Marian, una red neuronal secuencial transformer encoder-decoder especializada en traducción, entrenada sobre datos del corpus OPUS. Al tratarse de una exportación cuantizada del modelo original, el interés práctico reside en la reducción de huella de memoria y en la portabilidad: el repositorio ocupa 7,4 GB en total, pero cada precisión individual carga entre 306 MB y 694 MB, lo que permite desplegar traducción en entornos con recursos limitados, incluidos navegadores web y dispositivos con NPU.

La relevancia actual de esta ficha es doble: por un lado, permite evaluar una alternativa ligera y desplegable en local para traducción en-pt sin depender de APIs externas; por otro, ilustra el patrón de publicación "todas las precisiones en un repositorio" con métricas de fidelidad frente al grafo float32 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, fp8 (W8A8), int16 (A16W8), int8 (W8A8), q8 (int8 dinamico), yd-q4sf16 (4,5 bits de media, computo fp16), mxfp4 (4-bit float en bloques de 32) |
| Idiomas soportados | ingles (en), portugues (pt) |
| Licencia | other: apache-2.0-and-cc-by-4.0 (heredada del modelo base) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento
El modelo base `Helsinki-NLP/opus-mt-tc-big-en-pt` emplea la arquitectura Marian, un transformer encoder-decoder diseñado específicamente para traducción automática neuronal y entrenado con datos paralelos del corpus OPUS en el marco del proyecto OPUS-MT. Esta versión ONNX no reentrena el modelo: exporta los grafos a formato ONNX y genera variantes cuantizadas a partir de un grafo float32 de referencia que, según la model card, no se publica.

La innovación técnica de esta redistribución es el conjunto de precisiones optimizadas para distintos backends: `fp8` (FP8 E4M3 con pesos y activaciones, W8A8) para TensorRT y CUDA; `int16` (activaciones int16, pesos int8, A16W8) para NPU, CPU, WebNN y WASM; `int8` estático (W8A8) para NPU, TensorRT, CPU, WebNN y WASM; `q8` dinámico para CPU y WASM; `yd-q4sf16` ("Youni Dynamic", 4,5 bits de media con cómputo fp16) para GPU, CPU y WASM; y `mxfp4` (OCP Microscaling, floats de 4 bits en bloques de 32 con una escala compartida) orientado a GPUs con cómputo FP4. Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas.

## Capacidades
- Traducción automática neuronal bidireccional inglés-portugués en el pipeline `translation`.
- Ejecución en múltiples runtimes de ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y WASM.
- Despliegue en navegador: WebGPU y WASM requieren `onnxruntime-web` 1.30 o posterior; con la importación `onnxruntime-web/webgpu` y `executionProviders: ["webgpu"]`.
- Ejecución en CPU, GPU (CUDA/TensorRT), NPU y WebNN según la precisión elegida.
- Compresión de memoria mediante cuantización: desde 694 MB (fp16) hasta 306 MB (yd-q4sf16) por programa cargado.
- No se documentan soporte de tool calling, agentes, modo de razonamiento, visión ni audio.

## Casos de uso
- Traducción de documentación técnica en-pt en pipelines de CI: el modelo exportado a ONNX puede invocarse desde un script Python con ONNX Runtime para traducir READMEs y guías al portugués dentro de un flujo automatizado, con la variante `int8` (562 MB) como compromiso entre fidelidad (0,997) y memoria (1.020 MB).
- Traducción en el navegador: gracias a los grafos `q8` (348 MB) y `yd-q4sf16` (306 MB) ejecutables con `onnxruntime-web` 1.30+, se puede ofrecer traducción en-pt del lado del cliente sin enviar texto a un servidor, útil en aplicaciones web de privacidad.
- Atención al cliente multilingüe en portugués: integrado en un backend C# o Python, el modelo traduce mensajes de entrada en inglés a portugués antes de pasarlos a un sistema de tickets, reduciendo dependencias de APIs de traducción de pago.
- Procesamiento por lotes en CPU para moderación de contenido: con `q8` a 13,8 runs/s en un Intel i7-8700K y 371 MB de memoria, es viable traducir lotes de comentarios en-pt en servidores sin GPU.
- Inferencia en GPU de bajo perfil: la variante `fp16` alcanza 40,1 runs/s en una RTX 4070 Ti (12 GB) con 2.411 MB de memoria, adecuada para servicios de traducción de baja latencia en tarjetas de consumo.
- Despliegue en dispositivos con NPU: la variante `int16` (A16W8) está pensada para NPU y WebNN, lo que permite traducir en portátiles con acelerador neuronal sin GPU dedicada.
- Traducción de artículos o corpus de investigación en-pt: el modelo Marian de OPUS está entrenado con datos paralelos multidisciplinares, adecuado para traducir resúmenes y textos académicos en pipelines de preprocesado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card sí publica métricas de fidelidad (similitud coseno frente al grafo float32 de referencia), velocidad y memoria medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Fidelidad (vs float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 694 MB | GPU, CPU, WebGPU, WASM | 1.000 | 40,1 runs/s (GPU) | 2.411 MB |
| fp8 | 563 MB | TensorRT, CUDA | 0,998 | no disponible | no disponible |
| int16 | 562 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| int8 | 562 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,997 | 19,0 runs/s (CPU) | 1.020 MB |
| q8 | 348 MB | CPU, WASM | 0,998 | 13,8 runs/s | 371 MB |
| yd-q4sf16 | 306 MB | GPU, CPU, WASM | 0,994 | 34,5 runs/s (GPU) | 1.685 MB |
| mxfp4 | 353 MB | TensorRT, CPU | 0,985 | no disponible | no disponible |

Una ejecución ("run") se define como una llamada a todos los componentes del modelo sobre entradas grabadas. La fidelidad de `mxfp4` se midió decodificando los pesos a float16, porque ONNX Runtime 1.29 no dispone de kernel de cálculo FP4 en la máquina de pruebas; no se reportan velocidad ni memoria para esa precisión.

## Requisitos de hardware
- VRAM/memoria estimada por precisión (uso en carga ligera): 2.411 MB (fp16), 1.685 MB (yd-q4sf16), 1.020 MB (int8), 371 MB (q8); fp8, int16 y mxfp4 no tienen medición reportada.
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) como referencia de pruebas en GPU; FP8 requiere TensorRT o CUDA; MXFP4 está destinado a GPUs con cómputo FP4.
- Caben en GPU de consumo: todas las precisiones medidas (máximo 2.411 MB en fp16) caben en cualquier GPU de consumo actual, incluida RTX 3060 o inferiores.
- Ejecución en CPU: `int8` (19,0 runs/s) y `q8` (13,8 runs/s) medidos en Intel i7-8700K; son las opciones viables para servidores sin GPU.
- Opciones de despliegue: ONNX Runtime en Python, C++ y C#; `onnxruntime-web` 1.30 o posterior para WebGPU y WASM; TensorRT para fp8, int8 y mxfp4; WebNN y NPU para int16/int8. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 40,1 runs/s (fp16 en GPU), 34,5 runs/s (yd-q4sf16 en GPU), 19,0 runs/s (int8 en CPU), 13,8 runs/s (q8 en CPU). El tamaño de lote y la memoria del pool por defecto de ONNX Runtime modifican el consumo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato y disponibilidad |
|---|---|---|---|---|---|
| Younicorn/opus-mt-tc-big-en-pt-ONNX | no disponible | no disponible | en, pt | apache-2.0 + cc-by-4.0 | ONNX con pesos externos, 7 precisiones, repo de 7,4 GB |
| Helsinki-NLP/opus-mt-tc-big-en-pt (modelo base) | no disponible | no disponible | en, pt | apache-2.0 + cc-by-4.0 | Transformers; no publica grafos ONNX |
| Otros modelos Marian de OPUS (no especificados) | no disponible | no disponible | pares de idiomas distintos | variable | no disponible |
| Modelos de traducción NLLB / M2M-100 (referencia general) | no disponible en la información | no disponible | multilingüe | variable | no disponible |

No se dispone de comparativas de rendimiento (BLEU, COMET u otras) en la información proporcionada; la única comparación disponible es de fidelidad y recursos entre las propias precisiones de este repositorio.

## Limitaciones y advertencias
- La cuantización introduce pérdida de calidad: la fidelidad frente a float32 varía entre 1.000 (fp16, int16) y 0,985 (mxfp4), con `yd-q4sf16` y `int8` en 0,994 y 0,997 respectivamente. Para tareas sensibles conviene validar la precisión elegida sobre el dominio real.
- `mxfp4` no tiene velocidad ni memoria medidas en la información disponible y requiere GPUs con cómputo FP4; no debe asumirse ganancia de rendimiento sin medirla.
- El grafo float32 de referencia no se publica, por lo que no es posible reproducir las métricas de fidelidad desde este repositorio.
- En navegador, la importación estándar `onnxruntime-web` usa el proveedor WebGPU antiguo y puede producir salidas incorrectas con algunos grafos `fp16`; es obligatorio `onnxruntime-web/webgpu` 1.30 o posterior para WebGPU.
- Solo se soportan los idiomas inglés y portugués; no hay multilingüismo más allá del par.
- Riesgo de alucinación y sesgos: no documentado en la model card; como modelo Marian entrenado por OPUS, puede heredar sesgos del corpus y presentar degradación en texto fuera de dominio o código.
- Licencia: `apache-2.0-and-cc-by-4.0`, heredada del modelo base; es necesario cumplir ambas licencias en uso comercial y distribución.
- Repositorio de 7,4 GB por incluir todas las precisiones simultáneamente; conviene descargar únicamente la precisión necesaria para reducir almacenamiento y ancho de banda.
- El número de descargas es bajo (37) y el modelo no tiene likes; el uso en producción debería ir precedido de evaluación propia.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt-tc-big-en-pt-ONNX
- Modelo base en Hugging Face: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-pt
- Licencia del modelo base (enlace de licencia de la model card): https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-pt
- Proyecto OPUS-MT (Helsinki-NLP): no disponible en la información proporcionada
- Paper, blog, demo o repositorios adicionales: no disponibles en la información proporcionada

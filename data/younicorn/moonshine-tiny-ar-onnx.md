# Younicorn/moonshine-tiny-ar-ONNX

## Resumen

`moonshine-tiny-ar-ONNX` es una exportación a formato ONNX del modelo de reconocimiento automático de voz (ASR) `UsefulSensors/moonshine-tiny-ar`, publicado por el usuario Younicorn. Se trata de una familia de grafos ONNX que incluye varias precisiones (fp32, fp16, int16, q8 y q4) en un único repositorio, pensada para ejecutarse directamente con ONNX Runtime en Python, C++, C#, transformers.js o en el navegador mediante WebGPU y WASM. El modelo está especializado en transcripción de árabe (`ar`) y deriva de la arquitectura Moonshine, orientada a ASR de bajo coste computacional.

La relevancia de esta publicación radica en que empaqueta todas las precisiones cuantizadas en un solo repositorio con pesos externos (`*.onnx_data`), lo que facilita el despliegue en entornos heterogéneos: desde GPU con CUDA hasta CPU, NPU, WebNN o navegador. El autor documenta métricas de fidelidad (similitud coseno frente al grafo fp32), velocidad y memoria medidas en una RTX 4070 Ti y un Intel i7-8700K con ONNX Runtime 1.29, lo que permite elegir la precisión adecuada según el hardware objetivo.

El modelo base es `UsefulSensors/moonshine-tiny-ar`, y la licencia es la del modelo base (`other`, `base-model-licence`). El repositorio ocupa 1.4 GB e incluye el grafo fp32 de referencia junto con las variantes cuantizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Moonshine (ASR, exportado a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), q8 (int8 dinamico), q4 (pesos 4-bit, computo fp32) |
| Idiomas soportados | arabe (`ar`) |
| Licencia | other (`base-model-licence`, heredada de `UsefulSensors/moonshine-tiny-ar`) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es una exportación ONNX de `UsefulSensors/moonshine-tiny-ar`, que a su vez deriva de la arquitectura Moonshine, un modelo de reconocimiento automático de voz diseñado para ser ligero y eficiente. La información disponible no detalla la arquitectura interna concreta (número de capas, dimensiones, mecanismo de atención) ni los datos de entrenamiento del modelo base: número de tokens, composición del dataset o si hubo etapas de ajuste fino con RLHF/DPO. Todos estos datos deben considerarse no disponibles en la información proporcionada.

La innovación técnica destacable de esta publicación es el empaquetado multi-precisión en un único repositorio: cada componente del pipeline ASR se ofrece en `onnx/{component}_{precision}.onnx` con sus pesos externos al lado. El autor indica que las variantes que perdían calidad o no aportaban ganancia fueron eliminadas. Se documenta una excepción importante: no existe `decoder_with_past_model` en `int16`, por lo que debe usarse el de `fp16`. Las precisiones se describen como: `fp32` (pesos y cómputo float32), `fp16` (pesos y cómputo float16), `int16` (activaciones int16, pesos int8, A16W8), `q8` (int8 dinámico en pesos y activaciones) y `q4` (pesos 4-bit con cómputo float32).

## Capacidades

- Reconocimiento automático de voz (ASR) en árabe (`ar`), tarea principal del pipeline `automatic-speech-recognition`.
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecución en navegador con WebGPU y WASM (requiere onnxruntime-web 1.30 o superior para WebGPU).
- Ejecución en NPU, CPU y WebNN en las precisiones adecuadas (`int16` para NPU/CPU/WebNN/WASM; `q8` y `q4` para CPU/WASM).
- Selección de precisión según compromiso calidad/velocidad/memoria, con fidelidad documentada frente al grafo fp32.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de pensamiento en la información disponible.

## Casos de uso

- Transcripción de audio en árabe en aplicaciones de escritorio: el modelo puede cargarse en Python, C++ o C# con ONNX Runtime y transcribir entradas de audio en local, usando `fp16` en GPU o `q8`/`q4` en CPU para reducir huella de memoria.
- Transcripción en el navegador sin servidor: con onnxruntime-web 1.30+ y el proveedor WebGPU (o WASM como alternativa), el modelo permite transcribir audio árabe directamente en el cliente, evitando enviar datos a un backend.
- Despliegue en dispositivos con NPU: la variante `int16` (A16W8) está orientada a NPU, CPU, WebNN y WASM, lo que permite integrar el ASR en hardware de borde con aceleración de red neuronal.
- Servicio de subtitulado o dictado en árabe con requisitos de baja memoria: la variante `q8` ocupa 28 MB y consume unos 80 MB de memoria en carga ligera, adecuada para entornos con recursos limitados.
- Integración en pipelines de CI/CD o herramientas de accesibilidad: al ser grafos ONNX estándar, pueden invocarse desde scripts y servicios existentes sin dependencias de frameworks de deep learning pesados.
- Prototipado y evaluación comparativa de precisiones: el repositorio incluye el grafo fp32 de referencia y las variantes cuantizadas, lo que facilita medir el impacto de la cuantización en la calidad de transcripción sobre datos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (WER, MMLU, etc.) en la información disponible. El autor sí documenta métricas de fidelidad, velocidad y memoria de las precisiones ONNX medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Fidelidad (coseno vs fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 109 MB | GPU, CPU, WebGPU, WASM | referencia | 43.2 runs/s (GPU) | 443 MB |
| fp16 | 55 MB | GPU, CPU, WebGPU, WASM | 1.000 | 39.9 runs/s (GPU) | 389 MB |
| int16 | 62 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| q8 | 28 MB | CPU, WASM | 0.955 | 6.6 runs/s | 80 MB |
| q4 | 56 MB | CPU, WASM | 0.978 | 17.9 runs/s | 106 MB |

Notas del autor: una ejecución equivale a una llamada de cada componente sobre entradas grabadas; la memoria es la del proceso en carga ligera (lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más); el tamaño es lo que carga un programa (un decoder fusionado o su par dividido, no ambos); las celdas vacías de velocidad o memoria no se midieron en las condiciones propias de esa precisión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; la memoria de proceso medida en carga ligera es de 443 MB (fp32), 389 MB (fp16), 80 MB (q8) y 106 MB (q4) en el entorno de pruebas del autor.
- GPU recomendadas: el autor midió en una NVIDIA RTX 4070 Ti (12 GB) con CUDA. No se especifican otras GPU.
- Cabe en GPU de consumo: sí, según las mediciones en RTX 4070 Ti; el tamaño de los grafos (28-109 MB) sugiere que cabe en GPU de gama media, aunque no se documentan pruebas en otras tarjetas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, onnxruntime-web (WebGPU y WASM, versión 1.30 o superior para WebGPU), WebNN y NPU.
- Latencia y throughput estimados: 43.2 runs/s en GPU con fp32, 39.9 runs/s en GPU con fp16, 17.9 runs/s en CPU con q4 y 6.6 runs/s en CPU con q8 (medidos en RTX 4070 Ti e Intel i7-8700K con ONNX Runtime 1.29).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia interna, las propias variantes de precisión del repositorio ofrecen distintos compromisos:

| Variante | Tamano | Fidelidad | Velocidad | Memoria |
|---|---|---|---|---|
| fp32 | 109 MB | referencia | 43.2 runs/s (GPU) | 443 MB |
| fp16 | 55 MB | 1.000 | 39.9 runs/s (GPU) | 389 MB |
| int16 | 62 MB | 1.000 | no disponible | no disponible |
| q8 | 28 MB | 0.955 | 6.6 runs/s (CPU) | 80 MB |
| q4 | 56 MB | 0.978 | 17.9 runs/s (CPU) | 106 MB |

## Limitaciones y advertencias

- El modelo está especializado únicamente en árabe (`ar`); no se documenta soporte multilingüe.
- La cuantización reduce la fidelidad frente al grafo fp32: `q8` alcanza 0.955 de similitud coseno y `q4` 0.978, lo que puede degradar la calidad de transcripción en producción.
- En `int16` no existe `decoder_with_past_model`; debe usarse el de `fp16`, lo que implica mezclar precisiones.
- En navegador, el proveedor WebGPU antiguo del import plano `onnxruntime-web` produce salidas incorrectas con algunos grafos `fp16`; es necesario importar `onnxruntime-web/webgpu` (1.30 o superior).
- Las mediciones de velocidad y memoria se realizaron en un entorno concreto (RTX 4070 Ti, i7-8700K, ONNX Runtime 1.29) y en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más recursos.
- La licencia es `other` (`base-model-licence`), heredada de `UsefulSensors/moonshine-tiny-ar`; deben revisarse los términos del modelo base antes de un uso comercial.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- No se dispone de datos sobre la longitud de contexto de audio soportada ni sobre el rendimiento en benchmarks estándar de ASR (WER).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/moonshine-tiny-ar-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-ar
- Licencia del modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-ar

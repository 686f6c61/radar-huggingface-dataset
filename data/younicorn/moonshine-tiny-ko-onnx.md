# Younicorn/moonshine-tiny-ko-ONNX

## Resumen

`moonshine-tiny-ko-ONNX` es una conversión a formato ONNX del modelo de reconocimiento automático del habla (ASR) `usefulsensors/moonshine-tiny-ko`, un modelo de la familia Moonshine optimizado para transcripción en coreano. Lo publica el usuario Younicorn y su valor principal es que reúne en un único repositorio todas las precisiones del modelo (`fp32`, `fp16`, `int16`, `q8` y `q4`), de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js, navegador) puede cargar directamente los grafos sin necesidad de reconvertir el modelo original.

El modelo es una variante "tiny" de Moonshine orientada al idioma coreano (`ko`), pensada para transcripción de voz con requisitos de cómputo muy reducidos: la precisión `q8` ocupa 29 MB y la `fp32` 109 MB por programa cargado. Esta combinación de tamaño mínimo y disponibilidad de cuantizaciones de 4 y 8 bits lo hace relevante para despliegues en el borde (edge), navegador (WebGPU/WASM) y entornos con CPU sin GPU dedicada, donde otros modelos ASR de mayor tamaño no son viables.

El repositorio ocupa 1,5 GB en total, aunque ese tamaño corresponde al conjunto de todos los componentes y precisiones publicados, no a una única instancia de inferencia. La licencia es la del modelo base (`other`, `base-model-licence`), por lo que las condiciones de uso heredan las del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia Moonshine; grafo ONNX de codificador-decodificador de speech recognition) |
| Parametros totales | no disponible (variante "tiny"; tamaño de pesos `fp32` 109 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), q8 (int8 dinámico), q4 (pesos 4 bits) |
| Idiomas soportados | coreano (`ko`) |
| Licencia | other — `base-model-licence` (licencia de UsefulSensors/moonshine-tiny-ko) |
| Formato de pesos | ONNX (`.onnx` + pesos externos `*.onnx_data`) |

Precisiones publicadas y metricas declaradas por el autor (medidas con ONNX Runtime 1.29 sobre una RTX 4070 Ti de 12 GB y un Intel i7-8700K):

| Precision | Tamano | Plataforma | Fidelidad (coseno vs fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 109 MB | GPU, CPU, WebGPU, WASM | referencia | 44,1 runs/s (GPU) | 443 MB |
| fp16 | 55 MB | GPU, CPU, WebGPU, WASM | 1.000 | 39,0 runs/s (GPU) | 389 MB |
| int16 | 62 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| q8 | 29 MB | CPU, WASM | 0.996 | 10,6 runs/s | 185 MB |
| q4 | 56 MB | CPU, WASM | 0.879 | 19,3 runs/s | 104 MB |

## Arquitectura y entrenamiento

No se dispone de detalles de la arquitectura interna, del proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) ni de la innovación técnica concreta del modelo base `usefulsensors/moonshine-tiny-ko` en la información proporcionada. La única información estructural disponible es que se trata del modelo Moonshine "tiny" para coreano exportado a ONNX, con grafos separados por componente (`onnx/{component}_{precision}.onnx`) y pesos externos adyacentes (`*.onnx_data`).

El único detalle técnico relevante de la conversión es que la precision `int16` no incluye `decoder_with_past_model`, por lo que debe usarse el de `fp16`. Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas y no se listan. La fidelidad se mide como similitud coseno de las salidas frente al grafo `fp32` sobre entradas reales (1 = idéntico), lo que permite cuantificar la degradación: `q8` mantiene 0,996 mientras `q4` cae a 0,879.

## Capacidades

- Reconocimiento automático del habla (ASR) en coreano, con pipeline `automatic-speech-recognition`.
- Inferencia en GPU, CPU, NPU, WebNN, WebGPU y WASM mediante ONNX Runtime.
- Ejecución en navegador con `onnxruntime-web` 1.30 o posterior (WebGPU y WASM).
- Integración directa en programas Python, C++, C# y transformers.js sin reconversión.
- Múltiples precisiones para ajustar el equilibrio entre fidelidad, tamaño y velocidad (`fp32` como referencia; `q8` y `q4` para entornos limitados).
- Soporte de pesos externos (`*.onnx_data`) para grafos de mayor tamaño.
- No se documentan capacidad multilingüe, tool calling, agentes, vision, audio adicional ni modo de razonamiento (`think`).

## Casos de uso

- Transcripción en navegador: carga de los grafos `q8` o `q4` con `onnxruntime-web` y WASM/WebGPU para transcribir audio coreano directamente en el cliente, sin enviar el audio a un servidor, útil en aplicaciones web de notas de voz o subtitulado.
- Aplicaciones de escritorio multiplataforma en C++ o C#: el formato ONNX y los pesos externos permiten incrustar el ASR en programas nativos para dictado o transcripción offline en coreano.
- Subtitulado y actas de reuniones en coreano: pipeline servidor con ONNX Runtime en CPU (`q8`, 10,6 runs/s con 185 MB) o en GPU (`fp16`, 39,0 runs/s), suficiente para transcripción de reuniones y archivo de audio con requisitos de memoria reducidos.
- Dispositivos de borde y embedded con NPU: la precisión `int16` (A16W8) está pensada para NPU, CPU, WebNN y WASM, manteniendo fidelidad 1.000 respecto a `fp32`, adecuada para asistentes de voz en hardware de bajo consumo.
- Investigación y evaluación de cuantización: el repositorio publica todas las precisiones con métricas de fidelidad y velocidad medibles, lo que sirve para estudiar el impacto de cuantizar un modelo ASR pequeño en coreano.
- Prototipado rápido con memoria limitada: el grafo `q4` ocupa 104 MB de memoria y logra 19,3 runs/s en CPU, lo que permite levantar un prototipo de transcripción en máquinas de gama media sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay métricas como WER, MMLU, HumanEval o GSM8K). Los únicos datos de rendimiento son las métricas de inferencia de la tabla de precisiones (fidelidad coseno, runs/s y memoria), incluidas en la sección de especificaciones técnicas.

## Requisitos de hardware

- VRAM/ memoria de inferencia estimada según la precisión: `fp32` 443 MB, `fp16` 389 MB, `q8` 185 MB, `q4` 104 MB (medida por proceso en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime consume más).
- GPU: el autor midió sobre una NVIDIA RTX 4070 Ti de 12 GB con CUDA (44,1 runs/s en `fp32`, 39,0 runs/s en `fp16`); no se especifican otras GPU.
- CPU: referencia Intel i7-8700K para las precisiones pensadas para CPU (`q8` 10,6 runs/s, `q4` 19,3 runs/s).
- Caben ampliamente en GPU de consumo: incluso la precision `fp32` requiere menos de 0,5 GB de memoria de proceso, muy por debajo de cualquier GPU consumer moderna; el modelo no requiere GPU en `q8`/`q4`.
- Aceleradores adicionales: `int16` está orientado a NPU, CPU, WebNN y WASM; `fp32`/`fp16` a GPU, CPU, WebGPU y WASM; `q8`/`q4` a CPU y WASM.
- Despliegue: ONNX Runtime (Python, C++, C#, WebNN, WebGPU, WASM), transformers.js y `onnxruntime-web` 1.30+; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un grafo ONNX de ASR).
- Latencia/throughput: 44,1 runs/s (fp32 GPU), 39,0 runs/s (fp16 GPU), 10,6 runs/s (q8 CPU), 19,3 runs/s (q4 CPU). Una "run" es una llamada de cada componente sobre entradas grabadas. No hay datos para `int16`.

## Comparativa con modelos similares

No se dispone en la información proporcionada de comparativas con otros modelos ASR en coreano ni del mismo tamaño. El único modelo relacionado identificable es su base, `UsefulSensors/moonshine-tiny-ko`, del que este repositorio es una conversión a ONNX y del que hereda arquitectura y licencia; no se publican datos comparativos numéricos entre ambos.

| Modelo | Formato | Idiomas | Licencia | Relación |
|---|---|---|---|---|
| moonshine-tiny-ko-ONNX | ONNX (multiple precisión) | ko | other (base-model-licence) | Este repositorio |
| UsefulSensors/moonshine-tiny-ko | no disponible | ko | other (base-model-licence) | Modelo base del que deriva |

## Limitaciones y advertencias

- Solo coreano (`ko`): no hay evidencia de soporte para otros idiomas en la información disponible.
- Degradación de calidad con cuantización: `q4` tiene fidelidad 0,879 respecto a `fp32`, lo que implica diferencias apreciables en las salidas; para producción con requisitos de precisión conviene usar `fp16`, `int16` o `q8`.
- En WebGPU, la precision `fp16` puede dar salidas incorrectas si se usa la importación plana `onnxruntime-web` con el proveedor WebGPU antiguo; es obligatorio importar `onnxruntime-web/webgpu` (1.30+) y crear la sesión con `executionProviders: ["webgpu"]`.
- La precision `int16` no incluye `decoder_with_past_model`: hay que usar el de `fp16` al combinar componentes.
- Las métricas de memoria corresponden a carga ligera; con lotes mayores o el pool de memoria por defecto de ONNX Runtime el consumo aumenta.
- Licencia `other` (`base-model-licence`): las restricciones de uso comercial no están detalladas en la información proporcionada y deben consultarse en el modelo base.
- No se documentan sesgos, tasas de alucinación ni benchmarks de WER; deben evaluarse con datos propios antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/moonshine-tiny-ko-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-ko
- Licencia (enlace del autor): https://huggingface.co/UsefulSensors/moonshine-tiny-ko

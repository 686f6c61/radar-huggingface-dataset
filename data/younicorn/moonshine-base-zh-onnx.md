# Younicorn/moonshine-base-zh-ONNX

## Resumen

`Younicorn/moonshine-base-zh-ONNX` es una conversión a formato ONNX del modelo de reconocimiento automático del habla (ASR) `UsefulSensors/moonshine-base-zh`, la variante en chino de la familia Moonshine desarrollada por Moonshine AI. El repositorio no introduce un modelo nuevo, sino que empaqueta los grafos ONNX del modelo base en seis precisiones distintas (`fp16`, `fp32`, `int16`, `q4`, `q4f16` y `q8f16`) para su ejecución con ONNX Runtime en Python, C++, C#, WebGPU, WASM y WebNN.

Su relevancia práctica radica en que permite desplegar un modelo ASR en chino en entornos muy heterogéneos, desde un navegador con WASM hasta una NPU, con pesos externos (`*.onnx_data`) y tamaños que van de 60 MB (`q4f16`) a 247 MB (`fp32`). El autor publica métricas de fidelidad (similitud coseno frente al grafo `fp32`) y de rendimiento medidas en una RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29.

La ficha se centra en lo que el repositorio documenta explícitamente; los datos sobre arquitectura interna, datos de entrenamiento o benchmarks del modelo base no están incluidos en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: `UsefulSensors/moonshine-base-zh`, familia Moonshine) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `fp16`, `fp32`, `int16` (A16W8), `q4` (4 bits, cómputo fp32), `q4f16` (4 bits, cómputo fp16), `q8f16` (8 bits, cómputo fp16) |
| Idiomas soportados | no disponibles (la variante `-zh` sugiere chino, pero no se documenta en la model card) |
| Licencia | `other` (`base-model-licence`, heredada de `UsefulSensors/moonshine-base-zh`) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tarea | Reconocimiento automático del habla (ASR) |
| Libreria | `onnx` (ONNX Runtime 1.29 en las mediciones) |
| Tamano del repositorio | 2,6 GB |
| Descargas / likes | 30 descargas, 0 likes |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni su proceso de entrenamiento: no se indica número de parámetros, número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. Lo único documentado es que se trata de una conversión a ONNX de `UsefulSensors/moonshine-base-zh`, con grafos por componente (`onnx/{component}_{precision}.onnx`) y pesos externos adjuntos.

La innovación técnica del repositorio es el propio empaquetado multi-precisión: se publican el grafo `fp32` de referencia y cinco variantes cuantizadas, descartando las que perdían calidad o no aportaban ganancia. La fidelidad se mide como similitud coseno de las salidas frente al grafo `fp32` sobre entradas reales (1 = idéntico). Además, se advierte de que la precisión `int16` no incluye `decoder_with_past_model`, por lo que debe tomarse el de `fp16`.

## Capacidades

- Reconocimiento automático del habla (ASR) en la variante china del modelo base.
- Ejecución en múltiples backends mediante ONNX Runtime: Python, C++, C#, `transformers.js`, WebGPU, WASM y WebNN.
- Despliegue en GPU (CUDA), CPU y NPU según la precisión elegida.
- Cuantización selectiva con control de fidelidad: `fp16`, `int16` y `q8f16` alcanzan similitud coseno 1.000 frente a `fp32`; `q4f16` llega a 0.979 y `q4` a 0.967.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción en el navegador: el grafo `q4f16` (60 MB) o `fp16` (124 MB) puede cargarse con `transformers.js` sobre WebGPU o WASM, permitiendo dictado y subtitulado en cliente sin enviar audio a un servidor.
- Subtitulado y transcripción de audio en chino en servidores CPU: la precisión `q4` (98 MB, 148 MB de memoria, 10,3 ejecuciones/s en un i7-8700K) es adecuada para procesar colas de audio en hardware sin GPU.
- Integración en aplicaciones de escritorio en C# o C++: los grafos ONNX se cargan directamente con ONNX Runtime, lo que facilita incrustar ASR en herramientas nativas sin dependencias de Python.
- Despliegue en dispositivos con NPU: la precisión `int16` (A16W8, 115 MB) está pensada para NPU y WebNN, útil en portátiles y equipos de borde con aceleradores de inferencia.
- Servicio de transcripción de baja latencia en GPU: `fp16` alcanza 32,7 ejecuciones/s en una RTX 4070 Ti con 449 MB de memoria, suficiente para transcripción casi en tiempo real de flujos de audio.
- Prototipado y validación de calidad: el grafo `fp32` (247 MB) sirve como referencia para comparar la fidelidad de las variantes cuantizadas antes de elegir una para producción.
- Pipelines de evaluación reproducible: al publicarse todas las precisiones en un mismo repositorio, se pueden comparar fidelidad, memoria y velocidad con el mismo conjunto de entradas grabadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad ASR (WER, CER, MMLU, etc.) en la información disponible. El autor sí publica métricas de fidelidad y rendimiento de las conversiones ONNX, medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Fidelidad (coseno vs fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 124 MB | GPU, CPU, WebGPU, WASM | 1.000 | 32,7 ejecuciones/s (GPU) | 449 MB |
| `fp32` | 247 MB | GPU, CPU, WebGPU, WASM | referencia | 35,0 ejecuciones/s (GPU) | 623 MB |
| `int16` | 115 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| `q4` | 98 MB | CPU, WASM | 0.967 | 10,3 ejecuciones/s (CPU) | 148 MB |
| `q4f16` | 60 MB | GPU, CPU, WebGPU, WASM | 0.979 | 30,8 ejecuciones/s (GPU) | 371 MB |
| `q8f16` | 82 MB | GPU, CPU, WASM | 1.000 | 30,8 ejecuciones/s (GPU) | 399 MB |

Notas del autor: una ejecución equivale a una llamada de cada componente sobre entradas grabadas; la memoria es la del proceso en carga ligera y puede aumentar con lotes mayores o con el pool de memoria por defecto de ONNX Runtime; el tamaño corresponde a lo que carga un programa (decoder fusionado o su par dividido, no ambos).

## Requisitos de hardware

- VRAM/memoria estimada: entre 148 MB (`q4`, CPU) y 623 MB (`fp32`, GPU) de memoria de proceso en carga ligera, según la tabla del autor.
- GPU recomendadas: el autor midió en una NVIDIA RTX 4070 Ti de 12 GB con CUDA; no se documentan mediciones en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: sí; `fp16` (449 MB), `q4f16` (371 MB) y `q8f16` (399 MB) son compatibles con cualquier GPU consumer con soporte CUDA o WebGPU.
- CPU: `q4` funciona en CPU (Intel i7-8700K, 10,3 ejecuciones/s); `fp16`, `fp32`, `q4f16` y `q8f16` también se listan como compatibles con CPU.
- NPU y WebNN: solo `int16` está marcado para NPU y WebNN.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, `transformers.js`, WebGPU, WASM y WebNN. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 32,7 ejecuciones/s (`fp16`, GPU), 35,0 (`fp32`, GPU), 30,8 (`q4f16` y `q8f16`, GPU) y 10,3 (`q4`, CPU). No se midieron `int16`.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural, el propio repositorio incluye seis variantes del mismo modelo base que pueden compararse entre sí en fidelidad, tamaño y velocidad (véase la tabla de benchmarks). No se documentan alternativas ASR de otros autores.

## Limitaciones y advertencias

- La model card no documenta sesgos, tasa de alucinación ni calidad de transcripción (WER/CER) del modelo base.
- No se especifican los idiomas soportados; aunque el sufijo `-zh` apunta a chino, no hay confirmación explícita ni datos de multilingüismo.
- La licencia es `other` (`base-model-licence`), heredada de `UsefulSensors/moonshine-base-zh`; las condiciones para uso comercial deben consultarse en el enlace de licencia del modelo base, no están detalladas aquí.
- La precisión `int16` no incluye `decoder_with_past_model`; hay que usar el de `fp16`, lo que complica el despliegue mixto.
- Las cuantizaciones `q4` (0.967) y `q4f16` (0.979) pierden fidelidad frente a `fp32`; en producción conviene validar la calidad ASR real antes de adoptarlas.
- Las mediciones de velocidad y memoria corresponden a un entorno concreto (RTX 4070 Ti, i7-8700K, ONNX Runtime 1.29, carga ligera) y pueden variar con lote, pool de memoria y hardware.
- El repositorio ocupa 2,6 GB porque incluye todas las precisiones; en despliegue solo debe descargarse la variante necesaria.
- No se documenta pipeline ni tarea en los metadatos de Hugging Face (`Pipeline: no disponible`).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/moonshine-base-zh-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-base-zh
- Licencia (enlace declarado en la model card): https://huggingface.co/UsefulSensors/moonshine-base-zh

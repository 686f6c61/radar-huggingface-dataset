# Younicorn/moonshine-tiny-zh-ONNX

## Resumen

`Younicorn/moonshine-tiny-zh-ONNX` es un paquete de grafos ONNX cuantizados del modelo de reconocimiento automático de voz (ASR) `UsefulSensors/moonshine-tiny-zh`, una variante en chino del modelo Moonshine Tiny. Lo publica el usuario Younicorn y su propósito es ofrecer el modelo en múltiples precisiones (fp32, fp16, int16, q4 y q8) dentro de un único repositorio, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, WASM) pueda cargarlo directamente sin conversiones adicionales.

El modelo base es un modelo de transcripción de voz de tipo encoder-decoder con arquitectura Moonshine, orientado a chino, y el repositorio empaqueta cada componente del pipeline (encoder, decoder y decoder dividido) como archivos `.onnx` con pesos externos en `*.onnx_data`. El tamaño total del repositorio es de 0,6 GB y cada precisión ocupa entre 37 MB y 109 MB, lo que permite desplegar ASR en GPU de consumo, CPU, NPU y navegador.

Su relevancia radica en la portabilidad: al publicar todas las precisiones con métricas de fidelidad frente al grafo fp32 y de rendimiento medidas en hardware concreto (RTX 4070 Ti e Intel i7-8700K), facilita la elección de precisión según el presupuesto de memoria y latencia en aplicaciones de transcripción en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Moonshine (encoder-decoder para ASR) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), q4 (pesos 4 bits, computo fp32), q8 (int8 dinamico) |
| Idiomas soportados | chino (variante `-zh` del modelo base); no se detallan otros idiomas |
| Licencia | other (`base-model-licence`, heredada de UsefulSensors/moonshine-tiny-zh) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna ni el proceso de entrenamiento del modelo base; solo indica que se trata de grafos ONNX derivados de `UsefulSensors/moonshine-tiny-zh`. Por el nombre y la familia Moonshine, se trata de un modelo encoder-decoder para reconocimiento de voz, pero no se proporcionan datos sobre número de parámetros, tokens de entrenamiento, composición del dataset ni técnicas de ajuste (RLHF, DPO, etc.).

La innovación técnica del repositorio es la publicación conjunta de cinco precisiones con métricas de fidelidad (similitud coseno frente al grafo fp32 sobre entradas reales): fp16 y int16 alcanzan 1.000, q4 alcanza 0.957 y q8 alcanza 0.866. Se eliminaron las variantes que perdían calidad o no aportaban mejora. Cada componente se publica como `onnx/{component}_{precision}.onnx` con sus pesos externos, y se incluye el grafo fp32 de referencia.

## Capacidades

- Reconocimiento automático de voz (ASR) en chino, con salida de transcripción de texto.
- Ejecución en múltiples backends de ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, CPU y NPU.
- Despliegue con cuantización seleccionable según el compromiso calidad/velocidad/memoria.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.
- No se documenta modo de pensamiento ni capacidades multilingües adicionales al chino.

## Casos de uso

- Transcripción en tiempo real en navegador: usando la precisión fp16 o q4 con ONNX Runtime Web (WebGPU/WASM), el modelo puede transcribir audio de usuario directamente en el cliente sin enviar datos a un servidor, gracias a su tamaño reducido (37-62 MB).
- Subtitulado de vídeo en servidor con GPU de consumo: con fp16 en una RTX 4070 Ti se miden 42,7 ejecuciones por segundo, suficiente para procesar flujos de audio en tiempo real o por lotes.
- Asistentes de voz en dispositivos embebidos: la precisión int16 (A16W8, 62 MB) está pensada para NPU, CPU, WebNN y WASM, lo que permite integrar ASR en hardware con recursos limitados.
- Procesamiento por lotes en CPU: la precisión q4 (62 MB, 90 MB de memoria, 20,7 ejecuciones/s) ofrece un equilibrio adecuado para transcripción offline en servidores sin GPU.
- Aplicaciones de accesibilidad: transcripción de voz a texto en aplicaciones de escritorio o móviles usando el runtime de ONNX Runtime correspondiente a la plataforma (C#, C++, Python).
- Pipelines de análisis de audio en producción: al ser grafos ONNX estándar, se pueden integrar en servicios existentes de inferencia ONNX Runtime sin dependencias de frameworks de deep learning pesados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (WER, MMLU, etc.) en la información disponible. El repositorio sí publica métricas de fidelidad y rendimiento por precisión, medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 55 MB | GPU, CPU, WebGPU, WASM | 1.000 | 42,7 runs/s (GPU) | 377 MB |
| fp32 | 109 MB | GPU, CPU, WebGPU, WASM | referencia | 46,8 runs/s (GPU) | 441 MB |
| int16 | 62 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| q4 | 62 MB | CPU, WASM | 0.957 | 20,7 runs/s | 90 MB |
| q8 | 37 MB | CPU, WASM | 0.866 | 7,7 runs/s | 66 MB |

Una ejecución corresponde a una llamada de todos los componentes sobre entradas grabadas. La memoria indicada es la del proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.

## Requisitos de hardware

- VRAM estimada para inferencia: 377 MB (fp16) y 441 MB (fp32) en carga ligera en GPU; q4 y q8 están orientadas a CPU con 90 MB y 66 MB de memoria de proceso respectivamente.
- GPU recomendadas: cualquier GPU compatible con CUDA que soporte ONNX Runtime; las mediciones se realizaron en una RTX 4070 Ti (12 GB), pero el consumo de memoria es muy bajo.
- Cabe en GPU de consumo: sí, con amplio margen (menos de 0,5 GB de memoria de proceso en fp16/fp32).
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, WASM, WebNN y NPU.
- Latencia y throughput: 42,7 runs/s (fp16, GPU), 46,8 runs/s (fp32, GPU), 20,7 runs/s (q4, CPU), 7,7 runs/s (q8, CPU); int16 sin medición de velocidad publicada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento (WER u otras métricas) del modelo base ni de alternativas comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia estructural:

| Modelo | Formato | Precisiones | Licencia | Disponibilidad |
|---|---|---|---|---|
| Younicorn/moonshine-tiny-zh-ONNX | ONNX | fp32, fp16, int16, q4, q8 | other (base-model-licence) | Hugging Face |
| UsefulSensors/moonshine-tiny-zh | no disponible | no disponible | other | Hugging Face |
| Otras variantes Moonshine | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni tasas de alucinación del modelo base.
- El modelo está orientado al chino; no se detallan otros idiomas soportados.
- La licencia es `other` (`base-model-licence`) heredada del modelo base; es necesario consultar los términos en el repositorio de `UsefulSensors/moonshine-tiny-zh` antes de un uso comercial.
- La precisión q8 reduce la fidelidad a 0.866 respecto a fp32 y su velocidad en CPU es notablemente inferior (7,7 runs/s frente a 20,7 de q4), por lo que puede no ser adecuada para producción sensible a calidad o latencia.
- Las métricas de velocidad y memoria se midieron en hardware concreto (RTX 4070 Ti, i7-8700K) y en carga ligera; en otros entornos o con lotes mayores los valores variarán.
- No se proporcionan datos de parámetros, contexto ni entrenamiento, lo que limita la evaluación técnica detallada del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/moonshine-tiny-zh-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-zh
- Licencia (enlace del modelo base): https://huggingface.co/UsefulSensors/moonshine-tiny-zh

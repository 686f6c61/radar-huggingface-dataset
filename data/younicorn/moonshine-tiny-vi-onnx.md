# Younicorn/moonshine-tiny-vi-ONNX

## Resumen

moonshine-tiny-vi-ONNX es una exportación a formato ONNX del modelo de reconocimiento automático del habla UsefulSensors/moonshine-tiny-vi, especializado en vietnamita. Lo publica el usuario Younicorn y reúne en un único repositorio todas las precisiones disponibles (fp32, fp16, int16, q8 y q4), con los grafos ONNX y sus pesos externos (`*.onnx_data`). El objetivo es permitir la inferencia directa con ONNX Runtime desde Python, C++, C#, transformers.js o el navegador (WebGPU y WASM), sin depender de frameworks de deep learning completos.

El modelo base pertenece a la familia Moonshine, orientada a transcripción de voz con una arquitectura encoder-decoder compacta y pensada para ejecutarse en dispositivos con recursos limitados. La versión "tiny" mantiene un tamaño reducido (147 MB en fp32) que permite desplegar ASR en CPU, GPU de consumo o incluso en el navegador. Es relevante ahora porque las variantes cuantizadas (q8 de 38 MB y q4 de 63 MB) facilitan la transcripción de vietnamita en entornos de borde y aplicaciones web sin servidor dedicado.

El repositorio ocupa 1,6 GB e incluye también el grafo de referencia en float32. La licencia es la del modelo base (etiquetada como "other" / base-model-licence), por lo que las condiciones de uso comercial dependen del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo transformer (familia Moonshine), exportado a ONNX |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), q8 (int8 dinamico), q4 (4 bits) |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | other (base-model-licence, heredada de UsefulSensors/moonshine-tiny-vi) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Tabla de precisiones publicada en la model card (medida en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Ejecuta en | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 147 MB | GPU, CPU, WebGPU, WASM | referencia | 40,1 runs/s (GPU) | 473 MB |
| fp16 | 74 MB | GPU, CPU, WebGPU, WASM | 1,000 | 38,9 runs/s (GPU) | 411 MB |
| int16 | 72 MB | NPU, CPU, WebNN, WASM | 1,000 | no disponible | no disponible |
| q8 | 38 MB | CPU, WASM | 0,940 | 7,6 runs/s | 80 MB |
| q4 | 63 MB | CPU, WASM | 0,915 | 18,4 runs/s | 100 MB |

## Arquitectura y entrenamiento

El modelo base es un sistema de reconocimiento automático del habla de la familia Moonshine, con arquitectura encoder-decoder y un tamaño "tiny" orientado a inferencia ligera. La exportación a ONNX separa los componentes en grafos independientes (`onnx/{component}_{precision}.onnx`) con los pesos externos en archivos `*.onnx_data` adyacentes. En la precisión int16 no existe `decoder_with_past_model`, por lo que debe utilizarse el de fp16.

Las precisiones incluidas son: fp32 (pesos y cómputo en float32), fp16 (pesos y cómputo en float16), int16 (activaciones int16 con pesos int8, A16W8), q8 (int8 dinámico en pesos y activaciones) y q4 (pesos de 4 bits con cómputo en float32). Según la model card, las variantes que perdían calidad o no aportaban ventaja fueron eliminadas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) en vietnamita.
- Inferencia directa con ONNX Runtime en Python, C++, C# y transformers.js.
- Ejecución en navegador mediante onnxruntime-web 1.30 o superior: WebGPU (importando `onnxruntime-web/webgpu` y usando `executionProviders: ["webgpu"]`) y WASM.
- Ejecución en CPU, GPU, NPU (int16), WebNN y WASM según la precisión elegida.
- No se documentan capacidades de generación de texto, visión, tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Transcripción de voz en el navegador: el grafo q8 (38 MB) o q4 (63 MB) se ejecuta con WASM en onnxruntime-web, permitiendo dictado o subtitulado en aplicaciones web sin backend dedicado.
- Aplicaciones móviles o de borde en vietnamita: la variante int16 (72 MB) está pensada para NPU, CPU, WebNN y WASM, adecuada para asistentes de voz en dispositivos con memoria limitada.
- Servicios de transcripción de bajo coste en CPU: con q8 el proceso consume unos 80 MB y alcanza 7,6 runs/s en el i7-8700K de referencia, viable para procesamiento por lotes de audio.
- Integración en pipelines C++ o C#: los grafos ONNX se cargan directamente desde aplicaciones nativas sin dependencias de PyTorch, útil en software de escritorio con transcripción integrada.
- Subtitulado de contenido en vietnamita: la variante fp16 mantiene fidelidad 1,000 respecto a fp32 con 74 MB y 411 MB de memoria, apta para servidores con GPU de consumo.
- Prototipado y evaluación de ASR: el grafo fp32 de referencia (147 MB) permite comparar fidelidad de las cuantizaciones y validar resultados antes de elegir una precisión de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (WER, MMLU, etc.) en la información disponible. La model card solo incluye métricas de fidelidad, velocidad y memoria de las precisiones ONNX respecto al grafo fp32, recogidas en la tabla de especificaciones.

## Requisitos de hardware

- VRAM/memoria estimada: 473 MB en fp32, 411 MB en fp16, 80 MB en q8 y 100 MB en q4 (memoria del proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más).
- GPU recomendadas: la model card cita medidas en una NVIDIA RTX 4070 Ti (12 GB) con CUDA; no se especifican otras GPU.
- GPU de consumo: sí, cabe holgadamente en cualquier GPU de consumo reciente, dado que fp16 requiere unos 411 MB de memoria.
- CPU: funciona en CPU con todas las precisiones; las medidas de CPU se realizaron en un Intel i7-8700K.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, onnxruntime-web 1.30 o superior (WebGPU y WASM), WebNN y NPU para int16.
- Latencia y throughput: 40,1 runs/s en fp32 y 38,9 runs/s en fp16 con GPU; 7,6 runs/s en q8 y 18,4 runs/s en q4 en CPU. Un "run" es una llamada a cada componente sobre entradas grabadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia estructural, el propio modelo base UsefulSensors/moonshine-tiny-vi es el punto de partida del que derivan estas exportaciones ONNX; no se han encontrado en la información disponible alternativas cuantizadas de la misma familia con datos comparables.

## Limitaciones y advertencias

- Solo soporta vietnamita; no se documentan otros idiomas.
- La cuantización reduce la fidelidad: q8 alcanza 0,940 y q4 0,915 de similitud coseno respecto a fp32, lo que puede degradar la precisión de transcripción.
- En int16 no hay `decoder_with_past_model`; es obligatorio usar el de fp16.
- En el navegador, el import plano `onnxruntime-web` mantiene el proveedor WebGPU antiguo y algunos grafos fp16 producen salidas incorrectas; hay que importar `onnxruntime-web/webgpu` (1.30 o superior).
- La licencia es "other" (base-model-licence): las condiciones de uso comercial deben consultarse en el repositorio del modelo base UsefulSensors/moonshine-tiny-vi.
- No se documentan sesgos, tasas de alucinación ni limitaciones de contexto del modelo base.
- El repositorio ocupa 1,6 GB porque incluye todas las precisiones; en producción conviene descargar solo la variante necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/moonshine-tiny-vi-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-vi
- Licencia (enlace indicado en la model card): https://huggingface.co/UsefulSensors/moonshine-tiny-vi

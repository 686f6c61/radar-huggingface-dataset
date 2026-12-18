# Younicorn/moonshine-base-uk-ONNX

## Resumen

`Younicorn/moonshine-base-uk-ONNX` es un paquete de grafos ONNX cuantizados del modelo de reconocimiento automático del habla `UsefulSensors/moonshine-base-uk`, una variante para ucraniano de la familia Moonshine de Useful Sensors. El repositorio no entrena un modelo nuevo: exporta el modelo base a múltiples precisiones (fp16, q8f16, int16, q8, q4f16 y q4) para que cualquier runtime compatible con ONNX Runtime pueda cargarlas directamente en Python, C++, C#, navegador (WebGPU/WASM) o NPU.

La relevancia de esta publicación es práctica: agrupa todas las precisiones en un único repositorio con la nomenclatura `onnx/{component}_{precision}.onnx` y pesos externos adyacentes (`*.onnx_data`), de modo que un desarrollador puede elegir el equilibrio entre tamaño, velocidad y fidelidad sin cambiar de fuente. El tamaño total del repositorio es de 2,4 GB, aunque cada precisión individual ocupa entre 69 MB y 152 MB.

El modelo base es de tipo encoder-decoder para transcripción de voz, con arquitectura Moonshine; los datos concretos de parámetros totales, contexto y datos de entrenamiento no están publicados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Moonshine (encoder-decoder para ASR); detalles internos no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | fp16, q8f16, int16 (A16W8), q8 (int8 dinámico), q4f16, q4 |
| Idiomas soportados | no disponible en la model card; el sufijo `uk` del modelo base sugiere ucraniano |
| Licencia | other — `base-model-licence` (heredada de `UsefulSensors/moonshine-base-uk`) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Librería | onnx |
| Pipeline | automatic-speech-recognition |
| Tamaño del repositorio | 2,4 GB (todas las precisiones juntas) |

Tabla de precisiones publicada por el autor (medida en una NVIDIA RTX 4070 Ti de 12 GB e Intel i7-8700K con ONNX Runtime 1.29):

| Precisión | Tamaño | Ejecuta en | Fidelidad a float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 152 MB | GPU, CPU, WebGPU, WASM | 1.000 | 32,3 runs/s (GPU) | 465 MB |
| q8f16 | 98 MB | GPU, CPU, WebGPU, WASM | 1.000 | 30,6 runs/s (GPU) | 411 MB |
| int16 | 129 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| q8 | 78 MB | CPU, WASM | 0.875 | 4,1 runs/s | 126 MB |
| q4f16 | 69 MB | GPU, CPU, WebGPU, WASM | 0.976 | 29,9 runs/s (GPU) | 383 MB |
| q4 | 107 MB | CPU, WASM | 0.962 | 9,8 runs/s | 155 MB |

## Arquitectura y entrenamiento

El modelo base `UsefulSensors/moonshine-base-uk` pertenece a la familia Moonshine, orientada a reconocimiento automático del habla, y el sufijo `uk` indica una adaptación al ucraniano. La model card de este repositorio no documenta la arquitectura interna, el número de capas, la dimensión del modelo ni el número de tokens de entrenamiento; tampoco indica si hubo ajuste fino supervisado, RLHF o DPO. Toda esa información debe consultarse en la ficha del modelo base.

La contribución de este repositorio es exclusivamente de despliegue: exporta el modelo a grafos ONNX con pesos externos y aplica cuantizaciones estáticas y dinámicas. Las variantes descritas son `fp16` (pesos y cómputo en float16), `q8f16` (pesos de 8 bits con cómputo float16), `int16` (activaciones int16 y pesos int8, A16W8), `q8` (int8 dinámico en pesos y activaciones), `q4f16` (pesos de 4 bits con cómputo float16) y `q4` (pesos de 4 bits con cómputo float32). El autor indica que las variantes que perdían calidad o no aportaban nada fueron eliminadas, y que los grafos float32 de referencia no se publican. Una nota técnica importante: la variante `int16` no incluye `decoder_with_past_model`, por lo que debe tomarse el de `fp16`.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) mediante el pipeline `automatic-speech-recognition`.
- Ejecución en múltiples backends a través de ONNX Runtime: Python, C++, C#, WebGPU, WASM y WebNN.
- Despliegue en navegador con `onnxruntime-web` 1.30 o superior; para WebGPU hay que importar `onnxruntime-web/webgpu` y crear la sesión con `executionProviders: ["webgpu"]`.
- Ejecución en NPU mediante la variante `int16` (A16W8).
- Selección de compromiso entre tamaño, velocidad y fidelidad mediante seis precisiones distintas.
- Soporte de decodificación con estado (`decoder_with_past_model`) en todas las precisiones salvo `int16`.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada más allá del propio ASR, ni modo de razonamiento.

## Casos de uso

- Transcripción en navegador: usar `q4f16` o `q8f16` con `onnxruntime-web/webgpu` para transcribir audio del micrófono en el cliente sin enviar datos a un servidor; el tamaño de 69-98 MB y la fidelidad de 0,976-1,000 lo hacen viable en WebGPU.
- Aplicaciones de escritorio en C++ o C#: integrar el grafo `q8` (78 MB, 126 MB de memoria) en una app nativa con ONNX Runtime para dictado offline en equipos sin GPU.
- Servicio de transcripción en GPU: desplegar `fp16` o `q8f16` con ONNX Runtime CUDA, con 32,3 y 30,6 runs/s respectivamente en una RTX 4070 Ti, para procesar lotes de audio en un backend de subtitulado.
- Inferencia en NPU: emplear `int16` en dispositivos con acelerador neuronal (A16W8) para transcripción de bajo consumo, usando el `decoder_with_past_model` de `fp16`.
- Transcripción en dispositivos de recursos limitados: `q4` (107 MB, 9,8 runs/s en CPU) para Raspberry Pi o portátiles sin GPU, aceptando una fidelidad de 0,962.
- Pipeline de accesibilidad en tiempo real: combinar `q4f16` en WebGPU con un buffer de audio y el decodificador con estado para subtítulos en directo en el navegador, con 29,9 runs/s en GPU.
- Evaluación comparativa de cuantizaciones: usar el repositorio como banco de pruebas para medir el impacto de cada precisión en la tasa de error de transcripción sobre un corpus propio de ucraniano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (WER, MMLU, etc.) en la información disponible. El autor solo publica métricas de fidelidad (similitud coseno frente al grafo float32) y de rendimiento, recogidas en la tabla de especificaciones: `fp16` y `q8f16` alcanzan fidelidad 1.000; `q4f16` 0,976; `q4` 0,962; `q8` 0,875. Las velocidades medidas en RTX 4070 Ti son 32,3, 30,6 y 29,9 runs/s para `fp16`, `q8f16` y `q4f16`; en CPU, 4,1 runs/s para `q8` y 9,8 runs/s para `q4`. Una "run" se define como una llamada a cada componente sobre entradas grabadas.

## Requisitos de hardware

- VRAM/memoria estimada: entre 126 MB (`q8`) y 465 MB (`fp16`) según la precisión, medidos como memoria del proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen más.
- GPU recomendadas: cualquier GPU con soporte CUDA para `fp16`, `q8f16`, `q4f16`; el autor midió en una RTX 4070 Ti de 12 GB. No se especifican requisitos mínimos de VRAM, pero el consumo de 383-465 MB indica que cabe en GPUs consumer de gama media y baja.
- Cabe en GPU consumer: sí, con amplio margen; también en CPU e incluso en NPU con `int16`.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), `onnxruntime-web` 1.30+ con WebGPU o WASM, WebNN y proveedores de ejecución para NPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: 32,3 runs/s en GPU (`fp16`), 30,6 (`q8f16`), 29,9 (`q4f16`); en CPU, 4,1 runs/s (`q8`) y 9,8 runs/s (`q4`). No hay datos de latencia por segundo de audio.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural, la familia Moonshine de Useful Sensors incluye variantes base y tiny para distintos idiomas, pero no se han aportado parámetros, contexto ni resultados de benchmarks de esas alternativas en esta ficha.

## Limitaciones y advertencias

- La licencia es `other` con nombre `base-model-licence`, heredada de `UsefulSensors/moonshine-base-uk`; las condiciones exactas de uso comercial no están detalladas en la información disponible y deben consultarse en el enlace de la licencia antes de desplegar en producción.
- No hay benchmarks de calidad (WER) publicados; la fidelidad coseno de 0,875 en `q8` indica una degradación apreciable frente a float32 y conviene validarla con audio real antes de usarla.
- La variante `int16` carece de `decoder_with_past_model` propio; usar el de `fp16` introduce una dependencia cruzada entre precisiones.
- En navegador, la importación genérica `onnxruntime-web` mantiene un proveedor WebGPU antiguo en el que las capas de 8 bits (`q8f16`) no cargan y algunos grafos `fp16` producen salidas incorrectas; es obligatorio `onnxruntime-web/webgpu` 1.30+.
- El idioma soportado no está declarado en la model card; el sufijo `uk` sugiere ucraniano, pero no se documenta cobertura multilingüe ni el rendimiento en otros idiomas.
- No se documentan sesgos, riesgo de alucinación en transcripción ni limitaciones de duración de audio; deben evaluarse empíricamente.
- El repositorio no incluye los grafos float32 de referencia, por lo que no es posible reproducir la medición de fidelidad desde este paquete.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/moonshine-base-uk-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-base-uk
- Licencia (enlace declarado en la model card): https://huggingface.co/UsefulSensors/moonshine-base-uk

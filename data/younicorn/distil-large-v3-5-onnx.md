# Younicorn/distil-large-v3.5-ONNX

## Resumen

`Younicorn/distil-large-v3.5-ONNX` es una conversión a formato ONNX del modelo de reconocimiento automático del habla `distil-whisper/distil-large-v3.5`, una versión destilada de Whisper large-v3.5 orientada a transcripción en inglés. El repositorio, publicado por el usuario Younicorn, agrupa en un único espacio todas las precisiones cuantizadas del modelo (`fp16`, `int16` y `q4f16`) con sus pesos externos en ficheros `*.onnx_data`, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlas directamente.

La relevancia de esta ficha radica en que ofrece una alternativa ligera y portable para transcripción de audio: la variante `q4f16` ocupa 534 MB y alcanza 44,7 veces tiempo real en GPU, con un WER de 5,89 % en fleurs-en, mientras que `fp16` ocupa 1.513 MB con un WER de 7,51 %. El repositorio completo pesa 8,5 GB porque incluye todas las precisiones y sus ficheros de pesos externos.

El modelo está pensado para despliegues en navegador (WebGPU y WASM con onnxruntime-web 1.30 o superior), en dispositivos con NPU (variante `int16`) y en servidores con GPU o CPU mediante ONNX Runtime. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper destilado (encoder-decoder transformer) convertido a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper, no especificada en la model card) |
| Tipos de cuantizacion | fp16, int16 (A16W8: activaciones int16, pesos int8), q4f16 (pesos 4 bits, computo fp16) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es una conversión a ONNX de `distil-whisper/distil-large-v3.5`, un Whisper destilado que mantiene la arquitectura encoder-decoder original pero con menos capas y, por tanto, menor coste computacional. La model card no documenta el proceso de destilación, el número de tokens de entrenamiento ni la composición del dataset; esa información pertenece al modelo base y no se reproduce aquí.

La innovación técnica de este repositorio es la publicación conjunta de varias precisiones en una misma estructura de rutas (`onnx/{component}_{precision}.onnx`), con pesos externos adyacentes. Las variantes que perdían calidad o no aportaban ganancia fueron eliminadas, y los grafos en float32 (referencia a partir de la cual se construyen las demás) no se publican. La model card advierte de que en navegador, con WebGPU, es necesario importar `onnxruntime-web/webgpu` (versión 1.30 o superior) y crear la sesión con `executionProviders: ["webgpu"]`; la importación simple de `onnxruntime-web` mantiene el proveedor WebGPU antiguo, con el que algunos grafos `fp16` producen salidas incorrectas.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés, tarea principal del pipeline `automatic-speech-recognition`.
- Transcripción de audio con las tres precisiones publicadas: `fp16` para máxima fidelidad en GPU/CPU/WebGPU/WASM, `int16` para NPU/CPU/WebNN/WASM y `q4f16` para el menor consumo de memoria en GPU/CPU/WebGPU/WASM.
- Ejecución portable mediante ONNX Runtime en Python, C++, C# y transformers.js.
- Ejecución en navegador con WebGPU y WASM (onnxruntime-web 1.30 o superior).
- No se documentan capacidades de traducción, identificación de idioma, tool calling, agentes ni modos de razonamiento; el modelo está orientado exclusivamente a transcripción en inglés.

## Casos de uso

- Transcripción de reuniones y llamadas en inglés: el modelo puede procesar audio en tiempo real o por lotes con la variante `q4f16` (534 MB, 44,7x tiempo real en GPU), adecuada para servicios donde el coste de memoria es crítico.
- Subtitulado automático en aplicaciones web: la variante `fp16` o `q4f16` puede ejecutarse en el navegador con WebGPU mediante onnxruntime-web 1.30, sin enviar el audio a un servidor.
- Procesamiento en dispositivos con NPU: la variante `int16` (A16W8) está diseñada para NPU, CPU, WebNN y WASM, lo que permite integrar transcripción en portátiles y dispositivos edge.
- Pipelines de transcripción en servidor con ONNX Runtime: cualquier programa en Python, C++ o C# puede cargar los grafos ONNX directamente, facilitando la integración en backends existentes sin dependencias de PyTorch.
- Análisis de grabaciones de atención al cliente: la variante `fp16` ofrece un WER de 7,51 % en fleurs-en con 2.735 MB de memoria en carga ligera, suficiente para transcribir grandes volúmenes de audio en inglés.
- Aplicaciones de accesibilidad en tiempo real: la velocidad de 42,3x tiempo real en GPU con `fp16` permite transcripción de baja latencia en herramientas de apoyo a personas con discapacidad auditiva.
- Prototipado rápido en entornos sin GPU: las variantes `int16` y `q4f16` pueden ejecutarse en CPU y WASM, lo que facilita pruebas locales y despliegues en contenedores sin aceleración hardware.

## Benchmarks y rendimiento

La model card proporciona métricas medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad es la similitud coseno de las salidas frente al grafo float32 en entradas reales (1 = idéntico); el WER es sobre fleurs-en (menor es mejor); la memoria es la del proceso en carga ligera; el tamaño es lo que carga un programa (decoder fusionado o su par dividido, no ambos).

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 1.513 MB | GPU, CPU, WebGPU, WASM | WER fleurs-en: 7,51 % | 42,3x tiempo real (GPU) | 2.735 MB |
| `int16` | 1.298 MB | NPU, CPU, WebNN, WASM | fidelidad a float32: 0,999 | no disponible | no disponible |
| `q4f16` | 534 MB | GPU, CPU, WebGPU, WASM | WER fleurs-en: 5,89 % | 44,7x tiempo real (GPU) | 1.635 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo es exclusivamente de ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: 2.735 MB de memoria de proceso en carga ligera con `fp16` y 1.635 MB con `q4f16` (medido en RTX 4070 Ti con ONNX Runtime 1.29); con lotes mayores o el pool de memoria por defecto de ONNX Runtime el consumo aumenta.
- GPU recomendadas: el autor midió en una NVIDIA RTX 4070 Ti (12 GB) con CUDA; no se especifican otras GPU, pero cualquier GPU compatible con CUDA y ONNX Runtime debería funcionar.
- Cabe en GPU de consumo: sí; `fp16` y `q4f16` caben en tarjetas de 12 GB como la RTX 4070 Ti, y `q4f16` (534 MB de pesos) es apta para GPU de gama media con menos VRAM.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; en navegador, onnxruntime-web 1.30 o superior con WebGPU o WASM; la variante `int16` está orientada a NPU, CPU, WebNN y WASM.
- Latencia y throughput: 42,3x tiempo real en GPU con `fp16` y 44,7x tiempo real en GPU con `q4f16`, medidos en RTX 4070 Ti; no se publican cifras para `int16` ni para CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/distil-large-v3.5-ONNX` (este) | no disponible | no disponible | WER fleurs-en 7,51 % (`fp16`), 5,89 % (`q4f16`) | MIT | ONNX, 3 precisiones, 8,5 GB repo |
| `distil-whisper/distil-large-v3.5` (base) | no disponible | no disponible | no disponible en la informacion | MIT | pesos originales (no ONNX) |
| `openai/whisper-large-v3` | no disponible | no disponible | no disponible en la informacion | MIT | pesos originales |
| `whisper-large-v3-turbo` | no disponible | no disponible | no disponible en la informacion | MIT | pesos originales |

La comparativa se limita a los modelos mencionados en la información disponible; no se han encontrado datos de benchmarks de los modelos alternativos en las fuentes proporcionadas, por lo que no se incluyen cifras comparativas de rendimiento.

## Limitaciones y advertencias

- El modelo solo soporta inglés (`en`); no se documenta soporte multilingüe.
- La model card no detalla sesgos conocidos, pero al ser un modelo destilado de Whisper hereda las limitaciones típicas de la familia (posibles sesgos de acento, ruido y dominio).
- Riesgo de alucinación en transcripciones con audio ruidoso o silencioso, comportamiento habitual en modelos Whisper; no se documenta mitigación específica.
- La variante `fp16` en navegador requiere onnxruntime-web 1.30 o superior con el import `onnxruntime-web/webgpu`; con el import simple, algunos grafos `fp16` producen salidas incorrectas.
- Los grafos float32 de referencia no se publican, lo que limita la reproducibilidad de las métricas de fidelidad.
- La licencia MIT permite uso comercial, pero se recomienda revisar las condiciones del modelo base `distil-whisper/distil-large-v3.5`.
- El repositorio pesa 8,5 GB al incluir todas las precisiones y pesos externos; en producción conviene descargar solo la precisión necesaria.
- No se documentan parámetros totales, longitud de contexto ni datos de entrenamiento en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/distil-large-v3.5-ONNX
- Modelo base: https://huggingface.co/distil-whisper/distil-large-v3.5
- ONNX Runtime: https://onnxruntime.ai/
- onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
- transformers.js: https://github.com/huggingface/transformers.js

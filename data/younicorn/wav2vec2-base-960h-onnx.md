# Younicorn/wav2vec2-base-960h-ONNX

## Resumen

`Younicorn/wav2vec2-base-960h-ONNX` es una redistribución en formato ONNX del modelo de reconocimiento automático del habla `onnx-community/wav2vec2-base-960h-ONNX`, que a su vez deriva del conocido wav2vec2-base-960h de Facebook/Meta. El repositorio empaqueta los grafos ONNX en dos precisiones (`fp16` e `int16`) junto con sus pesos externos (`*.onnx_data`), de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente sin conversión adicional.

El modelo resuelve transcripción de voz a texto en inglés (entrenado sobre el corpus LibriSpeech 960h) y está pensado para despliegue en entornos donde no se quiere depender de PyTorch: navegador (WebGPU/WASM), CPU, NPU o WebNN. La versión `int16` ocupa 122 MB y la `fp16` 189 MB, lo que lo hace viable en dispositivos con recursos limitados.

Su relevancia actual es práctica: reduce la barrera de entrada para integrar ASR en aplicaciones web y edge, con métricas de fidelidad publicadas frente al grafo float32 de referencia (99,55 % en `fp16` y 98,65 % en `int16` medido como similitud coseno en alineamiento FLEURS en_us).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer encoder convolucional + atención, ASR) |
| Parametros totales | no disponible (el modelo base wav2vec2-base tiene ~95 M, dato no confirmado en la información proporcionada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (float16 pesos y cómputo), int16 (activaciones int16, pesos int8, A16W8) |
| Idiomas soportados | no disponible en la información proporcionada (el checkpoint base 960h está entrenado en inglés) |
| Licencia | other / base-model-licence (hereda la del modelo base `onnx-community/wav2vec2-base-960h-ONNX`) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es wav2vec2-base, un encoder transformer con extractor convolucional de características que procesa audio crudo y produce representaciones que se decodifican a texto mediante un cabezal CTC. El checkpoint 960h se entrenó sobre LibriSpeech 960 horas (inglés). No se dispone en la información proporcionada de detalles sobre el proceso de cuantización más allá de las precisiones publicadas (`fp16` e `int16` A16W8) y de que las variantes que perdían calidad o no aportaban ganancia fueron eliminadas del repositorio.

La innovación técnica destacable de este repositorio es el empaquetado multi-precisión: un único repositorio contiene los grafos ONNX de cada precisión con sus pesos externos, listos para cargar en ONNX Runtime. El autor documenta que en navegador WebGPU y WASM requieren onnxruntime-web 1.30 o superior, y advierte que el import plano `onnxruntime-web` mantiene el proveedor WebGPU antiguo, donde algunos grafos `fp16` producen salidas incorrectas.

## Capacidades

- Reconocimiento automático del habla (ASR) en inglés (según el checkpoint base 960h).
- Transcripción de audio a texto mediante decodificación CTC.
- Ejecución en múltiples backends de ONNX Runtime: Python, C++, C#, transformers.js.
- Despliegue en navegador con WebGPU y WASM (onnxruntime-web >= 1.30).
- Ejecución en CPU, NPU y WebNN para la precisión `int16`.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción en aplicaciones web sin backend: cargando el grafo `fp16` con onnxruntime-web y WebGPU se puede transcribir audio del micrófono directamente en el navegador, evitando enviar datos a un servidor.
- Subtitulado de vídeo en el cliente: el modelo procesa clips de audio en lotes (el autor reporta 8,1 clips/s en GPU con `fp16`), adecuado para generar subtítulos en tiempo casi real en aplicaciones de edición.
- Asistentes de voz en edge: la variante `int16` (122 MB) cabe en dispositivos con NPU o CPU modesta, permitiendo dictado offline en aplicaciones de escritorio o móviles.
- Procesamiento por lotes de grabaciones en servidor: con ONNX Runtime en CPU se pueden transcribir archivos de audio en pipelines de datos sin depender de PyTorch.
- Integración en pipelines C++/C#: al ser grafos ONNX estándar, se pueden incrustar en aplicaciones nativas de escritorio (por ejemplo, software de accesibilidad o herramientas de notas).
- Evaluación y prototipado de ASR en investigación: sirve como baseline ligero y reproducible para comparar cuantizaciones (`fp16` frente a `int16`) en condiciones reales de despliegue.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad frente al grafo float32 de referencia (similitud coseno en alineamiento FLEURS en_us) y de velocidad/memoria medidas en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29:

| Precisión | Tamaño | Ejecuta en | Calidad (alineamiento FLEURS en_us, %) | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 189 MB | GPU, CPU, WebGPU, WASM | 99,55 | 8,1 clips/s (GPU) | 675 MB |
| `int16` | 122 MB | NPU, CPU, WebNN, WASM | 98,65 | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (WER en LibriSpeech, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 675 MB de memoria de proceso en carga ligera para `fp16` en GPU (según el autor); para `int16` no se reporta.
- GPU recomendadas: el autor midió en NVIDIA RTX 4070 Ti (12 GB); cualquier GPU con CUDA compatible con ONNX Runtime debería servir.
- Cabe en GPU consumer: sí, con amplio margen (675 MB de memoria de proceso en `fp16`).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, onnxruntime-web (WebGPU/WASM >= 1.30), WebNN y NPU para `int16`.
- Latencia y throughput: 8,1 clips/s en GPU con `fp16` (RTX 4070 Ti); el resto de combinaciones no fue medido en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/wav2vec2-base-960h-ONNX | ~95 M (base, no confirmado) | no disponible | 99,55 % fidelidad (`fp16`) vs float32 | other / base-model-licence | Hugging Face (ONNX) |
| onnx-community/wav2vec2-base-960h-ONNX | ~95 M (base, no confirmado) | no disponible | referencia del que deriva este repo | licencia del modelo base | Hugging Face (ONNX) |
| wav2vec2-base-960h (PyTorch, Meta) | ~95 M | no disponible | WER estándar en LibriSpeech test-clean/test-other (no disponible aquí) | MIT/Apache según checkpoint original (no confirmado) | Hugging Face (PyTorch) |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas como Whisper o Conformer.

## Limitaciones y advertencias

- El checkpoint base 960h está entrenado en inglés; no se garantiza transcripción correcta en otros idiomas.
- Riesgo de alucinación y errores en audio con ruido, acentos no ingleses o vocabulario fuera de dominio (LibriSpeech es lectura limpia).
- La licencia es `other` con `base-model-licence` heredada del modelo base; es necesario revisar los términos del repositorio `onnx-community/wav2vec2-base-960h-ONNX` antes de uso comercial.
- En navegador, el import plano `onnxruntime-web` puede producir salidas incorrectas con grafos `fp16`; se requiere `onnxruntime-web/webgpu` 1.30 o superior.
- La cuantización `int16` reduce la fidelidad al 98,65 % frente al float32; puede degradar la precisión de transcripción en condiciones difíciles.
- No se publican métricas estándar de WER ni detalles de entrenamiento en la información disponible.
- El repositorio tiene muy pocas descargas (64) y ningún like, lo que sugiere poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/wav2vec2-base-960h-ONNX
- Modelo base: https://huggingface.co/onnx-community/wav2vec2-base-960h-ONNX
- Licencia del modelo base: https://huggingface.co/onnx-community/wav2vec2-base-960h-ONNX

# Younicorn/wav2vec2-large-xlsr-53-french-ONNX

## Resumen

`wav2vec2-large-xlsr-53-french-ONNX` es la conversión a formato ONNX del modelo de reconocimiento automático del habla (ASR) en francés `jonatasgrosman/wav2vec2-large-xlsr-53-french`, publicada por el usuario Younicorn. Se trata de una familia de grafos ONNX con pesos externos que permite ejecutar el modelo en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js y navegador mediante WebGPU o WASM), sin depender de PyTorch.

El repositorio agrupa tres precisiones cuantizadas —`fp16`, `q8f16` e `int16`— con tamaños de entre 348 MB y 632 MB, lo que reduce considerablemente la huella de memoria frente al modelo original en punto flotante de 32 bits. La granularidad del empaquetado (un fichero por componente y precisión, con los pesos en ficheros `*.onnx_data` adyacentes) está pensada para facilitar el despliegue en dispositivos con recursos limitados.

Es relevante ahora porque cubre un hueco concreto: aplicar el modelo base a entornos de inferencia ligera (CPU, NPU, navegador) manteniendo una fidelidad declarada de 1.000 respecto al grafo float32 y una calidad de alineación del 99,70-99,75 % en fleurs-fr_fr para las variantes `fp16` y `q8f16`. El modelo base tiene alrededor de 315 millones de parámetros y está afinado sobre XLSR-53 para transcripción de voz en francés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | wav2vec2 (transformer sobre características de audio), base `jonatasgrosman/wav2vec2-large-xlsr-53-french` |
| Parametros totales | 315 millones (wav2vec2-large) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `fp16` (float16 pesos y cómputo), `q8f16` (pesos 8 bits, cómputo float16), `int16` (activaciones int16, pesos int8, A16W8) |
| Idiomas soportados | Francés (`fr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamaño del repo | 1,3 GB |
| Pipeline | Automatic speech recognition |
| Librería | ONNX |

Además, el repositorio declara la creación el 12 de diciembre de 2026 y una última actualización el 31 de diciembre de 2026, con 145 descargas y 1 like en el momento de redactar esta ficha.

## Arquitectura y entrenamiento

El modelo subyacente es un wav2vec2-large (arquitectura XLSR-53) afinado para francés. La arquitectura wav2vec2 procesa el audio en forma de características crudas de onda y aplica un extractor convolucional seguido de una pila de bloques transformer; el resultado se mapea a tokens de texto mediante un head de clasificación para ASR. La variante XLSR-53 se preentrena sobre 53 idiomas y se afina después a un idioma concreto, en este caso francés.

El repositorio publicado no contiene pesos entrenados por el autor: es la exportación a ONNX del modelo base `jonatasgrosman/wav2vec2-large-xlsr-53-french`. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Los grafos float32 que sirven de referencia a las tres precisiones publicadas no se incluyen en el repositorio.

## Capacidades

- Reconocimiento automático del habla en francés, con salida de transcripción a partir de audio.
- Inferencia en ONNX Runtime en Python, C++, C# y transformers.js.
- Ejecución en navegador mediante `onnxruntime-web` 1.30 o posterior, con proveedor WebGPU o WASM.
- Ejecución en CPU, GPU CUDA, NPU, WebNN y WASM según la precisión.
- Cuantización agresiva con pérdida declarada reducida: fidelidad 1.000 respecto al grafo float32 y calidad de alineación del 99,97 % para `int16`, 99,70 % para `q8f16` y 99,75 % para `fp16` en fleurs-fr_fr.
- No se documentan capacidades de visión, audio generativo, tool calling ni agentes.

## Casos de uso

- Transcripción de audio en francés en entornos sin GPU: el grafo `int16` de 356 MB se ejecuta sobre CPU, NPU o WASM, por lo que es adecuado para servidores sin aceleración o para dispositivos de borde con francés como único idioma.
- Subtitulado y transcripción en el navegador: la variante `fp16` o `q8f16` con `onnxruntime-web` 1.30 y WebGPU permite transcribir audio localmente sin enviar datos a un servidor, útil en herramientas web de dictado o accesibilidad.
- Pipelines de ASR en producción con ONNX Runtime: al no depender de PyTorch, se puede integrar en servicios C++ o C# que ya usan ONNX Runtime para otros modelos, reduciendo el número de runtimes en el stack.
- Despliegue en sistemas embebidos con NPU: la variante `int16` está orientada a NPU y WebNN, adecuada para centros de llamadas con procesamiento local o interfaces de voz en dispositivos de consumo.
- Evaluación y reproducción de resultados de ASR: el repositorio incluye datos de calidad en fleurs-fr_fr, por lo que puede usarse como referencia rápida del impacto de cada cuantización sin volver a ejecutar el modelo original.
- Dictado y transcripción en aplicaciones de escritorio multiplataforma: al tener variantes para WASM y CUDA, el mismo paquete cubre clientes sin GPU y servidores con GPU con la misma API de ONNX Runtime.

## Benchmarks y rendimiento

| Precisión | Tamaño | Plataformas | Calidad (fleurs-fr_fr) | Fidelidad a float32 | Velocidad (RTX 4070 Ti) | Memoria |
|---|---|---|---|---|---|---|
| `fp16` | 632 MB | GPU, CPU, WebGPU, WASM | 99,75 % | 1,000 | 6,7 clips/s (GPU) | 1.065 MB |
| `q8f16` | 348 MB | GPU, CPU, WebGPU, WASM | 99,70 % | 1,000 | 6,6 clips/s (GPU) | 795 MB |
| `int16` | 356 MB | NPU, CPU, WebNN, WASM | 98,97 % | 1,000 | No medido | No medido |

Mediciones declaradas en una NVIDIA RTX 4070 Ti (12 GB), un Intel i7-8700K y ONNX Runtime 1.29. La velocidad y la memoria de `int16` no se midieron en sus propias condiciones. No se han publicado resultados de benchmarks adicionales (WER de Common Voice, FLEURS en formato completo, etc.) en la información disponible.

## Requisitos de hardware

- VRAM para `q8f16`: alrededor de 795 MB de memoria del proceso en carga ligera; el lote y el pool de memoria por defecto de ONNX Runtime aumentan el consumo.
- VRAM para `fp16`: alrededor de 1.065 MB de memoria del proceso en carga ligera.
- VRAM para `int16`: no disponible.
- GPU recomendadas: NVIDIA RTX 4070 Ti (medida de referencia); cualquier GPU con soporte CUDA puede ejecutar `fp16` y `q8f16`.
- Cabe en GPU de consumo (RTX 4070 Ti y anteriores) con amplio margen, dado que el consumo de memoria es inferior a 1,1 GB.
- Despliegue: ONNX Runtime en Python, C++ y C#; en navegador, `onnxruntime-web` 1.30 o superior con `webgpu`, o mediante WASM; `int16` orientado a NPU y WebNN.
- Latencia y throughput: aproximadamente 6,6-6,7 clips por segundo en RTX 4070 Ti para `q8f16` y `fp16` respectivamente; el resto no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad ASR fr | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/wav2vec2-large-xlsr-53-french-ONNX | 315 M (wav2vec2-large) | No disponible | 99,70-99,75 % alineación fleurs-fr_fr (`fp16`/`q8f16`) | Apache 2.0 | ONNX |
| jonatasgrosman/wav2vec2-large-xlsr-53-french | 315 M | No disponible | No disponible en esta ficha | Apache 2.0 | PyTorch/safetensors |
| whisper-large-v3 (ASR multilingüe) | 1.550 M | 30 s de audio (ventana) | No disponible | MIT | PyTorch/CT2/GGML |

La comparativa con whisper-large-v3 no está respaldada con datos de benchmarks en la información disponible; se incluye como referencia de otro modelo ASR ampliamente utilizado. No se han encontrado otros modelos ONNX equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Solo está afinado para francés; el modelo base XLSR-53 cubre más idiomas, pero esta exportación no está pensada ni validada para ellos.
- El rendimiento en acentos, ruido de fondo o audio telefónico no se documenta; la calidad de 99,70-99,75 % corresponde a la alineación de transcripciones sobre fleurs-fr_fr, no a un WER global.
- Riesgo de alucinación moderado asociado a modelos ASR: puede producir transcripciones plausibles aunque el audio sea ruidoso o ininteligible.
- La variante `int16` baja al 98,97 % en fleurs-fr_fr y no tiene mediciones de velocidad y memoria; se debería validar antes de usarla en producción.
- El uso en WebGPU requiere `onnxruntime-web` 1.30 o superior importado como `onnxruntime-web/webgpu`; con la importación anterior las capas de 8 bits no cargan y algunos grafos `fp16` dan salidas incorrectas.
- Los grafos float32 de referencia no se publican, por lo que no es posible recalcular la fidelidad localmente a partir de ellos.
- La licencia Apache 2.0 permite uso comercial, pero se mantiene la del modelo base; conviene revisar la model card original por si incluye condiciones adicionales sobre datos de entrenamiento.
- Aunque el repo pesa 1,3 GB, en tiempo de ejecución solo se carga una precisión y, en decodificador, o bien la versión combinada o su pareja separada, no ambas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/wav2vec2-large-xlsr-53-french-ONNX
- Modelo base: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-french

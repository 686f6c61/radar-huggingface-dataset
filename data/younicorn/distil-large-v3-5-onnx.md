# Younicorn/distil-large-v3.5-ONNX

## Resumen

Distil-large-v3.5-ONNX es una conversión a formato ONNX del modelo de reconocimiento automático del habla distil-whisper/distil-large-v3.5, publicada por el usuario Younicorn. No se trata de un modelo nuevo entrenado desde cero, sino de un empaquetado de grafos ONNX del modelo base de destilación de Whisper, ofrecido en varias precisiones numéricas dentro de un mismo repositorio. El objetivo es facilitar el despliegue del modelo en entornos que usan ONNX Runtime (Python, C++, C#, transformers.js, WebGPU), sin depender del ecosistema PyTorch.

El modelo base es un destilado de Whisper large-v3, diseñado para transcripción de audio con una calidad cercana al modelo original pero con menor coste computacional. Esta versión ONNX incluye cinco precisiones: bf16, fp8, int16, q4f16 y q8f16, con pesos externos al grafo (`*.onnx_data`). El repositorio ocupa 6,5 GB y se distribuye bajo licencia MIT, la misma del modelo base.

La relevancia de esta ficha es práctica: permite ejecutar un modelo de transcripción de calidad cercana a Whisper large en hardware modesto, incluyendo GPUs de consumo (RTX 4070 Ti) y aceleradores WebGPU o NPU, con métricas de velocidad y VRAM medidas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper destilado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper, 30 s por segmento) |
| Tipos de cuantizacion | bf16, fp8 (W8A8 E4M3), int16 (A16W8), q4f16, q8f16 |
| Idiomas soportados | no disponible en la model card (el modelo base Whisper es multilingue) |
| Licencia | MIT |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la del modelo base distil-whisper/distil-large-v3.5, un transformer encoder-decoder derivado de Whisper large-v3 mediante destilación de conocimiento. Esta ficha no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste por RLHF o DPO; esa información corresponde a la model card del modelo base, no a esta conversión.

La innovación de esta publicación es exclusivamente de despliegue: ofrece el mismo modelo en cinco grafos ONNX con precisiones distintas, generados a partir de un grafo float32 de referencia (no publicado). Según el autor, las variantes que perdían calidad fueron eliminadas y no se listan. Las precisiones cubren distintos backends: bf16 y fp8 para CUDA y TensorRT, int16 para NPU, y q4f16 y q8f16 para GPU, WebGPU y wasm.

## Capacidades

- Transcripción de audio a texto (reconocimiento automático del habla), tarea principal del modelo.
- Ejecución en múltiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, wasm y NPU.
- Selección de precisión según hardware: bf16 para CUDA, int16 para NPU, q4f16/q8f16 para GPU de consumo y WebGPU.
- Capacidades multilingües heredadas del modelo base Whisper (no detalladas en esta model card).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción por lotes en servidores con GPU: usar el grafo bf16 en ONNX Runtime con CUDA permite procesar audio a 46,1 veces tiempo real con un WER de 5,64 % en fleurs-en, adecuado para pipelines de subtitulado.
- Subtitulado en aplicaciones web: el grafo q4f16 con WebGPU (61,0 veces tiempo real, 1.140 MB de VRAM) permite transcripción en el navegador sin backend dedicado.
- Despliegue en dispositivos con NPU: la variante int16 (A16W8) está pensada para aceleradores NPU, útil en portátiles y equipos de borde con fidelidad 0,999 respecto a float32.
- Integración en aplicaciones .NET o C++: al ser grafos ONNX estándar, se cargan desde C# o C++ con ONNX Runtime sin dependencia de PyTorch.
- Prototipado rápido con transformers.js: el grafo q8f16 para wasm permite transcripción en entornos JavaScript sin GPU.
- Transcripción en GPU de consumo: el grafo bf16 cabe en una RTX 4070 Ti con 2.496 MB de VRAM, lo que permite ejecutarlo junto a otras cargas en una GPU de 12 GB.

## Benchmarks y rendimiento

Datos medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29:

| Precision | Tamano | Calidad (fleurs-en WER) | Velocidad | VRAM |
|---|---|---|---|---|
| bf16 | 1.978 MB | 5,64 % | 46,1x tiempo real | 2.496 MB |
| q4f16 | 932 MB | 5,89 % | 61,0x tiempo real | 1.140 MB |
| q8f16 | 1.388 MB | 5,78 % | 59,4x tiempo real | 1.583 MB |
| fp8 | 901 MB | fidelidad 0,984 a float32 | no disponible | no disponible |
| int16 | 1.298 MB | fidelidad 0,999 a float32 | no disponible | no disponible |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible, al no tratarse de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM estimada: entre 1.140 MB (q4f16) y 2.496 MB (bf16) según la medición del autor en RTX 4070 Ti.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA para bf16; fp8 requiere hardware FP8 (TensorRT); int16 requiere NPU.
- Cabe en GPU de consumo: sí, con margen amplio en tarjetas de 8 GB o superiores; q4f16 y q8f16 están orientados a GPU y WebGPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, wasm, TensorRT y NPU.
- Latencia y throughput: 46,1x tiempo real (bf16), 59,4x (q8f16) y 61,0x (q4f16) en RTX 4070 Ti; no hay datos para fp8 e int16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (fleurs-en WER) | Licencia | Formato |
|---|---|---|---|---|---|
| distil-large-v3.5-ONNX (bf16) | no disponible | 30 s por segmento | 5,64 % | MIT | ONNX |
| distil-large-v3.5 (PyTorch original) | no disponible | 30 s por segmento | no disponible en esta ficha | MIT | safetensors |
| Whisper large-v3 | 1.550 M aprox. | 30 s por segmento | no disponible en esta ficha | MIT | safetensors |

La comparación con alternativas solo puede establecerse frente al modelo base y a Whisper large-v3; no se dispone de datos de benchmarks de esos modelos en la información proporcionada, por lo que no se incluyen cifras comparativas.

## Limitaciones y advertencias

- Es una conversión de formato, no un modelo nuevo: hereda los sesgos y limitaciones del modelo base distil-whisper/distil-large-v3.5.
- Riesgo de alucinación en audio con ruido, silencios largos o habla solapada, comportamiento típico de la familia Whisper.
- La model card no detalla los idiomas soportados ni la cobertura multilingüe de esta conversión.
- Las variantes fp8 e int16 no tienen mediciones de velocidad ni VRAM publicadas; su rendimiento depende de hardware específico (FP8, NPU).
- El grafo float32 de referencia no se publica, por lo que no es posible reproducir las comparaciones de fidelidad.
- Licencia MIT, sin restricciones conocidas para uso comercial, pero conviene verificar la licencia del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del empaquetado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/distil-large-v3.5-ONNX
- Modelo base: https://huggingface.co/distil-whisper/distil-large-v3.5

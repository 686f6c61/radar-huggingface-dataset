# Younicorn/whisper-small.en-ONNX

## Resumen

Whisper-small.en-ONNX es una conversión a formato ONNX del modelo de reconocimiento automático de voz openai/whisper-small.en, publicada por el usuario Younicorn. El repositorio empaqueta el mismo modelo base en cinco precisiones distintas (fp16, fp8, int16, q4f16 y yd-q4sf16), cada una como un grafo ONNX independiente con sus pesos externos en ficheros `.onnx_data`. El objetivo es ofrecer una alternativa lista para producción en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js), sin necesidad de convertir el modelo desde PyTorch.

El modelo subyacente es Whisper small.en, un transformer encoder-decoder de OpenAI especializado en transcripción de audio en inglés, con aproximadamente 244 millones de parámetros. La versión `.en` está entrenada únicamente para inglés y no soporta traducción ni otros idiomas. La contribución de este repositorio no es un nuevo modelo, sino un conjunto de grafos optimizados con métricas de calidad, velocidad y consumo de VRAM medidas sobre una RTX 4070 Ti.

La relevancia de esta publicación radica en la variedad de precisiones: desde fp16 (1.072 MB) hasta yd-q4sf16 (541 MB con 4,5 bits de media), pasando por fp8 e int16 para hardware especializado. La variante yd-q4sf16 logra un WER de 6,31 % en fleurs-en, ligeramente mejor que fp16 (6,53 %), con un consumo de VRAM de 1.117 MB frente a 2.358 MB. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | aproximadamente 244 M (heredados de whisper-small.en) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en Whisper) |
| Tipos de cuantizacion | fp16, fp8 (E4M3, W8A8), int16 (A16W8), q4f16, yd-q4sf16 (Youni Dynamic, 4,5 bits de media) |
| Idiomas soportados | ingles unicamente (variante .en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper small.en: un transformer encoder-decoder con atención multi-cabeza estándar, diseñado para recibir espectrogramas mel de 30 segundos y generar transcripciones token a token. El modelo original fue entrenado por OpenAI sobre 680.000 horas de audio supervisado multilingüe y de traducción, aunque la variante `.en` se especializa en inglés. No se dispone de información sobre el proceso exacto de entrenamiento en la model card del repositorio.

La innovación técnica de esta publicación es el proceso de conversión y cuantización a ONNX. Cada precisión se publica como un grafo independiente con pesos externos, de modo que cualquier programa con ONNX Runtime puede cargarlos directamente. La variante `yd-q4sf16` (Youni Dynamic) aplica 4,5 bits de media con cómputo en float16, y según las mediciones del autor mantiene la fidelidad al grafo float32 (referencia no publicada) y mejora el WER respecto a fp16. Las variantes que perdieron calidad fueron eliminadas y no se listan. Los grafos float32 de referencia no se publican.

## Capacidades

- Transcripción de audio a texto en inglés (speech-to-text).
- Ejecución en múltiples runtimes mediante ONNX Runtime: Python, C++, C#, transformers.js.
- Soporte de GPU (fp16, q4f16, yd-q4sf16), WebGPU (fp16, q4f16), CUDA y TensorRT (fp8), NPU (int16) y CPU/wasm (yd-q4sf16).
- No soporta traducción a otros idiomas ni reconocimiento en idiomas distintos del inglés.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Transcripción de reuniones en inglés: el modelo puede procesar audio de 30 segundos por ventana y generar actas o resúmenes previos a un post-procesado, con un WER de 6,31 % en fleurs-en usando la variante yd-q4sf16.
- Subtitulado automático de vídeo en inglés: con 37,1 veces tiempo real en yd-q4sf16 sobre una RTX 4070 Ti, permite generar subtítulos para contenido en inglés en pipelines de edición.
- Despliegue en aplicaciones de escritorio multiplataforma: al estar en ONNX, se integra en aplicaciones C# o C++ que ya usan ONNX Runtime, sin dependencias de PyTorch.
- Inferencia en CPU y WebAssembly: la variante yd-q4sf16 corre en CPU y wasm, lo que permite transcripción local en navegador o en equipos sin GPU.
- Asistentes de voz locales en inglés: con 1.117 MB de VRAM en yd-q4sf16, cabe en GPUs de consumo y permite dictado o comandos de voz sin enviar audio a la nube.
- Prototipado rápido de pipelines ASR: la disponibilidad de cinco precisiones en un solo repositorio facilita comparar latencia y calidad antes de fijar una variante para producción.
- Evaluación en hardware especializado: las variantes fp8 (TensorRT) e int16 (NPU) permiten probar el modelo en aceleradores sin conversión manual.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29:

| Precision | Tamano | Calidad | Velocidad | VRAM |
|---|---|---|---|---|
| fp16 | 1.072 MB | WER fleurs-en: 6,53 % | 32,6x tiempo real | 2.358 MB |
| fp8 | 408 MB | fidelidad a float32: 0,997 | no disponible | no disponible |
| int16 | 637 MB | fidelidad a float32: 1,000 | no disponible | no disponible |
| q4f16 | 527 MB | WER fleurs-en: 6,93 % | 27,3x tiempo real | 1.827 MB |
| yd-q4sf16 | 541 MB | WER fleurs-en: 6,31 % | 37,1x tiempo real | 1.117 MB |

La fidelidad se define como la similitud coseno de las salidas respecto al grafo float32 sobre entradas reales (1 = idéntico). No se publican resultados de benchmarks estándar como MMLU o HumanEval, que no aplican a un modelo ASR.

## Requisitos de hardware

- VRAM estimada: 2.358 MB (fp16), 1.827 MB (q4f16), 1.117 MB (yd-q4sf16); fp8 e int16 requieren hardware específico (TensorRT y NPU respectivamente) y no se publican cifras de VRAM.
- GPU recomendadas: RTX 4070 Ti como referencia de medición; cualquier GPU con soporte de fp16 o WebGPU para las variantes correspondientes.
- Cabe en GPU de consumo: sí, todas las variantes con medición de VRAM caben en GPUs de 4 GB o más.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT (fp8), NPU (int16), CPU y wasm (yd-q4sf16).
- Latencia y throughput: 32,6x tiempo real (fp16), 27,3x (q4f16) y 37,1x (yd-q4sf16) sobre RTX 4070 Ti. No se publican cifras para fp8, int16 ni CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| whisper-small.en-ONNX (este) | aprox. 244 M | ventana de 30 s | ingles | Apache 2.0 | ONNX |
| openai/whisper-small.en | aprox. 244 M | ventana de 30 s | ingles | Apache 2.0 | PyTorch (safetensors/bin) |
| openai/whisper-small | aprox. 244 M | ventana de 30 s | multilingue | Apache 2.0 | PyTorch |
| whisper-base.en | aprox. 74 M | ventana de 30 s | ingles | Apache 2.0 | PyTorch |

La ventaja diferencial frente al modelo original es la disponibilidad en ONNX con cinco precisiones y métricas de VRAM y velocidad medidas; la desventaja es que solo cubre inglés y no ofrece la flexibilidad multilingüe de whisper-small. No se dispone de comparativas de WER con otros modelos ASR en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés: la variante `.en` no transcribe ni traduce otros idiomas.
- Riesgo de alucinación: como todo modelo Whisper, puede generar texto plausible en segmentos con silencio, ruido o audio ininteligible.
- Sesgos: hereda los sesgos del corpus de entrenamiento original de OpenAI, no documentados en esta model card.
- Ventana de audio fija de 30 segundos: audios más largos requieren segmentación previa.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar las condiciones del modelo base original.
- Los grafos float32 de referencia no se publican, por lo que la fidelidad a float32 no es verificable de forma independiente.
- El repositorio tiene 0 descargas y 0 likes: no hay validación comunitaria ni evidencia de uso en producción.
- Las cifras de velocidad y VRAM solo están medidas en una RTX 4070 Ti; el rendimiento en otro hardware puede diferir.
- No se documentan limitaciones específicas de las variantes fp8 e int16 más allá de requerir hardware dedicado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/whisper-small.en-ONNX
- Modelo base: https://huggingface.co/openai/whisper-small.en
- Modelo multilingüe equivalente: https://huggingface.co/openai/whisper-small

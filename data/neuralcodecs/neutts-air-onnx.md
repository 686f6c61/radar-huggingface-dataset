# NeuralCodecs/neutts-air-ONNX

## Resumen

NeuTTS Air ONNX es una exportación a formato ONNX Runtime GenAI del modelo de síntesis de voz neuphonic/neutts-air, un TTS de 0,5B parámetros basado en la arquitectura Qwen2 que incorpora clonación de voz instantánea. Desarrollado por el colectivo NeuralCodecs, este artefacto resuelve un problema concreto de despliegue: la exportación oficial en fp32 usa el operador `GroupQueryAttention`, que carece de kernel CUDA en ONNX Runtime y obliga a ejecutar la atención en CPU en cada paso, lastrando el rendimiento. Esta versión sustituye ese operador por `MultiHeadAttention`, que sí dispone de kernels fp32 en CUDA.

El modelo toma un clip de referencia codificado como códigos NeuCodec, la transcripción exacta de ese clip y el texto que se desea sintetizar. A partir de ahí genera tokens de habla NeuCodec que, decodificados, producen audio mono a 24 kHz en la voz de referencia. La arquitectura subyacente es un transformer decoder de 24 capas con vocabulario Qwen2 ampliado con 65.536 tokens de habla y tokens de control NeuTTS, hasta un total de 217.652 entradas.

La relevancia de esta exportación es práctica: alcanza unos 125 tokens/s en una RTX 3090, frente a los 50 tokens/s que requiere el tiempo real, lo que supone el doble de velocidad que la exportación oficial fp32 con idéntica salida. Existe además una variante bf16 (NeuralCodecs/neutts-air-bf16-ONNX) aproximadamente 1,45 veces más rápida en CUDA. La licencia es Apache 2.0 y el idioma soportado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder basado en Qwen2 (24 capas, operador MultiHeadAttention en ONNX) |
| Parametros totales | 0,5B (aproximadamente) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (KV cache de aproximadamente 50 MB a esa longitud) |
| Tipos de cuantizacion | fp32 (esta exportación); existe variante bf16 (NeuralCodecs/neutts-air-bf16-ONNX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx + model.onnx.data, 2,2 GB de pesos fp32) |

## Arquitectura y entrenamiento

El modelo es un decoder transformer de 24 capas derivado de Qwen2, adaptado para generación de habla mediante un vocabulario extendido: la tokenización Qwen2 se amplía con 65.536 tokens de habla NeuCodec y tokens de control propios de NeuTTS (217.652 entradas totales en el tokenizer). El pipeline completo consta de tres piezas: el modelo generador de tokens de habla, un fonemizador basado en espeak-ng y el decodificador NeuCodec que convierte los tokens en audio a 24 kHz. ONNX Runtime GenAI se encarga de la gestión del KV cache, el muestreo y el tokenizer.

La innovación técnica de esta exportación concreta reside en la elección de operadores: al emplear `MultiHeadAttention` en lugar de `GroupQueryAttention`, la atención se ejecuta en kernels CUDA fp32 en lugar de caer a CPU, lo que duplica el throughput respecto a la exportación oficial sin alterar la salida. El prompt sigue un formato específico con fonemas del texto de referencia y del texto objetivo, seguidos de los códigos de habla de referencia, sobre los que el modelo continúa generando. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) en la información proporcionada.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto plano.
- Clonación de voz instantánea: reproduce la voz de un clip de referencia de entre 3 y 15 segundos de un único hablante.
- Generación de audio a 24 kHz mediante tokens NeuCodec decodificados.
- Control de muestreo: opciones de sampling, semilla (`--seed`) y marca de agua (`--watermark`).
- Integración con ONNX Runtime GenAI, que gestiona KV cache, tokenizer y decodificación.
- Soporte de dos vías de integración: Python (`inference_example.py`) y C# mediante la librería NeuralCodecs 0.5.0.
- No soporta tool calling, agentes, visión ni audio de entrada más allá del clip de referencia.

## Casos de uso

- Clonación de voz para locuciones: a partir de un clip limpio de 3-15 segundos se puede generar narración nueva en esa misma voz, útil para audiolibros, podcasts o doblaje de material propio con autorización del hablante.
- Generación de avisos y notificaciones de voz: el modelo sintetiza frases cortas en inglés con una voz de marca consistente, integrándose en pipelines de backend mediante ONNX Runtime.
- Prototipado de asistentes conversacionales: al ejecutarse a 125 tokens/s en una RTX 3090 (2,5 veces el tiempo real), permite iterar sobre respuestas habladas en entornos de desarrollo sin esperas perceptibles.
- Pruebas de accesibilidad: conversión de texto a audio para lectores de pantalla o contenidos web en inglés, con la ventaja de poder fijar una voz concreta mediante el clip de referencia.
- Integración en aplicaciones .NET: la librería NeuralCodecs 0.5.0 permite invocar el modelo desde C# con `OnnxModels.CreateNeuTtsAsync`, adecuado para aplicaciones de escritorio o servicios Windows que ya dispongan de GPU NVIDIA.
- Investigación en TTS: el formato ONNX y la separación clara entre generador, fonemizador y decodificador facilitan experimentar con distintas voces de referencia, semillas y parámetros de muestreo en un entorno reproducible.
- Generación de contenido local con GPU de consumo: con 2,2 GB de pesos, una RTX 3090 o similar puede ejecutar el modelo en local sin depender de servicios en la nube.

## Benchmarks y rendimiento

| Metrica | Este modelo (fp32 CUDA) | Exportacion oficial fp32 | Variante bf16 |
|---|---|---|---|
| Throughput en RTX 3090 | ~125 tokens/s | ~62 tokens/s (mitad, atencion en CPU) | ~181 tokens/s (1,45x mas rapida) |
| Requisito de tiempo real | 50 tokens/s | 50 tokens/s | 50 tokens/s |
| RTF en CPU | ~2,7 (19 tokens/s) | No disponible | No disponible |
| Calidad de salida | Identica a la oficial | Referencia | No disponible |

No se han publicado resultados de benchmarks de calidad (MOS, similitud de voz, WER) en la información disponible.

## Requisitos de hardware

- VRAM: aproximadamente 2,2 GB para los pesos fp32, más unos 50 MB de KV cache a 2048 tokens. Cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: RTX 3090 (referencia medida a 125 tokens/s), así como A100, H100 o RTX 4090 para mayor margen. Cualquier GPU NVIDIA con soporte de CUDA 13 y cuDNN 9 es válida.
- GPU consumer: sí, cabe en tarjetas de gama media con al menos 4 GB de VRAM.
- Software: `onnxruntime-genai-cuda` (probado con 0.20.0 sobre onnxruntime 1.32.0), CUDA 13, cuDNN 9, espeak-ng vía el paquete `phonemizer` y el decodificador NeuCodec ONNX (`neuphonic/neucodec-onnx-decoder`), que se ejecuta en CPU a unas 40 veces el tiempo real.
- Alternativas de despliegue: ONNX Runtime GenAI (Python y C#); para uso exclusivo en CPU, las builds GGUF del repositorio upstream son más adecuadas (RTF de aproximadamente 2,7 en CPU con esta exportación).
- Latencia y throughput: 125 tokens/s en RTX 3090 frente a los 50 tokens/s del tiempo real; en CPU, 19 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Throughput (RTX 3090) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuralCodecs/neutts-air-ONNX (este) | 0,5B | 2048 | ~125 tokens/s | Apache 2.0 | Hugging Face |
| neuphonic/neutts-air-onnx (oficial) | 0,5B | 2048 | ~62 tokens/s (atencion en CPU) | Apache 2.0 | Hugging Face |
| NeuralCodecs/neutts-air-bf16-ONNX | 0,5B | 2048 | ~181 tokens/s (1,45x) | Apache 2.0 | Hugging Face |
| neuphonic/neutts-air (upstream, GGUF) | 0,5B | 2048 | No disponible (orientado a CPU) | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Solo soporta inglés; no se ha validado para otros idiomas.
- La clonación de voz exige el consentimiento explícito del hablante de la referencia; el uso indebido para suplantación constituye un riesgo ético y legal.
- Riesgo de artefactos y alucinaciones acústicas en textos largos o con fonética atípica; conviene validar la salida antes de producción.
- La exportación oficial en fp32 ejecuta la atención en CPU por falta de kernel CUDA para `GroupQueryAttention`; si se parte de ella, el rendimiento será la mitad.
- El decodificador int8 de NeuCodec (`neuphonic/neucodec-onnx-decoder-int8`) está restringido en Hugging Face: requiere aceptar sus términos y autenticarse con `hf auth login`.
- Dependencia de espeak-ng para la fonemización; en Windows hay que localizar la DLL manualmente o definir `PHONEMIZER_ESPEAK_LIBRARY`.
- El uso del chat template genérico de Qwen2 en `tokenizer_config.json` es incorrecto; debe emplearse el formato de prompt específico de NeuTTS.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre los derechos de las voces clonadas recae en el usuario.
- El modelo base tiene 0,5B parámetros: la calidad de voz y la naturalidad estarán por debajo de sistemas TTS de mayor tamaño.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NeuralCodecs/neutts-air-ONNX
- Modelo base: https://huggingface.co/neuphonic/neutts-air
- Exportación oficial ONNX: https://huggingface.co/neuphonic/neutts-air-onnx
- Variante bf16: https://huggingface.co/NeuralCodecs/neutts-air-bf16-ONNX
- Decodificador NeuCodec ONNX: https://huggingface.co/neuphonic/neucodec-onnx-decoder
- Decodificador NeuCodec int8 (restringido): https://huggingface.co/neuphonic/neucodec-onnx-decoder-int8
- Repositorio C# NeuralCodecs: https://github.com/DillionLowry/NeuralCodecs
- espeak-ng: https://github.com/espeak-ng/espeak-ng

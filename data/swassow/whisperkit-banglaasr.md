# swassow/whisperkit-banglaasr

## Resumen

`swassow/whisperkit-banglaasr` es una conversión a Core ML del modelo `bangla-speech-processing/BanglaASR`, un Whisper-small ajustado para reconocimiento automático del habla (ASR) en bengalí. El objetivo es ejecutar la transcripción en dispositivos Apple (iPhone y Mac) mediante WhisperKit, el framework de Argmax para inferencia local de Whisper en Swift.

No se trata de un entrenamiento nuevo: los pesos son idénticos a los del modelo original y solo se han convertido a los formatos `.mlmodelc` que espera WhisperKit (`MelSpectrogram`, `AudioEncoder` y `TextDecoder`, en float16). El repositorio ocupa aproximadamente 0,5 GB y está publicado bajo licencia MIT.

Su relevancia es práctica: permite transcripción de audio en bengalí completamente en local y sin conexión en hardware Apple, algo útil para aplicaciones móviles de accesibilidad, grabación de reuniones o dictado en ese idioma. El autor reconoce explícitamente que todo el mérito del modelo corresponde a los autores originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper-small (transformer encoder-decoder) convertido a Core ML |
| Parametros totales | no disponible (Whisper-small, ~244 M en el modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio estándar de Whisper, 30 s) |
| Tipos de cuantizacion | float16 (pesos convertidos a Core ML) |
| Idiomas soportados | bengalí (bn) |
| Licencia | MIT |
| Formato de pesos | Core ML (`.mlmodelc`: MelSpectrogram, AudioEncoder, TextDecoder) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper-small, un transformer encoder-decoder con entrada de espectrograma mel y salida de tokens de texto. El modelo original `bangla-speech-processing/BanglaASR` fue ajustado (fine-tuning) sobre audio en bengalí a partir de una base Whisper; no se dispone de detalles del dataset, número de tokens de audio ni proceso de ajuste en la información proporcionada.

La conversión a Core ML se realizó con `whisperkittools` mediante el comando `whisperkit-generate-model`. Como el `generation_config.json` original carecía de `alignment_heads`, el autor añadió los valores de `openai/whisper-small` (misma arquitectura) antes de convertir. Los controles de calidad de la herramienta pasaron: PSNR entre Core ML y PyTorch de 65-69 dB en el encoder de audio y 39,8 dB en el decoder de texto.

## Capacidades

- Transcripción de voz a texto en bengalí (tarea `transcribe`).
- Funcionamiento 100 % local en dispositivos Apple mediante WhisperKit, sin conexión a red.
- Integración en Swift con descarga de variantes desde Hugging Face.
- Decodificación con el tokenizador de `openai/whisper-small` y `language: "bn"`.
- No soporta otros idiomas: el modelo solo transcribe bengalí.
- No se documentan capacidades de traducción, tool calling, agentes ni modos de razonamiento.

## Casos de uso

- **Dictado en aplicaciones iOS/macOS**: integrar WhisperKit en una app Swift para convertir voz en bengalí a texto en tiempo real o diferido, aprovechando la ejecución local en el dispositivo.
- **Grabación y actas de reuniones en bengalí**: transcribir audio de reuniones o entrevistas sin enviar datos a la nube, útil por privacidad y por funcionamiento offline.
- **Accesibilidad**: subtitulado automático de contenido hablado en bengalí para personas con discapacidad auditiva en apps móviles.
- **Procesamiento por lotes en Mac**: transcribir archivos de audio largos en un Mac con Core ML, dividiendo el audio en segmentos de hasta 30 s.
- **Periodismo y archivo**: digitalizar entrevistas o grabaciones históricas en bengalí para su indexación y búsqueda posterior.
- **Prototipado de ASR multilingüe**: combinar esta variante con otras conversiones de WhisperKit para construir una app que seleccione el modelo según el idioma detectado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la fidelidad de la conversión: PSNR de 65-69 dB (encoder de audio) y 39,8 dB (decoder de texto) entre Core ML y PyTorch.

## Requisitos de hardware

- **VRAM/RAM**: el repositorio ocupa ~0,5 GB; en inferencia en dispositivo Apple el modelo se ejecuta en memoria unificada, por lo que el consumo es del orden de cientos de MB en float16.
- **GPU recomendadas**: hardware Apple con Neural Engine/GPU (iPhone y Mac con Apple Silicon); no está pensado para GPU NVIDIA.
- **Consumer GPU**: no aplica en el sentido habitual; cabe en cualquier iPhone o Mac moderno con Apple Silicon.
- **Despliegue**: WhisperKit (Swift) y `whisperkittools` para generar/conversión; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| swassow/whisperkit-banglaasr | Whisper-small (~244 M, no confirmado) | 30 s (Whisper estándar) | bn | MIT | Core ML |
| bangla-speech-processing/BanglaASR | Whisper-small (modelo base) | 30 s | bn | MIT (según este repo) | PyTorch/safetensors (no confirmado) |
| openai/whisper-small | ~244 M | 30 s | multilingüe | MIT | PyTorch/safetensors |
| Otros WhisperKit convertidos | variable | 30 s | según variante | según original | Core ML |

La diferencia clave frente al modelo original es el formato: esta versión está lista para WhisperKit en Apple, mientras que `BanglaASR` requiere conversión previa. Frente a `openai/whisper-small`, esta variante está especializada en bengalí pero no cubre otros idiomas.

## Limitaciones y advertencias

- Solo transcribe bengalí; no debe usarse para otros idiomas.
- Al ser una conversión, hereda los sesgos y errores del modelo original `BanglaASR`, cuyos detalles de entrenamiento no están disponibles.
- Riesgo de alucinación típico de Whisper en audio ruidoso o silencioso; conviene aplicar umbrales de confianza y segmentación adecuada.
- Requiere usar el tokenizador de `openai/whisper-small` y fijar `language: "bn"` y `task: .transcribe`; no se garantiza el comportamiento con otras configuraciones.
- El repositorio tiene muy pocas descargas (28) y ningún like, por lo que no hay validación comunitaria extensa.
- Licencia MIT según el autor; verificar la licencia del modelo original antes de uso comercial.
- Ventana de audio limitada a 30 s por segmento, como en Whisper estándar.

## Enlaces

- Hugging Face: https://huggingface.co/swassow/whisperkit-banglaasr
- Modelo base: https://huggingface.co/bangla-speech-processing/BanglaASR
- WhisperKit (Argmax): https://github.com/argmaxinc/argmax-oss-swift
- whisperkittools: https://github.com/argmaxinc/whisperkittools
- Tokenizador de referencia: https://huggingface.co/openai/whisper-small

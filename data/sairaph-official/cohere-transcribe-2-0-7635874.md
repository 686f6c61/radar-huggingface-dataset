# sairaph-official/cohere-transcribe-2.0-7635874

## Resumen

Cohere Transcribe 2.0 en formato LiteRT-LM es una conversión del modelo de reconocimiento automático del habla (ASR) CohereLabs/cohere-transcribe-2.0, empaquetada en un único fichero `.litertlm` de 2,15 GB para su uso con MediaPipe `AudioTranscriber` y con el runtime de voz a texto de LiteRT-LM. El repositorio lo publica sairaph-official como copia byte a byte del original de litert-community, con el único añadido de una nota en el README, y está pensado para transcripción de voz en inglés en dispositivos, incluyendo Android y servidores x86-64.

El modelo transcribe audio de 16 kHz en ventanas de 30 segundos, genera puntuación y mayúsculas, y conserva el modo verbatim del modelo fuente, que mantiene muletillas como "uh". La conversión está cuantizada a int8 y se ejecuta en CPU; se ha probado en un Pixel 8a con LiteRT-LM v0.19.0 y en un servidor Ubuntu 24.04 x86-64 con MediaPipe 1.2.0.

La relevancia actual reside en que permite ejecutar un modelo ASR de Cohere completamente en local, sin GPU y sin conexión, dentro de un ecosistema (LiteRT-LM y MediaPipe) orientado a despliegues móviles y de borde. La licencia es Apache 2.0 y el modelo base está identificado en los metadatos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR de Cohere convertido a LiteRT-LM; el modelo fuente no detalla arquitectura en la información disponible) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | ventana de audio de 30 segundos (entrada de 16 kHz) |
| Tipos de cuantización | int8 |
| Idiomas soportados | inglés (en); el modelo fuente admite árabe, alemán, griego, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita, chino y detección automática, pero esta conversión está fijada a inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM / TFLite), fichero único de 2,15 GB |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo fuente CohereLabs/cohere-transcribe-2.0 en la información proporcionada. La conversión a LiteRT-LM genera un fichero `.litertlm` que MediaPipe y LiteRT-LM cargan como asset de modelo; el proceso de exportación se realiza con los scripts `asr/export_cohere_asr_v2.py` y `asr/pack_speech2text.py` del repositorio hf-to-litertlm, que producen un `.tflite` int8 y lo empaquetan junto con el tokenizer y los metadatos de voz a texto.

El modelo fuente incluye cabezas de timestamps por palabra que no se exportaron en esta conversión, por lo que el fichero resultante no genera marcas temporales. El tokenizer empaquetado tiene un vocabulario de 16.384 tokens y carece de tokens de control de Whisper como `<|translate|>`, lo que condiciona la configuración de sesión en LiteRT-LM. No se detallan datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Transcripción de voz a texto en inglés con puntuación y mayúsculas automáticas.
- Modo verbatim: conserva muletillas y palabras de relleno del habla original.
- Procesamiento de audio de 16 kHz en ventanas de 30 segundos.
- Ejecución en CPU en dispositivos móviles (Android arm64, API 31 o superior) y en servidores x86-64 Linux.
- Integración con MediaPipe `AudioTranscriber` en Python y con el ejecutable `omni_runner` de LiteRT-LM.
- No soporta timestamps por palabra en esta conversión.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo ASR).
- Capacidad multilingüe limitada: esta conversión está fijada a inglés; el modelo fuente soporta más idiomas mediante reexportación.

## Casos de uso

- Transcripción de reuniones y notas de voz en local: el modelo procesa audio de 16 kHz en ventanas de 30 segundos y puede integrarse en aplicaciones de escritorio o servidores Linux sin depender de servicios en la nube, gracias a su licencia Apache 2.0 y a la ejecución en CPU.
- Subtitulado de contenido en inglés en dispositivos móviles: al ejecutarse en Android arm64 con LiteRT-LM, permite generar transcripciones con puntuación dentro de una app sin conexión, aunque sin timestamps por palabra.
- Dictado por voz en aplicaciones de productividad: la salida con mayúsculas y puntuación reduce el postprocesado necesario para insertar texto en editores o formularios.
- Archivado y búsqueda de audio corporativo: un servidor x86-64 con MediaPipe puede transcribir lotes de grabaciones en inglés para indexarlas y hacerlas consultables, usando el modo verbatim cuando se requiera fidelidad literal.
- Accesibilidad para personas con discapacidad auditiva: la transcripción en tiempo casi real en CPU permite mostrar texto de conversaciones presenciales o llamadas en inglés sin infraestructura de GPU.
- Prototipado e investigación en ASR de borde: al ser una conversión reproducible con scripts públicos, sirve para evaluar el rendimiento de LiteRT-LM y MediaPipe frente a otras rutas de despliegue en dispositivos.
- Transcripción de entrevistas y material de campo: el formato de fichero único y la ejecución sin GPU facilitan el despliegue en equipos portátiles o servidores modestos para procesar grabaciones en inglés.

## Benchmarks y rendimiento

| Ejecución | Qué se ejecutó | Audio | Tasa de error de palabra (WER) |
|---|---|---|---|
| Ubuntu 24.04 x86-64 CPU | modelo fuente en transformers (rama main en `4d3c8dc`), float32 | 73 clips de LibriSpeech dev-clean, 1,6–29,4 s cada uno (hf-internal-testing/librispeech_asr_dummy, revisión `5be9148`) | 2,96 % (34 errores en 1.150 palabras) |
| sam | no disponible (la información se corta) | no disponible | no disponible |

No se han publicado resultados de benchmarks del fichero `.litertlm` cuantizado a int8 en la información disponible. La velocidad no está medida ("not benchmarked yet") y el uso de memoria durante la transcripción tampoco se ha medido.

## Requisitos de hardware

- VRAM: no aplica; la inferencia se ejecuta en CPU.
- GPU: no se requiere. En Android, el backend GPU (`--backend=gpu`) falló en un Pixel 8a con LiteRT-LM v0.19.0 con los errores "Failed to compile model" y "Failed to modify graph with delegate" en 4 de 4 intentos; se recomienda `--backend=cpu`.
- CPU probadas: Pixel 8a (Android arm64) y servidor x86-64 con Ubuntu 24.04.
- Cabe en dispositivos de consumo: sí, se ha ejecutado en un Pixel 8a.
- Opciones de despliegue: MediaPipe 1.2.0 en Python (Linux x86-64), LiteRT-LM `omni_runner` v0.19.0 en Android arm64 (API 31+) y en línea de comandos.
- Dependencias del sistema en Linux: `libegl1`, `libgles2`, `libgl1` (MediaPipe necesita `libEGL.so.1`, `libGLESv2.so.2` y `libGL.so.1`).
- Latencia y throughput: no disponibles; la velocidad aún se está ajustando según el autor.
- NPU, iOS y uso de MediaPipe fuera de x86-64 Linux: no probados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Cohere Transcribe 2.0 (LiteRT-LM, esta ficha) | no disponible | ventana de audio de 30 s | inglés (esta conversión); modelo fuente multilingüe | Apache 2.0 | `.litertlm` int8 | Hugging Face (sairaph-official y litert-community) |
| CohereLabs/cohere-transcribe-2.0 (modelo fuente) | no disponible | no disponible | árabe, alemán, griego, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita, chino, auto | no disponible en la información | transformers (float32) | Hugging Face (CohereLabs) |
| Whisper (referencia de la ruta de conversión) | no disponible | ventanas de 30 s | multilingüe | no disponible en la información | múltiples | no disponible en la información |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo se ha probado con audio en inglés; esta conversión está fijada a ese idioma. Para otros idiomas hay que reexportar con `asr/export_cohere_asr_v2.py` usando el código de idioma correspondiente.
- No genera timestamps por palabra: las cabezas de timestamps del modelo fuente no se exportaron.
- En LiteRT-LM, si una `Speech2TextSessionConfig` fija `language` (incluso `en`), la sesión de Whisper reconstruye el prompt con tokens de control que no existen en este tokenizer, cayendo en la tabla de idiomas de Whisper con IDs fuera del vocabulario de 16.384 tokens. Hay que dejar el idioma de sesión sin fijar.
- El backend GPU en Android falla en el dispositivo probado; usar CPU.
- No probado: NPU, iOS, MediaPipe fuera de x86-64 Linux, audio de más de 30 segundos y LiteRT-LM dentro de una app (solo se ejecutó la herramienta de línea de comandos `omni_runner`).
- Velocidad y uso de memoria no medidos; el rendimiento en producción es incierto.
- Riesgo de alucinación y errores de transcripción inherentes a los modelos ASR; el WER medido de 2,96 % corresponde al modelo fuente en float32, no al fichero int8.
- Sesgos: no se documentan sesgos específicos en la información disponible; al ser un modelo entrenado principalmente con datos en inglés, puede tener peor rendimiento con acentos no nativos o variedades dialectales.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse los términos y la atribución del modelo original y de sus autores.
- El repositorio es una copia no modificada del original de litert-community; la responsabilidad de mantenimiento y soporte recae en el proyecto original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sairaph-official/cohere-transcribe-2.0-7635874
- Repositorio original de la conversión: https://huggingface.co/litert-community/cohere-transcribe-2.0/tree/76358748ab497b6a4993d9c65cda3b18f442083d
- Modelo fuente: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Notas de la ruta ASR en hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm/blob/1cf1c308078921d092ca67ad8dc9e3ecbbef1baa/docs/asr-route.md#cohere-transcribe-2-cohere_asr_v2-the-whisper-type
- Dataset de evaluación LibriSpeech dummy: https://huggingface.co/datasets/hf-internal-testing/librispeech_asr_dummy/tree/5be91486e11a2d616f4ec5db8d3fd248585ac07a
- MediaPipe: https://pypi.org/project/mediapipe/1.2.0/

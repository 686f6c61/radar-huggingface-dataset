# sairaph-official/Kokoro-82M-bdb0c6b

## Resumen

Kokoro-82M-bdb0c6b es una distribución empaquetada del modelo de síntesis de voz hexgrad/Kokoro-82M, publicado por el usuario sairaph-official y derivado del bundle original de litert-community. Se trata de un modelo TTS de 82 millones de parámetros basado en la arquitectura StyleTTS 2 combinada con un vocoder ISTFTNet, convertido al formato `.litertlm` para su ejecución íntegra en dispositivo mediante MediaPipe Text-to-Speech y LiteRT-LM, el runtime de inferencia on-device de Google.

El modelo resuelve el problema de sintetizar voz de calidad en Android, iOS, macOS, web y Python sin dependencias de red, sin Python en tiempo de ejecución y sin librerías de fonemas GPL externas. Todo el stack (modelo acústico INT8, vocoder, normalización de texto y grafema-a-fonema para 9 idiomas) está contenido en un único fichero de 295 MB, lo que simplifica enormemente el despliegue en aplicaciones móviles y de escritorio.

Es relevante porque demuestra que un TTS de 82M de parámetros puede ejecutarse en tiempo real (6-10x más rápido que tiempo real en una Galaxy S26 con FP16 y unos 0,35 GB de pico de memoria) manteniendo una inteligibilidad comparable al modelo original ejecutado en servidor. La licencia Apache-2.0 y la ausencia de dependencias GPL lo hacen apto para integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS 2 (modelo acústico) + ISTFTNet (vocoder) |
| Parametros totales | 82 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, procesa texto por frases) |
| Tipos de cuantizacion | INT8 en modelo acústico y vocoder; FP16/FP32 en ejecución GPU; ficheros `.litertlm` |
| Idiomas soportados | en (US y GB), es, fr, it, pt (Brasil), hi, zh (mandarín), ja |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM / MediaPipe); `.tflite` FP32 legado en `legacy/` (deprecado) |

## Arquitectura y entrenamiento

El modelo subyacente es hexgrad/Kokoro-82M, un TTS de 82M de parámetros que combina StyleTTS 2 para la generación de características acústicas con un vocoder ISTFTNet para la síntesis de forma de onda a 24 kHz. Esta distribución concreta no reentrena el modelo: empaqueta los pesos originales en un bundle `.litertlm` con el modelo acústico y el vocoder cuantizados a INT8, e incorpora front-ends de texto autocontenidos (normalización de texto y grafema-a-fonema) para 9 idiomas, evitando librerías de fonemas externas.

La innovación técnica principal es el empaquetado para MediaPipe Text-to-Speech y LiteRT-LM, que permite síntesis por streaming con segmentación automática en fronteras de frase y cláusula, streaming de tokens desde un LLM on-device (`openStream`/`pushText`/`finishInput`) y alineación a nivel de palabra con timestamps. Existen dos variantes: una con vocoder optimizado para GPU (convoluciones INT8 con activaciones en coma flotante, ejecutable en OpenCL, WebGPU y Metal) y otra con operaciones de dequantize explícitas para que XNNPACK en CPU produzca audio limpio. No se dispone de información sobre el dataset de entrenamiento original, número de tokens ni si hubo RLHF/DPO en la información proporcionada.

## Capacidades

- Síntesis de voz multilingüe en 9 idiomas/dialectos: inglés americano y británico, español, francés, italiano, portugués brasileño, hindi, mandarín y japonés.
- 54 voces Kokoro v1.0 incluidas en el bundle.
- Salida de audio PCM mono a 24 kHz en float32 en el rango [-1.0, 1.0].
- Síntesis por streaming de baja latencia (`synthesizeStream`), con segmentación automática en fronteras de frase y cláusula.
- Streaming de texto desde un LLM on-device en tiempo real (`openStream`/`pushText`/`finishInput`), con inicio de síntesis en cuanto llega la primera frontera de frase.
- Alineación con timestamps a nivel de palabra (`wordTimestamps`), con campos `word`, `startChar`, `endChar`, `startSec` y `endSec` mapeados a offsets de caracteres del texto de entrada.
- Normalización de texto y grafema-a-fonema integrados para los 9 idiomas, sin dependencias externas.
- Ejecución on-device en Android, iOS, macOS, web (WASM) y Python/C++ vía LiteRT-LM.
- No soporta tool calling ni razonamiento multi-paso: es un modelo TTS puro.

## Casos de uso

- Lectura por voz en aplicaciones móviles: integración en apps Android e iOS mediante MediaPipe TextToSpeech para leer notificaciones, artículos o mensajes, aprovechando el bundle único de 295 MB y la ejecución sin red.
- Asistentes conversacionales on-device: conexión del stream de tokens de un LLM local a `openStream`/`pushText` para que la respuesta hablada empiece a reproducirse en cuanto se detecta la primera frase, reduciendo la latencia percibida.
- Accesibilidad: síntesis de voz para lectores de pantalla y aplicaciones de apoyo a personas con discapacidad visual, con soporte multilingüe y timestamps de palabra para resaltado sincronizado del texto.
- Subtitulado y doblaje automatizado: uso de `wordTimestamps` para alinear audio y texto en herramientas de transcripción, subtitulado o generación de pistas de audio sincronizadas.
- Navegación y avisos en vehículos o dispositivos IoT: síntesis de indicaciones cortas con baja latencia y bajo consumo de memoria (unos 0,35 GB de pico en GPU), sin depender de conectividad.
- Aprendizaje de idiomas: generación de pronunciaciones en los 9 idiomas soportados con voces nativas, útil en apps de práctica de idiomas y flashcards con audio.
- Prototipado web: ejecución en navegador vía WebGPU/WASM para demos de TTS sin backend, gracias al soporte de LiteRT-LM en web.

## Benchmarks y rendimiento

La model card reporta que, en un benchmark de inteligibilidad de 800 frases en 8 idiomas, el modelo iguala o supera al Kokoro original ejecutado en servidor. También indica una velocidad de síntesis 6-10x más rápida que tiempo real en una Galaxy S26 con GPU y precisión FP16, con un pico de memoria de aproximadamente 0,35 GB (variante GPU) frente a 0,7-0,95 GB (variante CPU/GPU). No se han publicado resultados numéricos detallados de benchmarks estándar (MOS, WER, etc.) en la información disponible.

| Metrica | Valor reportado |
|---|---|
| Velocidad de sintesis | 6-10x tiempo real (Galaxy S26, GPU, FP16) |
| Memoria pico (variante GPU) | ~0,35-0,5 GB |
| Memoria pico (variante CPU/GPU) | ~0,7-0,95 GB |
| Inteligibilidad | Iguala o supera al Kokoro en servidor (800 frases, 8 idiomas) |
| Tamano del bundle | 295 MB por fichero `.litertlm` |

## Requisitos de hardware

- VRAM/RAM estimada: ~0,35-0,5 GB de pico con la variante GPU (`kokoro_int8_gpu_fp16.litertlm`); ~0,7-0,95 GB con la variante CPU/GPU (`kokoro_int8_fp16.litertlm`).
- GPU recomendadas: cualquier GPU soportada por el delegado GPU de LiteRT (OpenCL, WebGPU o Metal). En móvil, SoCs recientes como el de la Galaxy S26; en escritorio, GPUs con soporte Metal u OpenCL.
- Cabe en GPU de consumo: sí, con un consumo de memoria muy inferior a 1 GB; también funciona en CPU sola (XNNPACK) con la variante CPU/GPU.
- Opciones de despliegue: MediaPipe TextToSpeech Task, LiteRT-LM (Android, iOS, macOS, Python, web, C++). En Android, las librerías aceleradoras GPU están en `prebuilt/android_arm64/*.so`.
- Latencia y throughput: 6-10x tiempo real en Galaxy S26 con GPU FP16; el vocoder en FP16 nativo reduce aproximadamente a la mitad la latencia frente a FP32.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato on-device | Licencia | Notas |
|---|---|---|---|---|---|
| Kokoro-82M-bdb0c6b (este) | 82M | 9 | `.litertlm` (MediaPipe/LiteRT-LM) | Apache-2.0 | Bundle unico con front-ends integrados, 54 voces |
| hexgrad/Kokoro-82M (original) | 82M | 9 | PyTorch/safetensors | Apache-2.0 | Requiere Python y librerias de fonemas externas |
| litert-community/Kokoro-82M | 82M | 9 | `.litertlm` | Apache-2.0 | Mismo bundle; este repo es copia byte a byte |

No se dispone de información sobre otros modelos TTS on-device comparables (por ejemplo, Piper o variantes de VITS empaquetadas) en la información proporcionada.

## Limitaciones y advertencias

- Es una copia sin modificar del bundle de litert-community; los pesos son idénticos y solo se añadió una nota en el README.
- La variante GPU requiere el delegado GPU de LiteRT; si no está disponible, el vocoder cae silenciosamente a CPU y el audio puede sonar más ruidoso. Para dispositivos solo CPU debe usarse la variante `kokoro_int8_fp16.litertlm`.
- El fichero `.tflite` FP32 legado en `legacy/` está deprecado y solo soporta inglés y CPU.
- Riesgo de alucinación y artefactos de pronunciación en textos con nombres propios, siglas o dominios muy específicos, inherente a los sistemas TTS.
- Cobertura limitada a 9 idiomas/dialectos; no soporta otros idiomas ni cambio de voz por idioma más allá de las 54 voces incluidas.
- Es un modelo exclusivamente TTS: no realiza razonamiento, tool calling ni generación de texto.
- Aunque la licencia es Apache-2.0, conviene verificar los términos de las voces y del modelo base original antes de uso comercial a gran escala.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/sairaph-official/Kokoro-82M-bdb0c6b
- Repo original del bundle: https://huggingface.co/litert-community/Kokoro-82M/tree/bdb0c6b9f81ad6622711236de0d1f1188b296fca
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- MediaPipe Text-to-Speech Task: https://ai.google.dev/edge/mediapipe/solutions/audio/text_to_speech
- LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Ejemplos LiteRT: https://github.com/google-ai-edge/litert-samples
- Carpeta legacy (deprecada): https://huggingface.co/litert-community/Kokoro-82M/tree/main/legacy
- Paper StyleTTS 2 (arXiv:2306.07691): https://arxiv.org/abs/2306.07691
- Paper ISTFTNet (arXiv:2203.02395): https://arxiv.org/abs/2203.02395

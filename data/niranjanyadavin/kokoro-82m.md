# NiranjanYadavIN/Kokoro-82M

## Resumen

Kokoro-82M en formato LiteRT-LM es una empaquetación del modelo de síntesis de voz hexgrad/Kokoro-82M (82 millones de parámetros, arquitectura StyleTTS 2 + ISTFTNet) realizada por NiranjanYadavIN para su ejecución completamente en dispositivo mediante MediaPipe Text-to-Speech y el runtime LiteRT-LM de Google. El paquete `.litertlm` incluye en un único fichero los pesos del modelo acústico y del vocoder cuantizados a INT8, las 54 voces de Kokoro v1.0 y los front-ends de texto (normalización y conversión grafema-fonema) para 9 idiomas o dialectos, sin dependencia de Python, de red ni de bibliotecas fonéticas GPL.

El modelo resuelve el problema de desplegar TTS multilingüe de calidad en Android, iOS, macOS, Web y C++ sin infraestructura servidor. Con 295 MB por fichero y un pico de memoria de aproximadamente 0,35-0,5 GB en la variante GPU, sintetiza habla a 24 kHz y entre 6 y 10 veces más rápido que tiempo real en una GPU de Galaxy S26 con precisión FP16.

Su relevancia actual radica en que permite integrar voz en aplicaciones edge y en pipelines de LLM en dispositivo con streaming de tokens a audio, timestamps a nivel de palabra y cambio de voz e idioma sin recargar pesos, todo bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS 2 + ISTFTNet (modelo acústico + vocoder) |
| Parametros totales | 82 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | INT8 en modelo acústico y vocoder; precision FP16 o FP32 en GPU; variante CPU con dequantize explícito para XNNPACK |
| Idiomas soportados | en (US y GB), es, fr, it, pt (Brasil), hi, zh (mandarín), ja |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); `.tflite` legacy en `legacy/` (obsoleto) |

## Arquitectura y entrenamiento

El modelo subyacente es Kokoro-82M, un sistema TTS de 82 millones de parámetros que combina StyleTTS 2 para la generación acústica con ISTFTNet como vocoder. La empaquetación LiteRT-LM exporta el grafo del vocoder de forma que los valores intermedios permanezcan en el rango FP16, lo que permite ejecución nativa en GPU y reduce aproximadamente a la mitad la latencia del vocoder frente a FP32. El paquete incluye dos variantes: una optimizada para GPU (convoluciones del vocoder con pesos INT8 y activaciones en coma flotante, ejecutables en OpenCL, WebGPU y Metal) y otra para CPU o GPU (con operaciones de dequantize explícitas para que XNNPACK genere audio limpio en CPU).

No se dispone en la información proporcionada de detalles sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card tampoco documenta innovaciones de decodificación especulativa ni atención lineal; las innovaciones destacadas son de despliegue: front-ends de texto autocontenidos para 9 idiomas sin bibliotecas GPL, streaming de síntesis por límites de frase y cláusula, y streaming de tokens desde un LLM en dispositivo.

## Capacidades

- Síntesis de voz multilingüe en 9 idiomas o dialectos: inglés americano y británico, español, francés, italiano, portugués brasileño, hindi, mandarín y japonés.
- 54 voces Kokoro v1.0 incluidas en el paquete, con cambio de voz e idioma por utterance sin recargar pesos.
- Streaming de síntesis de baja latencia (`synthesizeStream` / `synthesize_stream`) con segmentación automática en frases y cláusulas y entrega de buffers `AudioChunk`.
- Streaming en tiempo real desde un LLM (`openStream` / `start_stream`) con empuje incremental de deltas de texto y comienzo de síntesis en cuanto llega el primer límite de frase.
- Timestamps a nivel de palabra (`wordTimestamps` / `word_timestamps`) con campos `word`, `startChar`, `endChar`, `startSec` y `endSec` mapeados a offsets de carácter del texto de entrada.
- Control de velocidad de habla (`speakingRate` en el rango (0.0, 4.0], por defecto 1.0).
- Cancelación de barge-in sin bloqueos mediante `cancel()`, con aborto de la síntesis en curso en milisegundos desde Kotlin o Swift.
- Salida de audio PCM mono a 24 kHz en float32 normalizado en [-1.0, 1.0].
- Ejecución en Android, iOS, macOS, Python, Web y C++ mediante MediaPipe Text-to-Speech y LiteRT-LM.

## Casos de uso

- Lectura por voz en aplicaciones móviles: integración del paquete `.litertlm` en una app Android o iOS mediante MediaPipe TextToSpeech para narrar artículos o libros, con timestamps de palabra que permiten resaltar el texto a medida que se lee.
- Asistentes conversacionales en dispositivo: uso de `openStream` para conectar la salida de un LLM local con la síntesis de voz, de modo que el asistente empiece a hablar en cuanto el modelo emite la primera frase, sin esperar a completar la respuesta.
- Accesibilidad: conversión de texto a voz para personas con discapacidad visual o dificultades de lectura, aprovechando el control de velocidad y el cambio de voz sin recargar el modelo.
- Navegación y avisos en tiempo real: generación de instrucciones de voz en apps de mapas o conducción con latencia baja y cancelación inmediata cuando cambia la ruta, gracias a `cancel()` y a la síntesis en streaming.
- Aprendizaje de idiomas: reproducción de frases en los 9 idiomas soportados con voces nativas y control de velocidad, útil para ejercicios de pronunciación y comprensión auditiva.
- Lectura de notificaciones y mensajes: síntesis en segundo plano de notificaciones push o mensajes con la voz e idioma configurados por el usuario, sin conexión de red y con un pico de memoria de 0,35-0,5 GB en GPU.
- Kioscos y dispositivos embebidos: despliegue en hardware sin GPU dedicada usando la variante CPU/GPU (`kokoro_int8_fp16.litertlm`), que mantiene audio inteligible con XNNPACK.

## Benchmarks y rendimiento

La model card reporta una prueba de inteligibilidad sobre 800 frases en 8 idiomas en la que el modelo empaquetado iguala o supera al Kokoro original ejecutado en servidor. También indica una velocidad de síntesis de 6 a 10 veces más rápida que tiempo real en la GPU de un Galaxy S26 con FP16 y un pico de memoria de aproximadamente 0,35 GB. No se publican cifras de MMLU, HumanEval, GSM8K ni métricas TTS estándar como MOS o WER en la información disponible.

| Metrica | Resultado | Condiciones |
|---|---|---|
| Velocidad de síntesis | 6-10x tiempo real | GPU Galaxy S26, FP16 |
| Pico de memoria (variante GPU) | ~0,35-0,5 GB | GPU con delegado LiteRT |
| Pico de memoria (variante CPU/GPU) | ~0,7-0,95 GB | CPU o GPU |
| Inteligibilidad | Iguala o supera a Kokoro en servidor | 800 frases, 8 idiomas |

## Requisitos de hardware

- VRAM o memoria estimada: 0,35-0,5 GB de pico con la variante GPU (`kokoro_int8_gpu_fp16.litertlm`); 0,7-0,95 GB con la variante CPU/GPU (`kokoro_int8_fp16.litertlm`).
- GPU recomendadas: cualquier GPU soportada por el delegado GPU de LiteRT (OpenCL, WebGPU o Metal); en móvil se cita la GPU de un Galaxy S26. No se especifican modelos de escritorio concretos como A100, H100 o RTX 4090 en la información disponible.
- Cabe en GPU de consumo: sí, dado el reducido tamaño del modelo (82 M de parámetros) y el pico de memoria inferior a 1 GB; la model card no detalla modelos concretos de GPU de consumo.
- Opciones de despliegue: MediaPipe Text-to-Speech Task y LiteRT-LM en Android, iOS, macOS, Python, Web y C++; en Android se requieren las librerías aceleradoras del delegado GPU en `prebuilt/android_arm64/*.so`.
- Latencia y throughput: 6-10x tiempo real en GPU de Galaxy S26 con FP16; la ejecución FP16 en GPU reduce aproximadamente a la mitad la latencia del vocoder frente a FP32. No se publican cifras de latencia absoluta por frase.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| Kokoro-82M LiteRT-LM (este) | 82 M | 9 | `.litertlm`, on-device (Android, iOS, Web, C++) | Apache-2.0 | INT8, 54 voces, streaming y timestamps |
| hexgrad/Kokoro-82M (original) | 82 M | 9 | PyTorch, servidor | Apache-2.0 | Modelo base; requiere Python y bibliotecas fonéticas externas |
| Kokoro-82M `.tflite` legacy | 82 M | en | `.tflite`, CPU | Apache-2.0 | Obsoleto; solo inglés, tres grafos bucketed y demo de longitud fija |

No se dispone en la información proporcionada de comparativas con otros sistemas TTS on-device como Piper, VITS o Coqui TTS.

## Limitaciones y advertencias

- La variante GPU ejecutada con `Delegate.CPU` o sin acelerador GPU disponible hace que el vocoder corra en CPU de forma silenciosa: el habla sigue siendo inteligible pero puede sonar más ruidosa; para dispositivos solo CPU debe usarse `kokoro_int8_fp16.litertlm`.
- El fichero FP32 `.tflite` de la raíz del repositorio está obsoleto y se ha movido a `legacy/`; las integraciones nuevas deben usar los ficheros `.litertlm`.
- No se documentan en la información disponible sesgos de voces o idiomas, tasas de alucinación (no aplica en el mismo sentido que en LLM, pero sí posibles errores de pronunciación o normalización) ni limitaciones de longitud de entrada más allá de la segmentación por frases.
- La calidad de pronunciación depende de los front-ends G2P incluidos; no se detalla su cobertura ante neologismos, siglas o texto mixto de varios idiomas en una misma utterance.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse la procedencia de las 54 voces incluidas en el paquete base.
- El rendimiento de 6-10x tiempo real se ha medido en un dispositivo concreto (Galaxy S26); en hardware más antiguo o sin GPU los tiempos pueden degradarse notablemente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NiranjanYadavIN/Kokoro-82M
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- MediaPipe Text-to-Speech Task: https://ai.google.dev/edge/mediapipe/solutions/audio/text_to_speech
- Ficheros legacy: https://huggingface.co/litert-community/Kokoro-82M/tree/main/legacy
- Paper StyleTTS 2: https://arxiv.org/abs/2306.07691
- Paper ISTFTNet: https://arxiv.org/abs/2203.02395

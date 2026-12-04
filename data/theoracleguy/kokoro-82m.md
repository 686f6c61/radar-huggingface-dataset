# theoracleguy/Kokoro-82M

## Resumen

Kokoro-82M es un modelo de síntesis de voz (text-to-speech) de 82 millones de parámetros desarrollado originalmente por hexgrad, basado en la arquitectura StyleTTS 2 combinada con un vocoder ISTFTNet. Esta ficha concreta, publicada por el usuario theoracleguy, es un empaquetado del modelo base en formato `.litertlm` para su ejecución totalmente en dispositivo mediante MediaPipe Text-to-Speech y LiteRT-LM, el runtime de inferencia on-device de Google. El resultado es un único fichero que contiene el modelo acústico y el vocoder cuantizados a INT8, las 54 voces de Kokoro v1.0 y los front-ends de texto (normalización y conversión grafema-fonema) para 9 idiomas o dialectos.

El problema que resuelve es la dependencia de infraestructura de servidor y de librerías externas de fonemas (habitualmente con licencia GPL) para generar voz de calidad. Al integrar todo el pipeline en un solo artefacto Apache-2.0, permite síntesis de voz multilingüe en Android, iOS, macOS, Web, Python y C++ sin Python ni red. Según la model card, sintetiza entre 6 y 10 veces más rápido que tiempo real en la GPU de un Galaxy S26 con FP16 y un pico de memoria de unos 0,35 GB.

Es relevante ahora porque el despliegue de asistentes de voz y de LLM locales exige TTS de baja latencia que no salga del dispositivo. La versión GPU del bundle (295 MB) reduce a la mitad el consumo de memoria frente a la variante solo CPU, y la integración con streaming de tokens de un LLM on-device permite iniciar la locución en cuanto llega el primer límite de frase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS 2 (modelo acústico) + ISTFTNet (vocoder) |
| Parametros totales | 82 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; segmenta por frases y cláusulas) |
| Tipos de cuantizacion | INT8 en pesos del modelo acústico y del vocoder; activaciones en FP16/FP32 en GPU |
| Idiomas soportados | en (US y GB), es, fr, it, pt (Brasil), hi, zh (mandarín), ja |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (bundle LiteRT-LM/MediaPipe); `.tflite` FP32 en `legacy/` (obsoleto) |

| Parametro adicional | Valor |
|---|---|
| Voces incluidas | 54 (Kokoro v1.0) |
| Frecuencia de muestreo de salida | 24 kHz mono, PCM float32 en [-1.0, 1.0] |
| Tamano del fichero GPU | 295 MB (`kokoro_int8_gpu_fp16.litertlm`) |
| Tamano del fichero CPU/GPU | 295 MB (`kokoro_int8_fp16.litertlm`) |
| Tamano del repo | 1,3 GB |
| Backends | CPU (XNNPACK), GPU (OpenCL, WebGPU, Metal) |
| Plataformas | Android, iOS, macOS, Web (WASM), Python, C++ |

## Arquitectura y entrenamiento

El modelo base es Kokoro-82M de hexgrad, un TTS de 82 M de parámetros que combina StyleTTS 2 para la generación acústica con ISTFTNet como vocoder. StyleTTS 2 emplea un enfoque de difusión por estilo que permite control de prosodia y timbre, mientras que ISTFTNet convierte el espectrograma en forma de onda de 24 kHz. Esta ficha no reentrena el modelo: es una conversión y cuantización del checkpoint original a grafos LiteRT, con el modelo acústico y el vocoder en INT8 y el grafo del vocoder exportado de modo que los valores intermedios permanezcan en el rango FP16, lo que habilita ejecución nativa FP16 en GPU y reduce aproximadamente a la mitad la latencia del vocoder frente a FP32.

La innovación técnica del empaquetado no está en el entrenamiento sino en la integración: los front-ends de normalización de texto y conversión grafema-fonema para los 9 idiomas van embebidos en el propio fichero, eliminando dependencias de Python y de librerías GPL de fonemas, de modo que todo el stack queda bajo Apache-2.0. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO para el modelo base, por lo que esos datos se consideran no disponibles en la información proporcionada.

## Capacidades

- Síntesis de voz multilingüe en 9 idiomas o dialectos: inglés estadounidense y británico, español, francés, italiano, portugués de Brasil, hindi, mandarín y japonés.
- 54 voces empaquetadas, con cambio de voz y de idioma por enunciado mediante `SynthesisOptions` (`voiceId`, `locale`) sin recargar pesos.
- Streaming de síntesis de baja latencia (`synthesizeStream` / `synthesize_stream`): segmenta entradas de varias frases en límites de frase y cláusula y emite buffers `AudioChunk`.
- Streaming de tokens de LLM a TTS en tiempo real (`openStream` / `start_stream`) con `pushText` / `push_text` y `finishInput` / `finish_input`; la locución arranca en cuanto llega el primer límite de frase.
- Alineación temporal a nivel de palabra (`wordTimestamps` / `word_timestamps`) con entradas `word`, `startChar`, `endChar`, `startSec` y `endSec`, útil para resaltado de texto tipo karaoke.
- Control de velocidad de habla (`speakingRate`, rango (0.0, 4.0], por defecto 1.0).
- Cancelación de barge-in sin bloqueos (interrupción de la locución en curso).
- Inferencia totalmente on-device sin red ni Python.

## Casos de uso

- Asistentes de voz en móvil: el bundle se integra en apps Android e iOS con MediaPipe y genera voz sin salir del dispositivo, lo que preserva la privacidad del texto dictado y elimina la latencia de red.
- Lectura en voz alta con resaltado: los timestamps a nivel de palabra permiten sincronizar el texto mostrado con el audio, adecuado para apps de accesibilidad, aprendizaje de idiomas o lectura guiada.
- Voz para LLM local: el streaming de tokens (`pushText`) permite que un modelo de lenguaje on-device empiece a hablar en cuanto produce la primera frase, reduciendo el tiempo hasta el primer audio percibido.
- Audiolibros y podcasts generados: el cambio de voz por enunciado y el control de velocidad permiten alternar narradores y ajustar el ritmo sin recargar el modelo.
- Sistemas de navegación y avisos en vehículo: la síntesis multilingüe con cambio de idioma rápido y la baja huella de memoria (unos 0,35 GB en GPU) encajan en unidades con recursos limitados.
- Atención al cliente en kioscos o terminales: TTS on-device para respuestas habladas en varios idiomas sin depender de conectividad, con cancelación de barge-in para interrumpir la locución.
- Accesibilidad web: ejecución en Web mediante WebGPU o WASM permite ofrecer lectura de contenido sin backend de voz.

## Benchmarks y rendimiento

La model card menciona un benchmark de inteligibilidad de 800 frases en 8 idiomas en el que el bundle iguala o supera al Kokoro original ejecutándose en servidor, pero no publica la tabla de puntuaciones. Tampoco se detallan resultados de métricas estándar como MOS, WER de ASR sobre la salida o latencia por frase. Los únicos datos cuantitativos disponibles son de velocidad y memoria:

| Metrica | Valor declarado |
|---|---|
| Velocidad de síntesis | 6–10× tiempo real en GPU de Galaxy S26 con FP16 |
| Memoria pico (version GPU) | ~0,35 GB (rango 0,35–0,5 GB) |
| Memoria pico (version CPU/GPU) | ~0,7–0,95 GB |
| Benchmark de inteligibilidad | 800 frases, 8 idiomas; iguala o supera a Kokoro en servidor (sin cifras publicadas) |

No se han publicado resultados de benchmarks estándar (MOS, WER) en la información disponible.

## Requisitos de hardware

- VRAM o memoria estimada: unos 0,35–0,5 GB de pico con la versión GPU (`kokoro_int8_gpu_fp16.litertlm`); unos 0,7–0,95 GB con la versión CPU/GPU (`kokoro_int8_fp16.litertlm`).
- GPU recomendadas: cualquier GPU soportada por el delegado GPU de LiteRT (OpenCL, WebGPU o Metal). En móvil, GPUs de Galaxy S26 y equivalentes; en escritorio, GPUs con soporte de los backends citados.
- Cabe en GPU de consumo: sí, el modelo de 82 M en INT8 ocupa 295 MB y el pico de memoria es inferior a 1 GB, por lo que funciona en hardware móvil y en GPUs de consumo con los backends soportados.
- Dispositivos sin GPU utilizable: usar la versión CPU/GPU con XNNPACK; la versión GPU, ejecutada en CPU, produce audio inteligible pero potencialmente más ruidoso.
- Opciones de despliegue: MediaPipe Text-to-Speech Task, LiteRT-LM, apps de ejemplo en `google-ai-edge/litert-samples`; en Android, librerías aceleradoras en `prebuilt/android_arm64/*.so`.
- Latencia y throughput: 6–10× tiempo real en la GPU de referencia; el vocoder en FP16 nativo reduce su latencia aproximadamente a la mitad frente a FP32. No se publican cifras de latencia por frase ni de throughput en otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato on-device | Licencia | Notas |
|---|---|---|---|---|---|
| Kokoro-82M (este bundle LiteRT) | 82 M | 9 | `.litertlm` (MediaPipe/LiteRT-LM) | Apache-2.0 | 54 voces, streaming de tokens, timestamps por palabra |
| hexgrad/Kokoro-82M (original) | 82 M | 9 | PyTorch (safetensors) | Apache-2.0 | Requiere Python y front-ends externos; referencia de calidad |
| Kokoro-82M `.tflite` FP32 (legacy) | 82 M | solo inglés | `.tflite` | Apache-2.0 | Obsoleto, solo CPU, grafos por buckets |

No se dispone en la información proporcionada de datos comparativos con otros modelos TTS on-device (por ejemplo, Piper o VITS) en parámetros, contexto o rendimiento, por lo que esa comparación se considera no disponible.

## Limitaciones y advertencias

- La versión GPU ejecutada sin acelerador GPU disponible cae silenciosamente a CPU y puede generar audio más ruidoso; en ese caso debe usarse la versión CPU/GPU.
- El fichero `.tflite` FP32 de `legacy/` está obsoleto y limitado a inglés y CPU; no debe usarse en integraciones nuevas.
- No se publican cifras de calidad objetivas (MOS, WER) ni detalles de sesgos del modelo base; el riesgo de alucinación en TTS se traduce en pronunciaciones erróneas o prosodia incorrecta en texto ambiguo.
- La cobertura lingüística se limita a los 9 idiomas o dialectos listados; no hay soporte declarado para otras lenguas.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia y procedencia de las voces y de los datos de entrenamiento del modelo base antes de un despliegue en producción.
- El rendimiento declarado (6–10× tiempo real) se midió en un dispositivo concreto (Galaxy S26); en hardware inferior la latencia puede ser mayor y no se ofrecen garantías.
- El bundle depende del runtime LiteRT-LM y de las librerías aceleradoras correspondientes; versiones incompatibles del runtime pueden impedir la carga del fichero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/theoracleguy/Kokoro-82M
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- MediaPipe Text-to-Speech Task: https://ai.google.dev/edge/mediapipe/solutions/audio/text_to_speech
- Apps de ejemplo LiteRT: https://github.com/google-ai-edge/litert-samples
- Carpeta legacy del bundle: https://huggingface.co/litert-community/Kokoro-82M/tree/main/legacy
- Paper StyleTTS 2 (arXiv:2306.07691): https://arxiv.org/abs/2306.07691
- Paper ISTFTNet (arXiv:2203.02395): https://arxiv.org/abs/2203.02395

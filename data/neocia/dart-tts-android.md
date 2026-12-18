# neocia/dart-tts-android

## Resumen

DART TTS embarcado (Android) es una prueba de concepto de síntesis de voz (text-to-speech) en portugués con control de acento (pt-BR / pt-PT) que se ejecuta íntegramente en el teléfono, en CPU y sin conexión a internet. Lo desarrolla el usuario neocia y se publica en Hugging Face como `neocia/dart-tts-android`, con formato de pesos ONNX y librería Piper.

El sistema se compone de tres modelos alumno con arquitectura Piper (VITS, calidad *medium*, unos 16 M de parámetros, no autorregresivos y extremo a extremo sin vocoder separado), destilados de una cascada profesora formada por DART (TTS con latentes separados de hablante y acento) seguida de un conversor de voz zero-shot (OpenVoice V2, kNN-VC o Seed-VC). Cada alumno ocupa 73,5 MB en fp32 y 21,7 MB en int8, y se distribuye junto a dos APK de Android (231 MB fp32 y 71 MB int8) para dispositivos arm64 con Android 8 o superior.

Su relevancia radica en que demuestra que es posible obtener TTS neuronal multiacento de calidad aceptable en un dispositivo móvil de gama media, con RTF de aproximadamente 0,046 en servidor x86 (unas 20 veces más rápido que el tiempo real) y sin dependencia de la nube, un escenario útil para aplicaciones de accesibilidad, asistentes offline o entornos con restricciones de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Piper (VITS), no autorregresiva, extremo a extremo sin vocoder separado |
| Parametros totales | ~16 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | fp32 y cuantizacion dinamica int8 (ONNX Runtime) |
| Idiomas soportados | Portugues (pt-BR y pt-PT) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`model.onnx`, `model.int8.onnx`) con metadatos de sherpa-onnx |

## Arquitectura y entrenamiento

El alumno emplea la arquitectura Piper basada en VITS, de calidad *medium*, con aproximadamente 16 M de parámetros. Es un modelo no autorregresivo que genera audio de extremo a extremo sin vocoder separado y trabaja a 22 050 Hz con fonemas de eSpeak pt-br. Se exporta a ONNX en precisión fp32 y en versión cuantizada dinámicamente a int8 mediante ONNX Runtime.

El entrenamiento se realizó por destilación a nivel de secuencia desde una cascada profesora compuesta por DART (TTS no autorregresivo con latentes separados de hablante y acento, entrenado sobre CETUC + FalAR balanceado) y un conversor de voz zero-shot que toma una grabación real de referencia de cada hablante. Se generaron aproximadamente 8 000 audios sintéticos (2 000 frases de CETUC y FalAR, multiplicadas por 2 voces y 2 acentos), usando frases de test fuera del corpus. El entrenamiento partió de un *warm start* del checkpoint Piper pt_BR *faber medium*, con 750 épocas, batch 32 y tasa de muestreo de 22 050 Hz. Hay tres variantes de alumno que comparten arquitectura y solo difieren en el conversor de voz usado en la cascada profesora: OpenVoice V2, kNN-VC y Seed-VC.

## Capacidades

- Generación de voz en portugués con dos variedades de acento: brasileño (pt-BR) y europeo (pt-PT).
- Cuatro identificadores de hablante (speaker id 0 a 3) que combinan dos voces reales (falante 868 de FalAR y Jean Carlos de CETUC) con los dos acentos.
- Inferencia 100 % local en CPU del dispositivo móvil, sin conexión a internet.
- Control de velocidad de habla mediante el parámetro `speed` en la API de sherpa-onnx.
- Ejecución en Android 8 o superior sobre arquitectura arm64, con APK listos para instalar.
- Integración en Python mediante `sherpa-onnx` (versión menor que 2, que conserva eSpeak embebido) y salida a WAV con `soundfile`.
- Medición de RTF y duración de audio en la propia interfaz de la aplicación.
- No dispone de soporte de tool calling, razonamiento multi-paso, visión ni audio de entrada; es exclusivamente un modelo TTS.

## Casos de uso

- Lectura de pantalla para accesibilidad en Android: el modelo puede convertir texto en voz en tiempo real en el propio dispositivo, sin enviar contenido a servidores externos, lo que resulta adecuado para usuarios con discapacidad visual que manejan información sensible.
- Asistentes de voz offline: aplicaciones de navegación, conducción o zonas sin cobertura pueden sintetizar avisos y respuestas en portugués con latencia baja gracias al RTF inferior a 1 en CPU móvil.
- Aplicaciones educativas de idiomas: al ofrecer las variedades pt-BR y pt-PT con el mismo texto, permite practicar la escucha de ambas normas del portugués, aunque la diferenciación de acento es limitada en esta versión.
- Audiolibros y locuciones de bajo coste: el tamaño de 21,7 MB en int8 y la ausencia de vocoder separado facilitan empaquetar el modelo en aplicaciones ligeras para generar narraciones de documentos o noticias.
- Sistemas de megafonía o kioscos embebidos: al ejecutarse en CPU sin GPU, puede integrarse en dispositivos con recursos limitados para anuncios de turnos, avisos de transporte o información turística en portugués.
- Prototipado de investigación en destilación TTS: el repositorio incluye código de corpus, entrenamiento y evaluación, por lo que sirve como base reproducible para experimentar con destilación de cascadas DART más conversor de voz a modelos Piper.
- Generación de contenido para pruebas de calidad: permite crear audios sintéticos con distintos hablantes y acentos para evaluar sistemas de reconocimiento de voz o de verificación de hablante sin depender de grabaciones reales.

## Benchmarks y rendimiento

El autor publica métricas de similitud de hablante (CS, ECAPA-TDNN, donde 1 equivale a la misma voz) y de RTF. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a un modelo TTS.

| Profesor | CS real x alumno (nativo) | CS real x alumno (trocado) | CS profesor x alumno |
|---|---|---|---|
| DART + OpenVoice V2 | 0,537 | 0,414 | 0,843 |
| DART + kNN-VC | 0,698 | 0,712 | 0,890 |
| DART + Seed-VC | 0,777 | 0,773 | 0,818 |

| Modelo | RTF en servidor x86 (sherpa-onnx 1.13.8, CPU, 4 hilos) |
|---|---|
| fp32 | ~0,046 (aproximadamente 20 veces el tiempo real) |
| int8 | ~0,20 |

El RTF en móvil se muestra en la propia aplicación y no se ha publicado como cifra agregada.

## Requisitos de hardware

- VRAM: no aplica; la inferencia se realiza en CPU. El modelo pesa 73,5 MB en fp32 y 21,7 MB en int8.
- GPU recomendadas: no requiere GPU. Funciona en CPU x86 de servidor y en CPU arm64 de móvil.
- Compatibilidad con GPU de consumo: irrelevante para este modelo; no se distribuye versión CUDA.
- Despliegue: sherpa-onnx (APK Android y API Python), con datos de eSpeak incluidos en `espeak-ng-data.tar.bz2`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: RTF aproximado de 0,046 en fp32 y 0,20 en int8 sobre servidor x86 con 4 hilos; el RTF en dispositivo móvil se consulta en la interfaz de la aplicación.
- Almacenamiento: APK de 231 MB (fp32) y 71 MB (int8); los tres modelos completos ocupan 0,6 GB en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neocia/dart-tts-android (Piper VITS) | ~16 M | no aplica | CS real x alumno entre 0,414 y 0,777; RTF 0,046 (fp32) | no disponible | Hugging Face, APK Android y Python |
| Piper pt_BR faber medium (checkpoint base) | ~16 M (calidad medium) | no aplica | no disponible en la informacion | no disponible | Repositorio Piper |
| Kokoro-82M | 82 M | no aplica | no disponible en la informacion | no disponible | Hugging Face (mencionado como candidato futuro por el autor) |
| DART (profesor) | no disponible | no aplica | CS profesor x alumno entre 0,818 y 0,890 | no disponible | Referenciado en el repositorio del autor |

No se dispone de datos comparativos de benchmarks con otras alternativas TTS en la información proporcionada.

## Limitaciones y advertencias

- Diferenciación de acento limitada: los alumnos mantienen bien el timbre, pero distinguen poco los acentos pt-BR y pt-PT. La entrada siempre se fonetiza con eSpeak pt-br y el identificador de voz por sí solo no cambia la pronunciación.
- La licencia no está indicada en la ficha de Hugging Face ni en la model card, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- Es una prueba de concepto: no hay garantías de estabilidad ni de soporte a largo plazo.
- Dependencia de eSpeak para la fonetización: la API de Python requiere `sherpa-onnx` en versión menor que 2, ya que la 2.x eliminó eSpeak embebido.
- Solo portugués: no hay soporte multilingüe ni de otros idiomas.
- Calidad *medium* de Piper: la naturalidad y expresividad son inferiores a las de modelos TTS de mayor tamaño o basados en difusión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria publicada.
- Los APK están firmados para instalación desde fuentes desconocidas y requieren Android 8 o superior en arm64; si ya hay una versión previa instalada, debe desinstalarse antes.
- Los datos de RTF en móvil no se publican de forma agregada; solo se muestran en pantalla durante el uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neocia/dart-tts-android
- APK fp32: https://huggingface.co/neocia/dart-tts-android/resolve/main/apk/dart-tts-fp32.apk
- APK int8: https://huggingface.co/neocia/dart-tts-android/resolve/main/apk/dart-tts-int8.apk
- Repositorio de código (corpus, entrenamiento, evaluación y app): https://github.com/neocia/dart-base-distill
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx

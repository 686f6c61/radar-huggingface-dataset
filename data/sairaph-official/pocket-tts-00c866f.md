# sairaph-official/pocket-tts-00c866f

## Resumen

PocketTTS 100M es un sistema de síntesis de voz (text-to-speech) de Kyutai, empaquetado en formato `.litertlm` por la comunidad LiteRT para su ejecución on-device mediante MediaPipe y LiteRT en Android, iOS, macOS, web, Python y C++. Esta ficha concreta corresponde a una copia sin modificar del bundle `litert-community/pocket-tts` (commit `00c866f`), rehosteada por el usuario `sairaph-official` para la aplicación TTS Server.

El modelo combina un backbone autorregresivo FlowLM de 6 capas estadoful con un códec neuronal Mimi con decodificador streaming, todo cuantizado a INT8, y produce audio PCM mono a 24 kHz en punto flotante de 32 bits. El paquete incluye además el tokenizador SentencePiece y los embeddings de condicionamiento de voz precalculados, de modo que no requiere fonemizador externo ni dependencias de Python en tiempo de inferencia.

Su relevancia actual radica en la posibilidad de desplegar síntesis de voz multilingüe (siete idiomas: inglés, francés, alemán, español, italiano, portugués y neerlandés) en dispositivos móviles y web con un único fichero mapeado en memoria, con bundles por idioma de entre 120 y 156 MB y un bundle multilingüe de 725 MB. La licencia CC-BY-4.0 permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FlowLM autorregresivo estadoful (6 capas) + red de flow-matching Euler LSD de 2 pasos + códec neuronal Mimi streaming |
| Parametros totales | 100M (aproximado, según model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | en-US, fr-FR, de-DE, es-ES, it-IT, pt-BR, nl-NL |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.litertlm` (LiteRT, mapeado en memoria) |
| Frecuencia de muestreo de salida | 24 kHz mono, PCM float32 en rango [-1.0, 1.0] |
| Voces incluidas | 14 voces en 7 idiomas (8 en inglés, 1 por cada uno del resto más `alba` compartida) |
| Tamano del repositorio | 1.7 GB |
| Runtime | MediaPipe TextToSpeech Task sobre LiteRT |
| Plataformas | Android, iOS, macOS, web, Python, C++ |

## Arquitectura y entrenamiento

El sistema se compone de cuatro subgrafos LiteRT cuantizados a INT8 empaquetados en un único fichero `.litertlm`: un acondicionador de texto, un backbone FlowLM autorregresivo estadoful de 6 capas, una red de flow-matching Euler LSD de 2 pasos para la generación de latentes, y un decodificador de códec neuronal Mimi con estado para streaming. El modelo base es `kyutai/tts-voices` (PocketTTS de Kyutai), y esta publicación es una cuantización del mismo, no un reentrenamiento.

La generación de audio es por streaming: los latentes se producen fotograma a fotograma y el códec Mimi los decodifica de forma incremental, con una planificación adaptativa del primer chunk (1 fotograma en el paso 0, 2 fotogramas en los pasos 1 a 4, y 4 fotogramas en adelante) para reducir la latencia inicial. Los embeddings de condicionamiento de voz van precalculados dentro del bundle, lo que elimina la necesidad de un fonemizador o de Python en el dispositivo. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Síntesis de voz a partir de texto con salida PCM mono a 24 kHz en float32, normalizada en [-1.0, 1.0].
- Streaming de baja latencia mediante `synthesizeStream` / `synthesize_stream`, que emite buffers `AudioChunk` a medida que el códec Mimi decodifica los latentes.
- Multilingüe en siete idiomas (inglés, francés, alemán, español, italiano, portugués y neerlandés) con voces específicas por idioma.
- Selección de voz en tiempo de ejecución mediante `voiceId`; si se omite `locale`, el idioma se infiere de la voz.
- Descubrimiento de voces disponibles en el bundle cargado mediante `listVoices()` / `list_voices()`.
- Carga modular de idiomas complementarios: si se coloca un `pocket_tts_<lang>_int8.litertlm` en el mismo directorio que el bundle inglés, MediaPipe lo descubre y carga bajo demanda.
- Cambio de voz entre idiomas en menos de un milisegundo en el bundle multilingüe.
- Despliegue autocontenido sin dependencias externas de fonemización ni de Python.

## Casos de uso

- Lectura por voz en aplicaciones móviles: el bundle inglés de 156 MB o los bundles por idioma de ~120 MB permiten empaquetar la síntesis dentro de la app Android o iOS sin llamadas a servidor, usando MediaPipe TextToSpeech sobre LiteRT.
- Asistentes de voz on-device: la síntesis por streaming con planificación adaptativa del primer chunk reduce el tiempo hasta el primer audio, adecuado para respuestas conversacionales de baja latencia sin conexión.
- Accesibilidad y lectores de pantalla: la salida PCM float32 a 24 kHz y la disponibilidad de voces en siete idiomas permiten narrar contenido en la lengua del usuario con un único fichero mapeado en memoria.
- Aplicaciones web sin backend de TTS: el soporte de LiteRT para web permite ejecutar la síntesis en el navegador y evitar costes de infraestructura y problemas de privacidad al no enviar texto a servidores.
- Localización de contenido: el bundle multilingüe de 725 MB permite cambiar de voz e idioma en menos de un milisegundo, útil en aplicaciones de aprendizaje de idiomas o demos multilingües.
- Descarga selectiva de idiomas en producción: la carga modular de bundles complementarios permite distribuir solo los idiomas que el usuario descarga, reduciendo el tamaño inicial de la aplicación.
- Prototipado en Python y C++: el mismo `.litertlm` se ejecuta en escritorio para pruebas y validación antes de desplegar en móvil, sin reentrenar ni reconvertir el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: entre ~120 y 156 MB para bundles por idioma y ~725 MB para el bundle multilingüe, dado que los ficheros se mapean en memoria; el consumo real depende del runtime y del estado del códec Mimi.
- GPU recomendadas: no se especifican; el diseño está orientado a aceleración on-device (CPU/GPU/NPU móvil) mediante LiteRT, no a GPUs de centro de datos.
- Cabe en GPU de consumo: sí, por tamaño; cualquier GPU con al menos 1 GB de memoria libre puede alojar el bundle multilingüe, aunque el objetivo principal es la ejecución en dispositivos móviles y web.
- Opciones de despliegue: MediaPipe TextToSpeech Task sobre LiteRT en Android, iOS, macOS, web, Python y C++. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: la model card describe una planificación adaptativa del primer chunk (1 fotograma en el paso 0, 2 en los pasos 1 a 4, 4 en adelante) orientada a baja latencia; no se publican cifras concretas de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| PocketTTS 100M (esta ficha) | ~100M | 7 | `.litertlm` / MediaPipe + LiteRT | CC-BY-4.0 | On-device, streaming, bundles de 120-725 MB |
| Kyutai PocketTTS (original) | ~100M | 7 | Pesos originales de Kyutai | no disponible en la informacion | Modelo base del que deriva esta cuantización |
| litert-community/pocket-tts | ~100M | 7 | `.litertlm` / MediaPipe + LiteRT | CC-BY-4.0 | Publicación original de la que esta es copia byte a byte |

No se dispone de información sobre otros modelos TTS comparables (por ejemplo, de otros autores) en la documentación proporcionada.

## Limitaciones y advertencias

- Esta publicación es una copia sin modificar del bundle `litert-community/pocket-tts` en el commit `00c866f`; solo se añadió una nota en el README. Cualquier corrección o actualización debe buscarse en el repositorio original.
- La licencia CC-BY-4.0 exige atribución a los autores originales (Kyutai y litert-community) en cualquier uso, incluido el comercial.
- No se dispone de información sobre sesgos de voz, acentos o variedades dialectales dentro de cada idioma; las voces incluidas son un conjunto cerrado y limitado (14 en total).
- No se documentan métricas de calidad (MOS, WER), latencia ni throughput, por lo que la evaluación en producción requiere pruebas propias.
- El modelo está orientado a síntesis de voz; no realiza otras tareas (reconocimiento, traducción, etc.).
- El bundle inglés cubre `en-US`; las variantes regionales distintas no están cubiertas explícitamente.
- No se especifican requisitos mínimos de hardware ni versiones mínimas de MediaPipe/LiteRT; conviene validar la compatibilidad con la versión del runtime antes de desplegar.
- Al ser una cuantización INT8, puede haber una degradación de calidad respecto a los pesos originales de Kyutai, no cuantificada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sairaph-official/pocket-tts-00c866f
- Repositorio original: https://huggingface.co/litert-community/pocket-tts/tree/00c866f2397788f514ab6bbcb931be22afc3b58f
- Modelo base: https://huggingface.co/kyutai/tts-voices
- Repositorio de Kyutai PocketTTS: https://github.com/kyutai-labs/pocket-tts
- MediaPipe Text-to-Speech Task: https://ai.google.dev/edge/mediapipe/solutions/audio/text_to_speech
- LiteRT: https://ai.google.dev/edge/litert

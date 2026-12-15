# udgamlabs/Shruti

## Resumen

Shruti es un modelo de reconocimiento automático del habla (ASR) de 55 millones de parámetros desarrollado por Udgam Labs, especializado en hindi, inglés e hinglish (código mezclado hindi-inglés). Está construido sobre Cactus Whistle (Apache-2.0) de Cactus Compute, con todos los pesos reentrenados sobre 2.732 horas de habla india con licencia abierta y un vocabulario ampliado con 714 piezas en devanagari. El objetivo es transcribir voz en dispositivos de forma totalmente offline, sin servidor ni conexión a internet.

El modelo destaca por su tamaño reducido: el archivo principal `shruti.cact` ocupa 29,5 MB con pesos cuantizados a 4 bits y activaciones a 8 bits, pensado para el motor Cactus (macOS, Linux, Windows, Android, iOS y WebAssembly). En un Samsung Galaxy F62 de 2021 transcribe una frase en aproximadamente un segundo usando 80 MB de memoria. La salida mantiene el hindi en devanagari y las palabras inglesas en latín, reproduciendo la forma en que los usuarios escriben hinglish de forma natural.

Su relevancia radica en cubrir un nicho poco atendido: ASR en hinglish y acentos indios ejecutable en móvil y navegador con licencia permisiva (Apache-2.0), algo que los modelos grandes de ASR no ofrecen con este perfil de despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder (8 capas de encoder + 8 de decoder, anchura 512) |
| Parámetros totales | 55M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (audio de 16 kHz de cualquier longitud) |
| Tipos de cuantización | 4 bits pesos / 8 bits activaciones (`shruti.cact`); fp32 completo (`shruti.safetensors`) |
| Idiomas soportados | Hindi (hi), inglés (en), hinglish (código mezclado) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.cact` (29,5 MB), `.safetensors` (222 MB, fp32), ONNX (repo separado Shruti-ONNX) |
| Entrada / salida | Audio 16 kHz de cualquier longitud → texto (hindi en devanagari, inglés en latín minúscula) |
| Motor de ejecución | Cactus (Apache-2.0): macOS, Linux, Windows, Android, iOS, WebAssembly |
| Modelo base | Cactus-Compute/whistle |

## Arquitectura y entrenamiento

Shruti es un transformer encoder-decoder de 55M de parámetros con 8 capas de encoder y 8 de decoder, anchura de 512. Hereda la arquitectura de Cactus Whistle pero reentrena los 55M de pesos desde cero sobre 2.732 horas de habla india con licencia abierta y añade 714 piezas de vocabulario en devanagari para representar el hindi correctamente.

Los datos de entrenamiento provienen de múltiples corpus abiertos: IndicVoices, Vaani-transcription-part, Shrutilipi, NPTEL, Kathbath, Rural_Women_ASR_v2, Common Voice 17.0, LibriSpeech, FLEURS y MUCS-Hinglish. La combinación cubre hindi, inglés indio, acentos regionales y habla código-mezclada. No se detalla en la información disponible el uso de RLHF, DPO ni técnicas de alineación; el modelo está orientado a transcripción supervisada.

La innovación técnica principal es la eficiencia de despliegue: cuantización 4-bit/8-bit con el motor Cactus, ejecución en WebAssembly sin cabeceras especiales de servidor, y soporte de transcripción en streaming palabra a palabra (`--audio-stream`). También permite pasar `keywords` para favorecer términos concretos y `word_timestamps=True`.

## Capacidades

- Reconocimiento automático del habla en hindi, inglés e hinglish con detección automática de idioma.
- Transcripción código-mezclada con salida coherente: hindi en devanagari y palabras inglesas en latín minúscula (p. ej. "मेरा order कब आएगा").
- Transcripción en streaming en tiempo real, palabra a palabra.
- Timestamps por palabra (`word_timestamps=True`).
- Sesgo de vocabulario mediante palabras clave (`keywords`), útil para nombres propios y términos técnicos.
- Ejecución offline en dispositivos: móvil, portátil, navegador (WebAssembly) y librería C para apps nativas.
- Modo de idioma forzado (`language="en"`) para habla íntegramente en inglés.
- No es un modelo multimodal: no genera texto a partir de texto, no tiene tool calling ni capacidades de agente.

## Casos de uso

- Transcripción offline en móvil para notas de voz: la app puede convertir dictados en hindi o hinglish a texto sin conexión gracias a los 29,5 MB del archivo cuantizado y al motor Cactus nativo para Android/iOS.
- Subtitulado en directo en navegador: con el build WebAssembly y el modo `--audio-stream`, se puede transcribir audio de un micrófono o de un vídeo en una página web sin servidor ni cabeceras especiales.
- Atención al cliente en centros de llamadas indios: el modelo maneja hinglish y acentos regionales (Lahaja) de forma razonable, permitiendo transcribir llamadas para análisis de calidad o generación de resúmenes.
- Aplicaciones de accesibilidad para usuarios indios: dictado por voz en campos de formulario o mensajería, con salida en devanagari y palabras inglesas preservadas tal como el usuario las escribiría.
- Búsqueda de contenido en grabaciones largas: el soporte de timestamps por palabra y el procesamiento de audio de cualquier longitud facilitan indexar conferencias o clases (NPTEL) y localizar fragmentos concretos.
- Sistemas de voz para entornos sin conectividad (zonas rurales, dispositivos embebidos): el tamaño reducido y la ejecución offline encajan en hardware modesto con 80 MB de memoria.
- Integración en pipelines de transcripción vía ONNX Runtime o sherpa-onnx: el repo Shruti-ONNX permite usar el modelo con runtimes estándar en servidores o dispositivos con soporte ONNX.

## Benchmarks y rendimiento

Word error rate (%, menor es mejor). Mediciones realizadas por el autor el 2026-10-18/19 sobre los mismos conjuntos de test con el mismo normalizador y scorer. Shruti se ejecutó en el motor on-device (5-beam, idioma fijado); el resto en GPU o Mac con los ajustes de decodificación documentados. "n/c" = no comparable (el modelo solo escribe en alfabeto latino); "–" = no medido.

| Modelo | Tamaño | Monsoon Hindi | FLEURS Hindi | Lahaja (acentos hindi) | MUCS Hinglish | Svarah (inglés indio) | LibriSpeech (inglés) | Palabras inventadas en 100 clips silenciosos |
|---|---|---|---|---|---|---|---|---|
| **Shruti** | **29,5 MB** | 20,46 | 19,92 | 26,28 | **35,21** | 22,47 | 5,95 | 0 |
| Koyal-hi-120M | 481 MB | **11,64** | **9,56** | 18,70 | 57,51 | Solo hindi | Solo hindi | 0 |
| IndicConformer Hindi (fp32) | 482 MB | 15,31 | 11,31 | **13,18** | 64,48 | Solo hindi | Solo hindi | 88 |
| Vosk small Hindi + Indian English | 139 MB | 35,75 | 18,0 | – | – | – | – | – |

Shruti obtiene el mejor WER en MUCS Hinglish (35,21 frente a 57,51 y 64,48) y no inventa palabras en clips silenciosos (0 frente a 88 de IndicConformer), a costa de un WER mayor en hindi puro que modelos 10-16 veces más grandes.

## Requisitos de hardware

- VRAM/memoria para inferencia: aproximadamente 80 MB de memoria en dispositivo con `shruti.cact` (4-bit/8-bit), según la model card en un Samsung Galaxy F62.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU y dispositivos móviles. Los benchmarks se ejecutaron en el motor on-device.
- ¿Cabe en GPU de consumo? Sí, con enorme margen: 29,5 MB en cuantizado y 222 MB en fp32 caben en cualquier GPU consumer (RTX 3060, RTX 4090, etc.), aunque no es su escenario objetivo.
- Opciones de despliegue: motor Cactus (CLI, Python `cactus-compute`, librería C para Android/iOS, WebAssembly), ONNX Runtime y sherpa-onnx mediante el repo Shruti-ONNX.
- Latencia y throughput: aproximadamente una frase por segundo en un Samsung Galaxy F62 (2021) con 2 hilos; no se publican cifras de throughput en servidor.
- Plataformas del motor: macOS (arm64), Linux (x86_64), Windows (x86_64), Android (arm64), iOS y navegador.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Idiomas | Contexto | Licencia | Disponibilidad | Rendimiento destacado |
|---|---|---|---|---|---|---|
| **Shruti** | 55M / 29,5 MB (cact) | Hindi, inglés, hinglish | Audio de cualquier longitud | Apache-2.0 | Hugging Face, ONNX, WebAssembly | Mejor WER en MUCS Hinglish (35,21); 0 alucinaciones en silencio |
| Koyal-hi-120M | 120M / 481 MB | Hindi | No disponible | No disponible en la información | Hugging Face (adalat-ai) | Mejor WER en Monsoon (11,64) y FLEURS Hindi (9,56) |
| IndicConformer Hindi | fp32 / 482 MB | Hindi | No disponible | No disponible en la información | Hugging Face (OpenVoiceOS, ONNX) | Mejor WER en Lahaja (13,18); 88 palabras inventadas en silencio |
| Vosk small Hindi + Indian English | 139 MB | Hindi, inglés indio | No disponible | No disponible en la información | alphacephei.com | WER 35,75 en Monsoon Hindi |

Shruti es el único de la comparativa que cubre hinglish de forma nativa con salida mixta devanagari/latín y ejecución en navegador, a costa de precisión inferior en hindi puro frente a modelos más grandes.

## Limitaciones y advertencias

- Precisión inferior en hindi puro que modelos 10-16 veces más grandes (WER 20,46 en Monsoon frente a 11,64 de Koyal-hi-120M).
- Los demás idiomas del modelo base Whistle (alemán, francés, español, italiano, neerlandés, polaco) no se evaluaron y probablemente rindan peor tras el reentrenamiento.
- El modo `language="en"` está pensado solo para habla íntegramente en inglés; forzarlo en audio mixto puede degradar la transcripción.
- Riesgo de alucinación bajo en silencio (0 palabras inventadas en 100 clips), pero no se han publicado métricas de alucinación en audio ruidoso o con solapamiento de voces.
- Sesgos: el entrenamiento se centra en habla india; acentos no indios o inglés no indio pueden degradar el rendimiento (LibriSpeech WER 5,95 es aceptable pero no óptimo).
- La salida normaliza el inglés a minúsculas y sin puntuación detallada; puede requerir postprocesado para mayúsculas, puntuación o formato.
- El paquete Python `cactus-compute` envía contadores anónimos de uso por defecto; hay que definir `CACTUS_TELEMETRY=0` para desactivarlo. El CLI y WebAssembly no hacen llamadas de red.
- Licencia Apache-2.0: uso comercial permitido con atribución y conservación del aviso de licencia.
- No se documentan límites máximos de duración de audio ni consumo de memoria para audios muy largos en streaming.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/Shruti
- Modelo base Cactus Whistle: https://huggingface.co/Cactus-Compute/whistle
- Motor Cactus: https://huggingface.co/Cactus-Compute/cactus
- Binarios del motor Cactus (release 4.1.0): https://huggingface.co/Cactus-Compute/cactus/tree/main/releases/4.1.0
- Versión ONNX: https://huggingface.co/udgamlabs/Shruti-ONNX
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/udgamlabs/Shruti
- Demo en navegador: https://udgamlabs.com/models/shruti
- Código y ejemplos: https://github.com/udgamlabs/shruti
- Informe técnico: https://udgamlabs.com/research/shruti
- Koyal-hi-120M (comparativa): https://huggingface.co/adalat-ai/koyal-hi-120m-1.0
- IndicConformer Hindi ONNX (comparativa): https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-hi-onnx
- Modelos Vosk (comparativa): https://alphacephei.com/vosk/models

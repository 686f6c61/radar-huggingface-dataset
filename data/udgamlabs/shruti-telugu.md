# udgamlabs/shruti-telugu

## Resumen

Shruti Telugu es un modelo de reconocimiento automático del habla (ASR) desarrollado por Udgam Labs, diseñado específicamente para transcribir audio en telugu y en inglés, incluyendo conversaciones con mezcla de ambos idiomas (code-switching). Con 55,9 millones de parámetros y un archivo de pesos de solo 29,7 MB en cuantización de 4 bits, el modelo está pensado para ejecutarse íntegramente en dispositivo (on-device), sin conexión a internet y sin servidor, tanto en teléfonos Android como en portátiles y navegadores web mediante WebAssembly.

El modelo forma parte de la familia Shruti, que incluye variantes para hindi, marathi, tamil y bengalí. Se construye sobre Cactus Whistle (Apache-2.0) a través de Shruti Hindi: Udgam Labs reentrenó todos los pesos con voz abierta en telugu e inglés y añadió 700 piezas de vocabulario telugu. La arquitectura es de tipo encoder-decoder con 8 capas de encoder y 8 de decoder, anchura 512.

Su relevancia radica en la eficiencia: en un Samsung Galaxy F62 de 2021 transcribe 9,8 veces más rápido que el tiempo real usando 64 MB de memoria. En conversaciones cotidianas de telugu con inglés intercalado, comete menos errores que IndicConformer Telugu (137,7 MB) y que los fine-tunes de Whisper para telugu, hasta 32 veces más grandes. En telugu leído, sin embargo, los modelos mayores son más precisos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder (8 capas encoder + 8 capas decoder, anchura 512) |
| Parametros totales | 55.875.913 (55,9M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio de cualquier longitud (16 kHz); no se especifica límite en tokens |
| Tipos de cuantizacion | 4-bit pesos / 8-bit activaciones (.cact); fp32 incluido (safetensors, no probado) |
| Idiomas soportados | Telugu (te), inglés (en), y telugu mezclado con inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | .cact (motor Cactus), safetensors (fp32) |

## Arquitectura y entrenamiento

Shruti Telugu es un transformer encoder-decoder de 55,9M parámetros con 8 capas en cada bloque y anchura 512, derivado de Cactus Whistle (Apache-2.0) a través de Shruti Hindi. Udgam Labs reentrenó la totalidad de los pesos sobre voz abiertamente licenciada en telugu e inglés y amplió el vocabulario con 700 piezas específicas de telugu. Los conjuntos de datos empleados incluyen ai4bharat/IndicVoices, ai4bharat/Kathbath, ARTPARK-IISc/Vaani-transcription-part y openslr/librispeech_asr.

La innovación principal no reside en la arquitectura sino en el despliegue: el modelo se distribuye en un archivo .cact de 29,7 MB con pesos de 4 bits y activaciones de 8 bits para el motor Cactus (Apache-2.0), que ofrece ejecución nativa y WebAssembly. El modelo produce telugu en escritura telugu e inglés en latín minúscula, reflejando cómo escriben realmente los hablantes bilingües. No se detalla en la información disponible si hubo RLHF, DPO ni el número exacto de tokens de entrenamiento.

## Capacidades

- Transcripción de voz a texto en telugu, en inglés y en conversaciones con code-switching telugu-inglés.
- Salida con telugu en escritura telugu e inglés en latín minúscula, preservando la mezcla idiomática natural.
- Detección automática del idioma de entrada (telugu o inglés).
- Procesamiento de audio de 16 kHz de cualquier duración.
- Ejecución totalmente offline y on-device, sin servidor ni conexión a internet.
- Despliegue en navegador mediante WebAssembly, además de ejecución nativa en Mac y Android.
- No se menciona soporte de tool calling, agentes, visión, audio de entrada distinto de voz ni modo de razonamiento.

## Casos de uso

- Transcripción de reuniones y conversaciones bilingües: el modelo maneja code-switching telugu-inglés de forma nativa, por lo que puede transcribir reuniones de equipos tecnológicos en Hyderabad sin necesidad de posprocesar los términos ingleses.
- Subtitulado en directo en aplicaciones móviles: con 29,7 MB y transcripción 9,8x más rápida que tiempo real en un Galaxy F62, puede generar subtítulos en el propio teléfono sin enviar audio a la nube.
- Asistentes de voz embebidos: al ejecutarse con 64 MB de memoria y sin conexión, es adecuado para integrarse en apps de notas de voz o asistentes personales que funcionen en zonas con conectividad limitada.
- Transcripción en navegador para herramientas web: mediante la build WebAssembly del motor Cactus, se puede ofrecer dictado o transcripción en una página web sin backend, reduciendo costes de infraestructura y preservando la privacidad del audio.
- Digitalización de historiales clínicos o atención al ciudadano: permite dictar notas en telugu con términos médicos o administrativos en inglés en entornos con requisitos de privacidad, ya que el audio no sale del dispositivo.
- Investigación lingüística y creación de corpus: su licencia Apache-2.0 y su naturaleza offline facilitan la recogida y transcripción de corpus de habla telugu-inglés en campo, sin depender de APIs externas.
- Accesibilidad para personas con discapacidad auditiva: la transcripción local y de baja latencia permite mostrar texto en tiempo real en dispositivos de bajo coste.

## Benchmarks y rendimiento

Tasa de error de palabra (WER, %, menor es mejor), 200 clips por conjunto, mismos clips y evaluador para todos los modelos; Shruti Telugu medido en su motor on-device sobre un Mac, el 2 de noviembre de 2026.

| Modelo | Tamano archivo | FLEURS (leido) | Kathbath test-unknown (leido) | DiarBench, ingles en ingles (conversacion, held out) | DiarBench, referencia nativa |
|---|---|---|---|---|---|
| Shruti Telugu | 29,7 MB | 38,0 | 32,9 | 45,4 | 58,0 |
| Whisper tiny | 43,5 MB | 687,8 | 583,3 | 659,1 | 665,9 |
| Vosk Telugu (small, 0.42) | 60,5 MB | 77,1 | 80,1 | 93,8 | 92,0 |
| Whisper base | 81,8 MB | 220,1 | 363,3 | 371,3 | 375,5 |
| Dolphin base (int8) | 103,7 MB | 73,4 | 66,2 | 86,9 | 90,3 |
| IndicConformer Telugu (int8) | 137,7 MB | 24,5 | 23,0 | 52,9 | 37,3 |
| Whisper-tiny Telugu (vasista22) | 151,1 MB | 34,2 | 34,4 | 59,2 | 47,5 |
| Dolphin small (int8) | 249,7 MB | 60,9 | 52,6 | 98,0 | 98,7 |
| Whisper small | 264,5 MB | 169,7 | 154,1 | 201,1 | 205,1 |

En conversaciones con mezcla de inglés (DiarBench, inglés en inglés), Shruti Telugu obtiene 45,4 de WER, mejor que IndicConformer Telugu (52,9) y que Whisper-tiny Telugu (59,2), pese a ser entre 5 y 32 veces más pequeño. En telugu leído (FLEURS y Kathbath), IndicConformer Telugu y Whisper-tiny Telugu son más precisos.

## Requisitos de hardware

- VRAM/memoria: 64 MB de memoria en inferencia según la model card (motor Cactus, 4-bit).
- GPU recomendadas: no requiere GPU; está diseñado para CPU. Se ha medido en un Mac y en un Samsung Galaxy F62 (Android).
- Cabe en cualquier GPU de consumo e incluso en teléfonos de gama media; no se especifican modelos concretos de GPU.
- Opciones de despliegue: motor Cactus (nativo y WebAssembly), paquete Python `cactus-compute`, binario `cactus` para distintas plataformas, y build wasm para navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 9,8x más rápido que tiempo real en un Samsung Galaxy F62 (2021) con 64 MB de memoria. No se detallan latencias absolutas ni throughput en otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | WER DiarBench (ingles en ingles) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shruti Telugu | 55,9M | Audio 16 kHz de cualquier duración | 45,4 | Apache-2.0 | Hugging Face, on-device |
| IndicConformer Telugu | No disponible (137,7 MB int8) | No disponible | 52,9 | No disponible en la informacion | Hugging Face (ONNX) |
| Whisper-tiny Telugu (vasista22) | No disponible (151,1 MB) | No disponible | 59,2 | No disponible en la informacion | Hugging Face |
| Vosk Telugu (small 0.42) | No disponible (60,5 MB) | No disponible | 93,8 | No disponible en la informacion | alphacephei.com |

Shruti Telugu es el más pequeño de los cuatro y el mejor en conversación con code-switching, aunque en telugu leído IndicConformer y Whisper-tiny Telugu lo superan. No se dispone de datos de parámetros ni licencia de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- En telugu leído (FLEURS, Kathbath) es menos preciso que IndicConformer Telugu y Whisper-tiny Telugu; su ventaja se concentra en conversación con code-switching.
- Puede escribir palabras inglesas en escritura telugu en lugar de latín (la model card documenta el caso de "show" escrito en telugu).
- Puede introducir diferencias de espaciado en la salida (por ejemplo, unir palabras que deberían ir separadas).
- Solo cubre telugu e inglés; para hindi, marathi, tamil o bengalí hay que usar las otras variantes de la familia Shruti.
- El archivo fp32 en safetensors se incluye pero no ha sido probado por el autor.
- El paquete Python `cactus-compute` envía recuentos de uso anónimos por defecto; hay que definir `CACTUS_TELEMETRY=0` para desactivarlo.
- No se documentan sesgos específicos ni tasas de alucinación en la información disponible.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (IndicVoices, Kathbath, Vaani, LibriSpeech) para usos concretos.
- No se especifican límites de duración de audio ni comportamiento con ruido de fondo o acentos distintos de los evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/shruti-telugu
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/udgamlabs/Shruti
- Prueba en navegador: https://udgamlabs.com/models/shruti#telugu
- Código y ejemplos (telugu): https://github.com/udgamlabs/shruti/blob/main/docs/telugu.md
- Modelo base Shruti Hindi: https://huggingface.co/udgamlabs/Shruti
- Shruti Marathi: https://huggingface.co/udgamlabs/shruti-marathi
- Shruti Tamil: https://huggingface.co/udgamlabs/shruti-tamil
- Shruti Bengali: https://huggingface.co/udgamlabs/shruti-bengali
- Cactus Whistle: https://huggingface.co/Cactus-Compute/whistle
- Motor Cactus: https://huggingface.co/Cactus-Compute/cactus
- Binarios Cactus 4.1.0: https://huggingface.co/Cactus-Compute/cactus/tree/main/releases/4.1.0
- Whisper tiny: https://huggingface.co/openai/whisper-tiny
- Whisper base: https://huggingface.co/openai/whisper-base
- Whisper small: https://huggingface.co/openai/whisper-small
- Whisper-tiny Telugu (vasista22): https://huggingface.co/vasista22/whisper-telugu-tiny
- Dolphin base: https://huggingface.co/DataoceanAI/dolphin-base
- Dolphin small: https://huggingface.co/DataoceanAI/dolphin-small
- IndicConformer Telugu (ONNX): https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-te-onnx
- Vosk Telugu: https://alphacephei.com/vosk/models

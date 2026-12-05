# udgamlabs/shruti-manipuri

## Resumen

Shruti Manipuri es un modelo de reconocimiento automatico del habla (ASR) desarrollado por Udgam Labs, un laboratorio centrado en modelos de voz pequenos y ejecutables en dispositivo. Forma parte de la familia Shruti, que ofrece un modelo compacto por idioma, y en este caso cubre el manipuri (escrito en Meetei Mayek) y el ingles, incluyendo habla mezclada manipuri-ingles. Con aproximadamente 56 millones de parametros, 8 capas de encoder y 8 de decoder con anchura 512, el modelo esta pensado para transcripcion offline en telefonos, portatiles y navegadores.

El modelo se construye sobre Cactus Whistle (Apache-2.0) a traves de Shruti Hindi: se reentrenaron todos los pesos con audio de manipuri e ingles y se anadieron 700 piezas de vocabulario manipuri. El resultado se distribuye como un archivo de 29,7 MB con pesos en 4 bits y activaciones en 8 bits para el motor Cactus, e incluye tambien un archivo safetensors en fp32 que el autor no ha probado. En una Samsung Galaxy F62 de 2021 transcribe unas 11 veces mas rapido que tiempo real usando 64 MB de memoria.

Su relevancia actual reside en la combinacion de tamano minimo, ejecucion nativa y en WebAssembly sin conexion, y soporte de code-switching. No obstante, el propio autor califica los resultados como preliminares: las comparaciones con IndicConformer Manipuri se basan en solo 44 turnos de conversacion y ninguna persona hablante nativa ha revisado las transcripciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder (8 capas de encoder + 8 de decoder, anchura 512), motor Cactus Whistle |
| Parametros totales | Aproximadamente 56M (55.875.913) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (audio de entrada de cualquier longitud segun el autor) |
| Tipos de cuantizacion | 4 bits (pesos) con activaciones de 8 bits en el motor Cactus; safetensors fp32 incluido |
| Idiomas soportados | Manipuri (Meetei Mayek), ingles y mezcla manipuri-ingles |
| Licencia | Apache-2.0 (sujeta a los terminos de los datos de entrenamiento) |
| Formato de pesos | `.cact` (motor Cactus, 29,7 MB) y `.safetensors` (fp32) |
| Entrada / salida | Audio a 16 kHz de cualquier duracion → texto |
| Runtime | Motor Cactus (nativo y WebAssembly) |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder compacto de 8+8 capas y anchura 512, derivado de Cactus Whistle via Shruti Hindi. Udgam Labs reentreno la totalidad de los pesos sobre voz en manipuri e ingles y amplio el vocabulario con 700 piezas especificas de manipuri. La salida se genera en escritura Meetei Mayek para el manipuri, mientras que las palabras inglesas se mantienen en alfabeto latino en minusculas cuando el modelo las conserva en ingles.

Los datos de entrenamiento proceden de ai4bharat/IndicVoices, ARTPARK-IISc/Vaani-transcription-part y openslr/librispeech_asr. La model card no detalla el numero de horas ni la composicion exacta del dataset, ni menciona fases de RLHF o DPO (no aplicables habitualmente en ASR). La innovacion principal es la eficiencia: cuantizacion 4/8 bits, motor Cactus nativo y WebAssembly, y un unico archivo de 29,7 MB que permite inferencia completamente offline en dispositivo.

## Capacidades

- Transcripcion de voz a texto en manipuri con salida en escritura Meetei Mayek.
- Reconocimiento de ingles y de habla mezclada manipuri-ingles (code-switching), manteniendo aproximadamente el 60,9% de las 243 palabras inglesas de DiarBench en alfabeto latino.
- Deteccion automatica del idioma de la entrada (manipuri o ingles) sin configuracion manual.
- Procesamiento de audio de cualquier duracion a 16 kHz.
- Inferencia offline en dispositivo: nativa en Mac y Android, y en navegador mediante WebAssembly.
- Ejecucion con huella de memoria muy baja (64 MB medidos en un Galaxy F62).
- No dispone de tool calling, function calling, razonamiento multi-paso, vision ni audio generativo; es exclusivamente un modelo ASR.

## Casos de uso

- Transcripcion offline en moviles Android: integracion mediante el motor Cactus para dictado o notas de voz en manipuri sin conexion, gracias a sus 64 MB de memoria y su velocidad de 11x tiempo real en hardware de 2021.
- Aplicaciones web de accesibilidad: el build WebAssembly permite transcribir audio directamente en el navegador, sin enviar datos a un servidor, util para entornos con privacidad estricta.
- Subtitulado de reuniones bilingues manipuri-ingles: el soporte de code-switching permite generar subtitulos que preservan las palabras inglesas en alfabeto latino dentro de una conversacion en manipuri.
- Digitalizacion de archivos orales: transcripcion por lotes de grabaciones historicas o comunitarias en manipuri para su indexacion y busqueda textual.
- Asistentes de voz embebidos: al caber en un unico archivo de 29,7 MB y ejecutarse sin red, puede integrarse en dispositivos con recursos limitados (Raspberry Pi, telefonos de gama baja) para comandos y consultas por voz.
- Herramientas de aprendizaje de idiomas: practica de dictado en manipuri con transcripcion en Meetei Mayek y deteccion del ingles intercalado, util en contextos educativos bilingues.
- Investigacion en ASR de bajos recursos: punto de partida reproducible (Apache-2.0) para experimentos de code-switching y evaluacion en lenguas indias de bajos recursos.

## Benchmarks y rendimiento

Tasa de error de palabras (WER, %, menor es mejor). Mismas grabaciones y mismo evaluador para todos los modelos; Shruti Manipuri medido en su motor en dispositivo sobre un Mac el 3 de noviembre de 2026.

| Modelo | Tamano de archivo | IndicVoices valid | DiarBench, ingles en ingles | DiarBench, nativo |
|---|---|---|---|---|
| Shruti Manipuri | 29,7 MB | 36,0 | 48,2 | 66,0 |
| IndicConformer Manipuri (int8) | 137,7 MB | 31,2 | 65,4 | 53,5 |

Intervalos de confianza pareados al 95% (Shruti Manipuri menos el otro modelo, en puntos de WER; negativo indica menos errores para Shruti):

| Comparacion | Intervalo |
|---|---|
| IndicConformer, IndicVoices valid (por clip) | +2,07 a +7,70 |
| IndicConformer, DiarBench nativo (por clip) | +7,02 a +18,67 |
| IndicConformer, DiarBench nativo (por conversacion) | +6,39 a +20,31 |
| IndicConformer, DiarBench ingles en ingles (por clip) | -26,78 a -7,98 |
| IndicConformer, DiarBench ingles en ingles (por conversacion) | -31,04 a -8,05 |

El autor advierte que IndicVoices valid comparte fuente con los datos de entrenamiento y favorece al modelo, y que DiarBench se limita a 44 turnos de 20 conversaciones (815 palabras de referencia, 243 en ingles, en 39 turnos), por lo que los intervalos son amplios y los resultados deben considerarse preliminares.

## Requisitos de hardware

- VRAM/memoria estimada: 64 MB medidos en un Samsung Galaxy F62 durante la inferencia con el archivo `.cact` de 29,7 MB.
- GPU recomendadas: no requiere GPU; el autor lo midio en CPU de Mac, Android y Chrome. No se han publicado requisitos para GPU dedicadas.
- Cabe en cualquier GPU de consumo (RTX 4090, etc.) y en hardware mucho mas limitado, incluidos telefonos y navegadores.
- Opciones de despliegue: motor Cactus (`cactus-compute` en Python, binario `cactus` de linea de comandos y build WebAssembly); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 11x tiempo real en un Galaxy F62 de 2021; no se publican cifras de throughput en otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER (IndicVoices valid) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shruti Manipuri | ~56M | Audio de cualquier duracion | 36,0 | Apache-2.0 | Hugging Face, motor Cactus |
| IndicConformer Manipuri (int8) | No disponible | No disponible | 31,2 | No disponible en la informacion | Hugging Face (ONNX int8) |

No se dispone de informacion sobre otros modelos ASR comparables de manipuri en la documentacion proporcionada. La comparativa se limita a IndicConformer Manipuri, unico modelo con el que el autor publica resultados.

## Limitaciones y advertencias

- Resultados preliminares: la comparacion se basa en 44 turnos de 20 conversaciones, con intervalos de confianza amplios; el autor lo describe como una indicacion, no como una conclusion firme.
- IndicConformer Manipuri supera a Shruti en la referencia nativa (53,5 vs 66,0 en DiarBench) y en IndicVoices valid (31,2 vs 36,0).
- Ninguna persona hablante nativa de manipuri ha revisado las transcripciones; el unico ejemplo publicado proviene de una voz sintetica.
- Solo escribe Meetei Mayek, no escritura bengali, lo que puede no encajar con expectativas de usuarios acostumbrados a esa grafia.
- El reconocimiento de palabras inglesas es parcial: el 60,9% de las 243 palabras inglesas de DiarBench se mantienen en alfabeto latino; el resto se transcriben en Meetei Mayek.
- Riesgo de alucinacion y errores en audio ruidoso o con acentos no representados en el entrenamiento: no se documentan evaluaciones especificas.
- La licencia del modelo es Apache-2.0, pero los terminos de los datos de entrenamiento (IndicVoices, Vaani, LibriSpeech) pueden imponer condiciones adicionales para uso comercial; conviene revisarlos.
- El archivo safetensors fp32 incluido no ha sido probado por el autor.
- El paquete `cactus-compute` envia conteos de uso anonimos por defecto; debe configurarse `CACTUS_TELEMETRY=0` para desactivarlo.
- No soporta otras lenguas: cada idioma tiene su propio modelo Shruti.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/shruti-manipuri
- Coleccion de la familia Shruti: https://huggingface.co/collections/udgamlabs/shruti-6ad5f80d9d300685a6249c9b
- Modelo base Cactus Whistle: https://huggingface.co/Cactus-Compute/whistle
- Motor Cactus: https://huggingface.co/Cactus-Compute/cactus
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/udgamlabs/Shruti
- Pagina del modelo en Udgam Labs: https://udgamlabs.com/models/shruti/manipuri
- Codigo y ejemplos: https://github.com/udgamlabs/shruti/blob/main/docs/manipuri.md
- IndicConformer Manipuri (ONNX int8): https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-mni-onnx
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Dataset Vaani transcription: https://huggingface.co/datasets/ARTPARK-IISc/Vaani-transcription-part
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr

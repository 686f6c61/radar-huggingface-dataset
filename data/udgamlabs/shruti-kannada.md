# udgamlabs/shruti-kannada

## Resumen

Shruti Kannada es un modelo de reconocimiento automatico del habla (ASR) desarrollado por Udgam Labs, disenado para transcribir voz en kannada y en ingles, incluyendo conversaciones con cambio de codigo (code-switching) entre ambos idiomas. El modelo forma parte de la familia Shruti, que cubre tambien hindi, marathi, tamil, bengali, telugu, gujarati y odia, y deriva de Cactus Whistle (Apache-2.0) a traves de Shruti Hindi, con todos los pesos reentrenados sobre voz en kannada e ingles con licencias abiertas y un vocabulario ampliado con 700 piezas especificas del kannada.

Su principal singularidad es el despliegue en dispositivo: el modelo completo ocupa 29.7 MB en cuantizacion de 4 bits (pesos) y 8 bits (activaciones) y se ejecuta mediante el motor Cactus, tanto de forma nativa como compilado a WebAssembly, sin servidor ni conexion a internet. En un Samsung Galaxy F62 de 2021 transcribe 11.2 veces mas rapido que el tiempo real consumiendo 64 MB de memoria, lo que lo situa en la categoria de modelos ASR ultraligeros para movil y navegador.

Con aproximadamente 56 millones de parametros, el modelo prioriza la eficiencia y la privacidad sobre la precision absoluta: en habla leida obtiene tasas de error de palabra (WER) del 33.1% en FLEURS y 29.4% en Kathbath, mientras que en conversaciones reales con mezcla de ingles alcanza un 56.6% (referencia en caracteres latinos) o un 69.5% (referencia nativa). Aun asi, supera en ese escenario conversacional a modelos hasta 33 veces mas grandes, como los fine-tunes de Whisper para kannada de vasista22.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder de 8 capas cada uno, ancho 512 (familia Cactus Whistle) |
| Parametros totales | 55.875.913 (aproximadamente 56M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (audio de 16 kHz de cualquier longitud como entrada) |
| Tipos de cuantizacion | 4 bits en pesos y 8 bits en activaciones (formato .cact); se incluye version fp32 sin probar |
| Idiomas soportados | Kannada (kn), ingles (en) y kannada mezclado con ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | .cact (motor Cactus) y safetensors (fp32) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer encoder-decoder compacta: 8 capas en el encoder y 8 en el decoder, con una dimension de modelo de 512 y aproximadamente 56M de parametros totales. Parte de los pesos de Shruti Hindi, que a su vez deriva de Cactus Whistle (Cactus Compute), y Udgam Labs reentreno la totalidad de los pesos sobre datos de voz en kannada e ingles con licencias abiertas, anadiendo 700 piezas de vocabulario especificas del kannada para cubrir el alfabeto y los patrones morfologicos de ese idioma.

Los datos de entrenamiento provienen de los conjuntos ai4bharat/IndicVoices, ai4bharat/Kathbath, SPRINGLab/SPRING_INX_Kannada_R1, ARTPARK-IISc/Vaani-transcription-part y openslr/librispeech_asr. La model card no detalla el numero exacto de horas ni la composicion porcentual del dataset, ni menciona si se aplicaron etapas de RLHF o DPO. La innovacion tecnica principal no esta en el entrenamiento sino en el despliegue: el motor Cactus permite ejecutar el modelo cuantizado a 4/8 bits de forma nativa y en WebAssembly, con transcripcion en streaming y deteccion automatica de idioma entre kannada e ingles.

## Capacidades

- Transcripcion de voz en kannada, con salida en escritura kannada.
- Transcripcion de palabras en ingles dentro de una frase en kannada, manteniendolas en caracteres latinos en minuscula (code-switching).
- Deteccion automatica del idioma de la entrada (kannada o ingles) sin configuracion manual.
- Procesamiento de audio de 16 kHz de cualquier duracion.
- Ejecucion completamente offline en dispositivo, sin servidor ni conexion a internet.
- Despliegue nativo en escritorio y movil, y en navegador mediante WebAssembly.
- Salida de texto plano sin puntuacion ni formato enriquecido documentado.
- No se documentan capacidades de traduccion, diarizacion de hablantes, tool calling ni razonamiento multi-paso; es un modelo exclusivamente ASR.

## Casos de uso

- Dictado por voz en aplicaciones moviles para kannada: el modelo ocupa 29.7 MB y consume 64 MB de memoria, por lo que puede integrarse en apps Android o iOS para transcribir notas de voz sin enviar audio a la nube, preservando la privacidad del usuario.
- Subtitulado en directo de reuniones o clases en kannada: al transcribir 11.2 veces mas rapido que el tiempo real en un movil de 2021, puede generar subtitulos en tiempo real en un dispositivo de gama media sin infraestructura de servidor.
- Transcripcion en navegador para herramientas web: la compilacion WebAssembly permite ofrecer dictado o transcripcion dentro de una pagina web sin backend, util para formularios, buscadores por voz o accesibilidad.
- Procesamiento de conversaciones con code-switching kannada-ingles: en entornos urbanos como Bengaluru, donde se mezclan ambos idiomas, el modelo mantiene las palabras inglesas en caracteres latinos, lo que facilita su lectura y su posterior procesamiento por otros sistemas.
- Digitalizacion de audio en entornos con conectividad limitada: clinicas rurales, escuelas o administraciones publicas pueden transcribir entrevistas o registros en kannada en un portatil sin conexion.
- Preprocesamiento para pipelines de NLP en kannada: la salida de texto puede alimentar sistemas de analisis de sentimiento, busqueda o resumen en kannada, actuando como primera etapa de un pipeline local.
- Asistentes de voz embebidos: integrado en dispositivos de bajo consumo, puede convertir comandos de voz en kannada en texto para su posterior interpretacion por un modulo de comandos.

## Benchmarks y rendimiento

Tasa de error de palabra (WER, en %, menor es mejor), 200 clips por conjunto, mismos clips y mismo evaluador para todos los modelos. Medido el 2 de noviembre de 2026. El tamano es el del archivo publicado por cada autor (whisper.cpp q8_0 para Whisper).

| Modelo | Tamano | FLEURS (leido) | Kathbath test-unknown (leido) | DiarBench, ingles en ingles (conversacion, held out) | DiarBench, referencia nativa |
|---|---|---|---|---|---|
| Shruti Kannada | 29.7 MB | 33.1 | 29.4 | 56.6 | 69.5 |
| Whisper tiny | 43.5 MB | 305.5 | 371.7 | 574.5 | 584.5 |
| Whisper base | 81.8 MB | 179.5 | 178.5 | 248.8 | 252.4 |
| IndicConformer Kannada (int8) | 137.7 MB | 20.4 | 19.8 | 67.1 | 56.7 |
| Whisper-tiny Kannada (vasista22) | 151.1 MB | 29.7 | no disponible | 88.7 a 91.4 | no disponible |

En habla leida, IndicConformer Kannada supera a Shruti Kannada (20.4 frente a 33.1 en FLEURS; 19.8 frente a 29.4 en Kathbath). En conversacion con mezcla de ingles, Shruti Kannada obtiene mejor WER que IndicConformer Kannada (56.6 frente a 67.1) y que los fine-tunes de Whisper para kannada de vasista22 (88.7 a 91.4), pese a ser hasta 33 veces mas pequeno.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 64 MB de memoria en el motor Cactus con cuantizacion 4/8 bits, segun la medicion del autor en un Samsung Galaxy F62.
- GPU recomendadas: no requiere GPU; esta disenado para CPU en movil, escritorio y navegador. No se documentan requisitos para GPU dedicadas.
- Compatibilidad con GPU de consumo: irrelevante para el caso de uso previsto; el modelo cabe holgadamente en cualquier dispositivo, incluidos telefonos de gama media de 2021.
- Opciones de despliegue: motor Cactus (paquete `cactus-compute` de Python, binario `cactus` para linea de comandos y compilacion WebAssembly para navegador). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 11.2 veces mas rapido que el tiempo real en un Samsung Galaxy F62 de 2021; no se publican cifras de latencia por clip ni throughput en otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Contexto | WER FLEURS (leido) | WER DiarBench (conversacion) | Licencia | Despliegue |
|---|---|---|---|---|---|---|---|
| Shruti Kannada | ~56M | 29.7 MB | audio de cualquier longitud | 33.1 | 56.6 | Apache-2.0 | Cactus nativo y WASM, offline |
| IndicConformer Kannada | no disponible (varias veces mayor) | 137.7 MB (int8) | no disponible | 20.4 | 67.1 | no disponible en la informacion | ONNX |
| Whisper base | ~74M | 81.8 MB | 30 s por ventana | 179.5 | 248.8 | MIT (Whisper original) | whisper.cpp, servidor |
| Whisper-tiny Kannada (vasista22) | ~39M | 151.1 MB | 30 s por ventana | 29.7 | 88.7 a 91.4 | no disponible en la informacion | whisper.cpp, servidor |

Shruti Kannada es el mas pequeno de la comparativa y el unico disenado explicitamente para ejecucion offline en dispositivo y navegador. IndicConformer Kannada es mas preciso en habla leida pero peor en conversacion con code-switching y requiere un runtime ONNX mas pesado.

## Limitaciones y advertencias

- Precision limitada en conversacion: mas de la mitad de las palabras pueden ser erroneas en conversaciones reales con mezcla de ingles (WER del 56.6% con referencia en caracteres latinos y 69.5% con referencia nativa), segun el propio autor.
- En habla leida, modelos mucho mas grandes como IndicConformer Kannada son mas precisos (WER de 20.4 frente a 33.1 en FLEURS).
- No se documentan sesgos especificos, pero al entrenarse sobre corpus abiertos de voz en kannada e ingles puede heredar sesgos de acento, genero, edad y registro de esos conjuntos.
- Riesgo de alucinacion y errores de sustitucion en palabras, especialmente en palabras inglesas dentro de frases en kannada (el ejemplo de la model card muestra "parcel" transcrito como "ಭಾರಿಸಲ್ಲ" en el motor nativo del telefono).
- Cobertura limitada a kannada e ingles; no soporta otros idiomas indios, para los que existen otros miembros de la familia Shruti.
- La version fp32 en safetensors se incluye pero el autor indica que no la ha probado.
- El paquete `cactus-compute` envia conteos de uso anonimos por defecto; debe desactivarse con `CACTUS_TELEMETRY=0` si se requiere privacidad total.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento (IndicVoices, Kathbath, Vaani, LibriSpeech) para usos concretos.
- El modelo base Cactus Whistle y Shruti Hindi son Apache-2.0, lo que facilita la redistribucion, pero no se documentan garantias de soporte ni mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/shruti-kannada
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/udgamlabs/Shruti
- Demo en navegador (Udgam Labs): https://udgamlabs.com/models/shruti/kannada
- Codigo y ejemplos (GitHub): https://github.com/udgamlabs/shruti/blob/main/docs/kannada.md
- Shruti Hindi (modelo base): https://huggingface.co/udgamlabs/Shruti
- Shruti Marathi: https://huggingface.co/udgamlabs/shruti-marathi
- Shruti Tamil: https://huggingface.co/udgamlabs/shruti-tamil
- Shruti Bengali: https://huggingface.co/udgamlabs/shruti-bengali
- Shruti Telugu: https://huggingface.co/udgamlabs/shruti-telugu
- Shruti Gujarati: https://huggingface.co/udgamlabs/shruti-gujarati
- Shruti Odia: https://huggingface.co/udgamlabs/shruti-odia
- Cactus Whistle (modelo base original): https://huggingface.co/Cactus-Compute/whistle
- Motor Cactus (releases): https://huggingface.co/Cactus-Compute/cactus/tree/main/releases/4.1.0
- Whisper tiny: https://huggingface.co/openai/whisper-tiny
- Whisper base: https://huggingface.co/openai/whisper-base
- IndicConformer Kannada (ONNX): https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-kn-onnx
- Whisper-tiny Kannada (vasista22): https://huggingface.co/vasista22/whisper-kannada-tiny

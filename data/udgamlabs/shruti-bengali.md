# udgamlabs/shruti-bengali

## Resumen

Shruti Bengali es un modelo de reconocimiento automático del habla (ASR) desarrollado por Udgam Labs, diseñado para transcribir audio en bengalí, inglés y, de forma destacable, conversaciones que mezclan ambos idiomas (code-switching). Con 55,9 millones de parámetros y un archivo de solo 29,7 MB en cuantización de 4 bits, el modelo está pensado para ejecutarse íntegramente en dispositivo (on-device) y sin conexión, sobre el motor Cactus (Apache-2.0), con soporte para macOS, Linux, Windows, Android, iOS y WebAssembly.

El modelo parte de Shruti Hindi (construido a su vez sobre Cactus Whistle de Cactus Compute) y ha sido reentrenado en su totalidad con voz bengalí e inglesa de licencia abierta, añadiendo 700 piezas de vocabulario bengalí. Su propuesta diferencial es el rendimiento en habla conversacional con préstamos del inglés: en su conjunto de evaluación DiarBench obtiene una tasa de error por palabra (WER) del 36,0 % frente al 42,8 % de Vosk Bengali (90 MB) y el 39,3 % de IndicConformer Bengali (137,7 MB), modelos tres y cinco veces más grandes. En habla leída, en cambio, ambos competidores son más precisos.

Es relevante ahora porque demuestra que un modelo de menos de 60 M de parámetros puede superar a alternativas de mayor tamaño en el escenario realista de conversaciones bilingües, con un consumo de 64 MB de memoria y una velocidad de transcripción 12,6 veces superior al tiempo real en un Samsung Galaxy F62 de 2021. Forma parte de la familia Shruti, junto a las variantes de hindi, maratí y tamil.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder (8 capas de encoder + 8 de decoder, anchura 512), basada en Cactus Whistle |
| Parámetros totales | 55,9 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio de cualquier longitud (entrada); sin límite de contexto declarado en tokens |
| Tipos de cuantización | 4 bits pesos / 8 bits activaciones (`.cact`); fp32 incluido en el repo (no probado) |
| Idiomas soportados | Bengalí (`bn`), inglés (`en`) y bengalí mezclado con inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | `.cact` (motor Cactus, 29,7 MB) y `.safetensors` (fp32, no probado) |

## Arquitectura y entrenamiento

Shruti Bengali es un transformer encoder-decoder de 55,9 M de parámetros con 8 capas en cada bloque y anchura 512. Hereda la arquitectura de Cactus Whistle (Apache-2.0) a través de Shruti Hindi: los pesos se reinicializaron y reentrenaron por completo sobre voz bengalí e inglesa de licencia abierta, y se amplió el vocabulario con 700 piezas específicas del bengalí. El modelo produce bengalí en escritura bengalí y conserva las palabras inglesas en caracteres latinos, reflejando cómo escriben realmente los hablantes bilingües.

Los datos de entrenamiento provienen de seis conjuntos: ai4bharat/IndicVoices, ai4bharat/Kathbath, SPRINGLab/SPRING_INX_Bengali_R1 y R2, ARTPARK-IISc/Vaani-transcription-part y openslr/librispeech_asr. La model card no detalla el número total de horas ni si se aplicaron etapas de RLHF o DPO. La innovación principal es la eficiencia de despliegue: cuantización de 4 bits en pesos y 8 bits en activaciones, con un motor (Cactus, versión 4.1.0) que permite ejecución nativa y en WebAssembly sin servidor ni conexión.

## Capacidades

- Reconocimiento automático del habla en bengalí con salida en escritura bengalí.
- Reconocimiento de inglés con salida en caracteres latinos en minúscula.
- Manejo de code-switching bengalí-inglés dentro de una misma frase, con detección automática del idioma de entrada.
- Entrada de audio de 16 kHz de cualquier duración.
- Ejecución totalmente offline y on-device, sin servidor ni conexión a internet.
- Despliegue multiplataforma mediante el motor Cactus: macOS, Linux, Windows, Android, iOS y WebAssembly (navegador).
- Interfaz de línea de comandos (`cactus --model ... --audio ...`) y API de Python (`cactus.Whistle`).
- No dispone de tool calling, capacidades de agente, visión, audio generativo ni modo de razonamiento extendido; es un modelo exclusivamente ASR.

## Casos de uso

- Transcripción de reuniones y conversaciones bilingües: el modelo mantiene las palabras inglesas en caracteres latinos dentro de una transcripción bengalí, lo que resulta adecuado para equipos que alternan idiomas y necesitan actas legibles sin postprocesado manual.
- Subtitulado en dispositivos móviles: con 29,7 MB y 64 MB de memoria en ejecución, puede integrarse en una app Android o iOS que genere subtítulos en tiempo real sin enviar audio a la nube, útil por privacidad y por conectividad limitada.
- Dictado y notas de voz offline: un teclado o aplicación de notas puede transcribir audio de 16 kHz de cualquier duración en el propio teléfono, con una velocidad 12,6 veces superior al tiempo real en hardware de gama media de 2021.
- Atención al cliente en centros de contacto bengalíes: transcripción local de llamadas con préstamos del inglés (nombres de producto, términos técnicos) para análisis de calidad y búsqueda, sin coste de infraestructura de inferencia.
- Accesibilidad en la web: mediante la compilación WebAssembly del motor Cactus, una página puede transcribir voz en el navegador del usuario, como demuestra la demo de Udgam Labs, sin backend ni subida de datos.
- Archivado y búsqueda de contenido audiovisual: transcripción por lotes de grabaciones en bengalí e inglés en un portátil o servidor de CPU, dado el reducido tamaño del modelo y la ausencia de requisitos de GPU.
- Investigación lingüística sobre code-switching: el modelo sirve como referencia ligera y reproducible (licencia Apache-2.0) para estudiar la preservación de préstamos ingleses en la transcripción.

## Benchmarks y rendimiento

Tasa de error por palabra (WER, %, menor es mejor), 200 clips por conjunto, mismos clips y mismo evaluador para todos los modelos; Shruti Bengali medido en su motor on-device sobre un Mac el 2 de noviembre de 2026. El tamaño es el del archivo publicado por cada autor.

| Modelo | Tamaño | FLEURS (leído) | Kathbath test-unknown (leído) | DiarBench, inglés en inglés (conversación, held out) | DiarBench, referencia nativa |
|---|---|---|---|---|---|
| **Shruti Bengali** | **29,7 MB** | 29,9 | 22,2 | **36,0** | 41,8 |
| Whisper tiny | 43,5 MB | 361,6 | 403,7 | 540,9 | 543,2 |
| Whisper base | 81,8 MB | 176,7 | 214,5 | 339,9 | 341,6 |
| Vosk Bengali int8 (copia de terceros) | 28,6 MB | 20,9 | 22,4 | 43,3 | 39,1 |
| Vosk Bengali (Zipformer) | 90,0 MB | 20,8 | 21,65 | 42,8 | 38,5 |
| Dolphin base (int8) | 103,7 MB | 41,1 | 45,9 | 93,0 | 93,2 |
| IndicConformer Bengali (int8) | 137,7 MB | 20,65 | **12,07** | 39,3 | **34,8** |
| Dolphin small (int8) | 249,7 MB | 40,3 | 33,6 | 99,4 | 99,4 |
| Whisper small | 264,5 MB | 184,3 | 173,2 | 167,1 | 167,9 |

La model card incluye además una fila para SraVaani-1.0 (908,8 MB) cuyo valor en FLEURS aparece truncado en la información disponible.

## Requisitos de hardware

- Inferencia en CPU sin GPU: el modelo está diseñado para ejecutarse en el motor Cactus sobre CPU, con 64 MB de memoria en ejecución según la medición del autor.
- Dispositivo de referencia: Samsung Galaxy F62 (2021), donde transcribe 12,6 veces más rápido que el tiempo real.
- VRAM: no aplica; no se requiere GPU. No se han publicado requisitos de VRAM para el archivo fp32.
- GPU recomendadas: no disponibles; el caso de uso objetivo es CPU y dispositivos móviles.
- Cabe en cualquier GPU de consumo, pero no es el escenario previsto; el archivo `.cact` de 29,7 MB ocupa un espacio mínimo en disco y memoria.
- Opciones de despliegue: motor Cactus (`pip install cactus-compute`), binario `cactus` para macOS, Linux y Windows, build WebAssembly para navegador, y API de Python mediante `cactus.Whistle`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 12,6× tiempo real en el Galaxy F62 citado; no se han publicado cifras de latencia absoluta ni de throughput en otros equipos.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Idiomas | WER DiarBench (inglés en inglés) | WER FLEURS | Licencia | Despliegue |
|---|---|---|---|---|---|---|
| Shruti Bengali | 55,9 M / 29,7 MB | bn, en, code-switching | 36,0 | 29,9 | Apache-2.0 | On-device, WebAssembly, CPU |
| Vosk Bengali (Zipformer) | No disponible / 90,0 MB | bn | 42,8 | 20,8 | No indicada en la información disponible | Streaming, CPU |
| IndicConformer Bengali (int8) | No disponible / 137,7 MB | bn | 39,3 | 20,65 | No indicada en la información disponible | ONNX |
| Whisper small | No disponible / 264,5 MB | Multilingüe | 167,1 | 184,3 | No indicada en la información disponible | CPU/GPU, múltiples runtimes |

Shruti Bengali es el más pequeño de los cuatro y el mejor en el conjunto conversacional DiarBench, pero queda por detrás de Vosk e IndicConformer en habla leída (FLEURS y Kathbath). Whisper small, pese a su tamaño cinco veces mayor en esta comparación, obtiene WER muy superiores en bengalí.

## Limitaciones y advertencias

- En habla leída es menos preciso que Vosk Bengali e IndicConformer Bengali: 29,9 frente a 20,8 y 20,65 en FLEURS, y 22,2 frente a 21,65 y 12,07 en Kathbath test-unknown.
- Puede escribir palabras inglesas en escritura bengalí en lugar de caracteres latinos; la propia model card documenta el caso de "derby" y "goal" transcritos en bengalí.
- Se observan errores ortográficos menores en bengalí, como রবীন্দ্রসঙ্গীতের por রবীন্দ্রসংগীতের y চারটে por চারটেয়, según los ejemplos del autor.
- Solo cubre bengalí e inglés; para hindi, maratí o tamil deben usarse las otras variantes de la familia Shruti.
- El archivo fp32 en safetensors se incluye pero no ha sido probado por el autor; el formato soportado y validado es `.cact` con el motor Cactus.
- El paquete `cactus-compute` envía recuentos de uso anónimos por defecto; debe configurarse `CACTUS_TELEMETRY=0` para desactivarlo, algo relevante en entornos con requisitos de privacidad.
- No se han publicado datos sobre sesgos demográficos, acentos regionales ni robustez ante ruido; la evaluación se limita a 200 clips por conjunto.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las licencias de los conjuntos de datos de entrenamiento si se redistribuye el modelo en productos regulados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/shruti-bengali
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/udgamlabs/Shruti
- Prueba en navegador: https://udgamlabs.com/models/shruti?lang=bn
- Código y ejemplos (documentación de bengalí): https://github.com/udgamlabs/shruti/blob/main/docs/bengali.md
- Modelo base Shruti Hindi: https://huggingface.co/udgamlabs/Shruti
- Shruti Marathi: https://huggingface.co/udgamlabs/shruti-marathi
- Shruti Tamil: https://huggingface.co/udgamlabs/shruti-tamil
- Cactus Whistle: https://huggingface.co/Cactus-Compute/whistle
- Motor Cactus: https://huggingface.co/Cactus-Compute/cactus
- Binarios Cactus 4.1.0: https://huggingface.co/Cactus-Compute/cactus/tree/main/releases/4.1.0
- Whisper tiny: https://huggingface.co/openai/whisper-tiny
- Whisper base: https://huggingface.co/openai/whisper-base
- Whisper small: https://huggingface.co/openai/whisper-small
- Vosk Bengali (Zipformer): https://huggingface.co/alphacep/vosk-model-small-streaming-bn
- Vosk Bengali int8 (copia de terceros): https://huggingface.co/bbbipul/vosk-small-streaming-bn-int8
- Dolphin base: https://huggingface.co/DataoceanAI/dolphin-base
- Dolphin small: https://huggingface.co/DataoceanAI/dolphin-small
- IndicConformer Bengali (ONNX): https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-bn-onnx
- SraVaani-1.0: https://huggingface.co/ARTPARK-IISc/SraVaani-1.0

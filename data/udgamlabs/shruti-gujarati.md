# udgamlabs/shruti-gujarati

## Resumen

Shruti Gujarati es un modelo de reconocimiento automático del habla (ASR) desarrollado por Udgam Labs, orientado a la transcripción de audio en gujarati, en inglés y en habla mixta gujarati-inglés (code-switching). Con aproximadamente 56 millones de parámetros y un fichero de pesos de 29,7 MB en cuantización de 4 bits, el modelo está diseñado para ejecutarse íntegramente en dispositivo, sin servidor ni conexión a internet, tanto en motores nativos como en WebAssembly dentro del navegador. Forma parte de la familia Shruti, que incluye variantes para hindi, marathi, tamil, bengalí y telugu.

El modelo se construye sobre Cactus Whistle (Apache-2.0) a través de Shruti Hindi: Udgam Labs reentrenó todos los pesos con voz gujarati e inglesa de licencia abierta y añadió 700 piezas de vocabulario gujarati. La propuesta diferencial es el rendimiento en conversaciones reales con mezcla de idiomas, donde supera en tasa de error de palabra a modelos hasta treinta veces más grandes, manteniendo un tamaño reducido y una latencia apta para telefonía móvil.

La relevancia actual radica en la combinación de tres factores poco habituales: licencia Apache-2.0, despliegue offline en hardware de consumo y salida que respeta el uso real del gujarati escrito, con las palabras inglesas en alfabeto latino en minúsculas en lugar de transliterarlas. El modelo se publicó en noviembre de 2026 y acumula 188 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder de tipo transformer (8 capas de encoder + 8 de decoder, anchura 512), derivada de Cactus Whistle |
| Parametros totales | 55.875.913 (aproximadamente 56M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (acepta audio de 16 kHz de cualquier longitud) |
| Tipos de cuantizacion | 4 bits en pesos con activaciones de 8 bits (formato .cact); fichero fp32 en safetensors incluido sin probar |
| Idiomas soportados | Gujarati (gu), inglés (en) y gujarati mezclado con inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | .cact (motor Cactus) y safetensors (fp32) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder de 8 capas por bloque con anchura 512, heredada de Cactus Whistle y adaptada vía Shruti Hindi. El encoder procesa audio a 16 kHz de duración arbitraria y el decoder genera texto en el que el gujarati se emite en escritura gujarati y las palabras inglesas se mantienen en latín minúsculo, reflejando la convención de escritura real de los hablantes bilingües.

El entrenamiento consistió en un reentrenamiento completo de los pesos sobre un corpus de voz gujarati e inglesa con licencia abierta, compuesto por IndicVoices, Kathbath, SPRING_INX_Gujarati_R1 y R2, Vaani-transcription-part y LibriSpeech ASR. Se añadieron 700 piezas de vocabulario específicas del gujarati al tokenizador. La model card no detalla el número de tokens de audio procesados, la composición exacta del dataset ni si hubo fases de alineación o ajuste fino con preferencias.

La innovación principal es la compresión agresiva: pesos en 4 bits y activaciones en 8 bits dentro de un fichero de 29,7 MB que se ejecuta en el motor Cactus, con compilación nativa y WebAssembly. En un Samsung Galaxy F62 de 2021 transcribe 10,3 veces más rápido que tiempo real consumiendo 64 MB de memoria, lo que habilita inferencia completamente offline en dispositivos de gama media.

## Capacidades

- Transcripción de voz a texto en gujarati, con salida en escritura gujarati.
- Reconocimiento de palabras inglesas dentro de habla gujarati, emitidas en alfabeto latino en minúsculas.
- Detección automática del idioma del audio sin configuración previa.
- Procesamiento de audio de 16 kHz de cualquier duración.
- Ejecución offline en dispositivo, sin servidor ni conexión de red.
- Despliegue nativo (macOS, Android, línea de comandos) y en navegador mediante WebAssembly.
- No soporta tool calling, function calling, razonamiento multi-paso ni otras capacidades de agente; es un modelo puramente ASR.
- Sin capacidades de visión, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripción offline en aplicaciones móviles: el modelo se integra en apps Android mediante el motor Cactus nativo y transcribe conversaciones sin conexión, adecuado para entornos con conectividad limitada o requisitos de privacidad, con 64 MB de memoria en un Galaxy F62.
- Subtitulado y actas de reuniones bilingües: en reuniones donde se alterna gujarati e inglés, el modelo preserva las palabras inglesas en latín, lo que reduce el trabajo de corrección posterior frente a modelos que transliteran todo al gujarati.
- Dictado por voz en el navegador: mediante la compilación WebAssembly del motor Cactus, se puede ofrecer dictado en una página web sin enviar audio a ningún servidor, útil para formularios y herramientas internas.
- Atención al cliente telefónica: la transcripción 10,3 veces más rápida que tiempo real permite procesar llamadas en bruto en hardware modesto, aunque la ausencia de puntuación y de diarización limita su uso directo en producción sin postproceso.
- Investigación lingüística sobre code-switching: el modelo sirve como referencia ligera para estudiar el fenómeno de mezcla gujarati-inglés, con un rendimiento de 28,5 % de WER en DiarBench que supera a modelos mucho mayores en ese conjunto.
- Digitalización de archivos orales: grabaciones de campo o entrevistas en gujarati pueden transcribirse en un portátil sin GPU dedicada, dado el reducido tamaño del fichero y el consumo de memoria.
- Prototipado rápido de pipelines ASR: al ser Apache-2.0 y ejecutable con `pip install cactus-compute`, permite validar ideas de producto en horas sin infraestructura de inferencia.

## Benchmarks y rendimiento

Tasa de error de palabra (%, menor es mejor), 200 clips por conjunto, mismo scorer para todos los modelos; Shruti Gujarati medido en su motor on-device sobre un Mac el 2 de noviembre de 2026.

| Modelo | Tamano de fichero | FLEURS (lectura) | Kathbath test-unknown (lectura) | DiarBench, ingles en ingles (conversacion, held out) | DiarBench, referencia nativa |
|---|---|---|---|---|---|
| Shruti Gujarati | 29,7 MB | 27,9 | 20,7 | 28,5 | 33,6 |
| Whisper tiny | 43,5 MB | 205,9 | 222,9 | 469,1 | 472,4 |
| Whisper base | 81,8 MB | 191,1 | 189,4 | 278,6 | 280,9 |
| Dolphin base (int8) | 103,7 MB | 74,7 | 64,0 | 77,6 | 79,5 |
| Vosk Gujarati (small, 0.42) | 108,1 MB | 36,5 | 28,0 | 71,9 | 70,2 |
| IndicConformer Gujarati (int8) | 137,7 MB | 18,8 | 14,5 | 44,9 | 40,2 |
| Dolphin small (int8) | 249,7 MB | 61,6 | 47,3 | 92,9 | 93,4 |

En habla conversacional con mezcla de inglés, Shruti Gujarati obtiene 28,5 % de WER, mejor que SraVaani-1.0 (32,4 %, aproximadamente 30 veces más grande) e IndicConformer Gujarati (44,9 %, casi cinco veces más grande). En lectura de gujarati puro, IndicConformer (18,8 en FLEURS, 14,5 en Kathbath) y Vosk (36,5 y 28,0) son más precisos que Shruti Gujarati (27,9 y 20,7). El resto de la tabla de la model card aparece truncado en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica GPU dedicada; el motor Cactus consume 64 MB de memoria en un Samsung Galaxy F62 durante la transcripción.
- GPU recomendadas: ninguna imprescindible; el modelo está pensado para CPU. En servidor puede ejecutarse en cualquier CPU moderna sin aceleración.
- Cabe en cualquier GPU de consumo y en dispositivos móviles de gama media; no requiere CUDA.
- Opciones de despliegue: motor Cactus (nativo y WebAssembly), paquete `cactus-compute` de Python, binario `cactus` de línea de comandos y build wasm para navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 10,3 veces más rápido que tiempo real en un Samsung Galaxy F62 de 2021 con el motor nativo; no se publican cifras de throughput en servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER DiarBench (ingles en ingles) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shruti Gujarati | ~56M | Audio de longitud arbitraria | 28,5 | Apache-2.0 | Hugging Face, motor Cactus |
| IndicConformer Gujarati | ~5 veces mayor (no se detalla) | No disponible | 44,9 | No disponible en la informacion | Hugging Face (ONNX int8) |
| SraVaani-1.0 | ~30 veces mayor (no se detalla) | No disponible | 32,4 | No disponible en la informacion | No disponible en la informacion |
| Vosk Gujarati small 0.42 | No disponible | No disponible | 71,9 | No disponible en la informacion | alphacephei.com/vosk/models |

Shruti Gujarati es el más pequeño de los cuatro y el único con licencia Apache-2.0 confirmada y despliegue offline en navegador. IndicConformer es más preciso en lectura de gujarati puro, pero peor en conversación con mezcla de idiomas y con un fichero casi cinco veces mayor.

## Limitaciones y advertencias

- En lectura de gujarati puro es menos preciso que IndicConformer Gujarati (27,9 frente a 18,8 en FLEURS) y que Vosk (36,5 y 28,0 en Kathbath frente a 20,7).
- La model card documenta errores reales de sustitución léxica, como ઉછીની ("en préstamo") transcrito como ઓછીની.
- El inglés se emite en minúsculas y sin puntuación; no se documenta normalización de mayúsculas, signos ni marcas de hablante.
- Solo cubre gujarati e inglés; para hindi, marathi, tamil, bengalí o telugu existen modelos separados de la familia Shruti.
- El fichero fp32 en safetensors se incluye pero no ha sido probado por los autores; el soporte real está en el formato .cact.
- El paquete `cactus-compute` envía recuentos anónimos de uso por defecto; debe desactivarse con `CACTUS_TELEMETRY=0` si no se desea telemetría.
- No se han publicado datos sobre sesgos demográficos, acentos regionales fuera del corpus de entrenamiento ni robustez ante ruido de fondo.
- No se detalla la composición exacta del dataset ni el volumen de horas de audio, lo que dificulta evaluar la cobertura de dominios.
- La licencia Apache-2.0 permite uso comercial, pero la model card no ofrece garantías ni análisis de riesgo para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/shruti-gujarati
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/udgamlabs/Shruti
- Prueba en navegador: https://udgamlabs.com/models/shruti#gujarati
- Codigo y ejemplos: https://github.com/udgamlabs/shruti/blob/main/docs/gujarati.md
- Modelo base Shruti Hindi: https://huggingface.co/udgamlabs/Shruti
- Shruti Marathi: https://huggingface.co/udgamlabs/shruti-marathi
- Shruti Tamil: https://huggingface.co/udgamlabs/shruti-tamil
- Shruti Bengali: https://huggingface.co/udgamlabs/shruti-bengali
- Shruti Telugu: https://huggingface.co/udgamlabs/shruti-telugu
- Motor Cactus: https://huggingface.co/Cactus-Compute/cactus
- Cactus Whistle: https://huggingface.co/Cactus-Compute/whistle
- Binarios Cactus 4.1.0: https://huggingface.co/Cactus-Compute/cactus/tree/main/releases/4.1.0

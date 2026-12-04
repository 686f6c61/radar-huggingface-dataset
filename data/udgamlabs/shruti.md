# udgamlabs/Shruti

## Resumen

Shruti es un modelo de reconocimiento automático del habla (ASR) desarrollado por Udgam Labs, un laboratorio que lo publica bajo licencia Apache-2.0. Se trata de un modelo pequeño de 55 millones de parámetros que transcribe audio en hindi, inglés y hinglish (habla mezclada hindi-inglés) de forma totalmente offline, ejecutándose en dispositivos móviles, portátiles y navegadores web. Su principal innovación es el tamaño: el archivo cuantizado `shruti.cact` ocupa solo 29,5 MB, lo que permite inferencia en el propio dispositivo sin conexión a internet ni servidor.

El modelo parte de Cactus Whistle (Cactus Compute, Apache-2.0) y ha sido reentrenado íntegramente sobre 2.732 horas de audio indio con licencia abierta, añadiendo 714 piezas de vocabulario en escritura devanagari. La salida respeta la convención de escritura real del hinglish: las palabras hindi se escriben en devanagari y las inglesas se mantienen en latín en minúsculas, por ejemplo "मेरा order कब आएगा". Según el autor, en un Samsung Galaxy F62 de 2021 transcribe una frase en aproximadamente un segundo usando 80 MB de memoria.

La relevancia actual del modelo reside en su enfoque de despliegue: un motor de inferencia (Cactus) con soporte para macOS, Linux, Windows, Android, iOS y WebAssembly, y una variante ONNX publicada aparte para integrarse en ONNX Runtime y sherpa-onnx. Esto lo sitúa en la categoría de ASR de borde (edge ASR) para aplicaciones de dictado, subtitulado y asistentes de voz en contextos con conectividad limitada o requisitos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (8 capas de encoder + 8 de decoder, anchura 512) |
| Parametros totales | 55 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio de cualquier duración (entrada de 16 kHz); no se especifica límite de tokens |
| Tipos de cuantizacion | Pesos de 4 bits y activaciones de 8 bits en el archivo `shruti.cact`; pesos fp32 completos en `shruti.safetensors` |
| Idiomas soportados | Hindi, inglés e hinglish (mezcla de código); otros idiomas del modelo base no evaluados y probablemente más débiles |
| Licencia | Apache-2.0 |
| Formato de pesos | `shruti.cact` (29,5 MB, motor Cactus) y `shruti.safetensors` (222 MB, fp32); variante ONNX en repositorio separado |

## Arquitectura y entrenamiento

Shruti es un transformer encoder-decoder de 55 millones de parámetros con 8 capas en cada bloque y anchura 512. El modelo base es Cactus Whistle, un modelo ASR multilingüe de Cactus Compute publicado con licencia Apache-2.0. Udgam Labs reentrenó la totalidad de los pesos sobre 2.732 horas de voz india con licencia abierta y amplió el vocabulario con 714 piezas en devanagari para cubrir la escritura del hindi.

Los datos de entrenamiento provienen de un conjunto de corpus abiertos: IndicVoices, Vaani-transcription-part (ARTPARK-IISc), Shrutilipi, NPTEL, Kathbath, Rural_Women_ASR_v2, Common Voice 17.0, LibriSpeech, FLEURS y MUCS-Hinglish. No se detalla en la información disponible la composición exacta por horas de cada corpus ni si hubo etapas de ajuste con RLHF o DPO. La innovación técnica principal es la cuantización agresiva (4 bits en pesos, 8 bits en activaciones) que permite un archivo de 29,5 MB manteniendo calidad utilizable, junto con un motor de inferencia propio que soporta transcripción en streaming palabra a palabra y ejecución en WebAssembly.

## Capacidades

- Transcripción de voz a texto en hindi, inglés e hinglish con detección automática del idioma.
- Salida en escritura mixta: hindi en devanagari e inglés en latín minúsculas, respetando la convención de escritura del hinglish.
- Entrada de audio de 16 kHz de cualquier duración.
- Transcripción en streaming en tiempo real, palabra a palabra, mediante el modo `--audio-stream`.
- Soporte de palabras clave (`keywords`) para favorecer nombres o términos concretos en la transcripción.
- Marcas de tiempo por palabra (`word_timestamps=True`).
- Ejecución offline en macOS, Linux, Windows, Android, iOS y navegador web (WebAssembly).
- API en Python (`cactus-compute`), línea de comandos y biblioteca C (`cactus.h`) para integración en aplicaciones móviles.
- Variante ONNX para ONNX Runtime y sherpa-onnx.

## Casos de uso

- Dictado y notas de voz offline en aplicaciones móviles: el modelo se integra mediante la biblioteca C en Android e iOS y transcribe sin conexión, lo que resulta adecuado para usuarios en zonas con conectividad limitada y para preservar la privacidad del audio.
- Subtitulado en directo de reuniones o clases: el modo de streaming palabra a palabra permite generar subtítulos incrementales en un portátil, con la ventaja de que no se envía audio a ningún servidor.
- Asistentes de voz para hindi e hinglish: la salida en devanagari con términos ingleses en latín coincide con la forma en que los usuarios escriben habitualmente, lo que simplifica la integración en interfaces de chat y búsqueda.
- Transcripción de atención al cliente en centros de llamadas indios: el modelo maneja habla mezclada hindi-inglés, frecuente en este dominio, y puede desplegarse en el propio equipo del agente o en un servidor local sin depender de la nube.
- Aplicaciones web de accesibilidad: la compilación WebAssembly permite ofrecer transcripción dentro de una página sin cabeceras especiales de servidor ni backend, útil para formularios por voz o lectura de contenido.
- Procesamiento por lotes de archivos de audio en servidores modestos: el tamaño reducido del modelo (29,5 MB) y su bajo consumo de memoria (80 MB en móvil) permiten ejecutar varias instancias en CPU sin GPU dedicada.
- Investigación en ASR de bajo recurso: al ser Apache-2.0 y estar construido sobre corpus indios abiertos, sirve como punto de partida para ajustes finos en otras lenguas o variantes dialectales.

## Benchmarks y rendimiento

Tasa de error de palabra (WER, %, menor es mejor). Según el autor, todas las evaluaciones se realizaron con el mismo normalizador de texto y el mismo evaluador; Shruti se ejecutó en el motor on-device (haz de 5, idioma fijado) y los demás modelos en GPU o Mac. Medición del 18 y 19 de octubre de 2026.

| Modelo | Tamano | Monsoon Hindi | FLEURS Hindi | Lahaja (acentos hindi) | MUCS Hinglish | Svarah (ingles indio) | LibriSpeech (ingles) | Palabras inventadas en 100 clips silenciosos |
|---|---|---|---|---|---|---|---|---|
| Shruti | 29,5 MB | 20,46 | 19,92 | 26,28 | 35,21 | 22,47 | 5,95 | 0 |
| Koyal-hi-120M | 481 MB | 11,64 | 9,56 | 18,70 | 57,51 | Solo hindi | Solo hindi | 0 |
| IndicConformer Hindi (fp32) | 482 MB | 15,31 | 11,31 | 13,18 | 64,48 | Solo hindi | Solo hindi | 88 |
| Vosk small Hindi + Indian English | 139 MB | 35,75 | 18,0 | No disponible | No disponible | No disponible | No disponible | No disponible |

Shruti obtiene peor WER que Koyal-hi-120M e IndicConformer en hindi puro, pero es claramente mejor en hinglish (35,21 frente a 57,51 y 64,48) y no genera palabras inventadas en clips silenciosos, a diferencia de IndicConformer (88). La fila de Vosk está incompleta en la información disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo corre en CPU. En móvil consume unos 80 MB de memoria según el autor.
- GPU recomendadas: no aplica para el motor Cactus; la variante ONNX puede ejecutarse en CPU y, opcionalmente, en GPU mediante ONNX Runtime.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada; el archivo cuantizado de 29,5 MB es el que se usa en producción.
- Opciones de despliegue: motor Cactus (Python, CLI, biblioteca C, WebAssembly), ONNX Runtime y sherpa-onnx mediante la variante Shruti-ONNX.
- Latencia y throughput: aproximadamente un segundo por frase en un Samsung Galaxy F62 de 2021, con 2 hilos en teléfonos con dos núcleos rápidos. No se publican cifras de throughput por segundo de audio en otros hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Hindi (Monsoon) | Hinglish (MUCS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Shruti | 55 M | Audio de cualquier duración a 16 kHz | 20,46 | 35,21 | Apache-2.0 | Hugging Face, ONNX, WebAssembly |
| Koyal-hi-120M | 120 M | No disponible en la informacion | 11,64 | 57,51 | No disponible en la informacion | Hugging Face |
| IndicConformer Hindi | No disponible | No disponible en la informacion | 15,31 | 64,48 | No disponible en la informacion | Hugging Face (ONNX) |
| Vosk small Hindi + Indian English | No disponible | No disponible en la informacion | 35,75 | No disponible | No disponible en la informacion | Distribucion propia de Vosk |

Shruti se distingue por su tamano mucho menor (29,5 MB frente a 481 MB y 482 MB) y por su mejor rendimiento en habla mezclada hinglish, a costa de peor WER en hindi puro. Es el unico de la comparativa con despliegue WebAssembly documentado.

## Limitaciones y advertencias

- El WER en hindi puro es peor que el de modelos mas grandes como Koyal-hi-120M (20,46 frente a 11,64 en Monsoon Hindi) y que IndicConformer (15,31).
- Los demas idiomas del modelo base (alemán, francés, español, italiano, neerlandés, polaco) no se evaluaron y probablemente son más débiles tras el reentrenamiento; no deben usarse en producción sin validación.
- El modo `language="en"` solo debe usarse para habla íntegramente en inglés; forzarlo en habla mezclada puede degradar la transcripción.
- Riesgo de alucinación bajo: el autor reporta 0 palabras inventadas en 100 clips silenciosos, pero no se dispone de evaluación independiente.
- No se detallan sesgos demográficos ni de acento; los datos de entrenamiento se centran en habla india, por lo que el rendimiento en otras variedades del inglés o del hindi puede ser inferior.
- La licencia Apache-2.0 permite uso comercial, pero el paquete Python `cactus-compute` envía telemetría anónima por defecto (función, versiones y sistema operativo); debe desactivarse con `CACTUS_TELEMETRY=0` si no se desea.
- El motor de línea de comandos y la compilación WebAssembly no realizan llamadas de red, según el autor.
- No se publican resultados de benchmarks en la información disponible más allá de los de la tabla anterior; no hay evaluación independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/Shruti
- Variante ONNX: https://huggingface.co/udgamlabs/Shruti-ONNX
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/udgamlabs/Shruti
- Página del modelo en Udgam Labs: https://udgamlabs.com/models/shruti
- Informe técnico: https://udgamlabs.com/research/shruti
- Código y ejemplos: https://github.com/udgamlabs/shruti
- Modelo base Cactus Whistle: https://huggingface.co/Cactus-Compute/whistle
- Motor Cactus: https://huggingface.co/Cactus-Compute/cactus
- Binarios del motor Cactus (versión 4.1.0): https://huggingface.co/Cactus-Compute/cactus/tree/main/releases/4.1.0
- Modelo comparado Koyal-hi-120M: https://huggingface.co/adalat-ai/koyal-hi-120m-1.0
- Modelo comparado IndicConformer Hindi (ONNX): https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-hi-onnx
- Modelos Vosk: https://alphacephei.com/vosk/models

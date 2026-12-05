# udgamlabs/shruti-urdu

## Resumen

Shruti Urdu es un modelo de reconocimiento automático del habla (ASR) desarrollado por Udgam Labs, diseñado para transcribir voz en urdu e inglés directamente en el dispositivo, sin conexión a internet ni servidores. Forma parte de la familia Shruti de modelos ASR multilingües para lenguas indias y se presenta como un fichero de 29,7 MB (pesos en 4 bits) que cabe en un teléfono móvil, un portátil o una página web.

El modelo resuelve un problema concreto: la transcripción de conversaciones reales en urdu que mezclan palabras en inglés (code-switching), un fenómeno habitual en el habla cotidiana. A diferencia de otros ASR que normalizan todo al urdu nativo, Shruti Urdu mantiene las palabras inglesas en alfabeto latino y el urdu en escritura perso-árabe, imitando la forma en que los hablantes escriben realmente. Está construido sobre Cactus Whistle (Apache-2.0) a través de Shruti Hindi, con todos los pesos reentrenados sobre voz urdu e inglesa con licencia abierta y un vocabulario ampliado con 700 piezas de urdu.

Con aproximadamente 56 millones de parámetros (55.875.913; 8 capas de encoder y 8 de decoder, anchura 512), es un modelo encoder-decoder compacto pensado para inferencia en el borde. Su relevancia actual radica en que ofrece una alternativa ligera y de licencia permisiva (Apache-2.0) frente a modelos significativamente más grandes como Whisper o IndicConformer, con un rendimiento competitivo en conversaciones con code-switching, aunque por detrás en lectura de urdu nativo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (8 capas de encoder + 8 de decoder, anchura 512) |
| Parámetros totales | ~56M (55.875.913) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (acepta audio de 16 kHz de cualquier longitud) |
| Tipos de cuantización | Pesos 4 bits con activaciones 8 bits (`.cact`); fichero fp32 en safetensors incluido pero no probado |
| Idiomas soportados | Urdu, inglés y urdu mezclado con inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | `.cact` (motor Cactus, 29,7 MB) y `.safetensors` (fp32) |

## Arquitectura y entrenamiento

Shruti Urdu es un transformer encoder-decoder de 8+8 capas y anchura 512, con cerca de 56M de parámetros. Se construye sobre Cactus Whistle, un modelo ASR de Cactus Compute (Apache-2.0), pasando por Shruti Hindi: Udgam Labs reentrenó todos los pesos sobre voz urdu e inglesa con licencia abierta y añadió 700 piezas de vocabulario específicas del urdu. Los datos de entrenamiento provienen de los conjuntos ai4bharat/IndicVoices, ai4bharat/Kathbath, ARTPARK-IISc/Vaani-transcription-part y openslr/librispeech_asr.

El modelo está optimizado para ejecución en el borde mediante el motor Cactus, disponible en nativo y en WebAssembly. Los pesos publicados en `.cact` usan cuantización de 4 bits en pesos y 8 bits en activaciones, lo que reduce el fichero a 29,7 MB. La salida respeta el code-switching: el urdu se emite en escritura perso-árabe y las palabras inglesas en minúsculas latinas. No se detalla en la información disponible si hubo RLHF, DPO u otras etapas de alineación.

## Capacidades

- Transcripción de voz a texto en urdu (escritura perso-árabe) e inglés (alfabeto latino).
- Manejo de code-switching urdu-inglés: mantiene las palabras inglesas en letras latinas en lugar de transliterarlas.
- Detección automática del idioma en la entrada (urdu o inglés).
- Acepta audio de 16 kHz de cualquier longitud como entrada.
- Inferencia totalmente offline y en el dispositivo, sin servidor ni conexión.
- Ejecución nativa (Mac, Android) y en navegador mediante WebAssembly.
- Modelo pequeño (~56M parámetros) apto para entornos con memoria limitada (64 MB en el dispositivo medido).
- No se documentan capacidades de tool calling, agentes, visión, audio de salida ni modo de razonamiento extendido.

## Casos de uso

- Transcripción offline en aplicaciones móviles: integrar el fichero `.cact` de 29,7 MB en una app Android o iOS para dictado y notas de voz sin conexión, usando el motor Cactus nativo y sus 64 MB de memoria en un Galaxy F62.
- Subtitulado de conversaciones bilingües urdu-inglés: el modelo mantiene las palabras inglesas en latín y el urdu en perso-árabe, lo que simplifica la revisión por parte de hablantes que escriben de esa forma.
- Asistentes de voz en el navegador: el build WebAssembly permite transcribir audio dentro de una página web sin backend, útil para demos, accesibilidad o formularios por voz en regiones con conectividad limitada.
- Herramientas de accesibilidad para hablantes de urdu: dictado en tiempo real en dispositivos de gama media gracias a su velocidad (~11x tiempo real en el hardware medido).
- Procesamiento por lotes de audio en el borde: transcripción de grabaciones en portátiles o dispositivos sin GPU, donde un modelo de 56M parámetros evita costes de infraestructura en la nube.
- Investigación en ASR de lenguas indias: servir como línea base ligera y de licencia Apache-2.0 para experimentos de code-switching y comparación con modelos mayores como Whisper o IndicConformer.
- Aplicaciones de campo con privacidad estricta: al no requerir red, el audio no sale del dispositivo, lo que encaja en entornos sanitarios, legales o de campo donde la confidencialidad es crítica.

## Benchmarks y rendimiento

Word error rate (%, menor es mejor). Mismas grabaciones y evaluador para todos los modelos; Shruti Urdu medido en su motor on-device sobre un Mac el 2 de noviembre de 2026. FLEURS y Kathbath con 200 clips cada uno; DiarBench con 74 turnos de 25 conversaciones (held out). El tamaño es el del fichero publicado por cada fabricante (whisper.cpp q8_0 para Whisper).

| Modelo | Tamaño | FLEURS (lectura) | Kathbath test-unknown (lectura) | DiarBench, inglés en inglés (conversación) | DiarBench, referencia nativa |
|---|---|---|---|---|---|
| Shruti Urdu | 29,7 MB | 33,5 | 18,2 | 22,9 | 31,3 |
| Whisper tiny | 43,5 MB | 108,8 | 107,4 | 257,3 | 255,8 |
| Whisper base | 81,8 MB | 55,6 | 55,3 | 111,7 | 111,0 |
| Dolphin base (int8) | 103,7 MB | 63,0 | 57,5 | 98,5 | 99,0 |
| IndicConformer Urdu (int8) | 137,7 MB | 24,7 | 13,4 | 29,1 | 19,5 |
| Dolphin small (int8) | 249,7 MB | 75,3 | 51,3 | 98,5 | 99,0 |

En conversación con code-switching (DiarBench, inglés contado solo cuando se escribe en letras inglesas), Shruti Urdu obtiene 22,9 frente a 29,1 de IndicConformer Urdu. Sin embargo, contra la referencia nativa en los mismos turnos, IndicConformer va por delante (19,5 frente a 31,3), y también en lectura de urdu (FLEURS 24,7 frente a 33,5; Kathbath 13,4 frente a 18,2). El autor indica que ningún lector nativo de urdu ha revisado aún la salida.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el motor Cactus ejecuta el modelo en CPU. En el dispositivo medido (Samsung Galaxy F62 de 2021) usa 64 MB de memoria.
- GPU recomendadas: no aplica para el motor Cactus; no se documenta soporte GPU.
- Cabe en cualquier dispositivo de consumo: móviles de gama media, portátiles y navegador vía WebAssembly.
- Despliegue: motor Cactus (nativo y WebAssembly), paquete `cactus-compute` de Python y binario `cactus` de línea de comandos. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~11x más rápido que tiempo real en un Galaxy F62 (2021) según el autor; no se publican cifras de latencia absoluta ni throughput en otros equipos.
- El fichero fp32 en safetensors está incluido pero el autor indica que no lo ha probado.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Shruti Urdu | ~56M | 29,7 MB | Urdu, inglés, code-switching | Apache-2.0 | On-device, offline, WASM |
| Whisper tiny/base | 39M / 74M | 43,5 / 81,8 MB | Multilingüe | MIT | Servidor/GPU, multilingüe general |
| IndicConformer Urdu | No disponible | 137,7 MB | Urdu | No disponible en la información | ASR indio, mayor precisión en lectura |
| Dolphin base/small | No disponible | 103,7 / 249,7 MB | Asiático, urdu | No disponible en la información | ASR multilingüe asiático |

Shruti Urdu destaca por su tamaño mínimo y su licencia Apache-2.0, con mejor WER que Whisper tiny/base en todos los conjuntos evaluados y mejor que IndicConformer en conversación con code-switching bajo el criterio de letras inglesas. IndicConformer Urdu es superior en lectura de urdu nativo y en la referencia nativa de conversación, pero con un fichero casi cinco veces mayor y sin datos de licencia en la información disponible.

## Limitaciones y advertencias

- Ningún lector nativo de urdu ha revisado la salida del modelo, según el autor; la calidad percibida por hablantes nativos está pendiente de validación.
- El modelo comete errores en palabras urdu: el ejemplo de la model card muestra «ساتھ رکھ» transcrito como «سات ہٹ».
- Tiende a escribir préstamos léxicos en letras inglesas (por ejemplo, «ڈاکٹر» como «doctor»), lo que puede no coincidir con la convención de escritura del usuario.
- Rendimiento inferior a IndicConformer Urdu en lectura de urdu nativo (FLEURS 33,5 frente a 24,7; Kathbath 18,2 frente a 13,4) y en la referencia nativa de conversación (31,3 frente a 19,5).
- Solo cubre urdu, inglés y su mezcla; otras lenguas requieren otros modelos de la familia Shruti.
- El fichero fp32 en safetensors no ha sido probado por el autor; el soporte real se limita al motor Cactus.
- El paquete `cactus-compute` envía conteos de uso anónimos por defecto; hay que definir `CACTUS_TELEMETRY=0` para desactivarlo.
- No se documentan sesgos específicos ni tasas de alucinación; al ser ASR, el riesgo principal es la transcripción errónea, no la generación inventada.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento (IndicVoices, Kathbath, Vaani, LibriSpeech) para usos derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/shruti-urdu
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/udgamlabs/Shruti
- Prueba en navegador: https://udgamlabs.com/models/shruti/urdu
- Código y ejemplos (documentación de urdu): https://github.com/udgamlabs/shruti/blob/main/docs/urdu.md
- Modelo base Shruti Hindi: https://huggingface.co/udgamlabs/Shruti
- Cactus Whistle: https://huggingface.co/Cactus-Compute/whistle
- Motor Cactus: https://huggingface.co/Cactus-Compute/cactus
- Binarios Cactus 4.1.0: https://huggingface.co/Cactus-Compute/cactus/tree/main/releases/4.1.0
- Shruti Marathi: https://huggingface.co/udgamlabs/shruti-marathi
- Shruti Tamil: https://huggingface.co/udgamlabs/shruti-tamil
- Shruti Bengali: https://huggingface.co/udgamlabs/shruti-bengali
- Shruti Telugu: https://huggingface.co/udgamlabs/shruti-telugu
- Shruti Gujarati: https://huggingface.co/udgamlabs/shruti-gujarati
- Shruti Odia: https://huggingface.co/udgamlabs/shruti-odia
- Shruti Kannada: https://huggingface.co/udgamlabs/shruti-kannada
- Whisper tiny: https://huggingface.co/openai/whisper-tiny
- Whisper base: https://huggingface.co/openai/whisper-base
- Dolphin base: https://huggingface.co/DataoceanAI/dolphin-base
- Dolphin small: https://huggingface.co/DataoceanAI/dolphin-small
- IndicConformer Urdu (ONNX): https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-ur-onnx

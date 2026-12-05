# udgamlabs/shruti-punjabi

## Resumen

Shruti Punjabi es un modelo de reconocimiento automático del habla (ASR) desarrollado por Udgam Labs, diseñado para transcribir punyabí y conversaciones con mezcla de punyabí e inglés (code-switching) directamente en el dispositivo, sin conexión a internet. Con aproximadamente 56 millones de parámetros, se distribuye en un único fichero de 29,7 MB cuantizado a 4 bits, lo que permite ejecutarlo en teléfonos móviles, portátiles y navegadores mediante el motor Cactus (nativo y WebAssembly).

El modelo forma parte de la familia Shruti, que sigue la filosofía de un modelo pequeño por idioma. Se construye sobre Cactus Whistle (Apache-2.0) pasando por Shruti Hindi: se reentrenaron todos los pesos con habla punyabí e inglesa y se añadieron 700 piezas de vocabulario punyabí. La salida en punyabí se genera en escritura Gurmukhi, mientras que una parte de las palabras inglesas se mantiene en caracteres latinos, reflejando el habla real bilingüe.

Su relevancia actual radica en que ofrece transcripción offline en un dispositivo de gama media (un Samsung Galaxy F62 de 2021 transcribe unas 11 veces más rápido que el tiempo real usando 64 MB de memoria), con licencia Apache-2.0 y un tamaño que lo hace viable en entornos con recursos muy limitados o sin conectividad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo transformer (8 capas de encoder + 8 de decoder, anchura 512) sobre Cactus Whistle |
| Parámetros totales | Aproximadamente 56M (55.875.913) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (acepta audio de cualquier longitud según la model card) |
| Tipos de cuantización | Pesos a 4 bits y activaciones a 8 bits para el motor Cactus; se incluye un fichero fp32 sin probar |
| Idiomas soportados | Punyabí (Gurmukhi), inglés, y punyabí mezclado con inglés |
| Licencia | Apache-2.0 (sujeta a los términos de los datos de entrenamiento) |
| Formato de pesos | `.cact` (motor Cactus) y `.safetensors` (fp32) |

## Arquitectura y entrenamiento

Shruti Punjabi es un modelo encoder-decoder de 8 capas en cada bloque con anchura 512, derivado de Cactus Whistle y de Shruti Hindi. Se reentrenaron la totalidad de los pesos con datos de habla punyabí e inglesa y se amplió el vocabulario con 700 piezas específicas de punyabí. El modelo está optimizado para el motor Cactus, que ofrece ejecución nativa y WebAssembly, con cuantización a 4 bits en pesos y 8 bits en activaciones.

Los datos de entrenamiento provienen de varios corpus: ai4bharat/IndicVoices, ai4bharat/Kathbath, SPRINGLab/SPRING_INX_Punjabi_R1 y R2, ARTPARK-IISc/Vaani-transcription-part y openslr/librispeech_asr. La model card no detalla el número total de tokens ni si hubo etapas de RLHF o DPO; indica únicamente las fuentes de datos y que el modelo se entrenó para reconocer habla leída y conversacional con mezcla de idiomas. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Transcripción de voz a texto en punyabí (escritura Gurmukhi) e inglés, con detección automática del idioma.
- Manejo de code-switching punyabí-inglés: mantiene una parte de las palabras inglesas en caracteres latinos en minúscula (58,7 % de las palabras inglesas en las pruebas de DiarBench).
- Procesamiento de audio de 16 kHz de cualquier duración.
- Ejecución en el dispositivo (on-device) sin conexión, mediante motor nativo y WebAssembly.
- Funcionamiento en teléfonos móviles, portátiles y navegadores con un consumo de memoria de 64 MB en el dispositivo de prueba.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de conversaciones bilingües en atención al cliente: el modelo puede procesar audio de cualquier longitud y preservar términos ingleses en caracteres latinos, lo que facilita la revisión de diálogos reales con mezcla de idiomas.
- Subtitulado offline en dispositivos móviles: al ejecutarse en un teléfono de gama media a unas 11 veces el tiempo real, permite generar subtítulos en directo sin conexión.
- Notas de voz y actas de reuniones en entornos sin conectividad: la transcripción local evita enviar audio a servidores externos, útil en contextos con requisitos de privacidad.
- Aplicaciones web de accesibilidad: la compilación WebAssembly permite integrar la transcripción en una página sin backend, por ejemplo para dictado en formularios.
- Investigación lingüística sobre code-switching: la salida que conserva palabras inglesas en alfabeto latino facilita el análisis de fenómenos de alternancia de código en corpus punyabíes.
- Despliegue en dispositivos de borde (edge computing): con 29,7 MB y 64 MB de memoria, cabe en hardware con recursos muy limitados para tareas de transcripción continua.
- Prototipado rápido de ASR para punyabí: la licencia Apache-2.0 y el paquete `cactus-compute` permiten integrar el modelo en pipelines de investigación con pocas líneas de código.

## Benchmarks y rendimiento

Tasa de error de palabras (WER, %, menor es mejor). Mismas muestras y evaluador para todos los modelos; Shruti Punjabi medido en su motor on-device sobre un Mac (2 de noviembre de 2026).

| Modelo | Tamaño | FLEURS (leído) | Kathbath test-unknown (leído) | DiarBench, inglés en inglés | DiarBench, nativo |
|---|---|---|---|---|---|
| Shruti Punjabi | 29,7 MB | 29,3 | 18,6 | 32,6 | 38,3 |
| Whisper tiny | 43,5 MB | 311,5 | 337,8 | 468,7 | 467,7 |
| Whisper base | 81,8 MB | 201,6 | 207,9 | 275,9 | 275,3 |
| Dolphin base | 103,7 MB | 83,6 | 71,6 | 98,5 | 99,4 |
| IndicConformer Punjabi (int8) | 137,7 MB | 16,9 | 13,7 | 34,6 | 28,4 |
| Dolphin small | 249,7 MB | 62,2 | 51,0 | 99,2 | 99,2 |
| Whisper small | 264,5 MB | 129,4 | 123,4 | 145,1 | 144,7 |
| SraVaani-1.0 | 908,8 MB | 15,1 | 12,7 | 31,9 | 23,9 |

En conversaciones punyabíes, el modelo queda a la par de IndicConformer Punjabi y SraVaani-1.0 (32,6 frente a 34,6 y 31,9 en DiarBench con inglés en inglés; ambos intervalos pareados incluyen 0), pero por detrás de la referencia nativa en las mismas muestras (38,3 frente a 28,4 y 23,9) y en punyabí leído (FLEURS 29,3 frente a 16,9 y 15,1). DiarBench contiene 200 turnos de 44 conversaciones (5.881 palabras).

## Requisitos de hardware

- VRAM/memoria estimada: 64 MB de memoria en el dispositivo de prueba (Samsung Galaxy F62 de 2021) con el fichero de 29,7 MB.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU y ejecución en dispositivo, no requiere GPU dedicada.
- Cabe en GPU de consumo: sí, con un consumo de memoria muy inferior al de cualquier GPU de consumo; también en móviles y navegadores.
- Opciones de despliegue: motor Cactus (nativo y WebAssembly), paquete `cactus-compute` de Python, binario `cactus` de línea de comandos y compilación `wasm/` para navegador.
- Latencia y throughput: aproximadamente 11 veces más rápido que el tiempo real en un Samsung Galaxy F62 de 2021; no se publican cifras de latencia ni throughput en otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER FLEURS (punyabí) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shruti Punjabi | ~56M | No disponible (audio de cualquier longitud) | 29,3 | Apache-2.0 | Hugging Face, motor Cactus |
| IndicConformer Punjabi | No disponible | No disponible | 16,9 | No disponible en la información | Hugging Face (ONNX int8) |
| SraVaani-1.0 | No disponible | No disponible | 15,1 | No disponible en la información | Hugging Face |
| Whisper small | ~244M | 30 s por ventana | 129,4 | MIT | Hugging Face, whisper.cpp |

Shruti Punjabi destaca por su tamaño reducido y su licencia permisiva, aunque su precisión en punyabí leído es inferior a la de IndicConformer Punjabi y SraVaani-1.0, que son modelos de mayor tamaño.

## Limitaciones y advertencias

- Precisión inferior a la referencia nativa en conversaciones punyabíes (38,3 frente a 28,4 y 23,9 en DiarBench) y en punyabí leído (FLEURS 29,3 frente a 16,9 y 15,1).
- Ningún hablante nativo de punyabí ha revisado la salida del modelo según la model card.
- Solo cubre punyabí e inglés; otros idiomas tienen sus propios modelos Shruti.
- El fichero fp32 en safetensors se incluye pero no ha sido probado por los autores.
- La licencia Apache-2.0 del modelo está sujeta a los términos de los datos de entrenamiento, que pueden imponer restricciones adicionales para uso comercial.
- El paquete `cactus-compute` envía recuentos de uso anónimos por defecto; debe desactivarse con `CACTUS_TELEMETRY=0`.
- Riesgo de alucinación y errores en palabras inglesas: solo el 58,7 % de las palabras inglesas se mantienen en caracteres latinos, y se documentan confusiones como brake → break.
- No se documentan sesgos específicos ni limitaciones de longitud de contexto más allá de la aceptación de audio de cualquier duración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/shruti-punjabi
- Colección de la familia Shruti: https://huggingface.co/collections/udgamlabs/shruti-6ad5f80d9d300685a6249c9b
- Modelo base Cactus Whistle: https://huggingface.co/Cactus-Compute/whistle
- Motor Cactus: https://huggingface.co/Cactus-Compute/cactus
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/udgamlabs/Shruti
- Página del modelo en Udgam Labs: https://udgamlabs.com/models/shruti/punjabi
- Código y ejemplos: https://github.com/udgamlabs/shruti/blob/main/docs/punjabi.md
- Whisper tiny: https://huggingface.co/openai/whisper-tiny
- Whisper base: https://huggingface.co/openai/whisper-base
- Whisper small: https://huggingface.co/openai/whisper-small
- Dolphin base: https://huggingface.co/DataoceanAI/dolphin-base
- Dolphin small: https://huggingface.co/DataoceanAI/dolphin-small
- IndicConformer Punjabi (int8): https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-pa-onnx
- SraVaani-1.0: https://huggingface.co/ARTPARK-IISc/SraVaani-1.0

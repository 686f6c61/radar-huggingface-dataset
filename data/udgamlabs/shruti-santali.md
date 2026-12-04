# udgamlabs/shruti-santali

## Resumen

Shruti Santali es un modelo de reconocimiento automático del habla (ASR) desarrollado por Udgam Labs, diseñado específicamente para transcribir santali escrito en ol chiki, inglés y habla mixta santali-inglés. Con aproximadamente 56 millones de parámetros, es un modelo compacto pensado para ejecutarse íntegramente en dispositivo (on-device), sin servidor y sin conexión a internet, gracias al motor Cactus y a un formato de pesos cuantizado de 29,7 MB. Forma parte de la familia Shruti, que ofrece un modelo pequeño por idioma.

El modelo parte de Shruti Hindi (de Udgam Labs), construido a su vez sobre Cactus Whistle (de Cactus Compute), ambos con licencia Apache-2.0. Udgam Labs reentrenó todos los pesos sobre habla en santali e inglés y añadió 700 piezas de vocabulario santali. El resultado es un modelo que cabe en un teléfono móvil y que, según el autor, transcribe unas 13 veces más rápido que el tiempo real en un Samsung Galaxy F62 de 2021 usando 64 MB de memoria.

Su relevancia radica en cubrir una lengua de bajos recursos como el santali con un modelo extremadamente pequeño y desplegable en navegador mediante WebAssembly, algo poco habitual en ASR de lenguas minorizadas. El autor advierte que aún no ha habido revisión por parte de hablantes nativos de santali.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (8 capas de encoder + 8 de decoder, anchura 512) |
| Parametros totales | Aproximadamente 56M (55.875.913) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio de cualquier longitud a 16 kHz (no se especifica límite en tokens) |
| Tipos de cuantizacion | Pesos 4-bit con activaciones 8-bit (formato .cact); se incluye version fp32 sin probar |
| Idiomas soportados | Santali (ol chiki), inglés y santali mezclado con inglés |
| Licencia | Apache-2.0 (sujeta a los terminos de los datos de entrenamiento) |
| Formato de pesos | .cact (motor Cactus) y .safetensors (fp32) |

## Arquitectura y entrenamiento

Shruti Santali es un transformer encoder-decoder de 8 capas en cada bloque y anchura 512, con unos 56M de parámetros. Se construye sobre Shruti Hindi, que a su vez deriva de Cactus Whistle (Apache-2.0). Udgam Labs reentrenó la totalidad de los pesos sobre habla en santali e inglés y amplió el vocabulario con 700 piezas específicas de santali.

Los datos de entrenamiento provienen de ai4bharat/IndicVoices, ARTPARK-IISc/Vaani-transcription-part y openslr/librispeech_asr. La model card no detalla el número exacto de horas ni la composición porcentual del dataset, ni menciona explícitamente el uso de RLHF o DPO. La innovación principal es la eficiencia: un archivo de 29,7 MB con pesos 4-bit y activaciones 8-bit que se ejecuta en el motor Cactus, tanto de forma nativa como en WebAssembly dentro del navegador.

## Capacidades

- Transcripción de voz a texto en santali, con salida en escritura ol chiki.
- Transcripción de inglés y de habla mixta santali-inglés, manteniendo algunas palabras inglesas en alfabeto latino.
- Detección automática del idioma de entrada (santali o inglés).
- Procesamiento de audio de cualquier duración a 16 kHz.
- Ejecución on-device sin conexión, en teléfono, portátil o navegador.
- Inferencia mediante motor Cactus en Python, línea de comandos y WebAssembly.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de conversaciones en santali en dispositivos móviles sin cobertura: el modelo funciona offline y cabe en 64 MB de memoria, lo que permite dictado y notas de voz en zonas rurales sin conectividad.
- Aplicaciones de accesibilidad en navegador: mediante la compilación WebAssembly del motor Cactus, se puede integrar la transcripción directamente en una página web sin backend, útil para subtitulado en vivo de contenido en santali.
- Digitalización de archivos orales en santali: grabaciones de campo, entrevistas o material etnográfico pueden transcribirse localmente con un modelo de 29,7 MB, reduciendo costes de infraestructura.
- Sistemas de atención ciudadana en zonas con habla mixta santali-inglés: el modelo mantiene términos ingleses en alfabeto latino, lo que facilita el procesamiento posterior de nombres propios y tecnicismos.
- Herramientas educativas para la enseñanza del ol chiki: transcripción de ejercicios orales y apoyo a la lectoescritura en esta escritura.
- Integración en aplicaciones de mensajería o asistentes de voz de bajo consumo: el tamaño reducido y la velocidad (unas 13 veces el tiempo real en un Galaxy F62) permiten transcripción en tiempo real en hardware modesto.
- Prototipado rápido de ASR para lenguas minorizadas: sirve como base para fine-tuning en variedades dialectales del santali.

## Benchmarks y rendimiento

Tasa de error de palabra (%, menor es mejor). Mismas grabaciones y mismo evaluador para todos los modelos; Shruti Santali medido en su motor on-device sobre un Mac. Fecha de medición: 3 de noviembre de 2026.

| Modelo | Tamano de archivo | IndicVoices valid | DiarBench, ingles en ingles | DiarBench, nativo |
|---|---|---|---|---|
| Shruti Santali | 29,7 MB | 40,3 | 33,0 | 33,6 |
| IndicConformer Santali (int8) | 137,7 MB | 42,6 | 35,4 | 34,2 |

El autor señala que IndicVoices valid procede de la misma fuente que los datos de entrenamiento, por lo que favorece a Shruti Santali. DiarBench es conversación real externa: 99 turnos de 28 conversaciones, 2.897 palabras de referencia, 63 de ellas en inglés, en 34 turnos. Los intervalos de confianza pareados al 95% incluyen el 0 en todas las comparaciones, por lo que no se observa una ventaja clara frente a IndicConformer Santali. IndicConformer Santali tiene menos errores de carácter en ambas pruebas (11,7% frente a 15,88%; 13,3% frente a 16,88%). En LibriSpeech test-clean, Shruti Santali obtiene 5,98 (la model card trunca el dato). El 36,5% de las 63 palabras inglesas de DiarBench se escriben en alfabeto latino; IndicConformer Santali no escribe ninguna en alfabeto latino.

## Requisitos de hardware

- VRAM/memoria estimada: unos 64 MB de memoria en inferencia con el archivo .cact de 29,7 MB.
- GPU recomendadas: no requiere GPU; el motor Cactus está pensado para CPU. Se ha medido en un Mac, un Android (Samsung Galaxy F62 de 2021) y Chrome en ese mismo teléfono.
- Cabe en cualquier GPU de consumo y en dispositivos móviles; no se especifican modelos de GPU concretos.
- Opciones de despliegue: motor Cactus (paquete Python cactus-compute, binario de línea de comandos y compilación WebAssembly), con versiones nativas para distintas plataformas.
- Latencia y throughput: aproximadamente 13 veces más rápido que el tiempo real en un Samsung Galaxy F62; no se publican cifras de latencia absoluta ni de throughput en otros equipos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | WER IndicVoices valid | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shruti Santali | ~56M | Audio de cualquier duración a 16 kHz | 40,3 | Apache-2.0 | Hugging Face, motor Cactus |
| IndicConformer Santali (int8) | No disponible (archivo de 137,7 MB) | No disponible | 42,6 | No disponible en la informacion | Hugging Face (OpenVoiceOS/ai4bharat-indicconformer-sat-onnx) |

No se dispone de datos de otros modelos comparables de ASR en santali en la información proporcionada.

## Limitaciones y advertencias

- El autor indica que ningún hablante nativo de santali ha revisado las salidas del modelo.
- La prueba de inglés es muy reducida: solo 63 palabras inglesas en 34 turnos de DiarBench.
- Los intervalos de confianza al 95% incluyen el 0 en todas las comparaciones con IndicConformer Santali, por lo que no hay evidencia de superioridad.
- IndicConformer Santali presenta menos errores de carácter en ambas pruebas (11,7% y 13,3% frente a 15,88% y 16,88%).
- IndicVoices valid comparte fuente con los datos de entrenamiento, lo que puede inflar los resultados.
- El archivo fp32 en safetensors se incluye pero no ha sido probado por el autor.
- Solo cubre santali, inglés y su mezcla; otras lenguas requieren otros modelos de la familia Shruti.
- La licencia del modelo es Apache-2.0, pero los términos de los datos de entrenamiento (IndicVoices, Vaani, LibriSpeech) pueden imponer condiciones adicionales para uso comercial.
- El paquete cactus-compute envía recuentos de uso anónimos por defecto; debe desactivarse con CACTUS_TELEMETRY=0.
- Riesgo de alucinación y de errores en nombres propios o terminología técnica no contemplada en el vocabulario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/shruti-santali
- Colección de la familia Shruti: https://huggingface.co/collections/udgamlabs/shruti-6ad5f80d9d300685a6249c9b
- Modelo base Cactus Whistle: https://huggingface.co/Cactus-Compute/whistle
- Motor Cactus: https://huggingface.co/Cactus-Compute/cactus
- Demo en Hugging Face: https://huggingface.co/spaces/udgamlabs/Shruti
- Página del modelo en Udgam Labs: https://udgamlabs.com/models/shruti/santali
- Código y ejemplos (documentación de santali): https://github.com/udgamlabs/shruti/blob/main/docs/santali.md
- Binarios del motor Cactus (release 4.1.0): https://huggingface.co/Cactus-Compute/cactus/tree/main/releases/4.1.0
- Modelo comparable IndicConformer Santali: https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-sat-onnx

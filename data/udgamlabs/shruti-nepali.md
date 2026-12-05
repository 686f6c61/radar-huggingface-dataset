# udgamlabs/shruti-nepali

## Resumen

Shruti Nepali es un modelo de reconocimiento automático del habla (ASR) desarrollado por Udgam Labs, diseñado para transcribir nepalí y inglés —incluido el habla mezclada de ambos idiomas— en dispositivos locales sin conexión a internet. Forma parte de la familia Shruti, que sigue la filosofía de un modelo pequeño por idioma, y se construye sobre Cactus Whistle (Apache-2.0) pasando por Shruti Hindi: se reentrenaron todos los pesos con voz nepalí e inglesa y se añadieron 400 piezas de vocabulario nepalí.

El modelo tiene aproximadamente 56 millones de parámetros (55.722.313; 8 capas de encoder y 8 de decoder, anchura 512) y se distribuye en un archivo de 29,7 MB con pesos de 4 bits y activaciones de 8 bits para el motor Cactus. Su propuesta de valor es clara: un único archivo que funciona en un teléfono, un portátil o un navegador mediante WebAssembly, con un consumo de memoria de unos 64 MB y una velocidad de transcripción aproximadamente 10 veces superior al tiempo real en un Samsung Galaxy F62 de 2021.

Es relevante porque cubre un idioma con poca representación en el ecosistema ASR (nepalí) y porque prioriza el despliegue offline y en el dispositivo frente a la precisión bruta. El propio autor advierte que IndicConformer Nepali está por delante en habla leída y en conversación nativa, de modo que la elección del modelo depende del requisito de despliegue (local frente a servidor) más que de una superioridad en error de palabra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (8 capas de encoder + 8 de decoder, anchura 512), basada en Cactus Whistle |
| Parametros totales | 55.722.313 (aproximadamente 56M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (acepta audio de cualquier longitud a 16 kHz) |
| Tipos de cuantizacion | Pesos de 4 bits y activaciones de 8 bits en el archivo .cact; se incluye también un archivo fp32 en safetensors (no probado por el autor) |
| Idiomas soportados | Nepalí (devanagari), inglés y nepalí mezclado con inglés |
| Licencia | Apache-2.0 (el modelo); los datos de entrenamiento tienen sus propios términos |
| Formato de pesos | .cact (motor Cactus) y .safetensors (fp32) |

## Arquitectura y entrenamiento

Shruti Nepali es un transformer encoder-decoder compacto de 8 capas por bloque y anchura 512, derivado de Cactus Whistle y de Shruti Hindi. El autor reentrenó todos los pesos sobre voz nepalí e inglesa y amplió el vocabulario con 400 piezas específicas de nepalí. El modelo consume audio de 16 kHz de cualquier duración y produce texto, con el nepalí en devanagari y las palabras inglesas en minúsculas latinas cuando se mantienen en inglés.

El entrenamiento se apoya en tres conjuntos de datos: ai4bharat/IndicVoices, ARTPARK-IISc/Vaani-transcription-part y openslr/librispeech_asr. La model card no detalla el número total de tokens ni la composición exacta del dataset, ni menciona fases de RLHF o DPO. La innovación destacable no es arquitectónica sino de despliegue: el motor Cactus (Apache-2.0) permite ejecución nativa y en WebAssembly, con cuantización agresiva a 4 bits que mantiene el archivo por debajo de 30 MB.

## Capacidades

- Reconocimiento de voz a texto en nepalí, con salida en devanagari.
- Reconocimiento de inglés y de habla mezclada nepalí-inglés (code-switching), conservando las palabras inglesas en alfabeto latino cuando corresponde.
- Detección automática del idioma, con opción de forzar el idioma (por ejemplo, `language="ne"`) para mejorar el rendimiento en nepalí.
- Procesamiento de audio de cualquier longitud a 16 kHz.
- Ejecución totalmente offline y en el dispositivo: motor nativo (Mac, Android) y WebAssembly para navegador.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo ASR puro.
- No dispone de capacidades de visión, audio generativo ni modo de razonamiento.

## Casos de uso

- Transcripción offline en aplicaciones móviles: el modelo cabe en 64 MB de memoria y corre en un Android de gama media, por lo que se puede integrar en apps de notas de voz o dictado sin enviar audio a un servidor.
- Subtitulado local de reuniones o entrevistas en nepalí: al aceptar audio de cualquier longitud y funcionar sin conexión, permite generar transcripciones en entornos con conectividad limitada o requisitos de privacidad.
- Dictado en navegador: la compilación WebAssembly del motor Cactus permite transcribir directamente en una página web, útil para formularios o herramientas educativas sin backend.
- Procesamiento de conversaciones con code-switching: el modelo mantiene el inglés en alfabeto latino, lo que facilita la lectura de transcripciones de habla mixta nepalí-inglés en contextos urbanos o técnicos.
- Archivado y búsqueda de contenido audiovisual en nepalí: transcripción por lotes en máquinas sin GPU para indexar bibliotecas de audio o vídeo.
- Asistentes de voz embebidos en dispositivos de bajo consumo: el tamaño reducido y la latencia (unas 10 veces más rápido que tiempo real en un Galaxy F62) lo hacen apto para comandos de voz locales.
- Investigación lingüística y documentación de lenguas: herramienta de bajo coste para transcribir corpus de nepalí en trabajo de campo sin infraestructura de servidor.

## Benchmarks y rendimiento

Tasa de error de palabra (WER, %, menor es mejor). Mismas grabaciones y mismo evaluador para todos los modelos; Shruti Nepali medido en su motor on-device sobre un Mac el 3 de noviembre de 2026. El tamaño es el del archivo publicado por cada autor (whisper.cpp q8_0 para Whisper).

| Modelo | Tamano de archivo | FLEURS (leido) | IndicVoices valid | DiarBench, ingles en ingles | DiarBench, nativo |
|---|---|---|---|---|---|
| Shruti Nepali | 29,7 MB | 46,0 | 27,1 | 34,0 | 40,5 |
| Whisper tiny | 43,5 MB | 270,5 | 488,6 | 308,4 | 310,5 |
| Whisper base | 81,8 MB | 200,4 | 371,4 | 287,2 | 288,3 |
| IndicConformer Nepali (int8) | 137,7 MB | 29,9 | 18,4 | 37,4 | 28,6 |
| Whisper small | 264,5 MB | 126,7 | 226,5 | 238,0 | 237,6 |

El autor advierte que IndicVoices valid procede de la misma fuente que los datos de entrenamiento (aunque con hablantes y frases reservados), por lo que favorece a Shruti Nepali. DiarBench son conversaciones reales ajenas al entrenamiento: 45 turnos de 19 conversaciones, 874 palabras de referencia, 118 de ellas en inglés. Al forzar el idioma nepalí, FLEURS mejora de 46,0 a 42,2 y ninguno de los 200 clips se transcribe íntegramente en alfabeto latino (frente a 20 de 200 en detección automática).

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el motor Cactus está pensado para CPU. Consumo de memoria de unos 64 MB en el dispositivo durante la inferencia.
- GPU recomendadas: no aplica. El modelo está diseñado para CPU y ejecución nativa o WebAssembly.
- Cabe en cualquier dispositivo de consumo: se ha medido en un Samsung Galaxy F62 de 2021, en un Mac y en Chrome sobre ese mismo teléfono.
- Opciones de despliegue: motor Cactus (paquete `cactus-compute` de Python, binario `cactus` para línea de comandos y compilación `wasm/` para navegador). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 10 veces más rápido que el tiempo real en un Galaxy F62. El autor no publica cifras de latencia absoluta ni de throughput en otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER FLEURS | WER DiarBench nativo | Licencia | Despliegue |
|---|---|---|---|---|---|---|
| Shruti Nepali | 56M | No disponible (audio de cualquier longitud) | 46,0 | 40,5 | Apache-2.0 | On-device (Cactus, nativo y WASM) |
| IndicConformer Nepali | No disponible | No disponible | 29,9 | 28,6 | No disponible en la informacion | ONNX int8, 137,7 MB |
| Whisper tiny | 39M | 30 s por ventana | 270,5 | 310,5 | MIT | whisper.cpp q8_0, 43,5 MB |
| Whisper small | 244M | 30 s por ventana | 126,7 | 237,6 | MIT | whisper.cpp q8_0, 264,5 MB |

Shruti Nepali es el más pequeño de la comparativa y el único pensado explícitamente para ejecución offline en navegador y móvil. Frente a Whisper, la mejora en WER es muy amplia en nepalí. Frente a IndicConformer Nepali, pierde en precisión (46,0 frente a 29,9 en FLEURS; 40,5 frente a 28,6 en DiarBench nativo), pero ocupa menos de una cuarta parte del archivo.

## Limitaciones y advertencias

- Precisión inferior a IndicConformer Nepali en habla leída y conversación nativa; el autor lo reconoce explícitamente y no formula ninguna afirmación de superioridad.
- La detección automática de idioma puede desviar clips de nepalí a alfabeto inglés: 20 de 200 clips en FLEURS. Se recomienda fijar `language="ne"` cuando se sepa que el audio es nepalí.
- Ningún hablante nativo de nepalí ha revisado la salida del modelo según la model card.
- El archivo fp32 en safetensors se incluye pero no ha sido probado por el autor.
- La evaluación en IndicVoices valid procede de la misma fuente que el entrenamiento, por lo que sobreestima el rendimiento real.
- Riesgo de alucinación y de errores en nombres propios, cifras y términos técnicos, habitual en modelos ASR pequeños.
- Solo cubre nepalí e inglés; otros idiomas tienen sus propios modelos Shruti.
- La licencia del modelo es Apache-2.0, pero los términos de los datos de entrenamiento (IndicVoices, Vaani, LibriSpeech) deben revisarse para uso comercial.
- El paquete `cactus-compute` envía recuentos de uso anónimos por defecto; se desactivan con `CACTUS_TELEMETRY=0`.
- Dependencia del motor Cactus: no hay soporte documentado para runtimes ASR convencionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/shruti-nepali
- Colección de la familia Shruti: https://huggingface.co/collections/udgamlabs/shruti-6ad5f80d9d300685a6249c9b
- Modelo base Cactus Whistle: https://huggingface.co/Cactus-Compute/whistle
- Motor Cactus: https://huggingface.co/Cactus-Compute/cactus
- Binarios del motor Cactus (release 4.1.0): https://huggingface.co/Cactus-Compute/cactus/tree/main/releases/4.1.0
- Demo en Hugging Face: https://huggingface.co/spaces/udgamlabs/Shruti
- Prueba en el dispositivo: https://udgamlabs.com/models/shruti/nepali
- Código y ejemplos: https://github.com/udgamlabs/shruti/blob/main/docs/nepali.md
- Whisper tiny: https://huggingface.co/openai/whisper-tiny
- Whisper base: https://huggingface.co/openai/whisper-base
- Whisper small: https://huggingface.co/openai/whisper-small
- IndicConformer Nepali (ONNX int8): https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-ne-onnx

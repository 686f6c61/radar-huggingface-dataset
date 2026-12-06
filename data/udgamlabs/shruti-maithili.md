# udgamlabs/shruti-maithili

## Resumen

Shruti Maithili es un modelo de reconocimiento automático del habla (ASR) desarrollado por Udgam Labs, diseñado para transcribir maithili y inglés —incluido el habla mezclada de ambos idiomas— en dispositivos locales sin conexión a internet. Forma parte de la familia Shruti, que sigue la filosofía de un modelo pequeño por idioma, y se construye sobre Cactus Whistle (Apache-2.0) a través de Shruti Hindi, cuyos pesos fueron reentrenados íntegramente con voz en maithili e inglés y ampliados con 400 piezas de vocabulario maithili.

El modelo tiene aproximadamente 56 millones de parámetros (55.722.313), con una arquitectura encoder-decoder de 8 capas en cada bloque y anchura 512. Se distribuye en un archivo de 29,7 MB con pesos de 4 bits y activaciones de 8 bits para el motor Cactus, lo que permite ejecutarlo en un teléfono, un portátil o un navegador. En un Samsung Galaxy F62 de 2021 transcribe unas 9 veces más rápido que en tiempo real usando 64 MB de memoria.

La relevancia del modelo reside en su enfoque en la eficiencia y la privacidad: ofrece transcripción offline de maithili en escritura devanagari, preservando las palabras en inglés en caracteres latinos cuando el modelo las mantiene en inglés. El autor declara explícitamente que no formula afirmaciones comparativas de superioridad frente a alternativas como IndicConformer Maithili; su propuesta de valor es un único archivo pequeño que funciona sin servidor ni conexión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (8 capas de encoder + 8 de decoder, anchura 512) |
| Parámetros totales | ~56M (55.722.313) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (acepta audio de cualquier longitud según la model card) |
| Tipos de cuantización | 4 bits (pesos) y 8 bits (activaciones) para el motor Cactus; incluye archivo fp32 sin probar |
| Idiomas soportados | Maithili (mai), inglés (en) y maithili mezclado con inglés |
| Licencia | Apache-2.0 (modelo); condiciones de los datos de entrenamiento en la sección de datos |
| Formato de pesos | `.cact` (29,7 MB, motor Cactus) y `.safetensors` (fp32, no probado) |

## Arquitectura y entrenamiento

Shruti Maithili es un transformer encoder-decoder de aproximadamente 56 millones de parámetros, con 8 capas en el encoder y 8 en el decoder y una anchura de 512. Se construye sobre Cactus Whistle (Apache-2.0) de Cactus Compute, pasando por Shruti Hindi: Udgam Labs reentrenó todos los pesos con voz en maithili e inglés y añadió 400 piezas de vocabulario maithili. El modelo acepta audio de 16 kHz de cualquier longitud y produce texto, con el maithili en devanagari y las palabras en inglés en minúsculas latinas cuando el modelo las conserva en inglés.

Los datos de entrenamiento provienen de ai4bharat/IndicVoices, ARTPARK-IISc/Vaani-transcription-part y openslr/librispeech_asr. La model card no detalla el número de tokens de audio ni la composición exacta del dataset, ni menciona si hubo RLHF o DPO. La innovación técnica destacable es la eficiencia: pesos de 4 bits y activaciones de 8 bits en un archivo de 29,7 MB que se ejecuta con el motor Cactus (Apache-2.0), disponible de forma nativa y en WebAssembly, lo que permite inferencia en navegador y en dispositivos móviles sin servidor.

## Capacidades

- Transcripción de voz a texto en maithili, con salida en escritura devanagari.
- Transcripción de inglés y de habla mezclada maithili-inglés, manteniendo las palabras en inglés en caracteres latinos cuando el modelo las conserva en inglés.
- Detección automática del idioma de entrada (maithili o inglés) según la model card.
- Procesamiento de audio de 16 kHz de cualquier longitud.
- Ejecución offline y on-device: motor nativo y WebAssembly, sin servidor ni conexión a internet.
- Inferencia en navegador mediante la compilación WebAssembly del motor Cactus.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción offline en dispositivos móviles: la aplicación integra el archivo `.cact` de 29,7 MB con el motor Cactus nativo y transcribe voz en maithili sin conexión, útil en zonas con conectividad limitada. En un Galaxy F62 de 2021 se midió unas 9 veces más rápido que en tiempo real con 64 MB de memoria.
- Privacidad en la captura de voz: al ejecutarse en el propio dispositivo, el audio no sale del terminal, lo que resulta adecuado para entornos sanitarios, legales o administrativos que manejan conversaciones sensibles en maithili.
- Transcripción en navegador: la build WebAssembly del motor Cactus permite transcribir dentro de una página web sin backend, por ejemplo en formularios de accesibilidad o herramientas de dictado para hablantes de maithili.
- Documentación de reuniones bilingües: el modelo transcribe habla mezclada maithili-inglés conservando las palabras inglesas en caracteres latinos, lo que facilita actas y notas de reuniones donde se alternan ambos idiomas.
- Subtitulado y archivado de contenido audiovisual en maithili: se puede procesar audio de cualquier longitud para generar transcripciones en devanagari destinadas a archivos culturales o medios regionales.
- Asistentes de voz de bajo consumo: con 56M de parámetros y 64 MB de memoria en inferencia, el modelo cabe en dispositivos con recursos limitados para dictado o comandos de voz en maithili.
- Investigación lingüística y de ASR de bajos recursos: sirve como punto de partida para experimentos con maithili y code-switching, dado su tamaño reducido y su licencia Apache-2.0.

## Benchmarks y rendimiento

Word error rate (%, menor es mejor), mismos clips y mismo scorer para todos los modelos; Shruti Maithili medido en su motor on-device en un Mac el 3 de noviembre de 2026.

| Modelo | Tamaño de archivo | IndicVoices valid | DiarBench, inglés en inglés | DiarBench, nativo |
|---|---|---|---|---|
| Shruti Maithili | 29,7 MB | 42,5 | 45,7 | 51,2 |
| IndicConformer Maithili (int8) | 137,7 MB | 39,3 | 46,9 | 40,2 |

El autor advierte que IndicVoices valid es el split reservado de IndicVoices, con hablantes fuera del entrenamiento y frases bloqueadas, pero de la misma fuente que los datos de entrenamiento, por lo que favorece al modelo. DiarBench es conversación real externa: 54 turnos de 15 conversaciones, 727 palabras de referencia, 109 de ellas en inglés, en 30 turnos. La columna "inglés en inglés" puntúa contra referencias que escriben las palabras inglesas en caracteres latinos; la columna nativa puntúa contra referencias que las escriben en devanagari.

Intervalos pareados del 95% (Shruti Maithili menos el otro modelo, en puntos de WER; un intervalo que incluye 0 indica que no hay ventaja en ningún sentido):

- Frente a IndicConformer Maithili: IndicVoices valid +1,01 a +5,73 por clip; DiarBench nativo +6,67 a +14,77 por clip, +6,62 a +14,84 por conversación, +6,12 a +15,56 ignorando la escritura; DiarBench inglés en inglés -6,29 a +3,88 por clip, -5,54 a +3,23 por conversación, -2,81 a +7,26 ignorando la escritura.

## Requisitos de hardware

- Memoria en inferencia: 64 MB según la medición del autor en un Samsung Galaxy F62 de 2021 con el motor nativo.
- VRAM estimada: no aplica en el sentido habitual; el modelo está pensado para ejecución en CPU y entornos embebidos. No se dispone de cifras de VRAM para GPU.
- GPU recomendadas: no disponible; el motor Cactus está orientado a ejecución nativa y WebAssembly, no se documentan requisitos de GPU.
- Cabe en GPU consumer: no disponible; el modelo cabe en dispositivos móviles y navegadores, que es su objetivo declarado.
- Opciones de despliegue: motor Cactus (Apache-2.0) nativo y WebAssembly; paquete Python `cactus-compute`; binario `cactus` por plataforma; build `wasm/` para navegador.
- Latencia y throughput: aproximadamente 9 veces más rápido que tiempo real en un Samsung Galaxy F62 de 2021 con el motor nativo; no se publican cifras de latencia por clip ni de throughput en otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Tamaño de archivo | WER IndicVoices valid | Disponibilidad |
|---|---|---|---|---|---|---|
| Shruti Maithili | ~56M | No disponible (audio de cualquier longitud) | Apache-2.0 | 29,7 MB | 42,5 | Hugging Face, motor Cactus nativo y WASM |
| IndicConformer Maithili (int8) | No disponible | No disponible | No disponible | 137,7 MB | 39,3 | Hugging Face (ONNX) |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada. La comparación con IndicConformer Maithili es la única publicada por el autor, que además declara no formular una afirmación de superioridad: IndicConformer gana en IndicVoices valid (39,3 frente a 42,5) y en DiarBench nativo (40,2 frente a 51,2), mientras que en DiarBench con inglés en inglés el intervalo incluye el 0 (45,7 frente a 46,9), sin ventaja clara en ningún sentido.

## Limitaciones y advertencias

- El autor declara explícitamente que no formula ninguna afirmación comparativa de superioridad frente a IndicConformer Maithili.
- Ningún lector nativo de maithili ha revisado todavía la salida del modelo, según la model card.
- IndicVoices valid procede de la misma fuente que los datos de entrenamiento, por lo que favorece al modelo; DiarBench es la única evaluación externa.
- El modelo solo cubre maithili, inglés y la mezcla de ambos; otros idiomas tienen sus propios modelos Shruti.
- Riesgo de alucinación y errores de transcripción: el WER es de 42,5 en IndicVoices valid y de 45,7-51,2 en DiarBench, lo que implica una tasa de error elevada para producción sin revisión humana.
- El archivo fp32 en safetensors se incluye pero no ha sido probado por el autor.
- La licencia del modelo es Apache-2.0, pero las condiciones de los datos de entrenamiento (IndicVoices, Vaani, LibriSpeech) deben consultarse en la sección de datos de la model card.
- El paquete `cactus-compute` envía recuentos anónimos de uso por defecto; se desactiva con `CACTUS_TELEMETRY=0`.
- Las líneas de ejemplo de la model card fueron leídas por voces sintéticas de bibliotecas hindi, no por hablantes nativos de maithili.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/shruti-maithili
- Colección de la familia Shruti: https://huggingface.co/collections/udgamlabs/shruti-6ad5f80d9d300685a6249c9b
- Modelo base Cactus Whistle: https://huggingface.co/Cactus-Compute/whistle
- Motor Cactus: https://huggingface.co/Cactus-Compute/cactus
- Releases del binario Cactus: https://huggingface.co/Cactus-Compute/cactus/tree/main/releases/4.1.0
- Demo en Hugging Face: https://huggingface.co/spaces/udgamlabs/Shruti
- Página del modelo en Udgam Labs: https://udgamlabs.com/models/shruti/maithili
- Código y ejemplos: https://github.com/udgamlabs/shruti/blob/main/docs/maithili.md
- IndicConformer Maithili (comparativa): https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-mai-onnx

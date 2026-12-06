# udgamlabs/shruti-bodo

## Resumen

Shruti Bodo es un modelo de reconocimiento automático del habla (ASR) desarrollado por Udgam Labs, un laboratorio independiente. Se trata de un modelo encoder-decoder de aproximadamente 56 millones de parámetros (55.722.313, con 8 capas de encoder y 8 de decoder, anchura 512) especializado en bodo, una lengua sino-tibetana hablada principalmente en Assam (India), y en inglés, incluyendo el cambio de código (code-switching) entre ambas lenguas. Forma parte de la familia Shruti, que agrupa un modelo pequeño por idioma, y se construye sobre Cactus Whistle (Apache-2.0) a través de Shruti Hindi, con un reentrenamiento completo de pesos sobre habla bodo e inglesa y la incorporación de 400 piezas de vocabulario bodo.

El modelo resuelve un problema concreto: la transcripción de conversaciones bodo con mezcla de inglés en dispositivos sin conexión. Su propuesta central es el tamaño: un único archivo de 29,7 MB con pesos de 4 bits y activaciones de 8 bits para el motor Cactus, frente a los 137,7 MB del modelo de referencia IndicConformer Bodo. Según la model card, en conversaciones bodo reales comete aproximadamente un 27 % menos de errores que IndicConformer Bodo cuando se evalúa la escritura del inglés en letras latinas, aunque pierde frente a este cuando la referencia es nativa (inglés en devanagari) y en el split de validación de IndicVoices.

La relevancia actual del modelo está en su orientación a la inferencia en el dispositivo: se ejecuta en teléfonos, portátiles y navegadores mediante el motor Cactus, con compilación nativa y WebAssembly, sin servidor ni conexión a internet. En un Samsung Galaxy F62 de 2021 transcribe aproximadamente 11 veces más rápido que el tiempo real usando 64 MB de memoria. La salida del bodo se produce en escritura devanagari y aproximadamente la mitad de las palabras inglesas se mantienen en letras latinas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder (8 capas de encoder + 8 de decoder, anchura 512), basada en Cactus Whistle |
| Parametros totales | Aproximadamente 56M (55.722.313) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (acepta audio de 16 kHz de cualquier longitud) |
| Tipos de cuantizacion | Pesos de 4 bits y activaciones de 8 bits en el archivo `.cact`; se incluye un archivo fp32 sin probar |
| Idiomas soportados | Bodo (brx) e inglés (en), incluido bodo mezclado con inglés |
| Licencia | Apache-2.0 (sujeta a los términos de los datos de entrenamiento) |
| Formato de pesos | `.cact` (motor Cactus), 29,7 MB; `.safetensors` en fp32 incluido |

## Arquitectura y entrenamiento

Shruti Bodo es un transformer encoder-decoder de pequeño tamaño: 8 capas de encoder y 8 de decoder con anchura 512, lo que suma unos 55,7 millones de parámetros. Deriva de Cactus Whistle (Apache-2.0) a través de Shruti Hindi, el modelo de la misma familia para hindi. El proceso de adaptación consistió en reentrenar todos los pesos sobre habla bodo e inglesa y ampliar el vocabulario con 400 piezas específicas de bodo. El modelo acepta audio de 16 kHz de cualquier duración y produce texto, con el bodo en escritura devanagari y las palabras inglesas en minúsculas latinas cuando el modelo decide mantenerlas en inglés.

Los datos de entrenamiento declarados son ai4bharat/IndicVoices y openslr/librispeech_asr. La model card no detalla el número total de tokens ni la composición exacta del dataset, ni menciona explícitamente fases de RLHF o DPO. La innovación técnica destacable no está en la arquitectura sino en el empaquetado y el runtime: cuantización a 4 bits de pesos y 8 bits de activaciones para el motor Cactus, con compilación nativa y WebAssembly, que permite inferencia totalmente offline en dispositivos de gama media y en el navegador.

## Capacidades

- Reconocimiento automático del habla (speech-to-text) para bodo e inglés, incluido el cambio de código entre ambas lenguas en una misma intervención.
- Detección automática del idioma: no es necesario indicar si el audio es bodo o inglés.
- Salida en escritura devanagari para el bodo y en letras latinas para aproximadamente la mitad de las palabras inglesas (50,4 % de las 409 palabras inglesas de DiarBench).
- Entrada de audio de 16 kHz de cualquier longitud.
- Inferencia en el dispositivo sin conexión: motor Cactus nativo (Mac, Android) y WebAssembly (navegador).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de conversaciones bodo-inglés en zonas con conectividad limitada: el modelo funciona sin internet y sin servidor, por lo que puede desplegarse en teléfonos Android de gama media para transcribir entrevistas o reuniones en Assam directamente en el dispositivo.
- Subtitulado y actas de reuniones con code-switching: al mantener aproximadamente la mitad de las palabras inglesas en letras latinas y el bodo en devanagari, la salida es legible para hablantes bilingües sin necesidad de transliteración manual.
- Aplicaciones web de accesibilidad lingüística: la compilación WebAssembly permite integrar la transcripción en una página web sin backend, útil para servicios públicos o educativos que deban atender a hablantes de bodo.
- Digitalización de archivos orales: el modelo puede procesar audio de cualquier longitud en local para transcribir grabaciones de campo, entrevistas etnográficas o material docente, sin enviar datos sensibles a la nube.
- Asistentes de voz embebidos: con 64 MB de memoria y una velocidad aproximada de 11 veces el tiempo real en un Samsung Galaxy F62, es viable como motor de dictado o de comandos por voz en aplicaciones móviles.
- Investigación lingüística sobre bodo: sirve como herramienta de transcripción rápida para corpus de habla bodo con préstamos ingleses, con la advertencia de que ningún hablante nativo ha revisado aún la salida.
- Prototipado de pipelines ASR multilingües: al formar parte de la familia Shruti, un mismo motor Cactus puede alojar varios modelos por idioma, lo que simplifica el despliegue de una solución multilingüe en un único runtime.

## Benchmarks y rendimiento

Tasa de error de palabra (WER, %, menor es mejor). Mismos clips y mismo evaluador para todos los modelos; Shruti Bodo medido en su motor en dispositivo sobre un Mac, el 3 de noviembre de 2026. El tamaño es el del archivo publicado por cada autor.

| Modelo | Tamano de archivo | IndicVoices valid | DiarBench, ingles en ingles | DiarBench, nativo |
|---|---|---|---|---|
| Shruti Bodo | 29,7 MB | 34,5 | 39,9 | 51,5 |
| IndicConformer Bodo (int8) | 137,7 MB | 28,6 | 55,0 | 46,9 |

Interpretación según la model card: IndicVoices valid es el split de validación propio de IndicVoices, con hablantes excluidos del entrenamiento y frases bloqueadas, pero de la misma fuente que los datos de entrenamiento, por lo que favorece al modelo. DiarBench es conversación real ajena a esa fuente: 112 turnos de 25 conversaciones, 1.592 palabras de referencia, 409 de ellas inglesas, en 97 turnos. La columna "inglés en inglés" puntúa contra referencias que escriben las palabras inglesas en letras latinas, y las palabras inglesas solo cuentan si están escritas en letras inglesas; la columna "nativo" puntúa contra referencias que escriben esas palabras inglesas en devanagari.

Intervalos de confianza pareados del 95 % (Shruti Bodo menos el otro modelo, en puntos de WER; 1.000 remuestreos de clips, y "por conversación" remuestrea conversaciones completas). Un valor negativo indica menos errores de Shruti Bodo:

- Frente a IndicConformer Bodo: IndicVoices valid +3,47 a +8,51 por clip; DiarBench nativo +1,77 a +7,65 por clip, +1,28 a +8,03 por conversación y +2,62 a +8,40 ignorando la escritura; DiarBench inglés en inglés -19,42 a -10,63 por clip, -19,89 a -10,54 por conversación y -17,42 a -8,43 ignorando la escritura.
- El 50,4 % de las 409 palabras inglesas de DiarBench se escriben en letras inglesas en 112 turnos; IndicConformer Bodo no escribe ninguna.

## Requisitos de hardware

- VRAM estimada: el archivo `.cact` ocupa 29,7 MB; la model card indica un uso de 64 MB de memoria en un Samsung Galaxy F62 durante la inferencia.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU y para ejecución en dispositivo. No requiere GPU dedicada.
- Cabe en cualquier GPU de consumo y en teléfonos de gama media; el ejemplo medido es un Samsung Galaxy F62 de 2021.
- Opciones de despliegue: motor Cactus (paquete `cactus-compute` en Python, binario `cactus` para línea de comandos y compilación WebAssembly para navegador). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 11 veces más rápido que el tiempo real en un Samsung Galaxy F62 con 64 MB de memoria. No se publican cifras de latencia absoluta ni de throughput en otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER DiarBench (ingles en ingles) | WER IndicVoices valid | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Shruti Bodo | ~56M | No disponible (audio de cualquier longitud) | 39,9 | 34,5 | Apache-2.0 | Hugging Face, motor Cactus |
| IndicConformer Bodo (int8) | No disponible (archivo de 137,7 MB) | No disponible | 55,0 | 28,6 | No disponible en la informacion proporcionada | Hugging Face (OpenVoiceOS/ai4bharat-indicconformer-brx-onnx) |

No se dispone de datos de otros modelos comparables de ASR para bodo en la información proporcionada. La comparación con IndicConformer Bodo es la única medición publicada por el autor, con las salvedades de intervalos de confianza descritas en la sección de benchmarks.

## Limitaciones y advertencias

- La salida no ha sido revisada por ningún hablante nativo de bodo; el ejemplo de la model card proviene de un clip leído por una voz sintética, no de habla real.
- El modelo pierde frente a IndicConformer Bodo en IndicVoices valid (+3,47 a +8,51 puntos de WER) y en DiarBench con referencia nativa (+1,77 a +7,65 por clip), es decir, cuando se espera el inglés escrito en devanagari.
- Solo cubre bodo e inglés; otros idiomas requieren sus propios modelos de la familia Shruti.
- Riesgo de alucinación y de errores en palabras inglesas: solo el 50,4 % de las palabras inglesas de DiarBench se escriben en letras latinas, y la decisión de script puede no coincidir con la convención del usuario.
- La licencia del modelo es Apache-2.0, pero los términos de los datos de entrenamiento (IndicVoices, LibriSpeech) pueden imponer restricciones adicionales para uso comercial; deben revisarse antes de producción.
- El archivo fp32 incluido no ha sido probado por el autor.
- El paquete `cactus-compute` envía recuentos de uso anónimos por defecto; debe definirse `CACTUS_TELEMETRY=0` para desactivarlos.
- No se documentan resultados en otros conjuntos de evaluación ni comparaciones con modelos de ASR multilingües de mayor tamaño.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/shruti-bodo
- Colección de la familia Shruti: https://huggingface.co/collections/udgamlabs/shruti-6ad5f80d9d300685a6249c9b
- Modelo base Cactus Whistle: https://huggingface.co/Cactus-Compute/whistle
- Motor Cactus: https://huggingface.co/Cactus-Compute/cactus
- Releases del binario Cactus: https://huggingface.co/Cactus-Compute/cactus/tree/main/releases/4.1.0
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/udgamlabs/Shruti
- Página del modelo en udgamlabs.com: https://udgamlabs.com/models/shruti/bodo
- Código y ejemplos (documentación de bodo): https://github.com/udgamlabs/shruti/blob/main/docs/bodo.md
- Modelo de referencia IndicConformer Bodo: https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-brx-onnx

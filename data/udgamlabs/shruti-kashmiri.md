# udgamlabs/shruti-kashmiri

## Resumen

Shruti Kashmiri es un modelo de reconocimiento automático del habla (ASR) desarrollado por Udgam Labs, diseñado específicamente para transcribir kashmiri en escritura perso-árabe y inglés, incluyendo habla con mezcla de idiomas (code-switching). Con aproximadamente 56 millones de parámetros, es un modelo compacto pensado para ejecutarse íntegramente en el dispositivo, sin servidor ni conexión a internet, empaquetado en un único archivo de 29,7 MB con pesos cuantizados a 4 bits y activaciones de 8 bits para el motor Cactus.

El modelo forma parte de la familia Shruti (un modelo pequeño por idioma) y se construye sobre Cactus Whistle, pasando por Shruti Hindi como modelo base: se reentrenaron todos los pesos con habla kashmiri e inglesa y se añadieron 700 piezas de vocabulario kashmiri. Su relevancia radica en ofrecer ASR offline en un idioma de bajos recursos como el kashmiri, con un tamaño que cabe en un teléfono móvil y un motor que funciona tanto de forma nativa como en WebAssembly dentro del navegador.

La arquitectura es un modelo de secuencia a secuencia de tipo encoder-decoder con 8 capas de encoder y 8 de decoder y anchura 512. En una prueba con un Samsung Galaxy F62 de 2021 transcribe aproximadamente 9 veces más rápido que el tiempo real usando 64 MB de memoria. La licencia del modelo es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder (8 capas encoder + 8 capas decoder, anchura 512) |
| Parametros totales | ~56M (55.875.913) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (audio de cualquier longitud como entrada) |
| Tipos de cuantizacion | Pesos 4 bits y activaciones 8 bits (formato .cact); incluye archivo fp32 sin probar |
| Idiomas soportados | Kashmiri (perso-árabe), inglés y kashmiri mezclado con inglés |
| Licencia | Apache-2.0 (modelo); condiciones de los datos de entrenamiento aparte |
| Formato de pesos | .cact (motor Cactus) y .safetensors (fp32) |

## Arquitectura y entrenamiento

Shruti Kashmiri es un transformer encoder-decoder de aproximadamente 56 millones de parámetros, con 8 capas en el encoder y 8 en el decoder y una anchura de 512. Se construye sobre Cactus Whistle (Apache-2.0) a través de Shruti Hindi: se reentrenaron todos los pesos sobre habla kashmiri e inglesa y se añadieron 700 piezas de vocabulario específicas del kashmiri. La entrada es audio de 16 kHz de cualquier duración y la salida es texto, con kashmiri en escritura perso-árabe y palabras inglesas en minúsculas latinas cuando el modelo las mantiene en inglés.

Los datos de entrenamiento provienen de ai4bharat/IndicVoices, ARTPARK-IISc/Vaani-transcription-part y openslr/librispeech_asr. El modelo se distribuye en un archivo .cact de 29,7 MB con pesos a 4 bits y activaciones a 8 bits para el motor Cactus, e incluye además un archivo en precisión completa (safetensors, fp32) que el autor indica no haber probado. La innovación principal es la eficiencia: un único archivo que ejecuta ASR bilingüe en dispositivo, con motor nativo y WebAssembly, sin dependencia de servidor.

## Capacidades

- Transcripción de voz a texto en kashmiri con salida en escritura perso-árabe.
- Transcripción de inglés y de habla mixta kashmiri-inglés (code-switching), manteniendo palabras inglesas en letras latinas cuando corresponde.
- Detección automática del idioma de la entrada (kashmiri o inglés).
- Procesamiento de audio de 16 kHz de cualquier longitud.
- Ejecución completamente offline y en dispositivo, sin servidor ni conexión a internet.
- Funcionamiento en navegador mediante compilación WebAssembly del motor Cactus.
- No inventa palabras en silencio: 0 palabras generadas en 100 clips silenciosos según el autor.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción offline en dispositivos móviles: el modelo cabe en un teléfono y transcribe a unas 9 veces el tiempo real en un Galaxy F62 con 64 MB de memoria, útil para aplicaciones de notas de voz sin conectividad.
- Aplicaciones web de dictado en navegador: la compilación WebAssembly del motor Cactus permite integrar la transcripción en una página web sin backend, como demuestra la página de udgamlabs.com.
- Documentación de habla kashmiri en contextos de bajos recursos: permite digitalizar audio en perso-árabe donde hay pocos modelos disponibles y de tamaño reducido.
- Transcripción de conversaciones con mezcla de inglés: adecuado para hablantes que intercalan términos ingleses, ya que mantiene esas palabras en letras latinas.
- Herramientas de accesibilidad en dispositivos sin internet: subtitulado o dictado local en entornos con conectividad limitada o requisitos de privacidad.
- Procesamiento por lotes en hardware modesto: su tamaño de 29,7 MB y bajo consumo de memoria permiten ejecutarlo en portátiles o sistemas embebidos para transcribir archivos de audio.
- Integración en pipelines de investigación lingüística del kashmiri: sirve como base para anotación automática de corpus, con la cautela de que ningún hablante nativo ha revisado aún las salidas.

## Benchmarks y rendimiento

Tasa de error de palabras (%, menor es mejor), mismos clips y mismo evaluador para todos los modelos; Shruti Kashmiri medido en su motor en dispositivo sobre un Mac, el 3 de noviembre de 2026.

| Modelo | Tamano de archivo | IndicVoices valid | DiarBench |
|---|---|---|---|
| Shruti Kashmiri | 29,7 MB | 43,0 | 56,4 |
| IndicConformer Kashmiri (int8) | 137,7 MB | 48,7 | 58,2 |

Datos adicionales aportados por el autor:

| Metrica | Resultado |
|---|---|
| IndicVoices valid, diferencia frente a IndicConformer (por clip) | -8,39 a -3,17 puntos |
| DiarBench nativo, diferencia frente a IndicConformer (por clip) | -7,93 a +4,45 puntos |
| DiarBench nativo, diferencia frente a IndicConformer (por conversación) | -9,08 a +3,85 puntos |
| Palabras inglesas escritas en letras latinas (IndicVoices valid) | 75,6% (303 palabras) |
| LibriSpeech test-clean (inglés) | 6,08 |
| Silencio (100 clips) | 0 palabras inventadas |

El autor advierte que IndicVoices valid comparte fuente con los datos de entrenamiento y favorece al modelo, y que DiarBench (32 turnos, 748 palabras de referencia, ninguna en inglés) es demasiado pequeño para confirmar o descartar una ventaja, ya que su intervalo incluye 0.

## Requisitos de hardware

- VRAM/memoria estimada: 64 MB de memoria en el ejemplo medido en un Samsung Galaxy F62.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU y ejecución en dispositivo.
- Cabe en GPU de consumo: sí, por su tamaño de 29,7 MB y ~56M de parámetros; cualquier GPU moderna es sobrada.
- Opciones de despliegue: motor Cactus (nativo y WebAssembly), paquete Python `cactus-compute`, binario `cactus` de línea de comandos y build wasm para navegador.
- Latencia y throughput: aproximadamente 9 veces más rápido que el tiempo real en un Samsung Galaxy F62 de 2021; mediciones en Mac, Android y Chrome de ese teléfono.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IndicVoices valid (WER) | DiarBench (WER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Shruti Kashmiri | ~56M | No disponible | 43,0 | 56,4 | Apache-2.0 | Hugging Face, motor Cactus |
| IndicConformer Kashmiri (int8) | No disponible | No disponible | 48,7 | 58,2 | No disponible en la informacion | Hugging Face (ONNX) |
| Shruti Hindi (modelo base) | ~56M (familia Shruti) | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face |

El autor menciona que existen otros modelos de habla kashmiri que no ha medido; no se dispone de datos comparativos adicionales.

## Limitaciones y advertencias

- Ningún hablante nativo de kashmiri ha revisado aún las salidas del modelo, según el autor.
- El resultado principal en IndicVoices valid procede de un conjunto que comparte fuente con los datos de entrenamiento y favorece al modelo; en errores de carácter IndicConformer Kashmiri es mejor en ese conjunto (15,71% frente a 23,16%).
- La comparación en DiarBench se basa en solo 32 turnos y 748 palabras de referencia, sin inglés, y su intervalo de confianza incluye 0, por lo que no confirma una ventaja.
- El conjunto DiarBench no contiene inglés, así que no evalúa el comportamiento de code-switching.
- Solo cubre kashmiri e inglés; otros idiomas requieren sus propios modelos Shruti.
- El archivo en precisión completa (safetensors, fp32) está incluido pero no ha sido probado por el autor.
- El paquete `cactus-compute` envía recuentos de uso anónimos por defecto; debe configurarse `CACTUS_TELEMETRY=0` para desactivarlo.
- La licencia Apache-2.0 cubre el modelo, pero las condiciones de los datos de entrenamiento deben consultarse por separado.
- Riesgo de alucinación en audio no silencioso no cuantificado más allá de la prueba de silencio (0 palabras en 100 clips).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/shruti-kashmiri
- Colección de la familia Shruti: https://huggingface.co/collections/udgamlabs/shruti-6ad5f80d9d300685a6249c9b
- Modelo base Cactus Whistle: https://huggingface.co/Cactus-Compute/whistle
- Motor Cactus: https://huggingface.co/Cactus-Compute/cactus
- Releases del binario Cactus: https://huggingface.co/Cactus-Compute/cactus/tree/main/releases/4.1.0
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/udgamlabs/Shruti
- Página del modelo en udgamlabs.com: https://udgamlabs.com/models/shruti/kashmiri
- Código y ejemplos: https://github.com/udgamlabs/shruti/blob/main/docs/kashmiri.md
- IndicConformer Kashmiri (ONNX): https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-ks-onnx

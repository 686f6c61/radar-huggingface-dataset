# udgamlabs/shruti-sindhi

## Resumen

Shruti Sindhi es un modelo de reconocimiento automático del habla (ASR) desarrollado por Udgam Labs, orientado a la transcripción de sindhi —escrito en devanagari— y de inglés, incluyendo escenarios de cambio de código (code-switching) entre ambas lenguas. Con aproximadamente 56 millones de parámetros, forma parte de la familia Shruti, que sigue la filosofía de un modelo pequeño por idioma. Su propuesta central es la eficiencia extrema: un único archivo de 29,7 MB en cuantización de 4 bits que se ejecuta íntegramente en el dispositivo, sin servidor ni conexión a internet, tanto de forma nativa como en WebAssembly dentro del navegador.

El modelo se construye sobre Shruti Hindi, que a su vez deriva de Cactus Whistle (Apache-2.0) de Cactus Compute. Udgam Labs reentrenó todos los pesos con voz en sindhi e inglés y añadió 400 piezas de vocabulario específicas del sindhi. La arquitectura es un transformer encoder-decoder de 8 capas en cada bloque y anchura 512, con entrada de audio a 16 kHz de cualquier duración y salida de texto.

Su relevancia actual reside en demostrar que un modelo ASR de calidad razonable para una lengua de bajos recursos puede caber en 30 MB y funcionar de forma offline en un teléfono móvil, transcribiendo unas 11 veces más rápido que el tiempo real con 64 MB de memoria en un Samsung Galaxy F62 de 2021. Ahora bien, el propio autor advierte que no reclama superioridad comparativa frente a alternativas como IndicConformer Sindhi, y que la salida en devanagari no es utilizable por lectores de sindhi en escritura perso-árabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (8 capas encoder + 8 capas decoder, anchura 512) |
| Parametros totales | 55.722.313 (aprox. 56M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Audio de cualquier duración (sin límite declarado); contexto de texto no especificado |
| Tipos de cuantizacion | Pesos 4 bits y activaciones 8 bits (formato .cact); incluye archivo fp32 sin probar |
| Idiomas soportados | Sindhi (en devanagari), inglés, y sindhi mezclado con inglés |
| Licencia | Apache-2.0 (sujeta a los términos de los datos de entrenamiento) |
| Formato de pesos | .cact (motor Cactus), safetensors (fp32) |

## Arquitectura y entrenamiento

Shruti Sindhi es un transformer encoder-decoder compacto, con 8 capas de encoder y 8 de decoder y una anchura de 512 dimensiones, que suma unos 55,7 millones de parámetros. Procesa audio de entrada a 16 kHz de duración arbitraria y genera texto. Se inicializa desde Shruti Hindi y se reentrena por completo con voz en sindhi e inglés, ampliando el vocabulario en 400 piezas específicas del sindhi. La inferencia se realiza mediante el motor Cactus (Apache-2.0), disponible de forma nativa y en WebAssembly, lo que permite ejecución en Mac, Android y navegador.

Los datos de entrenamiento provienen de tres fuentes: ai4bharat/IndicVoices, ARTPARK-IISc/Vaani-transcription-part y openslr/librispeech_asr. No se detalla en la información disponible el número total de tokens ni la composición exacta del corpus, ni si hubo fases de RLHF o DPO (poco habituales en ASR). La innovación técnica principal no está en la arquitectura, sino en el empaquetado: cuantización a 4 bits de pesos y 8 bits de activaciones que reduce el modelo a 29,7 MB, junto con un motor de inferencia ligero que lo hace viable en dispositivos de gama media sin conexión.

## Capacidades

- Reconocimiento automático del habla para sindhi (salida en devanagari) e inglés.
- Manejo de cambio de código sindhi-inglés, manteniendo palabras inglesas en caracteres latinos cuando corresponde (por ejemplo, "biodata" o "photo").
- Detección automática del idioma de la entrada (sindhi o inglés) sin configuración previa.
- Transcripción de audio de cualquier duración a 16 kHz.
- Ejecución totalmente offline y en el dispositivo, sin servidor ni internet.
- Funcionamiento en navegador mediante WebAssembly.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio generativo ni modo de razonamiento explícito; es un modelo ASR puro.

## Casos de uso

- Transcripción offline en dispositivos móviles: la aplicación puede convertir voz a texto en un teléfono Android sin conexión, gracias a los 29,7 MB del archivo y al uso de 64 MB de memoria medido en un Galaxy F62.
- Herramientas de accesibilidad para hablantes de sindhi: subtitulado en tiempo real de conversaciones o clases, con la ventaja de que el modelo transcribe aproximadamente 11 veces más rápido que el tiempo real en hardware modesto.
- Aplicaciones web sin backend: integración mediante WebAssembly en una página que transcribe audio localmente, evitando enviar grabaciones a servidores externos y reduciendo costes de infraestructura.
- Documentación de reuniones bilingües sindhi-inglés: el modelo conserva términos ingleses en latín dentro de una transcripción en devanagari, útil en entornos profesionales donde se mezclan ambas lenguas.
- Digitalización de notas de voz en zonas con conectividad limitada: al no requerir internet, resulta adecuado para trabajo de campo, ONG o entornos rurales.
- Prototipado rápido de pipelines ASR: su pequeño tamaño y su licencia Apache-2.0 permiten incrustarlo en aplicaciones de escritorio o sistemas embebidos para pruebas de concepto sin infraestructura GPU.

## Benchmarks y rendimiento

Tasa de error de palabras (WER, %, menor es mejor), medidos el 3 de noviembre de 2026 con los mismos clips y el mismo evaluador para cada modelo; Shruti Sindhi ejecutado en su motor on-device sobre un Mac.

| Modelo | Tamano de archivo | IndicVoices valid | DiarBench, ingles en ingles | DiarBench, nativo |
|---|---|---|---|---|
| Shruti Sindhi | 29,7 MB | 33,0 | 34,2 | 38,0 |
| IndicConformer Sindhi (int8) | 137,7 MB | 33,1 | 38,7 | 35,8 |

El autor advierte que IndicVoices valid comparte fuente con los datos de entrenamiento, por lo que favorece al modelo, y que DiarBench consta solo de 27 turnos de 17 conversaciones (971 palabras de referencia, 51 en inglés en 12 turnos). Los intervalos de confianza pareados al 95 % (Shruti Sindhi menos el otro modelo) incluyen el cero en varios casos, por lo que no se puede afirmar una ventaja clara. Whisper no aparece en la tabla porque apenas produce devanagari en estos conjuntos.

## Requisitos de hardware

- VRAM/memoria estimada: unos 64 MB de memoria en inferencia según la medición del autor en un Samsung Galaxy F62 de 2021.
- GPU recomendadas: no requiere GPU; funciona en CPU. No se especifican modelos de GPU porque el diseño está orientado a dispositivos.
- Cabe en cualquier GPU de consumo e incluso en dispositivos móviles y navegadores; no necesita A100, H100 ni RTX 4090.
- Opciones de despliegue: motor Cactus (nativo y WebAssembly), paquete Python `cactus-compute`, binario de línea de comandos `cactus` y build wasm para navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 11 veces más rápido que el tiempo real en un Galaxy F62; no se ofrecen cifras adicionales de latencia absoluta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER IndicVoices valid | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shruti Sindhi | ~56M | Audio de cualquier duración | 33,0 | Apache-2.0 | Hugging Face, motor Cactus |
| IndicConformer Sindhi (int8) | No disponible | No disponible | 33,1 | No disponible en la informacion | Hugging Face (OpenVoiceOS, ONNX) |
| Whisper | No disponible para esta comparacion | No disponible | No comparable (casi no genera devanagari) | No disponible en la informacion | Amplia |

La comparación se limita a IndicConformer Sindhi, ya que el autor excluye explícitamente a Whisper por problemas de escritura. No se dispone de datos de otros modelos ASR de sindhi en la información proporcionada.

## Limitaciones y advertencias

- La salida de sindhi se escribe en devanagari, no en escritura perso-árabe, por lo que los lectores de sindhi perso-árabe no pueden usar directamente la transcripción.
- El autor no reclama superioridad comparativa: en IndicVoices valid está a la par de IndicConformer Sindhi (33,0 frente a 33,1) y el conjunto de conversación es muy pequeño (27 turnos).
- Ningún lector nativo de sindhi ha revisado la salida del modelo, según la model card.
- El conjunto IndicVoices valid comparte fuente con los datos de entrenamiento, lo que probablemente infla los resultados.
- El archivo en fp32 incluido no ha sido probado por el autor.
- Riesgo de alucinación y errores en palabras poco frecuentes, nombres propios y términos técnicos; no se documentan sesgos específicos.
- La licencia del modelo es Apache-2.0, pero los términos de los datos de entrenamiento (IndicVoices, Vaani, LibriSpeech) pueden imponer restricciones adicionales para uso comercial; conviene revisarlos.
- El paquete `cactus-compute` envía recuentos de uso anónimos por defecto; debe configurarse `CACTUS_TELEMETRY=0` para desactivarlo.
- No soporta otras lenguas distintas de sindhi e inglés; para otras lenguas existen modelos separados de la familia Shruti.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/udgamlabs/shruti-sindhi
- Colección de la familia Shruti: https://huggingface.co/collections/udgamlabs/shruti-6ad5f80d9d300685a6249c9b
- Modelo base Cactus Whistle: https://huggingface.co/Cactus-Compute/whistle
- Motor Cactus: https://huggingface.co/Cactus-Compute/cactus
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/udgamlabs/Shruti
- Página del modelo en Udgam Labs: https://udgamlabs.com/models/shruti/sindhi
- Código y ejemplos (GitHub): https://github.com/udgamlabs/shruti/blob/main/docs/sindhi.md
- Releases del binario Cactus: https://huggingface.co/Cactus-Compute/cactus/tree/main/releases/4.1.0
- IndicConformer Sindhi (ONNX): https://huggingface.co/OpenVoiceOS/ai4bharat-indicconformer-sd-onnx
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Dataset Vaani transcription: https://huggingface.co/datasets/ARTPARK-IISc/Vaani-transcription-part
- Dataset LibriSpeech ASR: https://huggingface.co/datasets/openslr/librispeech_asr
